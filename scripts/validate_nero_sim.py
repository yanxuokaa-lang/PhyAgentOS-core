#!/usr/bin/env python3
"""Record native dual-NERO initialization and posture holding in Isaac Sim 5.1.

Run with the installed Isaac Python environment. The imported URDF joint state
and drive targets supply the initial posture. All subsequent samples come from
PhysX articulation/rigid-body feedback, compared with URDF FK at the same q.
"""

from __future__ import annotations

import argparse
import gc
import json
import sys
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import numpy as np
from scipy.spatial.transform import Rotation

ROOT = Path(__file__).resolve().parents[1]
ADAPTER = ROOT / "examples/forge-adapters/isaacsim_lab"
sys.path.insert(0, str(ADAPTER / "src"))

from isaacsim_lab.dual_nero_scene import (  # noqa: E402
    SIDES,
    _snapshot,
    assemble_scene,
    compare_preservation,
    forward_kinematics,
    load_config,
    prepare_output,
)
from isaacsim_lab.nero_articulation import NeroArticulationFeedback  # noqa: E402

CHECKED_LINKS = tuple(
    f"{side}_{suffix}"
    for side in SIDES for suffix in ("arm_base", "link7", "gripper_flange")
)


def _write_report(path: Path, report: dict[str, Any]) -> None:
    path.write_text(json.dumps(report, indent=2, ensure_ascii=False, allow_nan=False) + "\n",
                    encoding="utf-8")


def _sample_evidence(
    robot: ET.Element, config: dict[str, Any], joint_names: list[str],
    positions: Any, velocities: Any, world_poses: dict[str, np.ndarray],
) -> dict[str, Any]:
    """Compare supplied feedback with the same-state official URDF, offline."""
    if len(joint_names) != 18 or len(set(joint_names)) != 18 or set(joint_names) != set(config["initial_joints"]):
        raise ValueError("native articulation must expose all 18 configured NERO joints exactly once")
    q, qd = np.asarray(positions, dtype=float), np.asarray(velocities, dtype=float)
    if q.shape != (18,) or qd.shape != (18,) or not np.isfinite([q, qd]).all():
        raise ValueError("native joint feedback must contain 18 finite positions and velocities")
    measured_q = dict(zip(joint_names, q.tolist(), strict=True))
    fk = forward_kinematics(robot, measured_q)
    world_from_base = np.eye(4)
    world_from_base[:3, 3] = config["base_origin_m"]
    links = {}
    for name in CHECKED_LINKS:
        actual = np.asarray(world_poses[name], dtype=float)
        if actual.shape != (4, 4) or not np.isfinite(actual).all():
            raise ValueError(f"native world pose is missing or non-finite: {name}")
        expected = world_from_base @ fk[name]
        position_error = float(np.linalg.norm(actual[:3, 3] - expected[:3, 3]))
        rotation_error = float(Rotation.from_matrix(expected[:3, :3].T @ actual[:3, :3]).magnitude())
        links[name] = {
            "world_pose_column_vector": actual.tolist(),
            "urdf_world_pose_at_measured_q": expected.tolist(),
            "position_error_m": position_error,
            "rotation_error_rad": rotation_error,
        }
    return {
        "joint_positions": measured_q,
        "joint_velocities": dict(zip(joint_names, qd.tolist(), strict=True)),
        "joint_error_from_configured_initial": {
            name: measured_q[name] - config["initial_joints"][name] for name in joint_names
        },
        "links": links,
        "max_fk_position_error_m": max(item["position_error_m"] for item in links.values()),
        "max_fk_rotation_error_rad": max(item["rotation_error_rad"] for item in links.values()),
    }


def _record_native_hold(
    app: Any, config: dict[str, Any], output_dir: Path, hold_steps: int, report: dict[str, Any],
) -> None:
    """Keep native handles in this frame so none escape into app shutdown."""
    import omni.physx
    from isaacsim.core.api import World
    from isaacsim.core.prims import RigidPrim, SingleArticulation
    from isaacsim.core.simulation_manager import SimulationManager
    from pxr import Usd, UsdPhysics

    world = None
    _physics_subscription = None
    physics = {"steps": 0, "elapsed_s": 0.0}

    def physics_step(dt):
        physics["steps"] += 1
        physics["elapsed_s"] += float(dt)

    try:
        assembled = assemble_scene(app, config, output_dir)
        stage = assembled["stage"]
        preservation = compare_preservation(
            assembled["preservation_before"],
            _snapshot(stage, assembled["preservation_excluded_roots"]),
        )
        _write_report(output_dir / "preservation_report.json", preservation)
        report.update(
            scene_path=str(assembled["scene_path"]), preservation=preservation,
            link_prim_paths=assembled["link_prim_paths"], camera_specs=assembled["camera_specs"],
        )
        if not preservation["preserved"]:
            raise RuntimeError("native assembly changed the original nonrobot source scene")
        root = stage.GetPrimAtPath(config["robot_prim_path"])
        roots = [str(prim.GetPath()) for prim in Usd.PrimRange(root)
                 if prim.HasAPI(UsdPhysics.ArticulationRootAPI)]
        if len(roots) != 1:
            raise RuntimeError(f"expected one native 18-DOF articulation, found {roots}")
        link_paths = {name: assembled["link_prim_paths"][name] for name in CHECKED_LINKS}
        for name, path in link_paths.items():
            if not stage.GetPrimAtPath(path).HasAPI(UsdPhysics.RigidBodyAPI):
                raise RuntimeError(f"imported link has no native rigid-body feedback: {name}")
        physics_scenes = [str(prim.GetPath()) for prim in stage.Traverse() if prim.IsA(UsdPhysics.Scene)]
        if len(physics_scenes) > 1:
            raise RuntimeError(f"source physics scene is ambiguous: {physics_scenes}")
        _physics_subscription = omni.physx.get_physx_interface().subscribe_physics_step_events(physics_step)
        world = World(
            stage_units_in_meters=1.0, backend="numpy", set_defaults=False,
            physics_prim_path=physics_scenes[0] if physics_scenes else "/physicsScene",
        )
        robot = world.scene.add(SingleArticulation(
            prim_path=roots[0], name="dual_nero", reset_xform_properties=False,
        ))
        link_feedback = world.scene.add(RigidPrim(
            prim_paths_expr=list(link_paths.values()), name="nero_fk_feedback", reset_xform_properties=False,
        ))
        # Isaac 5.1 performs real warmup updates here. The PhysX subscription
        # counts these separately from the requested hold steps. World.reset
        # initializes the registered views and applies their default states
        # from the imported drive targets, which were authored at configured q.
        world.reset()
        if not robot.handles_initialized or not link_feedback.is_physics_handle_valid():
            raise RuntimeError("native articulation or link physics handles did not initialize")
        joint_names = list(robot.dof_names)
        if set(link_feedback.prim_paths) != set(link_paths.values()):
            raise RuntimeError("native rigid-body view does not cover the six requested links")
        feedback = NeroArticulationFeedback(
            robot, link_feedback, link_paths, output_dir / "dual_nero_tabletop.urdf",
        )
        report.update(
            articulation_root=roots[0], joint_names=joint_names,
            initialization_physics_steps=physics["steps"], physics_dt_s=float(world.get_physics_dt()),
            feedback_source=(
                "NeroArticulationFeedback over valid PhysX SingleArticulation and "
                "RigidPrim tensor views after World.step"
            ),
            initialization={
                "method": "assembled URDF FK and JointStateAPI, then World.reset from imported drive targets",
                "configured_joint_positions": config["initial_joints"],
                "script_set_joint_positions_calls": 0,
                "note": "World.reset includes physics warmup and SDK post-reset default-state application",
            },
        )
        urdf = ET.parse(output_dir / "dual_nero_tabletop.urdf").getroot()
        report["joint_units"] = {
            joint.attrib["name"]: "rad" if joint.attrib["type"] == "revolute" else "m"
            for joint in urdf.findall("joint") if joint.attrib["type"] != "fixed"
        }
        with (output_dir / "native_hold_samples.jsonl").open("w", encoding="utf-8") as samples:
            for step in range(hold_steps + 1):
                if not app.is_running():
                    raise RuntimeError("Isaac app stopped before the requested hold completed")
                if step:
                    previous = physics["steps"]
                    world.step(render=False)
                    if physics["steps"] <= previous:
                        raise RuntimeError("World.step produced no physical step feedback")
                    report["completed_hold_steps"] = step
                if not robot.handles_initialized or not link_feedback.is_physics_handle_valid():
                    raise RuntimeError("native feedback handles became invalid during hold")
                measured = feedback.snapshot()
                positions = {
                    name: measured["joint_positions"][name] for name in joint_names
                }
                velocities = {
                    name: measured["joint_velocities"][name] for name in joint_names
                }
                evidence = _sample_evidence(
                    urdf, config, joint_names,
                    [positions[name] for name in joint_names],
                    [velocities[name] for name in joint_names],
                    measured["world_poses_numpy"],
                )
                evidence.update(
                    hold_step=step, phase="initialized" if step == 0 else "hold",
                    timestamp_utc=datetime.now(timezone.utc).isoformat(),
                    physics_steps=physics["steps"], physics_elapsed_s=physics["elapsed_s"],
                    simulation_time_s=float(SimulationManager.get_simulation_time()),
                    simulation_manager_steps=int(SimulationManager.get_num_physics_steps()),
                )
                samples.write(json.dumps(evidence, allow_nan=False) + "\n")
                samples.flush()
                report["final_state"] = evidence
                if step == 0:
                    report["initial_state"] = evidence
                peak_joint_errors = report.setdefault("peak_abs_joint_error_from_configured_initial", {})
                for name, error in evidence["joint_error_from_configured_initial"].items():
                    peak_joint_errors[name] = max(peak_joint_errors.get(name, 0.0), abs(error))
                report["peak_fk_position_error_m"] = max(
                    report.get("peak_fk_position_error_m", 0.0), evidence["max_fk_position_error_m"],
                )
                report["peak_fk_rotation_error_rad"] = max(
                    report.get("peak_fk_rotation_error_rad", 0.0), evidence["max_fk_rotation_error_rad"],
                )
        report["status"] = "hold_recorded"
    except Exception as error:
        # Convert exceptions while this frame still owns native handles. Do
        # not retain a native traceback across app.close().
        report.update(status="failed", error=f"{type(error).__name__}: {error}")
    finally:
        report["physics_steps"] = physics["steps"]
        report["physics_elapsed_s"] = physics["elapsed_s"]
        if world is not None:
            world.pause()
            World.clear_instance()
        _physics_subscription = None


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, default=ADAPTER / "configs/labutopia-dual-nero.json")
    parser.add_argument("--asset-root", type=Path, help="external official open_nero checkout")
    parser.add_argument("--output-dir", type=Path, required=True, help="new output directory")
    parser.add_argument("--hold-steps", type=int, default=120)
    args = parser.parse_args(argv)
    if args.hold_steps <= 0:
        parser.error("--hold-steps must be positive")
    config = load_config(args.config, args.asset_root)
    output_dir = args.output_dir.resolve()
    compiled = prepare_output(config, output_dir)
    report = {
        "status": "starting", "requested_hold_steps": args.hold_steps,
        "completed_hold_steps": 0, "physics_steps": 0, "app_close": "not_started",
        "compiled": compiled, "evidence_boundary": "native deployment and posture feedback only",
        "frame_convention": "world Z-up, metres, column-vector transforms; joints rad or m",
    }
    report_path = output_dir / "native_hold_report.json"
    _write_report(report_path, report)
    app = None
    try:
        # Import only after CLI invocation, using the installed Isaac Python.
        from isaacsim import SimulationApp

        app = SimulationApp({"headless": True, "renderer": "RayTracedLighting", "fast_shutdown": False,
                             "disable_viewport_updates": True})
        _record_native_hold(app, config, output_dir, args.hold_steps, report)
    except Exception as error:
        report.update(status="failed", error=f"{type(error).__name__}: {error}")
    finally:
        if app is not None:
            report["app_close"] = "pending"
            _write_report(report_path, report)
            gc.collect()
            print("Closing Isaac app normally", flush=True)
            try:
                app.close()
                report["app_close"] = "returned"
            except Exception as error:
                report.update(status="failed", app_close="failed",
                              close_error=f"{type(error).__name__}: {error}")
        _write_report(report_path, report)
    print(json.dumps({"status": report["status"], "report": str(report_path),
                      "app_close": report["app_close"]}), flush=True)
    return 0 if report["status"] == "hold_recorded" and report["app_close"] == "returned" else 1


if __name__ == "__main__":
    raise SystemExit(main())
