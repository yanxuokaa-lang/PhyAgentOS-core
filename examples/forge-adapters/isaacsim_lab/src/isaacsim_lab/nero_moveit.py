"""Compose AgileX NERO configuration and call MoveIt for offline planning.

FK and IK poses use the compiled URDF model frame, normally ``base_link``.
Every request supplies the complete robot state, including the inactive arm and
both grippers. The default pipeline returns geometric paths because the official
configuration disables acceleration limits. An explicit simulation acceleration
limit enables the official time parameterization adapter for arm planning.

MoveIt imports are lazy. Binding calls follow MoveIt 2.12.4's installed stubs and
``moveit_py/src/moveit`` sources. Results contain copied ROS messages or Python
values so C++ state, response and trajectory references stay inside the helper.
Use the context manager to release its model before shutting down MoveIt.
"""

from __future__ import annotations

import copy
import math
import xml.etree.ElementTree as ET
from collections.abc import Mapping
from pathlib import Path
from typing import Any

import yaml

SIDES = ("left", "right")
ARM_JOINTS = tuple(f"joint{i}" for i in range(1, 8))
GRIPPER_JOINTS = ("gripper_joint1", "gripper_joint2")
OFFICIAL_JOINTS = ARM_JOINTS + GRIPPER_JOINTS
TIME_PARAMETERIZATION_ADAPTER = (
    "default_planning_response_adapters/AddTimeOptimalParameterization"
)
MONITOR_TOPICS = {
    "joint_state_topic": "joint_states",
    "attached_collision_object_topic": "attached_collision_object",
    "monitored_planning_scene_topic": "monitored_planning_scene",
    "publish_planning_scene_topic": "planning_scene",
}


def _load_yaml(path: Path) -> dict[str, Any]:
    value = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"Expected a YAML mapping in {path}")
    return value


def _compose_srdf(robot: ET.Element, source: ET.Element) -> str:
    groups = {group.attrib["name"] for group in source.findall("group")}
    if groups != {"arm", "gripper"}:
        raise ValueError("Official SRDF must define the arm and gripper groups")
    links = {link.attrib["name"] for link in robot.findall("link")}
    joints = {joint.attrib["name"] for joint in robot.findall("joint")}
    required_joints = {f"{side}_{name}" for side in SIDES for name in OFFICIAL_JOINTS}
    required_links = {"base_link"} | {
        f"{side}_{name}" for side in SIDES for name in ("arm_base", "gripper_flange")
    }
    if required_joints - joints or required_links - links:
        raise ValueError(
            f"Compiled dual-NERO URDF is missing joints {sorted(required_joints - joints)} "
            f"or links {sorted(required_links - links)}"
        )
    result = ET.Element("robot", name=robot.attrib["name"])
    for side in SIDES:
        group_names = {name: f"{side}_{name}" for name in groups}
        for original in source:
            if original.tag not in {
                "group", "group_state", "end_effector", "passive_joint", "disable_collisions",
            }:
                raise ValueError(f"Unsupported official SRDF element {original.tag}")
            element = copy.deepcopy(original)
            for node in element.iter():
                for attribute, value in list(node.attrib.items()):
                    is_joint = attribute == "name" and node.tag in {"joint", "passive_joint"}
                    is_link = attribute in {"base_link", "tip_link", "parent_link", "link1", "link2"}
                    is_link = is_link or (attribute == "name" and node.tag == "link")
                    is_group = attribute in {"group", "parent_group"}
                    is_group = is_group or (attribute == "name" and node.tag == "group")
                    if is_joint:
                        mapped = f"{side}_{value}"
                        if mapped not in joints:
                            raise ValueError(f"SRDF joint {value!r} has no compiled joint {mapped!r}")
                        node.set(attribute, mapped)
                    elif is_link:
                        mapped = f"{side}_arm_base" if value == "base_link" else f"{side}_{value}"
                        if mapped not in links:
                            raise ValueError(f"SRDF link {value!r} has no compiled link {mapped!r}")
                        node.set(attribute, mapped)
                    elif is_group:
                        if value not in group_names:
                            raise ValueError(f"SRDF refers to unknown group {value!r}")
                        node.set(attribute, group_names[value])
                    elif attribute == "name" and node.tag == "end_effector":
                        node.set(attribute, f"{side}_{value}")
            result.append(element)
    # The compiled mounting plate is outside the official single-arm SRDF.
    # Permit its two direct fixed attachments after verifying their topology.
    for side in SIDES:
        arm_base = f"{side}_arm_base"
        mounts = [
            joint for joint in robot.findall("joint")
            if joint.attrib["type"] == "fixed"
            and joint.find("parent").get("link") == "base_link"
            and joint.find("child").get("link") == arm_base
        ]
        if len(mounts) != 1:
            raise ValueError(f"Expected one direct fixed mount from base_link to {arm_base}")
        mount = mounts[0]
        ET.SubElement(
            result, "disable_collisions",
            link1=mount.find("parent").get("link"),
            link2=mount.find("child").get("link"), reason="Adjacent",
        )
    return ET.tostring(result, encoding="unicode")


def build_moveit_config(
    compiled_urdf_path: Path | str,
    official_config_dir: Path | str,
    *,
    ompl_config_path: Path | str,
    node_namespace: str = "paos_nero",
    topic_namespace: str | None = None,
    simulation_acceleration_limit_rad_s2: float | None = None,
    planning_time: float = 5.0,
    wait_for_initial_state_timeout: float = 0.0,
) -> dict[str, Any]:
    """Compose existing assets without importing ROS or starting any processes.

    ``official_config_dir`` is the upstream package's ``config`` directory.
    Controller configuration is deliberately outside this planning composition.
    ``topic_namespace`` defaults to ``node_namespace``. The wrapper applies ROS
    remappings because MoveItCpp 2.12.4 uses fixed monitor topic names.

    Without a simulation acceleration override, remove the time parameterization
    adapter and preserve every official joint limit. With the override, set arm
    acceleration limits in rad/s² and retain the base YAML's response adapters.
    Gripper limits and the signs in named gripper states are always copied.
    Local mesh filenames become file URIs for MoveIt's resource retriever.
    The compiled source file and its complete topology are preserved.
    Two mounting-plate adjacency exclusions are derived from direct fixed joints.
    """
    official = Path(official_config_dir)
    urdf_path = Path(compiled_urdf_path).resolve()
    description = urdf_path.read_text(encoding="utf-8")
    robot = ET.fromstring(description)
    if robot.tag != "robot" or not robot.get("name"):
        raise ValueError("Compiled URDF must be a named robot")
    # resource_retriever needs file URIs for the compiler's absolute mesh paths.
    meshes_changed = False
    for mesh in robot.iter("mesh"):
        filename = mesh.attrib["filename"]
        if "://" not in filename:
            mesh.set("filename", (urdf_path.parent / filename).resolve().as_uri())
            meshes_changed = True
    if meshes_changed:
        description = ET.tostring(robot, encoding="unicode")
    semantic = _compose_srdf(robot, ET.parse(official / "nero.srdf").getroot())
    kinematics = _load_yaml(official / "kinematics.yaml")
    if not isinstance(kinematics.get("arm"), dict) or not kinematics["arm"].get("kinematics_solver"):
        raise ValueError("Official kinematics.yaml must configure the actual arm key")
    limits = _load_yaml(official / "joint_limits.yaml")
    source_limits = limits.get("joint_limits")
    if not isinstance(source_limits, dict) or set(source_limits) != set(OFFICIAL_JOINTS):
        raise ValueError("Official joint_limits.yaml must name joint1..7 and gripper_joint1/2")
    limits["joint_limits"] = {
        f"{side}_{name}": copy.deepcopy(value)
        for side in SIDES for name, value in source_limits.items()
    }
    if simulation_acceleration_limit_rad_s2 is not None:
        acceleration = float(simulation_acceleration_limit_rad_s2)
        if not math.isfinite(acceleration) or acceleration <= 0:
            raise ValueError("simulation_acceleration_limit_rad_s2 must be finite and positive")
        for side in SIDES:
            for name in ARM_JOINTS:
                limits["joint_limits"][f"{side}_{name}"].update(
                    has_acceleration_limits=True, max_acceleration=acceleration,
                )

    ompl = _load_yaml(Path(ompl_config_path))
    if not ompl.get("planner_configs"):
        # Same RRTConnect definition as moveit_configs_utils/ompl_defaults.yaml.
        ompl["planner_configs"] = {"RRTConnect": {"type": "geometric::RRTConnect", "range": 0.0}}
    source_arm = ompl.pop("arm", {})
    for side in SIDES:
        group_config = copy.deepcopy(source_arm)
        group_config.update(copy.deepcopy(ompl.get(f"{side}_arm", {})))
        group_config.setdefault("planner_configs", list(ompl["planner_configs"]))
        ompl[f"{side}_arm"] = group_config
    if simulation_acceleration_limit_rad_s2 is None:
        ompl["response_adapters"] = [
            adapter for adapter in ompl.get("response_adapters", [])
            if adapter != TIME_PARAMETERIZATION_ADAPTER
        ]

    namespace = node_namespace if topic_namespace is None else topic_namespace
    prefix = "/" + namespace.strip("/") if namespace.strip("/") else ""
    monitor = {key: f"{prefix}/{topic}" for key, topic in MONITOR_TOPICS.items()}
    monitor.update(
        name="nero_planning_scene_monitor", robot_description="robot_description",
        wait_for_initial_state_timeout=float(wait_for_initial_state_timeout),
    )
    return {
        "robot_description": description,
        "robot_description_semantic": semantic,
        "robot_description_kinematics": {
            f"{side}_arm": copy.deepcopy(kinematics["arm"]) for side in SIDES
        },
        "robot_description_planning": limits,
        "planning_pipelines": {"pipeline_names": ["ompl"]},
        "ompl": ompl,
        "plan_request_params": {
            "planning_pipeline": "ompl", "planner_id": "",
            "planning_attempts": 1, "planning_time": float(planning_time),
            "max_velocity_scaling_factor": limits.get("default_velocity_scaling_factor", 0.1),
            "max_acceleration_scaling_factor": limits.get("default_acceleration_scaling_factor", 0.1),
        },
        "planning_scene_monitor_options": monitor,
    }


class NeroMoveItPlanner:
    """Thin planning bindings with explicit full state and owned MoveIt lifetime.

    Construct from ``build_moveit_config(...)`` and use ``with`` or ``close()``.
    ``offline=True`` stops the state monitor immediately and skips the initial
    joint-state wait. Online monitoring is opt-in and uses the configured topics.
    IK is kinematic only. Joint-target planning uses MoveIt's planning scene.
    The returned trajectory message is geometric unless time parameterization is
    explicitly configured, and the result records that distinction.
    """

    def __init__(
        self, config: Mapping[str, Any], *, node_name: str = "paos_nero", offline: bool = True,
    ) -> None:
        self.config = copy.deepcopy(dict(config))
        monitor = self.config["planning_scene_monitor_options"]
        if offline:
            monitor["wait_for_initial_state_timeout"] = 0.0
        robot = ET.fromstring(self.config["robot_description"])
        self.joint_names = tuple(
            joint.attrib["name"] for joint in robot.findall("joint")
            if joint.attrib["type"] != "fixed"
        )
        self._moveit = None
        self._robot_model = None
        from moveit.core.robot_state import RobotState
        from moveit.planning import MoveItPy

        self._robot_state_type = RobotState
        remappings = {
            f"/{topic}": monitor[key] for key, topic in MONITOR_TOPICS.items()
        }
        scene_topic = monitor["publish_planning_scene_topic"]
        prefix = scene_topic.rsplit("/", 1)[0]
        for topic in ("collision_object", "planning_scene_world"):
            remappings[f"/{topic}"] = f"{prefix}/{topic}"
        self._moveit = MoveItPy(
            node_name=node_name, config_dict=self.config,
            provide_planning_service=False, remappings=remappings,
        )
        try:
            self._robot_model = self._moveit.get_robot_model()
            if offline:
                self._moveit.get_planning_scene_monitor().stop_state_monitor()
        except Exception:
            self.close()
            raise

    def _group(self, side: str) -> str:
        if side not in SIDES:
            raise ValueError("side must be left or right")
        return f"{side}_arm"

    def _robot_state(self, joint_positions: Mapping[str, float]) -> Any:
        if self._moveit is None:
            raise RuntimeError("NeroMoveItPlanner is closed")
        missing = set(self.joint_names) - joint_positions.keys()
        unknown = joint_positions.keys() - set(self.joint_names)
        if missing or unknown:
            raise ValueError(f"Supply ALL joint positions, missing {sorted(missing)}, unknown {sorted(unknown)}")
        positions = {name: float(joint_positions[name]) for name in self.joint_names}
        if not all(math.isfinite(value) for value in positions.values()):
            raise ValueError("Joint positions must be finite")
        state = self._robot_state_type(self._robot_model)
        try:
            state.set_to_default_values()
            state.joint_positions = positions
            state.update()
            return state
        finally:
            state = None

    def fk(self, side: str, joint_positions: Mapping[str, float]) -> Any:
        """Return the side's gripper_flange Pose in the URDF model frame."""
        self._group(side)
        state = self._robot_state(joint_positions)
        try:
            return state.get_pose(f"{side}_gripper_flange")
        finally:
            state = None

    def ik(
        self, side: str, pose: Any, joint_positions: Mapping[str, float], *, timeout: float = 0.1,
    ) -> dict[str, float] | None:
        """Solve a model-frame Pose with MoveIt, returning full state or None."""
        group = self._group(side)
        if not math.isfinite(timeout) or timeout <= 0:
            raise ValueError("IK timeout must be finite and positive")
        state = self._robot_state(joint_positions)
        try:
            if not state.set_from_ik(group, pose, f"{side}_gripper_flange", timeout):
                return None
            state.update()
            return dict(state.joint_positions)
        finally:
            state = None

    def check_collision(
        self, joint_positions: Mapping[str, float], *, side: str | None = None,
        verbose: bool = False,
    ) -> dict[str, Any]:
        """Check the full robot against itself and the current planning world.

        ``side=None`` checks the whole robot. A side selects its arm group,
        including collisions with the inactive arm and the planning world.
        Official within-arm exclusions apply. Cross-arm contacts remain enabled.
        The returned values own no planning scene or C++ state references.
        MoveIt 2.12.4 does not bind Contact, so pairs are available through its
        verbose log only. CollisionResult.contacts cannot be converted to Python.
        """
        from moveit.core.collision_detection import CollisionRequest, CollisionResult

        group = "" if side is None else self._group(side)
        state = monitor = scene = request = result = None
        try:
            state = self._robot_state(joint_positions)
            monitor = self._moveit.get_planning_scene_monitor()
            request = CollisionRequest()
            request.joint_model_group_name = group
            request.contacts = True
            request.max_contacts = 100
            request.verbose = verbose
            result = CollisionResult()
            with monitor.read_only() as scene:
                scene.check_collision(request, result, state)
                return {
                    "collision": bool(result.collision),
                    "contact_count": int(result.contact_count),
                }
        finally:
            result = request = scene = monitor = state = None

    def plan_joint_target(
        self, side: str, joint_positions: Mapping[str, float],
        target_joint_positions: Mapping[str, float],
    ) -> dict[str, Any]:
        """Plan one arm from full state to its seven explicitly named targets.

        The inactive arm and both grippers retain their supplied start positions.
        Success is determined by MoveItErrorCodes.SUCCESS, including when a
        failed MotionPlanResponse object evaluates as truthy.
        """
        group = self._group(side)
        expected = {f"{side}_{name}" for name in ARM_JOINTS}
        if set(target_joint_positions) != expected:
            raise ValueError(f"Joint target must supply exactly the seven joints of {group}")
        start = goal = component = response = trajectory = None
        try:
            start = self._robot_state(joint_positions)
            goal = self._robot_state(dict(joint_positions) | dict(target_joint_positions))
            component = self._moveit.get_planning_component(group)
            if not component.set_start_state(robot_state=start):
                raise RuntimeError("MoveIt rejected the explicit start state")
            if not component.set_goal_state(robot_state=goal):
                raise RuntimeError("MoveIt rejected the joint target state")
            response = component.plan()
            if response is None:
                return {"success": False, "error_code": None, "trajectory": None,
                        "time_parameterized": False}
            code = response.error_code
            success = code.val == code.SUCCESS
            message = None
            if success:
                trajectory = response.trajectory
                if trajectory is None:
                    raise RuntimeError("MoveIt reported SUCCESS without a trajectory")
                message = trajectory.get_robot_trajectory_msg()
            return {
                "success": success, "error_code": int(code.val),
                "planner_id": response.planner_id, "planning_time": response.planning_time,
                "trajectory": message,
                "time_parameterized": success and TIME_PARAMETERIZATION_ADAPTER
                in self.config["ompl"].get("response_adapters", []),
            }
        finally:
            trajectory = response = component = goal = start = None

    def close(self) -> None:
        """Release the retained model before MoveIt shuts down its ROS context."""
        moveit = self._moveit
        self._robot_model = None
        self._moveit = None
        if moveit is not None:
            moveit.shutdown()

    def __enter__(self) -> NeroMoveItPlanner:
        if self._moveit is None:
            raise RuntimeError("NeroMoveItPlanner is closed")
        return self

    def __exit__(self, exc_type: Any, exc_value: Any, traceback: Any) -> None:
        self.close()
