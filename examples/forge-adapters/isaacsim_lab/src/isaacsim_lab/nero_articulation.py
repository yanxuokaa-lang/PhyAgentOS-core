"""Adapter-private native NERO feedback, using caller-owned initialized views.

The caller samples between physics steps with Isaac's NumPy backend. Link poses
are world-frame, metre-valued column-vector transforms. Native quaternions use
wxyz. Joint positions retain the URDF's radians or signed metres, and velocities
retain radians/second or metres/second. Each snapshot owns its returned values.

No jaw-gap helper is provided. The official gripper_joint1/2 have opposite signed
limits and rotated local axes. Their origin separation is not the distance
between jaw surfaces: the collision meshes have an offset that varies along the
finger. A jaw-gap measurement needs a specified contact region and its geometry.
"""

from __future__ import annotations

import xml.etree.ElementTree as ET
from collections.abc import Mapping
from pathlib import Path
from typing import Any

import numpy as np
from scipy.spatial.transform import Rotation

from .dual_nero_scene import SIDES

EXPECTED_JOINTS = tuple(
    f"{side}_{suffix}"
    for side in SIDES
    for suffix in (*(f"joint{i}" for i in range(1, 8)), "gripper_joint1", "gripper_joint2")
)
CHECKED_LINKS = tuple(
    f"{side}_{suffix}"
    for side in SIDES
    for suffix in ("arm_base", "link7", "gripper_flange")
)
LIMIT_TOLERANCE = 1e-5


def _finite_array(value: Any, shape: tuple[int, ...], name: str) -> np.ndarray:
    result = np.array(value, dtype=float, copy=True)
    if result.shape != shape or not np.isfinite(result).all():
        raise ValueError(f"{name} must have shape {shape} and contain finite values")
    return result


class NeroArticulationFeedback:
    """Read SingleArticulation and RigidPrim without importing native SDKs.

    ``compiled_urdf`` accepts an Element, XML text, or a filesystem path produced
    by the existing scene compiler. ``link_prim_paths`` maps all six checked link
    names to their actual USD paths. Both native views may enumerate in any order.
    Construction parses model metadata. ``snapshot`` reads and validates feedback
    on every call, so callers retain control of physics stepping and freshness.
    """

    def __init__(
        self,
        articulation: Any,
        rigid_prims: Any,
        link_prim_paths: Mapping[str, str],
        compiled_urdf: ET.Element | str | Path,
    ) -> None:
        self._articulation = articulation
        self._rigid_prims = rigid_prims
        self._link_prim_paths = dict(link_prim_paths)
        if set(self._link_prim_paths) != set(CHECKED_LINKS):
            raise ValueError("link_prim_paths must map all six expected NERO links")
        paths = tuple(self._link_prim_paths.values())
        if any(not isinstance(path, str) or not path.strip() for path in paths):
            raise ValueError("link_prim_paths must contain nonempty prim paths")
        if len(set(paths)) != len(paths):
            raise ValueError("link_prim_paths must contain six unique prim paths")

        if isinstance(compiled_urdf, ET.Element):
            robot = compiled_urdf
        elif isinstance(compiled_urdf, str) and compiled_urdf.lstrip().startswith("<"):
            robot = ET.fromstring(compiled_urdf)
        else:
            robot = ET.parse(compiled_urdf).getroot()
        if robot.tag != "robot":
            raise ValueError("compiled URDF must have a robot root")
        movable = [joint for joint in robot.findall("joint") if joint.get("type") != "fixed"]
        names = [joint.get("name") for joint in movable]
        if len(names) != 18 or len(set(names)) != 18 or set(names) != set(EXPECTED_JOINTS):
            raise ValueError("compiled URDF must contain all 18 expected NERO joints exactly once")
        links = {link.get("name") for link in robot.findall("link")}
        if not set(CHECKED_LINKS) <= links:
            raise ValueError("compiled URDF is missing checked NERO links")
        self.joint_units: dict[str, str] = {}
        self._joint_limits: dict[str, tuple[float, float]] = {}
        for joint in movable:
            name, kind = joint.attrib["name"], joint.attrib["type"]
            expected_kind = "prismatic" if "_gripper_joint" in name else "revolute"
            if kind != expected_kind:
                raise ValueError(f"compiled NERO joint {name} must be {expected_kind}")
            limit = joint.find("limit")
            if limit is None or not {"lower", "upper"} <= limit.attrib.keys():
                raise ValueError(f"compiled URDF joint {name} is missing position limits")
            lower, upper = float(limit.attrib["lower"]), float(limit.attrib["upper"])
            if not np.isfinite([lower, upper]).all() or lower > upper:
                raise ValueError(f"compiled URDF joint {name} has invalid position limits")
            self._joint_limits[name] = (lower, upper)
            self.joint_units[name] = "rad" if kind == "revolute" else "m"

    def snapshot(self) -> dict[str, Any]:
        """Copy measured joints and world poses, rejecting incomplete feedback.

        Position limits allow an absolute 1e-5 numerical residual, in the joint's
        URDF unit. Accepted values are preserved without clipping or taking abs.
        Quaternions must be unit length within 1e-5 before rotation conversion.
        Native getter failures propagate to the caller.
        """
        names = tuple(self._articulation.dof_names)
        if len(names) != 18 or len(set(names)) != 18 or set(names) != set(EXPECTED_JOINTS):
            raise ValueError("native articulation must expose all 18 expected NERO joints exactly once")
        positions = _finite_array(self._articulation.get_joint_positions(), (18,), "joint positions")
        velocities = _finite_array(self._articulation.get_joint_velocities(), (18,), "joint velocities")
        for name, position in zip(names, positions, strict=True):
            lower, upper = self._joint_limits[name]
            if position < lower - LIMIT_TOLERANCE or position > upper + LIMIT_TOLERANCE:
                raise ValueError(f"native joint {name}={position} is outside its URDF limit [{lower}, {upper}]")

        paths = tuple(self._rigid_prims.prim_paths)
        if len(paths) != 6 or len(set(paths)) != 6 or set(paths) != set(self._link_prim_paths.values()):
            raise ValueError("native rigid view must expose the six expected prim paths exactly once")
        translations, orientations = self._rigid_prims.get_world_poses()
        translations = _finite_array(translations, (6, 3), "world positions")
        orientations = _finite_array(orientations, (6, 4), "world quaternions (wxyz)")
        norms = np.linalg.norm(orientations, axis=1)
        if not np.allclose(norms, 1.0, atol=1e-5, rtol=0):
            raise ValueError("world quaternions (wxyz) must have unit length")
        rotations = Rotation.from_quat(orientations[:, [1, 2, 3, 0]]).as_matrix()
        path_indices = {path: index for index, path in enumerate(paths)}
        world_poses = {}
        for name, path in self._link_prim_paths.items():
            index = path_indices[path]
            pose = np.eye(4)
            pose[:3, 3] = translations[index]
            pose[:3, :3] = rotations[index]
            world_poses[name] = pose
        return {
            "joint_positions": dict(zip(names, positions.tolist(), strict=True)),
            "joint_velocities": dict(zip(names, velocities.tolist(), strict=True)),
            "world_poses_numpy": world_poses,
        }
