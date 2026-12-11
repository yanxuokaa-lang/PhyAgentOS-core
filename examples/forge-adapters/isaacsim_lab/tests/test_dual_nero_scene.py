"""Offline scene geometry tests; no SimulationApp, motion or hardware is started."""

import copy
import json
import math
import os
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from types import ModuleType, SimpleNamespace

import numpy as np
import pytest

from isaacsim_lab.dual_nero_scene import (
    ARM_LINK_SUFFIXES,
    RETAINED_LINKS,
    SIDES,
    _create_cameras,
    _rgb_statistics,
    assemble_scene,
    camera_stream_config,
    compare_preservation,
    compile_urdf,
    forward_kinematics,
    load_config,
    look_at_matrix,
    validate_initial_joints,
)

CONFIG = Path(__file__).resolve().parents[1] / "configs/labutopia-dual-nero.json"


@pytest.fixture
def config(tmp_path):
    """A self-contained donor with the official named topology, without external assets."""
    cfg = json.loads(CONFIG.read_text(encoding="utf-8"))
    root = tmp_path / "assets"
    root.mkdir()
    mesh = root / "mesh.stl"
    mesh.write_text("solid fixture\nendsolid fixture\n", encoding="utf-8")
    robot = ET.Element("robot", name="test_donor")
    for name in sorted(RETAINED_LINKS | {"original_high_column"}):
        link = ET.SubElement(robot, "link", name=name)
        for kind in ("visual", "collision"):
            geometry = ET.SubElement(ET.SubElement(link, kind), "geometry")
            ET.SubElement(geometry, "mesh", filename=str(mesh))
    for side in SIDES:
        pairs = [(f"{side}_arm_joint", "fixed", "base_link", f"{side}_arm_base")]
        pairs += [(f"{side}_joint{i}", "revolute", f"{side}_arm_base" if i == 1 else f"{side}_link{i-1}", f"{side}_link{i}") for i in range(1, 8)]
        pairs += [(f"{side}_flange_joint", "fixed", f"{side}_link7", f"{side}_gripper_flange"),
                  (f"{side}_gripper_base_joint", "fixed", f"{side}_gripper_flange", f"{side}_gripper_base")]
        pairs += [(f"{side}_gripper_joint{i}", "prismatic", f"{side}_gripper_base", f"{side}_gripper_link{i}") for i in (1, 2)]
        for name, kind, parent, child in pairs:
            joint = ET.SubElement(robot, "joint", name=name, type=kind)
            ET.SubElement(joint, "parent", link=parent)
            ET.SubElement(joint, "child", link=child)
            ET.SubElement(joint, "origin", xyz="0 0 0.05", rpy="0 0 0")
            if kind != "fixed":
                ET.SubElement(joint, "axis", xyz="0 1 0")
                ET.SubElement(joint, "limit", lower="-3" if kind == "revolute" else "-0.04", upper="3" if kind == "revolute" else "0.04", effort="10", velocity="1")
    donor = root / "donor.urdf"
    ET.ElementTree(robot).write(donor, encoding="utf-8", xml_declaration=True)
    scene = tmp_path / "source.usda"
    scene.write_text('#usda 1.0\ndef Xform "World" {}\n', encoding="utf-8")
    cfg.update(asset_root=str(root), donor_urdf="donor.urdf", source_scene=str(scene))
    path = tmp_path / "config.json"
    path.write_text(json.dumps(cfg), encoding="utf-8")
    return load_config(path)


def test_compile_retains_two_arm_chains_and_replaces_mounts(config, tmp_path):
    destination = tmp_path / "tabletop.urdf"
    report = compile_urdf(config, destination)
    robot = ET.parse(destination).getroot()
    assert report["joints"] == {"revolute": 14, "prismatic": 4, "fixed": 6}
    assert {link.attrib["name"] for link in robot.findall("link")} == RETAINED_LINKS
    assert all(Path(mesh.attrib["filename"]).is_file() for mesh in robot.findall(".//mesh"))
    poses = forward_kinematics(robot, config["initial_joints"])
    np.testing.assert_allclose(poses["left_arm_base"][:3, 3] - poses["right_arm_base"][:3, 3], [0, 0.6, 0])
    np.testing.assert_allclose(poses["left_arm_base"][:3, 2], [0, 0, 1])
    np.testing.assert_allclose(poses["right_arm_base"][:3, 2], [0, 0, 1])
    assert robot.find("link[@name='original_high_column']") is None


def test_fk_matches_simple_known_chain(config, tmp_path):
    destination = tmp_path / "tabletop.urdf"
    compile_urdf(config, destination)
    robot = ET.parse(destination).getroot()
    joints = {name: 0.0 for name in config["initial_joints"]}
    joints["left_joint1"] = math.pi / 2
    poses = forward_kinematics(robot, joints)
    # Fixture has 50 mm between each joint. After joint1 rotates about Y,
    # subsequent local +Z segments point along world -X because of base yaw pi.
    np.testing.assert_allclose(poses["left_link2"][:3, 3], [-0.05, 0.3, 0.05], atol=1e-12)
    np.testing.assert_allclose(poses["right_link2"][:3, 3], [0, -0.3, 0.1], atol=1e-12)


@pytest.mark.parametrize("change", [{"left_joint1": 4.0}, {"left_joint1": float("nan")}, {"left_gripper_joint1": 0.1}])
def test_official_joint_limits_are_enforced(config, tmp_path, change):
    destination = tmp_path / "tabletop.urdf"
    compile_urdf(config, destination)
    robot = ET.parse(destination).getroot()
    with pytest.raises(ValueError, match="official URDF limit"):
        validate_initial_joints(robot, config["initial_joints"] | change)


def test_global_pose_is_vertical_and_exactly_800mm_above_table(config):
    camera = config["global_camera"]
    pose = look_at_matrix(camera["position_m"], camera["look_at_m"], camera["up"])
    np.testing.assert_allclose(-pose[:3, 2], [0, 0, -1])
    np.testing.assert_allclose(pose[:3, :3].T @ pose[:3, :3], np.eye(3))
    assert np.linalg.det(pose[:3, :3]) == pytest.approx(1)
    assert camera["position_m"][2] - config["table_top_z_m"] == pytest.approx(0.8)
    # World Y spans the longer horizontal image axis to cover both reagent rows.
    np.testing.assert_allclose(abs(pose[:3, 0]), [0, 1, 0])


def test_parallel_up_vector_is_rejected():
    with pytest.raises(ValueError, match="parallel"):
        look_at_matrix([0, 0, 1], [0, 0, 0], [0, 0, 1])


@pytest.mark.parametrize("field", ["tilted_global", "nonupright_base", "wrong_separation"])
def test_deployment_geometry_rejects_incompatible_mounts(config, tmp_path, field):
    if field == "tilted_global":
        config["global_camera"]["look_at_m"][0] += 0.1
        message = "vertically downward"
    elif field == "nonupright_base":
        config["arm_mounts"]["left"]["rpy_rad"][1] = 0.5
        message = "upright"
    else:
        config["arm_mounts"]["left"]["translation_m"][1] = 0.4
        message = "0.60 m"
    path = tmp_path / "incompatible.json"
    path.write_text(json.dumps(config), encoding="utf-8")
    with pytest.raises(ValueError, match=message):
        load_config(path)


def test_d435i_rgb_and_depth_have_distinct_intrinsics(config):
    camera = config["global_camera"]
    rgb, depth = (camera_stream_config(camera, stream) for stream in ("rgb", "depth"))
    assert (rgb["hfov_deg"], rgb["vfov_deg"]) == (69, 42)
    assert (depth["hfov_deg"], depth["vfov_deg"]) == (87, 58)
    rgb_fx = rgb["resolution"][0] / (2 * math.tan(math.radians(rgb["hfov_deg"]) / 2))
    depth_fx = depth["resolution"][0] / (2 * math.tan(math.radians(depth["hfov_deg"]) / 2))
    assert rgb_fx > depth_fx
    assert camera_stream_config(config["wrist_cameras"], "rgb") is config["wrist_cameras"]


@pytest.mark.parametrize("value", [[0, 0, 0], [128, 128, 128], [255, 0, 0]])
def test_constant_rgb_render_is_rejected(value):
    rgb = np.broadcast_to(np.asarray(value, dtype=np.uint8), (12, 16, 3))
    with pytest.raises(RuntimeError, match="spatially constant"):
        _rgb_statistics(rgb, "test_camera")


def test_varying_rgb_render_statistics():
    rgb = np.zeros((12, 16, 3), dtype=np.uint8)
    rgb[4:8, 5:10] = [40, 80, 120]
    stats = _rgb_statistics(rgb, "test_camera")
    assert stats["min_rgb"] == [0, 0, 0]
    assert stats["max_rgb"] == [40, 80, 120]
    assert all(value > 0 for value in stats["std_rgb"])


def test_created_camera_paths_parenting_and_support_do_not_block_view(config):
    pytest.importorskip("pxr")
    from pxr import Usd, UsdGeom

    stage = Usd.Stage.CreateInMemory()
    UsdGeom.Xform.Define(stage, "/World")
    links = {}
    for side in SIDES:
        path = f"/World/Robot/{side}_gripper_base"
        UsdGeom.Xform.Define(stage, path)
        links[f"{side}_gripper_base"] = path
    specs = _create_cameras(stage, config, links)
    light = stage.GetPrimAtPath(config["rig_prim_path"] + "/PreviewDomeLight")
    assert light.GetAttribute("inputs:intensity").Get() == config["preview_lighting"]["dome_intensity"]
    assert len(specs) == 3
    global_spec = specs[0]
    assert global_spec["prim_path"] != global_spec["depth_prim_path"]
    cache = UsdGeom.XformCache()
    rgb_pose = np.asarray(cache.GetLocalToWorldTransform(stage.GetPrimAtPath(global_spec["prim_path"]))).T
    depth_pose = np.asarray(cache.GetLocalToWorldTransform(stage.GetPrimAtPath(global_spec["depth_prim_path"]))).T
    np.testing.assert_allclose(rgb_pose, depth_pose)
    np.testing.assert_allclose(-rgb_pose[:3, 2], [0, 0, -1])
    bbox = UsdGeom.BBoxCache(Usd.TimeCode.Default(), [UsdGeom.Tokens.default_])
    boom = bbox.ComputeWorldBound(stage.GetPrimAtPath(config["rig_prim_path"] + "/CameraBoom")).ComputeAlignedRange()
    assert boom.GetMin()[2] >= config["global_camera"]["position_m"][2]
    for side, spec in zip(SIDES, specs[1:]):
        assert spec["parent_link_path"] == links[f"{side}_gripper_base"]
        assert spec["prim_path"] == spec["depth_prim_path"]


def test_preservation_detects_original_object_movement():
    before = {"/World/Bottle": {"type": "Xform", "attributes": {}, "relationships": {}, "world": np.eye(4).tolist()}}
    after = copy.deepcopy(before)
    after["/World/NewRobot"] = copy.deepcopy(before["/World/Bottle"])
    assert compare_preservation(before, after)["preserved"]
    after["/World/Bottle"]["world"][3][0] = 0.01
    report = compare_preservation(before, after)
    assert not report["preserved"]
    assert report["changed"] == [{"path": "/World/Bottle", "change": "world_transform"}]


def test_official_asset_links_joints_and_limits_are_preserved(tmp_path):
    cfg = json.loads(CONFIG.read_text(encoding="utf-8"))
    asset_root = (CONFIG.parent / cfg["asset_root"]).resolve()
    if not (asset_root / cfg["donor_urdf"]).is_file():
        pytest.skip("external official open_nero checkout is not installed")
    config = load_config(CONFIG)
    destination = tmp_path / "official_tabletop.urdf"
    compile_urdf(config, destination)
    original = ET.parse(config["donor_urdf"]).getroot()
    compiled = ET.parse(destination).getroot()
    for joint in compiled.findall("joint"):
        source = original.find(f"joint[@name='{joint.attrib['name']}']")
        assert source is not None
        changed = copy.deepcopy(source)
        if joint.attrib["name"] in {"left_arm_joint", "right_arm_joint"}:
            changed.find("origin").attrib = joint.find("origin").attrib
        assert ET.tostring(changed).split() == ET.tostring(joint).split()
    for side in SIDES:
        for suffix in ARM_LINK_SUFFIXES:
            name = f"{side}_{suffix}"
            source = copy.deepcopy(original.find(f"link[@name='{name}']"))
            target = compiled.find(f"link[@name='{name}']")
            for old_mesh, new_mesh in zip(source.findall(".//mesh"), target.findall(".//mesh")):
                old_mesh.set("filename", new_mesh.attrib["filename"])
            assert ET.tostring(source).split() == ET.tostring(target).split()
    poses = forward_kinematics(compiled, config["initial_joints"])
    assert len(poses) == 25
    assert poses["left_gripper_base"][0, 3] > 0.25
    assert poses["right_gripper_base"][0, 3] > 0.25


def test_cli_imports_from_outside_repository_without_pythonpath(tmp_path):
    script = CONFIG.parents[1] / "scripts/build_dual_nero_scene.py"
    environment = dict(os.environ)
    environment.pop("PYTHONPATH", None)
    result = subprocess.run([sys.executable, str(script), "--help"], cwd=tmp_path,
                            env=environment, capture_output=True, text=True)
    assert result.returncode == 0, result.stderr
    assert "--compile-only" in result.stdout


def test_assembly_requires_compilation_before_importing_kit(config, tmp_path):
    with pytest.raises(FileNotFoundError, match="compile_urdf must run before assemble_scene"):
        assemble_scene(object(), config, tmp_path)


def test_assembly_reuses_posture_cameras_and_preserves_source_references(config, tmp_path, monkeypatch):
    """Only the Kit importer is substituted; composition uses real offline USD."""
    pytest.importorskip("pxr")
    from pxr import Usd, UsdGeom

    from isaacsim_lab import dual_nero_scene

    output = tmp_path / "assembled"
    output.mkdir()
    compile_urdf(config, output / "dual_nero_tabletop.urdf")
    source = Usd.Stage.Open(config["source_scene"])
    UsdGeom.Xform.Define(source, "/World/Franka")
    bottle = UsdGeom.Xform.Define(source, "/World/Bottle")
    bottle.AddTranslateOp().Set((0.2, 0.1, 0.8))
    source.GetRootLayer().Save()
    calls = []
    imported_config = SimpleNamespace()

    def command(name, **arguments):
        calls.append(name)
        if name == "URDFCreateImportConfig":
            return True, imported_config
        assert name == "URDFParseAndImportFile"
        assert arguments["urdf_path"] == str(output / "dual_nero_tabletop.urdf")
        asset = Usd.Stage.CreateNew(arguments["dest_path"])
        root = UsdGeom.Xform.Define(asset, "/Robot")
        asset.SetDefaultPrim(root.GetPrim())
        asset.GetRootLayer().Save()
        return True, "/Robot"

    context = SimpleNamespace(stage=None)

    def open_stage(path):
        context.stage = Usd.Stage.Open(path)
        return context.stage is not None

    timeline = SimpleNamespace(pause=lambda: None, set_auto_update=lambda value: None)
    modules = {
        "omni": {}, "omni.kit": {},
        "omni.kit.commands": {"execute": command},
        "omni.timeline": {"get_timeline_interface": lambda: timeline},
        "omni.usd": {"get_context": lambda: SimpleNamespace(
            open_stage=open_stage, get_stage=lambda: context.stage)},
        "isaacsim": {}, "isaacsim.core": {}, "isaacsim.core.utils": {},
        "isaacsim.core.utils.extensions": {"enable_extension": lambda name: calls.append(name)},
        "isaacsim.core.utils.stage": {"is_stage_loading": lambda: False},
    }
    for name, attributes in modules.items():
        module = ModuleType(name)
        module.__dict__.update(attributes)
        monkeypatch.setitem(sys.modules, name, module)
        if "." in name:
            parent, attribute = name.rsplit(".", 1)
            setattr(sys.modules[parent], attribute, module)

    links = {"left_gripper_base": config["robot_prim_path"] + "/left_gripper_base"}
    cameras = [{"name": "fixture_camera", "parent_link_path": links["left_gripper_base"]}]

    def posture(stage, cfg, compiled):
        calls.append("posture")
        assert stage.GetPrimAtPath(cfg["robot_prim_path"]).IsValid()
        assert compiled == output / "dual_nero_tabletop.urdf"
        return links

    def create_cameras(stage, cfg, actual_links):
        calls.append("cameras")
        assert actual_links is links
        return cameras

    monkeypatch.setattr(dual_nero_scene, "_author_posture", posture)
    monkeypatch.setattr(dual_nero_scene, "_create_cameras", create_cameras)
    result = assemble_scene(SimpleNamespace(update=lambda: None), config, output)
    assert result["stage"] is context.stage
    assert result["link_prim_paths"] is links
    assert result["camera_specs"] is cameras
    assert calls[-2:] == ["posture", "cameras"]
    assert calls.count("URDFParseAndImportFile") == 1
    assert imported_config.merge_fixed_joints is False
    assert imported_config.fix_base is True
    assert result["stage"].GetRootLayer().subLayerPaths == [config["source_scene"]]
    assert not result["stage"].GetPrimAtPath("/World/Franka").IsActive()
    references = result["stage"].GetPrimAtPath(config["robot_prim_path"]).GetMetadata("references")
    assert references.prependedItems[0].assetPath == str(output / "dual_nero_robot.usda")
    assert str(result["scene_path"]) == str(output / "dual_nero_scene.usda")
    assert compare_preservation(result["preservation_before"], dual_nero_scene._snapshot(
        result["stage"], result["preservation_excluded_roots"],
    ))["preserved"]


def test_native_validator_reports_named_feedback_and_same_q_fk_errors(config, tmp_path):
    from scipy.spatial.transform import Rotation
    from scripts.validate_nero_sim import CHECKED_LINKS, _sample_evidence

    destination = tmp_path / "compiled.urdf"
    compile_urdf(config, destination)
    robot = ET.parse(destination).getroot()
    measured = dict(config["initial_joints"])
    measured["right_joint2"] += 0.1
    measured["left_gripper_joint2"] += 0.002
    names = list(reversed(measured))
    base = np.eye(4)
    base[:3, 3] = config["base_origin_m"]
    fk = forward_kinematics(robot, measured)
    poses = {name: base @ fk[name] for name in CHECKED_LINKS}
    # Perturb supplied feedback to check the reported residuals, without
    # representing these arrays as a simulated or executed robot motion.
    poses["right_gripper_flange"][0, 3] += 0.003
    poses["left_arm_base"][:3, :3] @= Rotation.from_rotvec([0, 0, 0.02]).as_matrix()
    sample = _sample_evidence(robot, config, names, [measured[name] for name in names],
                              np.zeros(18), poses)
    assert sample["joint_positions"] == measured
    assert sample["joint_error_from_configured_initial"]["right_joint2"] == pytest.approx(0.1)
    assert sample["joint_error_from_configured_initial"]["left_gripper_joint2"] == pytest.approx(0.002)
    assert set(sample["links"]) == set(CHECKED_LINKS)
    assert sample["links"]["right_gripper_flange"]["position_error_m"] == pytest.approx(0.003)
    assert sample["links"]["left_arm_base"]["rotation_error_rad"] == pytest.approx(0.02)
    assert sample["max_fk_position_error_m"] == pytest.approx(0.003)
    assert sample["max_fk_rotation_error_rad"] == pytest.approx(0.02)
    json.dumps(sample, allow_nan=False)


@pytest.mark.parametrize("invalid", ["missing_joint", "nonfinite", "limit"])
def test_native_validator_rejects_invalid_joint_feedback(config, tmp_path, invalid):
    from scripts.validate_nero_sim import _sample_evidence

    path = tmp_path / "compiled.urdf"
    compile_urdf(config, path)
    names = list(config["initial_joints"])
    q = [config["initial_joints"][name] for name in names]
    if invalid == "missing_joint":
        names.pop()
    elif invalid == "nonfinite":
        q[0] = float("nan")
    else:
        q[0] = 20.0
    with pytest.raises(ValueError):
        _sample_evidence(ET.parse(path).getroot(), config, names, q, np.zeros(18), {})


def test_native_validator_help_is_available_without_isaac_from_another_directory(tmp_path):
    script = CONFIG.parents[4] / "scripts/validate_nero_sim.py"
    environment = dict(os.environ)
    environment.pop("PYTHONPATH", None)
    result = subprocess.run([sys.executable, str(script), "--help"], cwd=tmp_path,
                            env=environment, capture_output=True, text=True)
    assert result.returncode == 0, result.stderr
    assert "--hold-steps" in result.stdout
    invalid = subprocess.run([sys.executable, str(script), "--output-dir", str(tmp_path / "unused"),
                              "--hold-steps", "0"], cwd=tmp_path, env=environment,
                             capture_output=True, text=True)
    assert invalid.returncode == 2
    assert not (tmp_path / "unused").exists()
