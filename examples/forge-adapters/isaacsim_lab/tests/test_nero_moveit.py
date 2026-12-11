"""Self-contained NERO configuration and thin-binding tests without ROS."""

import copy
import importlib.util
import json
import subprocess
import sys
import types
import weakref
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest
import yaml

MODULE_PATH = (
    Path(__file__).resolve().parents[1]
    / "src/isaacsim_lab/nero_moveit.py"
)
SPEC = importlib.util.spec_from_file_location("nero_moveit_under_test", MODULE_PATH)
nero = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(nero)


@pytest.fixture
def assets(tmp_path):
    """Official named topology and source values, independent of out/ assets."""
    robot = ET.Element("robot", name="fixture_tabletop_dual_nero")
    ET.SubElement(robot, "link", name="base_link")
    for side in ("left", "right"):
        suffixes = (
            "arm_base", *(f"link{i}" for i in range(1, 8)),
            "gripper_flange", "gripper_base", "gripper_link1", "gripper_link2",
        )
        for suffix in suffixes:
            ET.SubElement(robot, "link", name=f"{side}_{suffix}")
        edges = [(f"{side}_arm_joint", "fixed", "base_link", f"{side}_arm_base")]
        for i in range(1, 8):
            parent = f"{side}_arm_base" if i == 1 else f"{side}_link{i - 1}"
            edges.append((f"{side}_joint{i}", "revolute", parent, f"{side}_link{i}"))
        edges.extend([
            (f"{side}_gripper_flange_joint", "fixed", f"{side}_link7", f"{side}_gripper_flange"),
            (f"{side}_gripper_base_joint", "fixed", f"{side}_gripper_flange", f"{side}_gripper_base"),
            (f"{side}_gripper_joint1", "prismatic", f"{side}_gripper_base", f"{side}_gripper_link1"),
            (f"{side}_gripper_joint2", "prismatic", f"{side}_gripper_base", f"{side}_gripper_link2"),
        ])
        for name, kind, parent, child in edges:
            joint = ET.SubElement(robot, "joint", name=name, type=kind)
            ET.SubElement(joint, "parent", link=parent)
            ET.SubElement(joint, "child", link=child)
            if kind != "fixed":
                ET.SubElement(joint, "limit", lower="-3", upper="3", velocity="5", effort="10")
    urdf = tmp_path / "tabletop.urdf"
    ET.ElementTree(robot).write(urdf, encoding="unicode")
    official = tmp_path / "official_config"
    official.mkdir()
    srdf = ET.Element("robot", name="nero")
    for group, names in (
        ("arm", [f"joint{i}" for i in range(1, 8)]),
        ("gripper", ["gripper_joint1", "gripper_joint2"]),
    ):
        element = ET.SubElement(srdf, "group", name=group)
        for name in names:
            ET.SubElement(element, "joint", name=name)
    ET.SubElement(srdf.find("group"), "chain", base_link="base_link", tip_link="gripper_flange")
    zero = ET.SubElement(srdf, "group_state", name="zero", group="arm")
    for i in range(1, 8):
        ET.SubElement(zero, "joint", name=f"joint{i}", value="0")
    for name, positions in (("close", ("0", "0")), ("open", ("0.05", "-0.05"))):
        state = ET.SubElement(srdf, "group_state", name=name, group="gripper")
        for i, value in enumerate(positions, start=1):
            ET.SubElement(state, "joint", name=f"gripper_joint{i}", value=value)
    pairs = [
        ("base_link", "link1", "Adjacent"),
        ("base_link", "gripper_link2", "Never"),
        ("gripper_base", "gripper_flange", "Adjacent"),
        ("gripper_flange", "link7", "Adjacent"),
        ("gripper_link1", "gripper_link2", "Default"),
        ("link1", "link7", "Never"),
    ]
    for link1, link2, reason in pairs:
        ET.SubElement(srdf, "disable_collisions", link1=link1, link2=link2, reason=reason)
    ET.ElementTree(srdf).write(official / "nero.srdf", encoding="unicode")
    kinematics = {
        "arm": {"kinematics_solver": "kdl_kinematics_plugin/KDLKinematicsPlugin",
                "kinematics_solver_search_resolution": 0.005, "kinematics_solver_timeout": 0.005},
        "arm喔": {"kinematics_solver": "unused_solver", "kinematics_solver_timeout": 99},
    }
    limits = {"default_velocity_scaling_factor": 0.1, "default_acceleration_scaling_factor": 0.1,
              "joint_limits": {}}
    for name in [*(f"joint{i}" for i in range(1, 8)), "gripper_joint1", "gripper_joint2"]:
        limits["joint_limits"][name] = {
            "has_velocity_limits": True, "max_velocity": 3.0 if name.startswith("gripper") else 5.0,
            "has_acceleration_limits": False, "max_acceleration": 1.0,
        }
    ompl = {
        "planning_plugins": ["ompl_interface/OMPLPlanner"],
        "request_adapters": [
            "default_planning_request_adapters/CheckStartStateBounds",
            "default_planning_request_adapters/CheckStartStateCollision",
        ],
        "response_adapters": [
            "default_planning_response_adapters/AddTimeOptimalParameterization",
            "default_planning_response_adapters/ValidateSolution",
            "default_planning_response_adapters/DisplayMotionPath",
        ],
    }
    for name, content in (("kinematics.yaml", kinematics), ("joint_limits.yaml", limits)):
        (official / name).write_text(yaml.safe_dump(content, allow_unicode=True), encoding="utf-8")
    (official / "moveit_controllers.yaml").write_text(
        "moveit_controller_manager: do_not_load_this_controller\n", encoding="utf-8",
    )
    ompl_path = tmp_path / "ompl_planning.yaml"
    ompl_path.write_text(yaml.safe_dump(ompl), encoding="utf-8")
    return types.SimpleNamespace(
        urdf=urdf, official=official, ompl_path=ompl_path,
        kinematics=kinematics, limits=limits, ompl=ompl,
    )


def build(assets, **kwargs):
    return nero.build_moveit_config(
        assets.urdf, assets.official, ompl_config_path=assets.ompl_path, **kwargs,
    )


def test_dual_description_groups_chains_and_signed_gripper_states(assets):
    config = build(assets)
    assert config["robot_description"] == assets.urdf.read_text(encoding="utf-8")
    semantic = ET.fromstring(config["robot_description_semantic"])
    assert semantic.attrib["name"] == "fixture_tabletop_dual_nero"
    assert {group.attrib["name"] for group in semantic.findall("group")} == {
        "left_arm", "right_arm", "left_gripper", "right_gripper",
    }
    for side in ("left", "right"):
        arm = semantic.find(f"group[@name='{side}_arm']")
        assert [joint.attrib["name"] for joint in arm.findall("joint")] == [
            f"{side}_joint{i}" for i in range(1, 8)
        ]
        assert arm.find("chain").attrib == {
            "base_link": f"{side}_arm_base", "tip_link": f"{side}_gripper_flange",
        }
        opened = semantic.find(f"group_state[@group='{side}_gripper'][@name='open']")
        assert [joint.attrib for joint in opened] == [
            {"name": f"{side}_gripper_joint1", "value": "0.05"},
            {"name": f"{side}_gripper_joint2", "value": "-0.05"},
        ]


def test_mesh_filenames_become_resource_uris_without_changing_source_or_topology(assets):
    root = ET.parse(assets.urdf).getroot()
    filenames = ["/tmp/NERO meshes/link1.stl", "meshes/link2.stl",
                 "package://nero_description/link3.stl", "file:///tmp/link4.stl"]
    for link, filename in zip(root.findall("link"), filenames):
        geometry = ET.SubElement(ET.SubElement(link, "collision"), "geometry")
        ET.SubElement(geometry, "mesh", filename=filename)
    ET.ElementTree(root).write(assets.urdf, encoding="unicode")
    original = assets.urdf.read_bytes()
    composed = ET.fromstring(build(assets)["robot_description"])
    assert [mesh.get("filename") for mesh in composed.iter("mesh")] == [
        "file:///tmp/NERO%20meshes/link1.stl",
        (assets.urdf.parent / filenames[1]).resolve().as_uri(),
        *filenames[2:],
    ]
    assert assets.urdf.read_bytes() == original
    assert [link.attrib for link in composed.findall("link")] == [
        link.attrib for link in root.findall("link")
    ]
    assert [ET.tostring(joint) for joint in composed.findall("joint")] == [
        ET.tostring(joint) for joint in root.findall("joint")
    ]


def test_collision_pairs_are_exact_side_projections_without_cross_arm_exclusions(assets):
    source = ET.parse(assets.official / "nero.srdf").getroot()
    semantic = ET.fromstring(build(assets)["robot_description_semantic"])
    expected = []
    for side in ("left", "right"):
        for collision in source.findall("disable_collisions"):
            mapped = dict(collision.attrib)
            for key in ("link1", "link2"):
                suffix = "arm_base" if mapped[key] == "base_link" else mapped[key]
                mapped[key] = f"{side}_{suffix}"
            expected.append(mapped)
    actual = [element.attrib for element in semantic.findall("disable_collisions")]
    assert actual[:-2] == expected
    assert actual[-2:] == [
        {"link1": "base_link", "link2": f"{side}_arm_base", "reason": "Adjacent"}
        for side in ("left", "right")
    ]
    assert all(pair["link1"].split("_")[0] == pair["link2"].split("_")[0] for pair in actual[:-2])
    assert not any({pair["link1"].split("_")[0], pair["link2"].split("_")[0]} == {"left", "right"} for pair in actual)


def test_actual_arm_kinematics_and_all_official_limits_are_copied_independently(assets):
    config = build(assets)
    assert config["robot_description_kinematics"] == {
        "left_arm": assets.kinematics["arm"], "right_arm": assets.kinematics["arm"],
    }
    planning = config["robot_description_planning"]
    for side in ("left", "right"):
        for name, value in assets.limits["joint_limits"].items():
            assert planning["joint_limits"][f"{side}_{name}"] == value
    assert len(planning["joint_limits"]) == 18
    assert planning["default_velocity_scaling_factor"] == 0.1
    assert planning["default_acceleration_scaling_factor"] == 0.1
    planning["joint_limits"]["left_joint1"]["max_velocity"] = 99
    config["robot_description_kinematics"]["left_arm"]["kinematics_solver_timeout"] = 99
    assert planning["joint_limits"]["right_joint1"]["max_velocity"] == 5.0
    assert config["robot_description_kinematics"]["right_arm"] == assets.kinematics["arm"]
    assert build(assets)["robot_description_planning"] != planning


def test_moveitcpp_pipeline_topics_and_geometric_default_preserve_validation(assets):
    config = build(assets, node_namespace="deployment/nero")
    assert config["planning_pipelines"] == {"pipeline_names": ["ompl"]}
    assert config["planning_scene_monitor_options"]["joint_state_topic"] == "/deployment/nero/joint_states"
    assert config["planning_scene_monitor_options"]["wait_for_initial_state_timeout"] == 0.0
    assert config["ompl"]["planning_plugins"] == assets.ompl["planning_plugins"]
    assert config["ompl"]["request_adapters"] == assets.ompl["request_adapters"]
    assert config["ompl"]["response_adapters"] == assets.ompl["response_adapters"][1:]
    assert config["ompl"]["planner_configs"] == {
        "RRTConnect": {"type": "geometric::RRTConnect", "range": 0.0},
    }
    assert config["ompl"]["left_arm"]["planner_configs"] == ["RRTConnect"]
    assert not any("controller" in key or "execution" in key for key in config)
    assert build(assets, topic_namespace="/sim/nero/")["planning_scene_monitor_options"]["joint_state_topic"] == "/sim/nero/joint_states"
    assert build(assets, topic_namespace="")["planning_scene_monitor_options"]["joint_state_topic"] == "/joint_states"


def test_simulation_acceleration_is_explicit_and_changes_arm_limits_only(assets):
    config = build(assets, simulation_acceleration_limit_rad_s2=0.75)
    limits = config["robot_description_planning"]["joint_limits"]
    for side in ("left", "right"):
        for i in range(1, 8):
            assert limits[f"{side}_joint{i}"] == {
                **assets.limits["joint_limits"][f"joint{i}"],
                "has_acceleration_limits": True, "max_acceleration": 0.75,
            }
        for i in (1, 2):
            assert limits[f"{side}_gripper_joint{i}"] == assets.limits["joint_limits"][f"gripper_joint{i}"]
    assert config["ompl"]["response_adapters"] == assets.ompl["response_adapters"]
    assert build(assets)["robot_description_planning"]["joint_limits"]["left_joint1"]["has_acceleration_limits"] is False


@pytest.mark.parametrize("acceleration", [0, -1, float("nan"), float("inf")])
def test_invalid_explicit_acceleration_is_rejected(assets, acceleration):
    with pytest.raises(ValueError, match="finite and positive"):
        build(assets, simulation_acceleration_limit_rad_s2=acceleration)


def test_supplied_ompl_planners_and_arm_settings_are_preserved(assets):
    assets.ompl.update(
        planner_configs={"RRTConnectCustom": {"type": "geometric::RRTConnect", "range": 0.25}},
        arm={"longest_valid_segment_fraction": 0.007},
    )
    assets.ompl_path.write_text(yaml.safe_dump(assets.ompl), encoding="utf-8")
    config = build(assets)
    assert config["ompl"]["planner_configs"] == assets.ompl["planner_configs"]
    assert config["ompl"]["right_arm"] == {
        "longest_valid_segment_fraction": 0.007, "planner_configs": ["RRTConnectCustom"],
    }


@pytest.mark.parametrize("filename", ["nero.srdf", "kinematics.yaml", "joint_limits.yaml"])
def test_missing_official_files_fail_explicitly(assets, filename):
    (assets.official / filename).unlink()
    with pytest.raises(FileNotFoundError):
        build(assets)


@pytest.mark.parametrize("case", [
    "group", "joint", "link", "compiled_joint", "compiled_base",
    "compiled_mount_type", "compiled_mount_parent", "kinematics", "limits",
])
def test_incompatible_official_or_compiled_names_fail_explicitly(assets, case):
    if case in {"group", "joint", "link"}:
        path = assets.official / "nero.srdf"
        root = ET.parse(path).getroot()
        if case == "group":
            root.find("group").set("name", "arm喔")
        elif case == "joint":
            root.find("group/joint").set("name", "joint8")
        else:
            root.find("disable_collisions").set("link2", "unknown_link")
        ET.ElementTree(root).write(path, encoding="unicode")
    elif case in {"compiled_joint", "compiled_base", "compiled_mount_type", "compiled_mount_parent"}:
        root = ET.parse(assets.urdf).getroot()
        if case == "compiled_joint":
            root.find("joint[@name='right_joint7']").set("name", "missing_joint")
        elif case == "compiled_base":
            root.find("link[@name='base_link']").set("name", "missing_base")
        elif case == "compiled_mount_type":
            root.find("joint[@name='right_arm_joint']").set("type", "revolute")
        else:
            root.find("joint[@name='right_arm_joint']/parent").set("link", "left_arm_base")
        ET.ElementTree(root).write(assets.urdf, encoding="unicode")
    elif case == "kinematics":
        del assets.kinematics["arm"]
        (assets.official / "kinematics.yaml").write_text(yaml.safe_dump(assets.kinematics), encoding="utf-8")
    else:
        assets.limits["joint_limits"]["joint8"] = assets.limits["joint_limits"].pop("joint7")
        (assets.official / "joint_limits.yaml").write_text(yaml.safe_dump(assets.limits), encoding="utf-8")
    with pytest.raises(ValueError):
        build(assets)


def test_pure_composition_imports_no_ros_and_writes_no_assets(assets):
    source_files = [assets.urdf, assets.ompl_path, *assets.official.iterdir()]
    original = {path: path.read_bytes() for path in source_files}
    script = '''
import importlib.abc
import importlib.util
import json
import sys

class NoRos(importlib.abc.MetaPathFinder):
    def find_spec(self, fullname, path=None, target=None):
        if fullname.split('.')[0] in {'moveit', 'rclpy', 'geometry_msgs', 'moveit_msgs'}:
            raise AssertionError('Unexpected ROS import ' + fullname)

sys.meta_path.insert(0, NoRos())
spec = importlib.util.spec_from_file_location('nero', sys.argv[1])
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
config = module.build_moveit_config(sys.argv[2], sys.argv[3], ompl_config_path=sys.argv[4])
print(json.dumps(config['planning_pipelines']))
'''
    result = subprocess.run(
        [sys.executable, "-B", "-c", script, str(MODULE_PATH), str(assets.urdf),
         str(assets.official), str(assets.ompl_path)],
        check=True, capture_output=True, text=True,
    )
    assert json.loads(result.stdout) == {"pipeline_names": ["ompl"]}
    assert {path: path.read_bytes() for path in source_files} == original


@pytest.fixture
def moveit_bindings(monkeypatch):
    """Test doubles for the signatures verified against MoveIt 2.12.4."""
    calls = types.SimpleNamespace(
        instances=[], states=[], responses=[], components=[], trajectories=[],
        error_code=1, ik_success=True, start_accepted=True, goal_accepted=True,
        missing_response=False, missing_trajectory=False, last_plan=None,
        collision=False, contact_count=0, scenes=[],
    )

    class Model:
        pass

    class RobotState:
        def __init__(self, model):
            self.model = model
            self.joint_positions = {}
            self.updated = False
            calls.states.append(weakref.ref(self))

        def set_to_default_values(self):
            self.joint_positions = {}

        def update(self):
            self.updated = True

        def get_pose(self, link_name):
            assert self.updated
            return {"link": link_name, "positions": dict(self.joint_positions)}

        def set_from_ik(self, group, pose, tip, timeout):
            assert self.updated
            calls.last_ik = (group, pose, tip, timeout)
            if calls.ik_success:
                self.joint_positions[group.replace("_arm", "_joint1")] = 0.25
            return calls.ik_success

    class Trajectory:
        def __init__(self):
            calls.trajectories.append(weakref.ref(self))

        def get_robot_trajectory_msg(self):
            return {"joint_trajectory": copy.deepcopy(calls.last_plan)}

    class Response:
        def __init__(self):
            calls.responses.append(weakref.ref(self))
            self.error_code = types.SimpleNamespace(val=calls.error_code, SUCCESS=1)
            self.trajectory = None if calls.missing_trajectory else Trajectory()
            self.planner_id = "RRTConnect"
            self.planning_time = 0.02

        def __bool__(self):
            return True

    class Component:
        def __init__(self, group):
            self.group = group
            calls.components.append(weakref.ref(self))

        def set_start_state(self, *, robot_state):
            self.start = robot_state
            return calls.start_accepted

        def set_goal_state(self, *, robot_state):
            self.goal = robot_state
            return calls.goal_accepted

        def plan(self):
            calls.last_plan = (self.group, dict(self.start.joint_positions), dict(self.goal.joint_positions))
            return None if calls.missing_response else Response()

    class Scene:
        def __init__(self):
            calls.scenes.append(weakref.ref(self))

        def __enter__(self):
            return self

        def __exit__(self, *args):
            pass

        def check_collision(self, request, result, state):
            assert state.updated
            calls.last_collision = (request, dict(state.joint_positions))
            result.collision = calls.collision
            result.contact_count = calls.contact_count

    class MoveItPy:
        def __init__(self, *, node_name, config_dict, provide_planning_service, remappings):
            self.arguments = (node_name, config_dict, provide_planning_service, remappings)
            self.model = Model()
            self.monitor_stopped = False
            self.shutdown_count = 0
            calls.instances.append(self)

        def get_robot_model(self):
            return self.model

        def get_planning_scene_monitor(self):
            return types.SimpleNamespace(stop_state_monitor=self.stop_monitor, read_only=Scene)

        def stop_monitor(self):
            self.monitor_stopped = True

        def get_planning_component(self, group):
            return Component(group)

        def shutdown(self):
            for category in (calls.states, calls.responses, calls.components, calls.trajectories, calls.scenes):
                assert all(reference() is None for reference in category)
            self.shutdown_count += 1

    state_module = types.ModuleType("moveit.core.robot_state")
    state_module.RobotState = RobotState
    planning_module = types.ModuleType("moveit.planning")
    planning_module.MoveItPy = MoveItPy
    collision_module = types.ModuleType("moveit.core.collision_detection")
    collision_module.CollisionRequest = types.SimpleNamespace
    collision_module.CollisionResult = types.SimpleNamespace
    for name in ("moveit", "moveit.core"):
        monkeypatch.setitem(sys.modules, name, types.ModuleType(name))
    monkeypatch.setitem(sys.modules, "moveit.core.robot_state", state_module)
    monkeypatch.setitem(sys.modules, "moveit.planning", planning_module)
    monkeypatch.setitem(sys.modules, "moveit.core.collision_detection", collision_module)
    return calls


def positions():
    return {
        f"{side}_{name}": 0.01 * index
        for side in ("left", "right")
        for index, name in enumerate([*(f"joint{i}" for i in range(1, 8)), "gripper_joint1", "gripper_joint2"])
    }


@pytest.mark.parametrize("side", ["left", "right"])
def test_wrapper_fk_ik_and_plan_use_complete_state_and_release_cpp_objects(assets, moveit_bindings, side):
    supplied = positions()
    original = dict(supplied)
    target = {f"{side}_joint{i}": i * 0.1 for i in range(1, 8)}
    with nero.NeroMoveItPlanner(build(assets, topic_namespace="sim/nero")) as planner:
        pose = planner.fk(side, supplied)
        assert pose == {"link": f"{side}_gripper_flange", "positions": supplied}
        solved = planner.ik(side, pose, supplied)
        assert solved == supplied | {f"{side}_joint1": 0.25}
        assert moveit_bindings.last_ik == (f"{side}_arm", pose, f"{side}_gripper_flange", 0.1)
        result = planner.plan_joint_target(side, supplied, target)
        assert result["success"] is True
        assert result["error_code"] == 1
        assert result["time_parameterized"] is False
        assert result["trajectory"]["joint_trajectory"] == (f"{side}_arm", supplied, supplied | target)
        instance = moveit_bindings.instances[-1]
        assert instance.monitor_stopped
        assert instance.arguments[2] is False
        remappings = instance.arguments[3]
        assert remappings["/joint_states"] == "/sim/nero/joint_states"
        assert remappings["/planning_scene_world"] == "/sim/nero/planning_scene_world"
    assert instance.shutdown_count == 1
    assert planner._robot_model is None
    assert supplied == original
    planner.close()
    assert instance.shutdown_count == 1
    with pytest.raises(RuntimeError, match="closed"):
        planner.fk(side, supplied)


def test_online_monitor_is_retained_and_offline_timeout_does_not_mutate_input(assets, moveit_bindings):
    config = build(assets, wait_for_initial_state_timeout=2.0)
    with nero.NeroMoveItPlanner(config, offline=False):
        instance = moveit_bindings.instances[-1]
        assert not instance.monitor_stopped
        assert instance.arguments[1]["planning_scene_monitor_options"]["wait_for_initial_state_timeout"] == 2.0
    with nero.NeroMoveItPlanner(config):
        instance = moveit_bindings.instances[-1]
        assert instance.arguments[1]["planning_scene_monitor_options"]["wait_for_initial_state_timeout"] == 0.0
    assert config["planning_scene_monitor_options"]["wait_for_initial_state_timeout"] == 2.0


@pytest.mark.parametrize("side, group", [(None, ""), ("left", "left_arm"), ("right", "right_arm")])
def test_collision_query_uses_explicit_full_state_and_releases_scene(assets, moveit_bindings, side, group):
    moveit_bindings.collision = True
    moveit_bindings.contact_count = 2
    with nero.NeroMoveItPlanner(build(assets)) as planner:
        result = planner.check_collision(positions(), side=side, verbose=True)
        assert result == {"collision": True, "contact_count": 2}
        request, supplied = moveit_bindings.last_collision
        assert supplied == positions()
        assert request.joint_model_group_name == group
        assert request.contacts is True
        assert request.verbose is True
    assert all(reference() is None for reference in moveit_bindings.scenes)


@pytest.mark.parametrize("change", ["missing_inactive_arm", "unknown", "nonfinite"])
def test_wrapper_rejects_incomplete_or_invalid_full_state(assets, moveit_bindings, change):
    supplied = positions()
    if change == "missing_inactive_arm":
        del supplied["right_joint7"]
    elif change == "unknown":
        supplied["joint1"] = 0.0
    else:
        supplied["left_joint1"] = float("nan")
    with nero.NeroMoveItPlanner(build(assets)) as planner:
        with pytest.raises(ValueError):
            planner.fk("left", supplied)
    assert not moveit_bindings.states


def test_wrapper_reports_ik_failure_and_truthy_plan_failure(assets, moveit_bindings):
    moveit_bindings.ik_success = False
    moveit_bindings.error_code = -1
    with nero.NeroMoveItPlanner(build(assets)) as planner:
        assert planner.ik("left", {"pose": "unreachable"}, positions()) is None
        result = planner.plan_joint_target(
            "right", positions(), {f"right_joint{i}": 0.0 for i in range(1, 8)},
        )
    assert result["success"] is False
    assert result["error_code"] == -1
    assert result["trajectory"] is None
    assert result["time_parameterized"] is False


def test_wrapper_reports_missing_response_and_rejects_missing_success_trajectory(assets, moveit_bindings):
    target = {f"left_joint{i}": 0.0 for i in range(1, 8)}
    with nero.NeroMoveItPlanner(build(assets)) as planner:
        moveit_bindings.missing_response = True
        result = planner.plan_joint_target("left", positions(), target)
        assert result == {"success": False, "error_code": None, "trajectory": None,
                          "time_parameterized": False}
        moveit_bindings.missing_response = False
        moveit_bindings.missing_trajectory = True
        with pytest.raises(RuntimeError, match="SUCCESS without a trajectory"):
            planner.plan_joint_target("left", positions(), target)


def test_wrapper_marks_explicit_timed_simulation_plan(assets, moveit_bindings):
    with nero.NeroMoveItPlanner(build(assets, simulation_acceleration_limit_rad_s2=1.0)) as planner:
        result = planner.plan_joint_target(
            "left", positions(), {f"left_joint{i}": 0.0 for i in range(1, 8)},
        )
    assert result["time_parameterized"] is True


def test_wrapper_rejects_wrong_side_or_target_and_closes_on_exception(assets, moveit_bindings):
    with pytest.raises(ValueError, match="seven joints"):
        with nero.NeroMoveItPlanner(build(assets)) as planner:
            with pytest.raises(ValueError, match="left or right"):
                planner.fk("other", positions())
            planner.plan_joint_target("left", positions(), {"left_joint1": 0.2})
    assert moveit_bindings.instances[-1].shutdown_count == 1


@pytest.mark.parametrize("rejected", ["start", "goal"])
def test_wrapper_releases_states_when_moveit_rejects_input(assets, moveit_bindings, rejected):
    setattr(moveit_bindings, f"{rejected}_accepted", False)
    with nero.NeroMoveItPlanner(build(assets)) as planner:
        with pytest.raises(RuntimeError, match="MoveIt rejected"):
            planner.plan_joint_target(
                "left", positions(), {f"left_joint{i}": 0.0 for i in range(1, 8)},
            )


@pytest.mark.parametrize("failure", [None, "planning_exception", "apply_no_effect", "wrong_error_code"])
def test_validator_checks_void_scene_calls_and_cleans_up_collision_controls(monkeypatch, failure):
    path = Path(__file__).resolve().parents[4] / "scripts/validate_nero_moveit.py"
    spec = importlib.util.spec_from_file_location("nero_validator_under_test", path)
    validator = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(validator)
    world = {}
    scenes = []

    class CollisionObject:
        ADD = 0
        REMOVE = 1

        def __init__(self, *, id="", operation=0):
            self.id = id
            self.operation = operation
            self.header = types.SimpleNamespace(frame_id="")
            self.pose = types.SimpleNamespace(orientation=types.SimpleNamespace(w=0.0))

    class Scene:
        def __init__(self):
            scenes.append(weakref.ref(self))

        def __enter__(self):
            return self

        def __exit__(self, *args):
            pass

        def apply_collision_object(self, item):
            if item.operation == CollisionObject.REMOVE:
                world.pop(item.id, None)
            elif failure != "apply_no_effect":
                world[item.id] = item
            # This binding returns None even when the operation succeeds.

        @property
        def planning_scene_message(self):
            return types.SimpleNamespace(
                world=types.SimpleNamespace(collision_objects=list(world.values())),
            )

    class Planner:
        _moveit = types.SimpleNamespace(
            get_planning_scene_monitor=lambda: types.SimpleNamespace(read_write=Scene),
        )

        def check_collision(self, initial, *, side=None):
            return {"collision": bool(world), "contact_count": len(world)}

        def fk(self, side, initial):
            return {"pose": "model frame"}

        def plan_joint_target(self, side, initial, target):
            if failure == "planning_exception":
                raise RuntimeError("planner failed")
            return {"success": False, "error_code": -1 if failure == "wrong_error_code" else -10,
                    "trajectory": None}

    messages = types.ModuleType("moveit_msgs.msg")
    messages.CollisionObject = CollisionObject
    messages.MoveItErrorCodes = types.SimpleNamespace(START_STATE_IN_COLLISION=-10)
    shapes = types.ModuleType("shape_msgs.msg")
    shapes.SolidPrimitive = type("SolidPrimitive", (types.SimpleNamespace,), {"BOX": 1})
    monkeypatch.setitem(sys.modules, "moveit_msgs", types.ModuleType("moveit_msgs"))
    monkeypatch.setitem(sys.modules, "moveit_msgs.msg", messages)
    monkeypatch.setitem(sys.modules, "shape_msgs", types.ModuleType("shape_msgs"))
    monkeypatch.setitem(sys.modules, "shape_msgs.msg", shapes)
    if failure in {"planning_exception", "apply_no_effect"}:
        expected = "planner failed" if failure == "planning_exception" else "rejected"
        with pytest.raises(RuntimeError, match=expected):
            validator._collision_control(Planner(), "left", positions(), {"left_joint1": 0.05})
    else:
        result = validator._collision_control(Planner(), "left", positions(), {"left_joint1": 0.05})
        assert result["passed"] is (failure is None)
        assert result["before"]["collision"] is False
        assert result["with_world_box"]["collision"] is True
        assert result["after_removal"]["collision"] is False
    assert world == {}
    assert all(reference() is None for reference in scenes)


def test_validator_compares_sdk_mdh_to_arm_base_link7_at_three_samples(monkeypatch):
    path = Path(__file__).resolve().parents[4] / "scripts/validate_nero_moveit.py"
    spec = importlib.util.spec_from_file_location("nero_validator_sdk_under_test", path)
    validator = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(validator)
    sdk_calls = []

    def get_mdh(robot):
        assert robot == "nero"
        return ((0.1, 0.2, 0.3, 0.4),)

    def fk_from_mdh(mdh, joints):
        assert mdh == list(get_mdh("nero"))
        sdk_calls.append(list(joints))
        return [joints[0], 0.0, 0.0, 0.0, 0.0, 0.0]

    def forward_kinematics(robot, supplied):
        poses = {}
        for side, y in (("left", 0.3), ("right", -0.3)):
            base = validator.np.eye(4)
            base[1, 3] = y
            link7 = base.copy()
            link7[0, 3] = supplied[f"{side}_joint1"]
            flange = link7.copy()
            flange[2, 3] += 0.0397
            poses[f"{side}_arm_base"] = base
            poses[f"{side}_link7"] = link7
            poses[f"{side}_gripper_flange"] = flange
        return poses

    sdk = types.ModuleType("pyAgxArm")
    sdk.__spec__ = importlib.util.spec_from_loader("pyAgxArm", loader=None)
    kinematics = types.ModuleType("pyAgxArm.utiles.mdh_kinematics")
    kinematics.get_mdh = get_mdh
    kinematics.fk_from_mdh = fk_from_mdh
    monkeypatch.setitem(sys.modules, "pyAgxArm", sdk)
    monkeypatch.setitem(sys.modules, "pyAgxArm.utiles", types.ModuleType("pyAgxArm.utiles"))
    monkeypatch.setitem(sys.modules, "pyAgxArm.utiles.mdh_kinematics", kinematics)
    result = validator._sdk_comparison(
        ET.Element("robot"), positions(), types.SimpleNamespace(forward_kinematics=forward_kinematics),
    )
    assert sdk_calls == list(validator.SDK_JOINT_SAMPLES)
    assert result["sdk_documented_output_name"] == "flange pose"
    assert result["comparison_frame"] == "arm_base to link7"
    assert result["hardware_calibration_performed"] is False
    assert len(result["samples"]) == 6
    assert all(sample["translation_m"] == 0.0 for sample in result["samples"])
    assert all(sample["rotation_rad"] == 0.0 for sample in result["samples"])


@pytest.mark.parametrize("full_robot_collision", [False, True])
def test_validator_requires_full_robot_clearance_even_when_each_arm_passes(monkeypatch, full_robot_collision):
    path = Path(__file__).resolve().parents[4] / "scripts/validate_nero_moveit.py"
    spec = importlib.util.spec_from_file_location("nero_validator_full_robot_under_test", path)
    validator = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(validator)
    monkeypatch.setattr(validator, "_collision_control", lambda *args: {"passed": True})
    monkeypatch.setattr(validator, "_sdk_comparison", lambda *args: {"status": "unavailable"})

    class Planner:
        def fk(self, side, supplied):
            return types.SimpleNamespace(
                position=types.SimpleNamespace(x=0.0, y=0.0, z=0.0),
                orientation=types.SimpleNamespace(x=0.0, y=0.0, z=0.0, w=1.0),
            )

        def ik(self, side, pose, supplied):
            return dict(supplied)

        def check_collision(self, supplied, *, side=None, verbose=False):
            # Isolate the initial full-robot observation from the group checks.
            return {"collision": full_robot_collision if verbose else False, "contact_count": 0}

        def plan_joint_target(self, side, supplied, target):
            names = list(target)
            points = [
                types.SimpleNamespace(
                    positions=[state[name] for name in names],
                    time_from_start=types.SimpleNamespace(sec=0, nanosec=0),
                )
                for state in (supplied, target)
            ]
            message = types.SimpleNamespace(
                joint_trajectory=types.SimpleNamespace(joint_names=names, points=points),
            )
            return {"success": True, "error_code": 1, "time_parameterized": False,
                    "trajectory": message}

    scene = types.SimpleNamespace(forward_kinematics=lambda *args: {
        f"{side}_gripper_flange": validator.np.eye(4) for side in ("left", "right")
    })
    result = validator._evaluate(Planner(), ET.Element("robot"), positions(), scene, 0.05)
    assert all(arm["checks_passed"] for arm in result["arms"].values())
    assert result["full_robot_collision_free"] is (not full_robot_collision)
    assert result["checks_passed"] is (not full_robot_collision)
