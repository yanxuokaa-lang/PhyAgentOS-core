"""Independent tabletop dual-NERO deployment and paused RGB-D preview.

The pure compiler/FK helpers do not import Isaac Sim. The preview creates one
SimulationApp, imports real upstream meshes/joints, authors an initial posture,
and renders without advancing simulation time. It is not a motion Provider.
"""

from __future__ import annotations

import argparse
import copy
import json
import math
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

import numpy as np
from scipy.spatial.transform import Rotation

SIDES = ("left", "right")
ARM_LINK_SUFFIXES = (
    "arm_base", *(f"link{i}" for i in range(1, 8)),
    "gripper_flange", "gripper_base", "gripper_link1", "gripper_link2",
)
RETAINED_LINKS = {"base_link"} | {
    f"{side}_{suffix}" for side in SIDES for suffix in ARM_LINK_SUFFIXES
}


def _vector(value: Any, name: str, length: int = 3) -> np.ndarray:
    result = np.asarray(value, dtype=float)
    if result.shape != (length,) or not np.isfinite(result).all():
        raise ValueError(f"{name} must contain {length} finite numbers")
    return result


def load_config(path: Path | str, asset_root: Path | str | None = None) -> dict[str, Any]:
    """Resolve deployment paths and reject configurations the preview cannot build."""
    path = Path(path).resolve()
    config = json.loads(path.read_text(encoding="utf-8"))
    for key in ("source_scene", "asset_root"):
        value = Path(asset_root) if key == "asset_root" and asset_root else Path(config[key])
        config[key] = str((path.parent / value).resolve())
    config["donor_urdf"] = str((Path(config["asset_root"]) / config["donor_urdf"]).resolve())
    for key in ("source_scene", "donor_urdf"):
        if not Path(config[key]).is_file():
            raise FileNotFoundError(f"{key} does not exist: {config[key]}")
    table_z = float(config["table_top_z_m"])
    base = _vector(config["base_origin_m"], "base_origin_m")
    plate = _vector(config["base_plate"]["size_m"], "base_plate.size_m")
    if np.any(plate <= 0) or float(config["base_plate"]["mass_kg"]) <= 0:
        raise ValueError("base plate dimensions and mass must be positive")
    if not math.isclose(base[2] - plate[2], table_z, abs_tol=1e-6):
        raise ValueError("base origin must place the bottom of the mounting plate on the tabletop")
    mount_xyz = []
    for side in SIDES:
        mount = config["arm_mounts"][side]
        mount_xyz.append(_vector(mount["translation_m"], f"{side} mount translation"))
        rpy = _vector(mount["rpy_rad"], f"{side} mount rpy")
        if not np.allclose(rpy[:2], 0, atol=1e-8):
            raise ValueError("arm bases must remain upright (mount roll/pitch must be zero)")
    if not np.allclose(mount_xyz[0] - mount_xyz[1], [0, 0.6, 0], atol=1e-8):
        raise ValueError("arm bases must be 0.60 m apart along world Y")
    global_camera = config["global_camera"]
    eye = _vector(global_camera["position_m"], "global camera position")
    maximum = float(global_camera["max_height_above_table_m"])
    if maximum > 0.8 or eye[2] - table_z > maximum + 1e-9 or eye[2] <= base[2]:
        raise ValueError("global camera optical center must be above the base and at most 0.80 m above tabletop")
    target = _vector(global_camera["look_at_m"], "global camera target")
    if not np.allclose(target[:2], eye[:2], atol=1e-9) or target[2] >= eye[2]:
        raise ValueError("global camera must look vertically downward along world -Z")
    for name in ("global_camera", "wrist_cameras"):
        camera = config[name]
        for stream in ("rgb", "depth"):
            stream_config = camera_stream_config(camera, stream)
            resolution = _vector(stream_config["resolution"], f"{name}.{stream}.resolution", 2)
            if np.any(resolution <= 0) or np.any(resolution != resolution.astype(int)):
                raise ValueError(f"{name} resolution must contain positive integers")
            for key in ("hfov_deg", "vfov_deg"):
                if not 0 < float(stream_config[key]) < 180:
                    raise ValueError(f"{name}.{stream}.{key} must be between 0 and 180 degrees")
        clipping = _vector(camera["clipping_range_m"], f"{name} clipping", 2)
        if not 0 < clipping[0] < clipping[1]:
            raise ValueError(f"{name} clipping range must be positive and increasing")
        position = camera["position_m"] if name == "global_camera" else camera["translation_m"]
        look_at_matrix(position, camera["look_at_m"], camera["up"])
    if config["wrist_cameras"]["parent_link_suffix"] != "gripper_base":
        raise ValueError("this deployment mounts wrist cameras on the real gripper_base links")
    for key in ("robot_prim_path", "rig_prim_path"):
        if not config[key].startswith("/World/"):
            raise ValueError(f"{key} must be a child of /World")
    if config["robot_prim_path"] == config["rig_prim_path"]:
        raise ValueError("robot and rig prim paths must be distinct")
    config["config_path"] = str(path)
    return config


def camera_stream_config(camera: dict[str, Any], stream: str) -> dict[str, Any]:
    """Use the nominal depth optics unless an independent RGB imager is configured."""
    return camera["rgb"] if stream == "rgb" and "rgb" in camera else camera


def _rgb_statistics(rgb: Any, name: str) -> dict[str, Any]:
    """Reject constant renders such as the observed unlit all-black capture."""
    pixels = np.asarray(rgb).reshape(-1, 3)
    if np.ptp(pixels, axis=0).max() == 0:
        raise RuntimeError(f"RGB render is spatially constant: {name}; check preview lighting and camera view")
    return {"mean_rgb": pixels.mean(axis=0).tolist(),
            "std_rgb": pixels.std(axis=0).tolist(),
            "min_rgb": pixels.min(axis=0).tolist(), "max_rgb": pixels.max(axis=0).tolist()}


def _numbers(values: Any) -> str:
    return " ".join(f"{float(value):.16g}" for value in values)


def _resolve_mesh(filename: str, donor: Path, asset_root: Path) -> Path:
    if filename.startswith("package://"):
        mesh = asset_root / filename.removeprefix("package://")
    elif filename.startswith("file://"):
        mesh = Path(filename.removeprefix("file://"))
    else:
        mesh = donor.parent / filename
    mesh = mesh.resolve()
    if not mesh.is_file():
        raise FileNotFoundError(f"official NERO mesh does not exist: {mesh}")
    return mesh


def compile_urdf(config: dict[str, Any], destination: Path | str) -> dict[str, Any]:
    """Retain the real 18-DOF arm chains and replace only their tabletop mounting."""
    donor = Path(config["donor_urdf"])
    source = ET.parse(donor).getroot()
    links = {link.attrib["name"]: link for link in source.findall("link")}
    missing = RETAINED_LINKS - links.keys()
    if missing:
        raise ValueError(f"official donor is missing arm links: {sorted(missing)}")
    robot = ET.Element("robot", name="dual_nero_tabletop")
    for material in source.findall("material"):
        robot.append(copy.deepcopy(material))
    for link in source.findall("link"):
        if link.attrib["name"] not in RETAINED_LINKS:
            continue
        copied = copy.deepcopy(link)
        if copied.attrib["name"] == "base_link":
            copied.clear()
            copied.attrib["name"] = "base_link"
            size = np.asarray(config["base_plate"]["size_m"], dtype=float)
            mass = float(config["base_plate"]["mass_kg"])
            center = [0, 0, -size[2] / 2]
            inertial = ET.SubElement(copied, "inertial")
            ET.SubElement(inertial, "origin", xyz=_numbers(center), rpy="0 0 0")
            ET.SubElement(inertial, "mass", value=str(mass))
            inertia = mass / 12 * np.array([
                size[1] ** 2 + size[2] ** 2,
                size[0] ** 2 + size[2] ** 2,
                size[0] ** 2 + size[1] ** 2,
            ])
            ET.SubElement(inertial, "inertia", ixx=str(inertia[0]), iyy=str(inertia[1]),
                          izz=str(inertia[2]), ixy="0", ixz="0", iyz="0")
            for tag in ("visual", "collision"):
                element = ET.SubElement(copied, tag)
                ET.SubElement(element, "origin", xyz=_numbers(center), rpy="0 0 0")
                ET.SubElement(ET.SubElement(element, "geometry"), "box", size=_numbers(size))
                if tag == "visual":
                    material = ET.SubElement(element, "material", name="tabletop_mount")
                    ET.SubElement(material, "color", rgba="0.2 0.23 0.28 1")
        for mesh in copied.findall(".//mesh"):
            mesh.set("filename", str(_resolve_mesh(mesh.attrib["filename"], donor, Path(config["asset_root"]))))
        robot.append(copied)
    for joint in source.findall("joint"):
        parent = joint.find("parent").attrib["link"]
        child = joint.find("child").attrib["link"]
        if parent not in RETAINED_LINKS or child not in RETAINED_LINKS:
            continue
        copied = copy.deepcopy(joint)
        for side in SIDES:
            if copied.attrib["name"] == f"{side}_arm_joint":
                mount = config["arm_mounts"][side]
                origin = copied.find("origin")
                if origin is None:
                    origin = ET.SubElement(copied, "origin")
                origin.set("xyz", _numbers(mount["translation_m"]))
                origin.set("rpy", _numbers(mount["rpy_rad"]))
        robot.append(copied)
    counts = {kind: len([j for j in robot.findall("joint") if j.attrib["type"] == kind])
              for kind in ("revolute", "prismatic", "fixed")}
    if counts != {"revolute": 14, "prismatic": 4, "fixed": 6}:
        raise ValueError(f"expected the real 14R+4P dual-NERO chains; got {counts}")
    validate_initial_joints(robot, config["initial_joints"])
    ET.indent(robot, space="  ")
    destination = Path(destination)
    ET.ElementTree(robot).write(destination, encoding="utf-8", xml_declaration=True)
    return {"links": len(RETAINED_LINKS), "joints": counts,
            "mesh_files": sorted({m.attrib["filename"] for m in robot.findall(".//mesh")}),
            "source_urdf": str(donor), "compiled_urdf": str(destination)}


def validate_initial_joints(robot: ET.Element, positions: dict[str, float]) -> None:
    movable = {j.attrib["name"]: j for j in robot.findall("joint") if j.attrib["type"] != "fixed"}
    if positions.keys() != movable.keys():
        raise ValueError(f"initial joints must specify exactly {sorted(movable)}")
    for name, joint in movable.items():
        value = float(positions[name])
        limit = joint.find("limit")
        if not math.isfinite(value) or not float(limit.attrib["lower"]) <= value <= float(limit.attrib["upper"]):
            raise ValueError(f"initial joint {name}={value} is outside its official URDF limit")


def _origin_matrix(origin: ET.Element | None) -> np.ndarray:
    result = np.eye(4)
    if origin is not None:
        result[:3, 3] = np.fromstring(origin.get("xyz", "0 0 0"), sep=" ")
        result[:3, :3] = Rotation.from_euler("xyz", np.fromstring(origin.get("rpy", "0 0 0"), sep=" ")).as_matrix()
    return result


def forward_kinematics(robot: ET.Element, positions: dict[str, float]) -> dict[str, np.ndarray]:
    """URDF base-relative column-vector transforms; revolute inputs are radians."""
    validate_initial_joints(robot, positions)
    poses = {"base_link": np.eye(4)}
    pending = list(robot.findall("joint"))
    while pending:
        progressed = False
        for joint in pending[:]:
            parent, child = (joint.find(tag).attrib["link"] for tag in ("parent", "child"))
            if parent not in poses:
                continue
            motion = np.eye(4)
            kind = joint.attrib["type"]
            if kind != "fixed":
                axis = np.fromstring(joint.find("axis").get("xyz", "1 0 0"), sep=" ")
                axis /= np.linalg.norm(axis)
                q = positions[joint.attrib["name"]]
                if kind == "revolute":
                    motion[:3, :3] = Rotation.from_rotvec(axis * q).as_matrix()
                elif kind == "prismatic":
                    motion[:3, 3] = axis * q
                else:
                    raise ValueError(f"unsupported donor joint type: {kind}")
            poses[child] = poses[parent] @ _origin_matrix(joint.find("origin")) @ motion
            pending.remove(joint)
            progressed = True
        if not progressed:
            raise ValueError("donor joint graph is disconnected or cyclic")
    return poses


def look_at_matrix(eye: Any, target: Any, up: Any = (0, 0, 1)) -> np.ndarray:
    """Return a USD camera pose (-Z forward, +Y up) in the supplied parent frame."""
    eye, target, up = (_vector(value, name) for value, name in ((eye, "eye"), (target, "target"), (up, "up")))
    back = eye - target
    if np.linalg.norm(back) < 1e-9:
        raise ValueError("camera eye and target must differ")
    back /= np.linalg.norm(back)
    right = np.cross(up, back)
    if np.linalg.norm(right) < 1e-9:
        raise ValueError("camera up vector must not be parallel to the view direction")
    right /= np.linalg.norm(right)
    result = np.eye(4)
    result[:3, :3] = np.column_stack((right, np.cross(back, right), back))
    result[:3, 3] = eye
    return result


def compare_preservation(before: dict[str, Any], after: dict[str, Any]) -> dict[str, Any]:
    """Compare original nonrobot content; additional new robot/rig paths are allowed."""
    changes = []
    for path, old in before.items():
        new = after.get(path)
        if new is None:
            changes.append({"path": path, "change": "missing"})
            continue
        for key in ("type", "attributes", "relationships"):
            if old[key] != new[key]:
                changes.append({"path": path, "change": key})
        old_world, new_world = old.get("world"), new.get("world")
        if (old_world is None) != (new_world is None) or (
            old_world is not None and not np.allclose(old_world, new_world, atol=1e-8, rtol=0)
        ):
            changes.append({"path": path, "change": "world_transform"})
    return {"original_nonrobot_prims": len(before), "changed": changes,
            "preserved": not changes,
            "scope": "composed USD paths/types/attribute values/relationships/world transforms; no runtime physics claim"}


def _snapshot(stage: Any, excluded_roots: list[str]) -> dict[str, Any]:
    from pxr import UsdGeom

    cache = UsdGeom.XformCache()
    result = {}
    for prim in stage.TraverseAll():
        path = str(prim.GetPath())
        if any(path == root or path.startswith(root + "/") for root in excluded_roots):
            continue
        attributes = {}
        for attribute in prim.GetAttributes():
            attributes[attribute.GetName()] = {
                "type": str(attribute.GetTypeName()), "value": repr(attribute.Get()),
                "samples": [(time, repr(attribute.Get(time))) for time in attribute.GetTimeSamples()],
                "connections": [str(p) for p in attribute.GetConnections()],
            }
        xform = UsdGeom.Xformable(prim)
        result[path] = {"type": prim.GetTypeName(), "attributes": attributes,
                        "relationships": {r.GetName(): [str(p) for p in r.GetTargets()] for r in prim.GetRelationships()},
                        "world": np.asarray(cache.GetLocalToWorldTransform(prim)).tolist() if xform else None}
    return result


def _write_json(path: Path, value: Any) -> None:
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def prepare_output(config: dict[str, Any], output_dir: Path | str) -> dict[str, Any]:
    """Reserve a new run directory and compile the official robot; no simulator required."""
    output_dir = Path(output_dir).resolve()
    output_dir.mkdir(parents=True, exist_ok=False)
    compiled = compile_urdf(config, output_dir / "dual_nero_tabletop.urdf")
    revision = subprocess.run(["git", "-C", config["asset_root"], "rev-parse", "HEAD"],
                              check=True, capture_output=True, text=True).stdout.strip()
    poses = forward_kinematics(ET.parse(compiled["compiled_urdf"]).getroot(), config["initial_joints"])
    metadata = {"status": "compiled_only", "upstream_repository": config["upstream_repository"],
                "upstream_git_revision": revision, "asset_root": config["asset_root"],
                "acquisition_command": "git clone --branch master https://github.com/agilexrobotics/open_nero.git out/dual-nero-assets/open_nero",
                "compiler": compiled, "world_up": "Z", "meters_per_unit": 1.0,
                "arm_base_separation_m": 0.6,
                "initial_posture_method": "URDF FK authored in paused USD plus native JointStateAPI; no physics steps",
                "initial_joint_units": "revolute rad; prismatic m",
                "link_poses_in_base_column_vector": {name: matrix.tolist() for name, matrix in poses.items()},
                "evidence_boundary": "compile/preview only; no dual-arm control, hardware, task or dynamic-physics acceptance"}
    _write_json(output_dir / "resolved_config.json", config)
    _write_json(output_dir / "build_metadata.json", metadata)
    return metadata


def _set_local_matrix(prim: Any, matrix: np.ndarray) -> None:
    from pxr import Gf, UsdGeom

    UsdGeom.Xformable(prim).MakeMatrixXform().Set(Gf.Matrix4d(matrix.T.tolist()))


def _find_named(root: Any, name: str) -> Any:
    from pxr import Usd

    candidates = [prim for prim in Usd.PrimRange(root) if prim.GetName() == name]
    if len(candidates) != 1:
        raise RuntimeError(f"native URDF import must contain exactly one {name}; found {len(candidates)}")
    return candidates[0]


def _cube(stage: Any, path: str, size: Any, center: Any, collision: bool = False,
          color: tuple[float, float, float] = (0.22, 0.25, 0.3)) -> Any:
    from pxr import Gf, UsdGeom, UsdPhysics

    cube = UsdGeom.Cube.Define(stage, path)
    cube.CreateSizeAttr(1.0)
    cube.AddTranslateOp().Set(Gf.Vec3d(*center))
    cube.AddScaleOp().Set(Gf.Vec3f(*size))
    cube.CreateDisplayColorAttr([Gf.Vec3f(*color)])
    if collision:
        UsdPhysics.CollisionAPI.Apply(cube.GetPrim()).CreateCollisionEnabledAttr(True)
    return cube


def _author_posture(stage: Any, config: dict[str, Any], compiled_urdf: Path) -> dict[str, str]:
    from pxr import PhysxSchema, UsdGeom, UsdPhysics

    root = stage.GetPrimAtPath(config["robot_prim_path"])
    base = np.eye(4)
    base[:3, 3] = config["base_origin_m"]
    _set_local_matrix(root, base)
    robot = ET.parse(compiled_urdf).getroot()
    poses = forward_kinematics(robot, config["initial_joints"])
    links = {name: _find_named(root, name) for name in poses}
    cache = UsdGeom.XformCache()
    # Native importer emits sibling links. Parent-aware conversion also handles nested links.
    for name in sorted(links, key=lambda n: len(str(links[n].GetPath()).split("/"))):
        prim = links[name]
        parent_world = np.asarray(cache.GetLocalToWorldTransform(prim.GetParent())).T
        _set_local_matrix(prim, np.linalg.inv(parent_world) @ base @ poses[name])
        cache.Clear()
    for joint in robot.findall("joint"):
        kind, name = joint.attrib["type"], joint.attrib["name"]
        if kind == "fixed":
            continue
        prim = _find_named(root, name)
        token = "angular" if kind == "revolute" else "linear"
        value = float(config["initial_joints"][name])
        value = math.degrees(value) if kind == "revolute" else value
        state = PhysxSchema.JointStateAPI.Apply(prim, token)
        state.CreatePositionAttr(value)
        state.CreateVelocityAttr(0.0)
        # Imported drives must agree with the initial authored pose when inspected later.
        if prim.HasAPI(UsdPhysics.DriveAPI, token):
            UsdPhysics.DriveAPI(prim, token).CreateTargetPositionAttr(value)
    root.CreateAttribute("deployment:initialization", __import__("pxr", fromlist=["Sdf"]).Sdf.ValueTypeNames.String).Set("authored_fk_no_physics_steps")
    # Read back every transform now, so a changed importer hierarchy cannot silently misplace links.
    cache.Clear()
    for name, prim in links.items():
        actual = np.asarray(cache.GetLocalToWorldTransform(prim)).T
        if not np.allclose(actual, base @ poses[name], atol=1e-6):
            raise RuntimeError(f"native imported link pose disagrees with URDF FK: {name}")
    return {name: str(prim.GetPath()) for name, prim in links.items()}


def _create_cameras(stage: Any, config: dict[str, Any], links: dict[str, str]) -> list[dict[str, Any]]:
    from pxr import Gf, UsdGeom, UsdLux

    rig = config["rig_prim_path"]
    UsdGeom.Xform.Define(stage, rig)
    lighting = config["preview_lighting"]
    dome = UsdLux.DomeLight.Define(stage, rig + "/PreviewDomeLight")
    dome.CreateIntensityAttr(float(lighting["dome_intensity"]))
    dome.CreateColorAttr(Gf.Vec3f(*lighting["color"]))
    column = config["column"]
    global_camera = config["global_camera"]
    boom = column["boom"]
    eye = np.asarray(global_camera["position_m"], dtype=float)
    bottom, top = config["base_origin_m"][2], eye[2] + boom["height_above_optical_m"]
    _cube(stage, rig + "/CentralColumn", [*column["width_depth_m"], top - bottom],
          [*column["center_xy_m"], (top + bottom) / 2], collision=True)
    column_xy = np.asarray(column["center_xy_m"], dtype=float)
    # The column stays between the bases; the overhead boom ends above the optical center.
    # Both its lower surface and the housing lie behind the downward-facing imager.
    boom_start = np.array([*column_xy, top])
    boom_end = np.array([*eye[:2], top])
    direction = boom_end - boom_start
    boom_length = np.linalg.norm(direction[:2])
    boom_cube = _cube(stage, rig + "/CameraBoom",
                      [boom_length + column["width_depth_m"][0], boom["width_m"], boom["thickness_m"]],
                      (boom_start + boom_end) / 2, collision=True)
    boom_rotation = boom_cube.AddRotateZOp()
    boom_rotation.Set(math.degrees(math.atan2(direction[1], direction[0])))
    translation, scale, _ = boom_cube.GetOrderedXformOps()
    boom_cube.SetXformOpOrder([translation, boom_rotation, scale])
    cameras = []
    for name, parent, camera_config, position in [
        (global_camera["name"], rig, global_camera, global_camera["position_m"]),
        *[(f"{side}_wrist_rgbd", links[f"{side}_gripper_base"], config["wrist_cameras"],
           config["wrist_cameras"]["translation_m"]) for side in SIDES],
    ]:
        mount_path = parent + "/" + name + "_mount"
        mount = UsdGeom.Xform.Define(stage, mount_path)
        pose = look_at_matrix(position, camera_config["look_at_m"], camera_config["up"])
        _set_local_matrix(mount.GetPrim(), pose)
        # Housing sits behind the optical center along camera +Z; it cannot occlude -Z rays.
        housing_size = camera_config["housing_size_m"]
        _cube(stage, mount_path + "/HousingProxy", housing_size, [0, 0, housing_size[2] / 2],
              color=(0.12, 0.12, 0.14))
        if "mount_proxy_size_m" in camera_config:
            _cube(stage, parent + "/" + name + "_BracketProxy", camera_config["mount_proxy_size_m"],
                  camera_config["mount_proxy_translation_m"], color=(0.3, 0.3, 0.34))
        path = mount_path + "/Camera"
        camera = UsdGeom.Camera.Define(stage, path)
        camera.CreateClippingRangeAttr(Gf.Vec2f(*camera_config["clipping_range_m"]))
        depth_path = path
        if "rgb" in camera_config:
            depth_path = mount_path + "/DepthCamera"
            depth_camera = UsdGeom.Camera.Define(stage, depth_path)
            depth_camera.CreateClippingRangeAttr(Gf.Vec2f(*camera_config["clipping_range_m"]))
        cameras.append({"name": name, "prim_path": path, "mount_prim_path": mount_path,
                        "depth_prim_path": depth_path, "parent_link_path": parent, "config": camera_config})
    if "preview_camera" in config:
        preview = config["preview_camera"]
        overview = UsdGeom.Camera.Define(stage, rig + "/SceneOverview")
        _set_local_matrix(overview.GetPrim(), look_at_matrix(preview["position_m"], preview["look_at_m"], preview["up"]))
    return cameras


def assemble_scene(app: Any, config: dict[str, Any], output_dir: Path | str) -> dict[str, Any]:
    """Import and compose the compiled robot in a paused, shared native stage.

    The caller must compile dual_nero_tabletop.urdf in output_dir first
    (prepare_output does this). The caller owns the app and the returned
    stage's lifetime. Assembly performs no physics steps or sensor acquisition.
    """
    output_dir = Path(output_dir).resolve()
    compiled_urdf = output_dir / "dual_nero_tabletop.urdf"
    if not compiled_urdf.is_file():
        raise FileNotFoundError(f"compile_urdf must run before assemble_scene: {compiled_urdf}")

    import omni.kit.commands
    import omni.timeline
    import omni.usd
    from isaacsim.core.utils.extensions import enable_extension
    from isaacsim.core.utils.stage import is_stage_loading
    from pxr import Sdf, Usd, UsdGeom

    timeline = omni.timeline.get_timeline_interface()
    timeline.pause()
    timeline.set_auto_update(False)
    enable_extension("isaacsim.asset.importer.urdf")
    app.update()
    ok, import_config = omni.kit.commands.execute("URDFCreateImportConfig")
    if not ok:
        raise RuntimeError("native URDF import configuration could not be created")
    import_config.merge_fixed_joints = False
    import_config.fix_base = True
    import_config.make_default_prim = True
    import_config.create_physics_scene = False
    import_config.import_inertia_tensor = True
    robot_asset = output_dir / "dual_nero_robot.usda"
    imported = omni.kit.commands.execute(
        "URDFParseAndImportFile", urdf_path=str(output_dir / "dual_nero_tabletop.urdf"),
        import_config=import_config, dest_path=str(robot_asset),
    )
    if not imported[0] or not robot_asset.is_file():
        raise RuntimeError(f"native URDF import failed: {imported}")
    source = Usd.Stage.Open(config["source_scene"])
    if source is None:
        raise RuntimeError("original LabUtopia source stage could not be loaded")
    excluded = [*config["original_robot_roots"], config["robot_prim_path"], config["rig_prim_path"]]
    before = _snapshot(source, excluded)
    scene_path = output_dir / "dual_nero_scene.usda"
    layer = Sdf.Layer.CreateNew(str(scene_path))
    layer.subLayerPaths = [config["source_scene"]]
    stage = Usd.Stage.Open(layer)
    UsdGeom.SetStageUpAxis(stage, UsdGeom.Tokens.z)
    UsdGeom.SetStageMetersPerUnit(stage, 1.0)
    for path in config["original_robot_roots"]:
        if stage.GetPrimAtPath(path).IsValid():
            stage.OverridePrim(path).SetActive(False)
    root = UsdGeom.Xform.Define(stage, config["robot_prim_path"]).GetPrim()
    root.GetReferences().AddReference(str(robot_asset))
    links = _author_posture(stage, config, output_dir / "dual_nero_tabletop.urdf")
    cameras = _create_cameras(stage, config, links)
    stage.SetDefaultPrim(stage.GetPrimAtPath("/World"))
    stage.GetRootLayer().Save()
    context = omni.usd.get_context()
    if not context.open_stage(str(scene_path)):
        raise RuntimeError("composed dual-NERO stage could not be opened")
    while is_stage_loading():
        app.update()
    stage = context.get_stage()
    timeline.pause()
    return {"stage": stage, "link_prim_paths": links, "camera_specs": cameras,
            "scene_path": scene_path, "robot_asset_path": robot_asset,
            "preservation_before": before, "preservation_excluded_roots": excluded}


def build_preview(config: dict[str, Any], output_dir: Path | str, *, gui: bool = False,
                  keep_open: bool = False) -> dict[str, Any]:
    """Create real USD assets and three independent RGB/depth/calibration captures."""
    output_dir = Path(output_dir).resolve()
    metadata = prepare_output(config, output_dir)
    # Isaac imports must follow construction of the one application in this process.
    from isaacsim import SimulationApp

    app = SimulationApp({"headless": not gui, "renderer": "RayTracedLighting", "fast_shutdown": False})
    try:
        # Keep Kit/USD handles in a helper frame that returns before framework unload.
        return _render_preview(app, config, output_dir, metadata, gui=gui, keep_open=keep_open)
    finally:
        import gc

        gc.collect()
        app.close()


def _render_preview(app: Any, config: dict[str, Any], output_dir: Path,
                    metadata: dict[str, Any], *, gui: bool, keep_open: bool) -> dict[str, Any]:
    created_sensors = []
    try:
        import omni.replicator.core as rep
        import omni.timeline
        from isaacsim.sensors.camera import Camera
        from PIL import Image
        from pxr import UsdGeom

        assembly = assemble_scene(app, config, output_dir)
        stage, links, cameras = (assembly[key] for key in ("stage", "link_prim_paths", "camera_specs"))
        scene_path = assembly["scene_path"]
        before, excluded = assembly["preservation_before"], assembly["preservation_excluded_roots"]
        timeline = omni.timeline.get_timeline_interface()
        start_time = timeline.get_current_time()
        sensors = []
        for spec in cameras:
            camera_config = spec["config"]
            streams = {}
            for stream in ("rgb", "depth"):
                if stream == "depth" and spec["depth_prim_path"] == spec["prim_path"]:
                    streams[stream] = streams["rgb"]
                    continue
                stream_config = camera_stream_config(camera_config, stream)
                path = spec["prim_path"] if stream == "rgb" else spec["depth_prim_path"]
                sensor = Camera(prim_path=path, name=spec["name"] + "_" + stream, frequency=-1,
                                resolution=tuple(stream_config["resolution"]))
                created_sensors.append(sensor)
                sensor.initialize()
                sensor.add_distance_to_image_plane_to_frame()
                # Author USD focalLength=24 and matched apertures. Tiny USD values
                # produced an observed RTX view narrower than nominal K.
                sensor.set_focal_length(2.4)
                sensor.set_horizontal_aperture(4.8 * math.tan(math.radians(stream_config["hfov_deg"]) / 2), maintain_square_pixels=False)
                sensor.set_vertical_aperture(4.8 * math.tan(math.radians(stream_config["vfov_deg"]) / 2), maintain_square_pixels=False)
                sensor.set_clipping_range(*camera_config["clipping_range_m"])
                streams[stream] = sensor
            sensors.append((spec, streams))
        overview_sensor = None
        if "preview_camera" in config:
            preview = config["preview_camera"]
            overview_sensor = Camera(prim_path=config["rig_prim_path"] + "/SceneOverview",
                                     name="scene_overview_spectator", frequency=-1,
                                     resolution=tuple(preview["resolution"]))
            created_sensors.append(overview_sensor)
            overview_sensor.initialize()
            overview_sensor.set_focal_length(2.4)
            overview_sensor.set_horizontal_aperture(4.8 * math.tan(math.radians(preview["hfov_deg"]) / 2), maintain_square_pixels=False)
            overview_sensor.set_vertical_aperture(4.8 * math.tan(math.radians(preview["vfov_deg"]) / 2), maintain_square_pixels=False)
            overview_sensor.set_clipping_range(*preview["clipping_range_m"])
        rep.orchestrator.set_capture_on_play(False)
        for _ in range(int(config["render"]["warmup_frames"])):
            rep.orchestrator.step(rt_subframes=int(config["render"]["rt_subframes"]),
                                  delta_time=0.0, pause_timeline=True, wait_for_render=True)
        if timeline.is_playing() or not math.isclose(timeline.get_current_time(), start_time, abs_tol=1e-9):
            raise RuntimeError("preview rendering unexpectedly advanced the simulation timeline")
        overview_statistics = None
        if overview_sensor is not None:
            overview_rgb = overview_sensor.get_rgb()
            width, height = config["preview_camera"]["resolution"]
            if overview_rgb is None or np.asarray(overview_rgb).shape != (height, width, 3):
                raise RuntimeError("overview RGB annotator did not produce a frame")
            overview_statistics = _rgb_statistics(overview_rgb, "overview")
            Image.fromarray(np.asarray(overview_rgb, dtype=np.uint8)).save(output_dir / "overview.png")
        captures = []
        cache = UsdGeom.XformCache()
        for spec, streams in sensors:
            rgb, depth = streams["rgb"].get_rgb(), streams["depth"].get_depth()
            rgb_width, rgb_height = camera_stream_config(spec["config"], "rgb")["resolution"]
            width, height = camera_stream_config(spec["config"], "depth")["resolution"]
            if rgb is None or np.asarray(rgb).shape != (rgb_height, rgb_width, 3):
                raise RuntimeError(f"RGB annotator did not produce a frame: {spec['name']}")
            rgb_statistics = _rgb_statistics(rgb, spec["name"])
            if depth is None or np.asarray(depth).shape != (height, width):
                raise RuntimeError(f"depth annotator did not produce a frame: {spec['name']}")
            depth = np.asarray(depth, dtype=np.float32)
            valid = np.isfinite(depth) & (depth > 0)
            if not valid.any():
                raise RuntimeError(f"depth annotator has no positive finite samples: {spec['name']}")
            capture_dir = output_dir / spec["name"]
            capture_dir.mkdir()
            Image.fromarray(np.asarray(rgb, dtype=np.uint8)).save(capture_dir / "rgb.png")
            np.save(capture_dir / "depth_m.npy", depth)
            world = np.asarray(cache.GetLocalToWorldTransform(stage.GetPrimAtPath(spec["prim_path"]))).T
            optical = world @ np.diag([1, -1, -1, 1])
            calibration = {"name": spec["name"], "model": spec["config"]["model"],
                           "camera_prim_path": spec["prim_path"], "parent_link_path": spec["parent_link_path"],
                           "depth_camera_prim_path": spec["depth_prim_path"],
                           "resolution": [width, height],
                           "intrinsics_matrix": np.asarray(streams["depth"].get_intrinsics_matrix()).tolist(),
                           "rgb_resolution": [rgb_width, rgb_height],
                           "rgb_intrinsics_matrix": np.asarray(streams["rgb"].get_intrinsics_matrix()).tolist(),
                           "depth_intrinsics_matrix": np.asarray(streams["depth"].get_intrinsics_matrix()).tolist(),
                           "usd_optics": {
                               stream: {key: stage.GetPrimAtPath(
                                   spec["prim_path"] if stream == "rgb" else spec["depth_prim_path"]
                               ).GetAttribute(key).Get()
                                        for key in ("focalLength", "horizontalAperture", "verticalAperture")}
                               for stream in ("rgb", "depth")},
                           "rgb_depth_registration": "co-located ideal optics; depth is not resampled/aligned to RGB pixels",
                           "rgb_statistics": rgb_statistics,
                           "camera_to_world_usd_column_vector": world.tolist(),
                           "camera_to_world_optical_column_vector": optical.tolist(),
                           "usd_camera_axes": "+X right, +Y up, -Z forward",
                           "optical_axes": "+X right, +Y down, +Z forward",
                           "depth_kind": "distance_to_image_plane", "depth_unit": "m",
                           "distortion_noise": "ideal pinhole; no stereo/RGB offset, hardware noise, range or IMU emulation",
                           "configured_reference": spec["config"],
                           "positive_finite_depth_fraction": float(valid.mean()),
                           "positive_finite_depth_min_max_m": [float(depth[valid].min()), float(depth[valid].max())]}
            _write_json(capture_dir / "calibration.json", calibration)
            captures.append({"name": spec["name"], "directory": str(capture_dir),
                             "parent_link_path": spec["parent_link_path"]})
        preservation = compare_preservation(before, _snapshot(stage, excluded))
        _write_json(output_dir / "preservation_report.json", preservation)
        if not preservation["preserved"]:
            raise RuntimeError(f"original nonrobot source scene changed: {preservation['changed'][:5]}")
        stage.GetRootLayer().Save()
        metadata.update(status="rendered_paused_preview", scene_path=str(scene_path),
                        captures=captures, link_prim_paths=links,
                        preservation=preservation, simulation_time_start_s=start_time,
                        simulation_time_end_s=timeline.get_current_time(), physics_steps=0,
                        timeline_playing=timeline.is_playing())
        if overview_sensor is not None:
            metadata["overview"] = {"path": str(output_dir / "overview.png"),
                                    "rgb_statistics": overview_statistics,
                                    "purpose": "spectator preview; not a physical sensor"}
        _write_json(output_dir / "build_metadata.json", metadata)
        if gui and keep_open:
            while app.is_running():
                app.update()
        return metadata
    except Exception as error:
        metadata.update(status="preview_failed", error=f"{type(error).__name__}: {error}")
        _write_json(output_dir / "build_metadata.json", metadata)
        raise
    finally:
        # Release acquisition callbacks and render products before Kit unloads their APIs.
        # Each physical/render camera is listed once (shared wrist RGB/depth is reused).
        for sensor in reversed(created_sensors):
            sensor.pause()
            sensor.destroy()
        created_sensors.clear()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, default=Path(__file__).resolve().parents[2] / "configs/labutopia-dual-nero.json")
    parser.add_argument("--asset-root", type=Path, help="external official open_nero checkout")
    parser.add_argument("--output-dir", type=Path, required=True, help="new directory; existing paths are rejected")
    parser.add_argument("--compile-only", action="store_true", help="compile official URDF/FK without Isaac Sim")
    parser.add_argument("--gui", action="store_true", help="show Isaac Sim; headless is the default")
    parser.add_argument("--keep-open", action="store_true", help="keep a GUI preview open after saving captures")
    args = parser.parse_args(argv)
    if args.keep_open and not args.gui:
        parser.error("--keep-open requires --gui")
    config = load_config(args.config, args.asset_root)
    result = prepare_output(config, args.output_dir) if args.compile_only else build_preview(config, args.output_dir, gui=args.gui, keep_open=args.keep_open)
    print(json.dumps({"status": result["status"], "output_dir": str(args.output_dir.resolve())}, ensure_ascii=False))
    return 0
