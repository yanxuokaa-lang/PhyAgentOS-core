"""Native feedback tests with ordinary objects and official URDF joint geometry.

The self-contained fixture retains upstream joint origins, axes and limits from
AgileX open_nero revision 9164ce5b4ced1f0926a18849fc6cf70b392a4e54. Visual,
collision and inertial data are unnecessary for feedback. Scene composition
still goes through the existing compiler. No SDK, physics or hardware is used.
"""

import builtins
import copy
import importlib
import json
import xml.etree.ElementTree as ET
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import pytest
from scipy.spatial.transform import Rotation

from isaacsim_lab import nero_articulation
from isaacsim_lab.dual_nero_scene import (
    RETAINED_LINKS,
    SIDES,
    compile_urdf,
    forward_kinematics,
)
from isaacsim_lab.nero_articulation import CHECKED_LINKS, NeroArticulationFeedback

ADAPTER = Path(__file__).resolve().parents[1]
CONFIG = ADAPTER / "configs/labutopia-dual-nero.json"
OFFICIAL_ARM_GEOMETRY = (
    ("0 0 0.138", "0 0 0", "-2.70526", "2.70526"),
    ("0 0 0", "1.5707963 3.1415926 0", "-1.74", "1.74"),
    ("0 -0.31 0", "-1.5707963 0 3.1415926926", "-2.75", "2.75"),
    ("0 0 0", "-1.5707963 0 3.1415926926", "-1.01", "2.14"),
    ("0 -0.27001 0", "1.5707963 -1.5707963 0", "-2.75", "2.75"),
    ("0 0 0", "1.5707963 -1.5707963 0", "-0.73", "0.95"),
    ("0 -0.0235 0", "1.5707963 0 0", "-1.5707963", "1.5707963"),
)


@pytest.fixture
def urdf_path(tmp_path):
    config = json.loads(CONFIG.read_text(encoding="utf-8"))
    robot = ET.Element("robot", name="official_joint_geometry")
    for name in sorted(RETAINED_LINKS):
        ET.SubElement(robot, "link", name=name)
    for side in SIDES:
        mount = ET.SubElement(robot, "joint", name=f"{side}_arm_joint", type="fixed")
        ET.SubElement(mount, "parent", link="base_link")
        ET.SubElement(mount, "child", link=f"{side}_arm_base")
        for index, (xyz, rpy, lower, upper) in enumerate(OFFICIAL_ARM_GEOMETRY, start=1):
            joint = ET.SubElement(robot, "joint", name=f"{side}_joint{index}", type="revolute")
            parent = f"{side}_arm_base" if index == 1 else f"{side}_link{index - 1}"
            ET.SubElement(joint, "parent", link=parent)
            ET.SubElement(joint, "child", link=f"{side}_link{index}")
            ET.SubElement(joint, "origin", xyz=xyz, rpy=rpy)
            ET.SubElement(joint, "axis", xyz="0 0 1")
            ET.SubElement(joint, "limit", lower=lower, upper=upper, effort="100", velocity="5")
        for suffix, parent, child, xyz, rpy in (
            ("gripper_flange_joint", "link7", "gripper_flange", "0.032 0 -0.0235", "-1.5708 0 -1.5708"),
            ("gripper_base_joint", "gripper_flange", "gripper_base", "0 0 0.0055", "0 0 0"),
        ):
            joint = ET.SubElement(robot, "joint", name=f"{side}_{suffix}", type="fixed")
            ET.SubElement(joint, "parent", link=f"{side}_{parent}")
            ET.SubElement(joint, "child", link=f"{side}_{child}")
            ET.SubElement(joint, "origin", xyz=xyz, rpy=rpy)
        for index, rpy, axis, lower, upper in (
            (1, "1.5707963 0 3.1415926", "0 0 1", "0", "0.05"),
            (2, "1.5707963 0 0", "0 0 -1", "-0.05", "0"),
        ):
            joint = ET.SubElement(robot, "joint", name=f"{side}_gripper_joint{index}", type="prismatic")
            ET.SubElement(joint, "parent", link=f"{side}_gripper_base")
            ET.SubElement(joint, "child", link=f"{side}_gripper_link{index}")
            ET.SubElement(joint, "origin", xyz="0 0 0.1358", rpy=rpy)
            ET.SubElement(joint, "axis", xyz=axis)
            ET.SubElement(joint, "limit", lower=lower, upper=upper, effort="10", velocity="3")
    donor = tmp_path / "donor.urdf"
    ET.ElementTree(robot).write(donor, encoding="utf-8")
    config["donor_urdf"] = str(donor)
    compiled = tmp_path / "tabletop.urdf"
    compile_urdf(config, compiled)
    return compiled


class ArticulationView:
    def __init__(self, names, positions, velocities):
        self.dof_names = list(names)
        self.positions = positions
        self.velocities = velocities
        self.reads = []

    def get_joint_positions(self):
        self.reads.append("positions")
        return self.positions

    def get_joint_velocities(self):
        self.reads.append("velocities")
        return self.velocities


class RigidView:
    def __init__(self, paths, translations, orientations):
        self.prim_paths = list(paths)
        self.translations = translations
        self.orientations = orientations
        self.reads = []

    def get_world_poses(self):
        self.reads.append("world poses")
        return self.translations, self.orientations


@pytest.fixture
def native(urdf_path):
    robot = ET.parse(urdf_path).getroot()
    joints = [joint for joint in robot.findall("joint") if joint.get("type") != "fixed"]
    q = {}
    for index, joint in enumerate(joints):
        limit = joint.find("limit")
        lower, upper = float(limit.get("lower")), float(limit.get("upper"))
        q[joint.get("name")] = lower + (upper - lower) * (index + 1) / 20
    qd = {name: 0.01 * (index - 8) for index, name in enumerate(q)}
    world_from_base = np.eye(4)
    world_from_base[:3, 3] = json.loads(CONFIG.read_text(encoding="utf-8"))["base_origin_m"]
    fk = forward_kinematics(robot, q)
    poses = {name: world_from_base @ fk[name] for name in CHECKED_LINKS}
    mapping = {name: f"/World/DualNero/{name}" for name in CHECKED_LINKS}
    # Both native views deliberately differ from URDF order and mapping order.
    names = list(reversed(q))
    link_names = list(CHECKED_LINKS[2:] + CHECKED_LINKS[:2])
    articulation = ArticulationView(
        names, np.array([q[name] for name in names]), np.array([qd[name] for name in names]),
    )
    rigid = RigidView(
        [mapping[name] for name in link_names],
        np.array([poses[name][:3, 3] for name in link_names]),
        np.array([np.roll(Rotation.from_matrix(poses[name][:3, :3]).as_quat(), 1) for name in link_names]),
    )
    feedback = NeroArticulationFeedback(articulation, rigid, mapping, urdf_path)
    return SimpleNamespace(
        robot=robot, path=urdf_path, mapping=mapping, q=q, qd=qd, poses=poses,
        articulation=articulation, rigid=rigid, feedback=feedback,
    )


def test_snapshot_aligns_both_views_with_real_joint_geometry(native):
    snapshot = native.feedback.snapshot()
    assert set(snapshot) == {"joint_positions", "joint_velocities", "world_poses_numpy"}
    assert snapshot["joint_positions"] == native.q
    assert snapshot["joint_velocities"] == native.qd
    for name, pose in native.poses.items():
        actual = snapshot["world_poses_numpy"][name]
        assert isinstance(actual, np.ndarray)
        np.testing.assert_allclose(actual, pose, atol=1e-12)
    assert native.articulation.reads == ["positions", "velocities"]
    assert native.rigid.reads == ["world poses"]
    assert native.q["left_gripper_joint2"] < 0
    for side in SIDES:
        assert native.feedback.joint_units[f"{side}_joint1"] == "rad"
        assert native.feedback.joint_units[f"{side}_gripper_joint2"] == "m"


@pytest.mark.parametrize("source_kind", ["element", "xml", "path", "string_path"])
def test_constructor_accepts_compiled_urdf_sources_without_reading_views(native, source_kind):
    sources = {
        "element": native.robot, "xml": ET.tostring(native.robot, encoding="unicode"),
        "path": native.path, "string_path": str(native.path),
    }
    feedback = NeroArticulationFeedback(
        native.articulation, native.rigid, native.mapping, sources[source_kind],
    )
    assert native.articulation.reads == native.rigid.reads == []
    assert feedback.snapshot()["joint_positions"] == native.q


def test_import_and_construction_do_not_import_native_sdk(native, monkeypatch):
    original_import = builtins.__import__

    def offline_import(name, *args, **kwargs):
        if name.split(".")[0] in {"isaacsim", "omni", "pxr", "pyAgxArm"}:
            pytest.fail(f"native SDK import attempted: {name}")
        return original_import(name, *args, **kwargs)

    monkeypatch.setattr(builtins, "__import__", offline_import)
    importlib.reload(nero_articulation)
    feedback = nero_articulation.NeroArticulationFeedback(
        native.articulation, native.rigid, native.mapping, native.robot,
    )
    assert feedback.snapshot()["joint_positions"] == native.q


@pytest.mark.parametrize("defect", ["missing", "duplicate", "unknown", "extra"])
def test_snapshot_rejects_incomplete_or_ambiguous_joints(native, defect):
    names = native.articulation.dof_names
    if defect == "missing":
        names.pop()
    elif defect == "duplicate":
        names[-1] = names[0]
    elif defect == "unknown":
        names[-1] = "left_unknown_joint"
    else:
        names.append("extra_joint")
    with pytest.raises(ValueError, match="18 expected NERO joints exactly once"):
        native.feedback.snapshot()


@pytest.mark.parametrize("field", ["positions", "velocities"])
@pytest.mark.parametrize("shape", [(17,), (19,), (1, 18), (18, 1)])
def test_snapshot_rejects_wrong_joint_array_shape(native, field, shape):
    setattr(native.articulation, field, np.zeros(shape))
    with pytest.raises(ValueError, match=f"joint {field} must have shape"):
        native.feedback.snapshot()


@pytest.mark.parametrize("value", [np.nan, np.inf, -np.inf])
@pytest.mark.parametrize("field", ["positions", "velocities", "translations", "orientations"])
def test_snapshot_rejects_nonfinite_measurements(native, field, value):
    view = native.articulation if field in {"positions", "velocities"} else native.rigid
    getattr(view, field).flat[0] = value
    with pytest.raises(ValueError, match="finite"):
        native.feedback.snapshot()


@pytest.mark.parametrize("side", SIDES)
@pytest.mark.parametrize("suffix", ["joint1", "gripper_joint1", "gripper_joint2"])
@pytest.mark.parametrize("bound", ["lower", "upper"])
@pytest.mark.parametrize("residual", [0.0, 0.5e-5, 2e-5])
def test_urdf_position_limits_allow_only_numerical_residual(native, side, suffix, bound, residual):
    name = f"{side}_{suffix}"
    limit = native.robot.find(f"joint[@name='{name}']/limit")
    value = float(limit.get(bound)) + (-residual if bound == "lower" else residual)
    native.articulation.positions[native.articulation.dof_names.index(name)] = value
    if residual > 1e-5:
        with pytest.raises(ValueError, match=f"{name}=.*outside its URDF limit"):
            native.feedback.snapshot()
    else:
        assert native.feedback.snapshot()["joint_positions"][name] == value


@pytest.mark.parametrize("field,shape", [("translations", (5, 3)), ("translations", (6, 4)), ("orientations", (6, 3)), ("orientations", (1, 6, 4))])
def test_snapshot_rejects_wrong_pose_array_shape(native, field, shape):
    setattr(native.rigid, field, np.zeros(shape))
    with pytest.raises(ValueError, match="must have shape"):
        native.feedback.snapshot()


@pytest.mark.parametrize("quaternion", [(0, 0, 0, 0), (2, 0, 0, 0), (1, 1, 0, 0), (1e-12, 0, 0, 0)])
def test_snapshot_rejects_bad_quaternions(native, quaternion):
    native.rigid.orientations[0] = quaternion
    with pytest.raises(ValueError, match="quaternions.*unit length"):
        native.feedback.snapshot()


def test_wxyz_quaternion_conversion_and_small_unit_residual(native):
    native.rigid.orientations[0] = np.array([np.sqrt(0.5), 0, 0, np.sqrt(0.5)]) * (1 + 0.5e-5)
    snapshot = native.feedback.snapshot()
    name = next(name for name, path in native.mapping.items() if path == native.rigid.prim_paths[0])
    rotation = snapshot["world_poses_numpy"][name][:3, :3]
    np.testing.assert_allclose(rotation, [[0, -1, 0], [1, 0, 0], [0, 0, 1]], atol=1e-12)
    np.testing.assert_allclose(rotation.T @ rotation, np.eye(3), atol=1e-12)


@pytest.mark.parametrize("defect", ["missing", "duplicate", "unknown", "extra"])
def test_snapshot_rejects_incomplete_or_ambiguous_link_view(native, defect):
    paths = native.rigid.prim_paths
    if defect == "missing":
        paths.pop()
    elif defect == "duplicate":
        paths[-1] = paths[0]
    elif defect == "unknown":
        paths[-1] = "/World/Unknown"
    else:
        paths.append("/World/Extra")
    with pytest.raises(ValueError, match="six expected prim paths exactly once"):
        native.feedback.snapshot()


@pytest.mark.parametrize("defect", ["missing", "unknown_side", "duplicate_path", "empty_path"])
def test_constructor_rejects_invalid_link_mapping(native, defect):
    mapping = dict(native.mapping)
    if defect == "missing":
        mapping.pop("left_arm_base")
    elif defect == "unknown_side":
        mapping["middle_arm_base"] = mapping.pop("left_arm_base")
    elif defect == "duplicate_path":
        mapping["left_arm_base"] = mapping["right_arm_base"]
    else:
        mapping["left_arm_base"] = ""
    with pytest.raises(ValueError, match="link_prim_paths"):
        NeroArticulationFeedback(native.articulation, native.rigid, mapping, native.robot)


@pytest.mark.parametrize("defect", ["missing", "duplicate", "unknown", "wrong_type", "missing_limit", "inverted_limit", "nonfinite_limit", "missing_link", "wrong_root"])
def test_constructor_rejects_invalid_compiled_urdf(native, defect):
    robot = copy.deepcopy(native.robot)
    joint = robot.find("joint[@name='left_gripper_joint2']")
    if defect == "missing":
        robot.remove(joint)
    elif defect == "duplicate":
        robot.append(copy.deepcopy(joint))
    elif defect == "unknown":
        joint.set("name", "middle_gripper_joint2")
    elif defect == "wrong_type":
        joint.set("type", "revolute")
    elif defect == "missing_limit":
        joint.remove(joint.find("limit"))
    elif defect == "inverted_limit":
        joint.find("limit").set("lower", "1")
    elif defect == "nonfinite_limit":
        joint.find("limit").set("upper", "nan")
    elif defect == "missing_link":
        robot.remove(robot.find("link[@name='left_link7']"))
    else:
        robot.tag = "not_robot"
    with pytest.raises(ValueError, match="URDF|NERO"):
        NeroArticulationFeedback(native.articulation, native.rigid, native.mapping, robot)


def test_snapshots_copy_values_and_follow_later_view_reordering(native):
    first = native.feedback.snapshot()
    native.articulation.dof_names.reverse()
    native.articulation.positions = native.articulation.positions[::-1].copy()
    native.articulation.velocities = native.articulation.velocities[::-1].copy()
    native.rigid.prim_paths.reverse()
    native.rigid.translations = native.rigid.translations[::-1].copy()
    native.rigid.orientations = native.rigid.orientations[::-1].copy()
    second = native.feedback.snapshot()
    assert first["joint_positions"] == second["joint_positions"] == native.q
    for name in CHECKED_LINKS:
        np.testing.assert_allclose(second["world_poses_numpy"][name], first["world_poses_numpy"][name])
    name = native.articulation.dof_names[0]
    native.articulation.positions[0] += 0.001
    native.articulation.velocities[0] += 0.001
    native.rigid.translations[:] += 1
    third = native.feedback.snapshot()
    assert first["joint_positions"][name] == native.q[name]
    assert third["joint_positions"][name] == native.q[name] + 0.001
    assert first["joint_velocities"] == native.qd
    for name in CHECKED_LINKS:
        np.testing.assert_allclose(first["world_poses_numpy"][name], native.poses[name], atol=1e-12)


def test_native_getter_failure_propagates(native, monkeypatch):
    def unavailable():
        raise RuntimeError("native handle unavailable")

    monkeypatch.setattr(native.rigid, "get_world_poses", unavailable)
    with pytest.raises(RuntimeError, match="native handle unavailable"):
        native.feedback.snapshot()


def test_installed_official_urdf_through_scene_compiler(native, tmp_path):
    config = json.loads(CONFIG.read_text(encoding="utf-8"))
    assets = (CONFIG.parent / config["asset_root"]).resolve()
    donor = assets / config["donor_urdf"]
    if not donor.is_file():
        pytest.skip("optional external official open_nero assets are unavailable")
    config.update(asset_root=str(assets), donor_urdf=str(donor))
    compiled = tmp_path / "official_tabletop.urdf"
    compile_urdf(config, compiled)
    feedback = NeroArticulationFeedback(native.articulation, native.rigid, native.mapping, compiled)
    assert feedback.snapshot()["joint_positions"] == native.q
    assert feedback.joint_units == native.feedback.joint_units
    actual_fk = forward_kinematics(ET.parse(compiled).getroot(), native.q)
    fixture_fk = forward_kinematics(native.robot, native.q)
    for name in CHECKED_LINKS:
        np.testing.assert_allclose(actual_fk[name], fixture_fk[name], atol=1e-12)
