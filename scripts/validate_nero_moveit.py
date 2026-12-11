#!/usr/bin/env python3
"""Validate dual-NERO configuration and official planning without motion.

Source the ROS and official NERO workspace setup files before running this
script with their Python interpreter. Asset paths are explicit CLI inputs.
Exit status covers computation and collision controls. The report separately
records full-robot collisions, physical evidence and hardware evidence.
MoveIt shutdown completion is recorded after its close method returns.
The calling shell observes the final interpreter exit status.
"""

from __future__ import annotations

import argparse
import copy
import importlib.util
import json
import os
import sys
import traceback
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import numpy as np
from scipy.spatial.transform import Rotation

REPO_ROOT = Path(__file__).resolve().parents[1]
ADAPTER_SOURCE = REPO_ROOT / "examples/forge-adapters/isaacsim_lab/src/isaacsim_lab"
SDK_JOINT_SAMPLES = (
    [0.0, 0.6, 0.0, 1.2, 0.0, 0.0, 0.0],
    [0.2, 0.7, -0.3, 1.3, 0.1, 0.2, -0.1],
    [-0.4, 0.4, 0.4, 1.5, -0.2, -0.3, 0.3],
)


def _adapter_module(name: str) -> Any:
    # Direct loading keeps the validator independent of Isaac Sim package imports.
    spec = importlib.util.spec_from_file_location(name, ADAPTER_SOURCE / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def _pose_matrix(pose: Any) -> np.ndarray:
    matrix = np.eye(4)
    matrix[:3, 3] = [pose.position.x, pose.position.y, pose.position.z]
    matrix[:3, :3] = Rotation.from_quat([
        pose.orientation.x, pose.orientation.y, pose.orientation.z, pose.orientation.w,
    ]).as_matrix()
    return matrix


def _transform_error(reference: np.ndarray, measured: np.ndarray) -> dict[str, float]:
    difference = np.linalg.inv(reference) @ measured
    return {
        "translation_m": float(np.linalg.norm(difference[:3, 3])),
        "rotation_rad": float(Rotation.from_matrix(difference[:3, :3]).magnitude()),
    }


def _sdk_comparison(
    robot: ET.Element, initial: dict[str, float], scene_module: Any,
) -> dict[str, Any]:
    if importlib.util.find_spec("pyAgxArm") is None:
        return {"status": "unavailable", "reason": "pyAgxArm is absent from the Python path"}
    from pyAgxArm.utiles.mdh_kinematics import fk_from_mdh, get_mdh

    samples = []
    mdh = list(get_mdh("nero"))
    for joints in SDK_JOINT_SAMPLES:
        sdk_pose = fk_from_mdh(mdh, joints)
        sdk_transform = np.eye(4)
        sdk_transform[:3, 3] = sdk_pose[:3]
        sdk_transform[:3, :3] = Rotation.from_euler("xyz", sdk_pose[3:]).as_matrix()
        for side in ("left", "right"):
            positions = initial | {
                f"{side}_joint{i}": value for i, value in enumerate(joints, 1)
            }
            poses = scene_module.forward_kinematics(robot, positions)
            arm_base = np.linalg.inv(poses[f"{side}_arm_base"])
            urdf_transform = arm_base @ poses[f"{side}_link7"]
            samples.append({
                "side": side, "joint_positions_rad": joints,
                "urdf_source_frame": f"{side}_arm_base",
                "urdf_target_frame": f"{side}_link7",
                "sdk_fk_from_mdh_pose6": sdk_pose,
                "urdf_arm_base_to_link7": urdf_transform.tolist(),
                **_transform_error(urdf_transform, sdk_transform),
            })
    return {
        "status": "measured",
        "sdk_documented_output_name": "flange pose",
        "comparison_frame": "arm_base to link7",
        "interpretation": "numerical model comparison using the SDK MDH output frame",
        "hardware_calibration_performed": False,
        "samples": samples,
    }


def _collision_control(
    planner: Any, side: str, initial: dict[str, float], target: dict[str, float],
) -> dict[str, Any]:
    """Insert a temporary world box at the flange and remove it before planning.

    This integration check accesses the owned MoveIt monitor to exercise the
    installed scene bindings. All scene references stay local to this function.
    """
    from moveit_msgs.msg import CollisionObject, MoveItErrorCodes
    from shape_msgs.msg import SolidPrimitive

    before = planner.check_collision(initial, side=side)
    full_before = planner.check_collision(initial)
    obstacle = CollisionObject()
    obstacle.id = f"nero_validator_{side}_collision_control"
    obstacle.header.frame_id = "base_link"
    obstacle.pose.orientation.w = 1.0
    obstacle.operation = CollisionObject.ADD
    box = SolidPrimitive(type=SolidPrimitive.BOX, dimensions=[0.12, 0.12, 0.12])
    obstacle.primitives = [box]
    obstacle.primitive_poses = [copy.deepcopy(planner.fk(side, initial))]
    monitor = scene = None
    added = False
    try:
        monitor = planner._moveit.get_planning_scene_monitor()
        with monitor.read_write() as scene:
            # MoveIt 2.12.4 binds this call as void. Verify its scene effect.
            scene.apply_collision_object(obstacle)
            added = True
            objects = scene.planning_scene_message.world.collision_objects
            if not any(item.id == obstacle.id for item in objects):
                raise RuntimeError(f"MoveIt rejected the {side} collision control box")
        blocked = planner.check_collision(initial, side=side)
        full_blocked = planner.check_collision(initial)
        rejected_plan = planner.plan_joint_target(side, initial, target)
        rejected_plan.pop("trajectory")
    finally:
        try:
            if added:
                removal = CollisionObject(id=obstacle.id, operation=CollisionObject.REMOVE)
                with monitor.read_write() as scene:
                    scene.apply_collision_object(removal)
                    objects = scene.planning_scene_message.world.collision_objects
                    if any(item.id == obstacle.id for item in objects):
                        raise RuntimeError(f"MoveIt failed to remove the {side} collision control box")
        finally:
            scene = monitor = None
    after = planner.check_collision(initial, side=side)
    full_after = planner.check_collision(initial)
    return {
        "group": f"{side}_arm", "before": before,
        "with_world_box": blocked, "after_removal": after,
        "full_robot_before": full_before, "full_robot_with_world_box": full_blocked,
        "full_robot_after_removal": full_after,
        "plan_with_world_box": rejected_plan,
        "passed": (
            not before["collision"] and blocked["collision"] and not after["collision"]
            and not full_before["collision"] and full_blocked["collision"] and not full_after["collision"]
            and not rejected_plan["success"]
            and rejected_plan["error_code"] == MoveItErrorCodes.START_STATE_IN_COLLISION
        ),
    }


def _evaluate(
    planner: Any, robot: ET.Element, initial: dict[str, float], scene_module: Any,
    target_offset: float,
) -> dict[str, Any]:
    evidence = {
        "model_frame": "base_link",
        "pose_tolerance_m": 1e-4, "pose_tolerance_rad": 1e-3,
        "target_joint1_offset_rad": target_offset,
        "initial_joint_positions": initial,
        "full_robot_collision": planner.check_collision(initial, verbose=True),
        "arms": {},
    }
    reference_poses = scene_module.forward_kinematics(robot, initial)
    checks = [not evidence["full_robot_collision"]["collision"]]
    for side in ("left", "right"):
        fk = planner.fk(side, initial)
        fk_error = _transform_error(reference_poses[f"{side}_gripper_flange"], _pose_matrix(fk))
        target = {f"{side}_joint{i}": initial[f"{side}_joint{i}"] for i in range(1, 8)}
        target[f"{side}_joint1"] += target_offset
        target_pose = planner.fk(side, initial | target)
        solved = planner.ik(side, target_pose, initial)
        ik_error = None
        inactive_preserved = False
        if solved is not None:
            ik_error = _transform_error(_pose_matrix(target_pose), _pose_matrix(planner.fk(side, solved)))
            inactive_preserved = all(solved[name] == value for name, value in initial.items() if name not in target)
        control = _collision_control(planner, side, initial, target)
        planned = planner.plan_joint_target(side, initial, target)
        trajectory = planned.pop("trajectory")
        names = []
        points = []
        if trajectory is not None:
            names = list(trajectory.joint_trajectory.joint_names)
            points = [
                {
                    "positions": list(point.positions),
                    "time_from_start_s": point.time_from_start.sec + point.time_from_start.nanosec * 1e-9,
                }
                for point in trajectory.joint_trajectory.points
            ]
        endpoints_match = (
            set(names) == set(target) and len(points) >= 2
            and all(abs(points[0]["positions"][i] - initial[name]) < 1e-4 for i, name in enumerate(names))
            and all(abs(points[-1]["positions"][i] - target[name]) < 1e-4 for i, name in enumerate(names))
        )
        geometric_times = all(point["time_from_start_s"] == 0.0 for point in points)
        # Reconstruct full robot state at every returned geometric waypoint.
        waypoint_collisions = [
            planner.check_collision(initial | dict(zip(names, point["positions"])), side=side)["collision"]
            for point in points
        ]
        full_waypoint_collisions = [
            planner.check_collision(initial | dict(zip(names, point["positions"])))["collision"]
            for point in points
        ]
        passed = (
            fk_error["translation_m"] <= 1e-4 and fk_error["rotation_rad"] <= 1e-3
            and ik_error is not None and ik_error["translation_m"] <= 1e-4
            and ik_error["rotation_rad"] <= 1e-3 and inactive_preserved
            and control["passed"] and planned["success"] and endpoints_match
            and not planned["time_parameterized"] and geometric_times and not any(waypoint_collisions)
            and not any(full_waypoint_collisions)
        )
        evidence["arms"][side] = {
            "fk_link": f"{side}_gripper_flange",
            "fk_pose_in_model_frame": _pose_matrix(fk).tolist(), "fk_vs_urdf": fk_error,
            "ik_target_pose_in_model_frame": _pose_matrix(target_pose).tolist(),
            "ik_succeeded": solved is not None, "ik_pose_residual": ik_error,
            "ik_solution_joint_positions": solved, "inactive_joints_preserved": inactive_preserved,
            "collision_control": control,
            "plan": {
                **planned, "joint_names": names, "points": points,
                "endpoints_match": endpoints_match,
                "waypoint_group_collisions": waypoint_collisions,
                "waypoint_full_robot_collisions": full_waypoint_collisions,
                "collision_scope": f"{side}_arm against the complete robot and planning world",
            },
            "checks_passed": bool(passed),
        }
        checks.append(passed)
    sdk = _sdk_comparison(robot, initial, scene_module)
    evidence["sdk_fk_comparison"] = sdk
    if sdk["status"] == "measured":
        checks.extend(sample["translation_m"] <= 1e-4 and sample["rotation_rad"] <= 1e-3 for sample in sdk["samples"])
    evidence["checks_passed"] = bool(all(checks))
    evidence["full_robot_collision_free"] = not evidence["full_robot_collision"]["collision"]
    return evidence


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--compiled-urdf", type=Path, required=True)
    parser.add_argument("--official-config-dir", type=Path, required=True)
    parser.add_argument("--ompl-config", type=Path, required=True)
    parser.add_argument(
        "--initial-state-json", type=Path,
        default=REPO_ROOT / "examples/forge-adapters/isaacsim_lab/configs/labutopia-dual-nero.json",
        help="Full joint mapping or deployment JSON containing initial_joints",
    )
    parser.add_argument("--sdk-source", type=Path, help="Optional checkout directory containing pyAgxArm")
    parser.add_argument("--topic-namespace", default="paos_nero_validation")
    parser.add_argument("--planning-time", type=float, default=5.0)
    parser.add_argument("--target-offset-rad", type=float, default=0.05)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    report = {
        "status": "running", "started_at_utc": datetime.now(timezone.utc).isoformat(),
        "inputs": {
            "compiled_urdf": str(args.compiled_urdf.resolve()),
            "official_config_dir": str(args.official_config_dir.resolve()),
            "ompl_config": str(args.ompl_config.resolve()),
            "initial_state_json": str(args.initial_state_json.resolve()),
        },
        "environment": {
            "python": sys.executable, "python_version": sys.version,
            "LD_LIBRARY_PATH": os.environ.get("LD_LIBRARY_PATH", ""),
            "LD_PRELOAD": os.environ.get("LD_PRELOAD", ""),
            "RMW_IMPLEMENTATION": os.environ.get("RMW_IMPLEMENTATION", "default"),
        },
        "physical_evidence": {"physics_steps": 0, "articulation_feedback_measured": False},
        "hardware_evidence": {"connected": False, "commands_sent": 0, "calibration_performed": False},
        "moveit_shutdown_completed": False,
    }
    args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    exit_code = 1
    try:
        if args.sdk_source is not None:
            sys.path.insert(0, str(args.sdk_source.resolve()))
        nero = _adapter_module("nero_moveit")
        scene_module = _adapter_module("dual_nero_scene")
        source = json.loads(args.initial_state_json.read_text(encoding="utf-8"))
        initial = source.get("initial_joints", source)
        config = nero.build_moveit_config(
            args.compiled_urdf, args.official_config_dir, ompl_config_path=args.ompl_config,
            topic_namespace=args.topic_namespace, planning_time=args.planning_time,
        )
        robot = ET.fromstring(config["robot_description"])
        semantic = ET.fromstring(config["robot_description_semantic"])
        source_semantic = ET.parse(args.official_config_dir / "nero.srdf").getroot()
        report["structural_evidence"] = {
            "robot_name": robot.get("name"),
            "root_link_retained": robot.find("link[@name='base_link']") is not None,
            "groups": [group.get("name") for group in semantic.findall("group")],
            "official_disabled_collision_pairs": len(source_semantic.findall("disable_collisions")),
            "composed_disabled_collision_pairs": len(semantic.findall("disable_collisions")),
            "mount_adjacency_pairs": [
                pair.attrib for pair in semantic.findall("disable_collisions")
                if "base_link" in {pair.get("link1"), pair.get("link2")}
                and {pair.get("link1"), pair.get("link2")} & {"left_arm_base", "right_arm_base"}
            ],
            "cross_arm_disabled_collision_pairs": [
                pair.attrib for pair in semantic.findall("disable_collisions")
                if {pair.get("link1").split("_", 1)[0], pair.get("link2").split("_", 1)[0]}
                == {"left", "right"}
            ],
            "collision_mesh_elements": len(robot.findall("link/collision/geometry/mesh")),
            "projected_joint_limits": len(config["robot_description_planning"]["joint_limits"]),
            "planning_pipelines": config["planning_pipelines"],
            "response_adapters": config["ompl"]["response_adapters"],
            "topic_options": config["planning_scene_monitor_options"],
            "trajectory_semantics": "geometric",
        }
        planner = nero.NeroMoveItPlanner(config, node_name="paos_nero_validator")
        try:
            report["computational_evidence"] = _evaluate(
                planner, robot, initial, scene_module, args.target_offset_rad,
            )
            report["environment"]["loaded_ros_libraries"] = sorted({
                line.split()[-1] for line in Path("/proc/self/maps").read_text().splitlines()
                if any(name in line for name in ("librmw_fastrtps", "libfastrtps", "librclcpp"))
            })
        finally:
            planner.close()
            report["moveit_shutdown_completed"] = True
        report["status"] = "completed" if report["computational_evidence"]["checks_passed"] else "failed"
        exit_code = 0 if report["status"] == "completed" else 1
    except Exception as error:
        report["status"] = "failed"
        report["exception"] = {"type": type(error).__name__, "message": str(error)}
        traceback.print_exc()
    finally:
        report["finished_at_utc"] = datetime.now(timezone.utc).isoformat()
        args.output.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(json.dumps({
        "status": report["status"], "output": str(args.output),
        "moveit_shutdown_completed": report["moveit_shutdown_completed"],
        "full_robot_collision_free": report.get("computational_evidence", {}).get("full_robot_collision_free"),
    }), flush=True)
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
