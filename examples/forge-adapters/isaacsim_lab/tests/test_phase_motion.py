import sys
from copy import deepcopy
from pathlib import Path
from threading import Event
from types import SimpleNamespace

import numpy as np
import pytest
from scipy.spatial.transform import Rotation

from isaacsim_lab.phase_motion import (
    IsaacPhaseMotion,
    PhaseMotionError,
    acquire_direct_route_waypoints,
    acquire_failure_recovery_codes,
    acquire_failure_summary,
    acquire_min_reorient_radius,
    acquire_probe_terminal_seed_count,
    acquire_route_search_timeout,
    acquire_route_strategies,
    acquire_route_waypoints,
    acquire_staging_corridors,
    collision_hits,
    held_tool_pose,
    interpolate_pose,
    lula_base_pose_from_link_world,
    measured_acquire_extraction_waypoints,
    tool_feature_errors,
    pose_matrix,
    process_waypoints,
    smooth_joint_segment,
    source_motion_config,
    support_contact_allowed,
)


def test_lula_base_pose_uses_link_world_translation_and_scalar_first_quaternion():
    world_from_link = np.eye(4)
    world_from_link[:3, 3] = [-0.901, 0.36, 0.29]
    world_from_link[:3, :3] = Rotation.from_euler("z", np.pi / 2).as_matrix()
    position, orientation = lula_base_pose_from_link_world(world_from_link)
    assert np.allclose(position, [-0.901, 0.36, 0.29])
    # set_robot_base_pose consumes scalar-first quaternions; a 90 deg z turn is
    # [w, x, y, z] = [s, 0, 0, s], not the xyzw layout [0, 0, s, s].
    assert np.allclose(orientation, [np.sqrt(.5), 0., 0., np.sqrt(.5)])


def test_lula_base_pose_identity_matrix_keeps_identity_orientation():
    position, orientation = lula_base_pose_from_link_world(np.eye(4))
    assert np.allclose(position, [0., 0., 0.])
    assert np.allclose(orientation, [1., 0., 0., 0.])


@pytest.mark.parametrize("matrix", [
    np.ones((4, 4)),
    np.eye(3),
    np.array([[0., 0., 0., np.nan], [0., 0., 0., 0.], [0., 0., 0., 0.], [0., 0., 0., 1.]]),
])
def test_lula_base_pose_rejects_non_rigid_world_transform(matrix):
    with pytest.raises(PhaseMotionError) as error:
        lula_base_pose_from_link_world(matrix)
    assert error.value.code == "invalid_arm_base_pose"


def test_physx_object_hit_rejects_obstacle_after_ignored_robot():
    def query(_radius, _center, report, _any_hit):
        for path in ("/World/robot/hand", "/World/obstacle"):
            if not report(SimpleNamespace(collision=path)):
                break
    assert collision_hits(query, .1, [0, 0, 0], ignore=lambda path: path.startswith("/World/robot/")) == ["/World/obstacle"]


def test_physx_swallowed_callback_error_cannot_qualify_clear_route():
    def query(*args):
        try:
            args[-2](SimpleNamespace())
        except Exception:
            pass  # PhysX's C++ boundary logs and swallows Python errors.
    with pytest.raises(PhaseMotionError) as error:
        collision_hits(query, .1, [0, 0, 0], ignore=lambda _: False)
    assert error.value.code == "collision_query_failed"


@pytest.mark.parametrize("kind", ["sphere", "finger", "self"])
def test_collision_model_receipt_preserves_exact_queried_geometry(monkeypatch, kind):
    import json
    import sys
    import types

    model = IsaacPhaseMotion.__new__(IsaacPhaseMotion)
    model.config = config()
    model.robot = SimpleNamespace(prim_path="/robot")
    model.hand_from_tcp = np.eye(4)
    model.tcp = lambda _joints: pose_matrix([0., 0., 1.], [0., 0., 0., 1.])
    model.solver = SimpleNamespace(compute_forward_kinematics=lambda _link, _q: (np.array([0., 0., 1.]), np.eye(3)))
    model.spheres = [] if kind == "finger" else [
        {link: [{"center": [0., 0., 0.], "radius": .02}]}
        for link in (["panda_link1", "panda_link2", "panda_link5"] if kind == "self" else ["panda_hand"])]
    model.finger_boxes = lambda **_kw: [(np.array([-.01, -.02, -.03]), np.array([.01, .02, .03]))] if kind == "finger" else []
    carb = types.ModuleType("carb")
    carb.Float3 = carb.Float4 = lambda *args: tuple(args)
    monkeypatch.setitem(sys.modules, "carb", carb)
    physx = types.ModuleType("omni.physx")

    def overlap(*args):
        if kind != "self":
            args[-2](SimpleNamespace(collision="/table/mesh"))

    physx.get_physx_scene_query_interface = lambda: SimpleNamespace(overlap_box=overlap, overlap_sphere=overlap)
    monkeypatch.setitem(sys.modules, "omni.physx", physx)
    with pytest.raises(PhaseMotionError) as caught:
        model._collisions(np.zeros(7), "/source", False, False, np.eye(4))
    diagnostic = caught.value.diagnostics
    assert caught.value.code == ("self_collision" if kind == "self" else "route_collision")
    assert diagnostic["evidence_kind"] == "collision_model_overlap"
    assert diagnostic["checked_joints"] == [0.] * 7
    assert diagnostic["checked_tcp"][2][3] == 1.
    assert diagnostic["collision_margin_m"] == model.config["collision_margin_m"]
    assert json.loads(json.dumps(diagnostic)) == diagnostic
    if kind == "sphere":
        assert diagnostic["radius_m"] == pytest.approx(.023)
    elif kind == "finger":
        assert diagnostic["half_extents_m"] == pytest.approx([.013, .023, .033])
        assert diagnostic["finger_opening_mode"] == "full_travel_sweep"
    else:
        assert diagnostic["other_link"] == "panda_link5"


@pytest.mark.parametrize(
    "collision_path,support_contact,raises",
    [
        ("/World/table/surface/mesh", True, False),
        ("/World/table/surface/mesh", False, True),
        ("/World/tableware/surface/mesh", True, True),
    ],
)
def test_payload_support_contact_matches_only_configured_prim_subtree(
    monkeypatch, collision_path, support_contact, raises,
):
    import sys
    import types

    model = IsaacPhaseMotion.__new__(IsaacPhaseMotion)
    model.config = config()
    model.robot = SimpleNamespace(prim_path="/World/Franka")
    model.hand_from_tcp = np.eye(4)
    model.tcp = lambda _joints: pose_matrix([0., 0., 1.], [0., 0., 0., 1.])
    model.spheres = []
    model.finger_boxes = lambda **_kw: []
    model.payload_geometry = {
        "/World/source": [(np.array([-.01, -.01, -.01]), np.array([.01, .01, .01]))],
    }
    carb = types.ModuleType("carb")
    carb.Float3 = carb.Float4 = lambda *args: tuple(args)
    monkeypatch.setitem(sys.modules, "carb", carb)
    physx = types.ModuleType("omni.physx")

    def overlap(*args):
        args[-2](SimpleNamespace(collision=collision_path))

    physx.get_physx_scene_query_interface = lambda: SimpleNamespace(
        overlap_box=overlap,
        overlap_sphere=overlap,
    )
    monkeypatch.setitem(sys.modules, "omni.physx", physx)

    def check():
        model._collisions(
            np.zeros(7), "/World/source", True, True, np.eye(4),
            support_contact=support_contact,
        )
    if raises:
        with pytest.raises(PhaseMotionError) as caught:
            check()
        assert caught.value.code == "payload_collision"
    else:
        check()


def config():
    import json
    return json.loads((Path(__file__).parents[1] / "configs/labutopia-mixture-motion.json").read_text())


@pytest.mark.parametrize("source", ["/World/R05/Model", "/World/OperationArea/GlassRodHolder"])
def test_source_motion_config_preserves_unmatched_sources(source):
    original = {"lift_distance_m": .06}
    assert source_motion_config(original, source) is original
    original["source_lift_distances_m"] = {"/World/OperationArea/GlassRod": .12}
    assert source_motion_config(original, source) is original


def test_source_motion_config_copies_the_matched_descendant_override():
    original = {"lift_distance_m": .06, "source_lift_distances_m": {"/World/OperationArea/GlassRod": .12}}
    resolved = source_motion_config(original, "/World/OperationArea/GlassRod/Model/Cylinder")
    assert resolved is not original
    assert resolved["lift_distance_m"] == pytest.approx(.12)
    assert original["lift_distance_m"] == pytest.approx(.06)


def test_source_motion_config_selects_the_longest_prim_subtree():
    original = {"lift_distance_m": .06, "source_lift_distances_m": {
        "/World/OperationArea": .15, "/World/OperationArea/GlassRod/": .12}}
    assert source_motion_config(original, "/World/OperationArea/GlassRod/Model")["lift_distance_m"] == pytest.approx(.12)


def test_source_motion_config_never_reduces_the_default_lift():
    original = {"lift_distance_m": .2, "source_lift_distances_m": {"/World/OperationArea/GlassRod": .12}}
    assert source_motion_config(original, "/World/OperationArea/GlassRod")["lift_distance_m"] == pytest.approx(.2)


@pytest.mark.parametrize("value", [None, [], ".12", .12])
def test_source_motion_config_rejects_non_mapping_overrides(value):
    with pytest.raises(PhaseMotionError) as caught:
        source_motion_config({"lift_distance_m": .06, "source_lift_distances_m": value}, "/World/source")
    assert caught.value.code == "invalid_motion_configuration"


@pytest.mark.parametrize("value", [None, True, False, 0., -.1, ".12", np.nan, np.inf, -np.inf])
def test_source_motion_config_rejects_invalid_matched_lift(value):
    with pytest.raises(PhaseMotionError) as caught:
        source_motion_config({"lift_distance_m": .06, "source_lift_distances_m": {"/World/source": value}},
                             "/World/source/mesh")
    assert caught.value.code == "invalid_motion_configuration"


@pytest.mark.parametrize("strategy", ["direct", "staged"])
@pytest.mark.parametrize("source,distance", [("/World/OperationArea/GlassRod/Model/Cylinder", .12),
                                            ("/World/R05/Model", .06)])
def test_prepare_acquire_uses_only_the_matching_source_lift(strategy, source, distance):
    model, arguments = _pour_preparation_fixture()
    arguments.pop("held_invocation_ref")
    arguments["observation_model"] = {}
    arguments["manipulation_target"]["entity_prim_path"] = source
    model.config.update(lift_distance_m=.06, source_lift_distances_m={"/World/OperationArea/GlassRod": .12},
                        acquire_route_strategies=[strategy], acquire_route_selection="first_feasible",
                        acquire_transport_orientation_candidates_xyzw=[[0., 0., 0., 1.]])
    qualified = []
    actual_qualify = model.qualify

    def qualify(waypoints, *args, **kwargs):
        qualified.append(waypoints)
        return actual_qualify(waypoints, *args, **kwargs)

    model.qualify = qualify
    route, _ = model.prepare(arguments)
    grasp = next(pose for pose, _, stage in qualified[0] if stage == "grasp")
    lifted = next(pose for pose, _, stage in qualified[0] if stage == "lift")
    assert lifted[2, 3] - grasp[2, 3] == pytest.approx(distance)
    assert route["acquire_route_strategy"] == strategy
    assert model.config["lift_distance_m"] == pytest.approx(.06)


def test_prepare_place_uses_the_source_lift_for_transport_and_retreat():
    model, arguments = _pour_preparation_fixture()
    arguments["operation"] = "place"
    arguments["manipulation_target"]["entity_prim_path"] = "/World/OperationArea/GlassRod/Model/Cylinder"
    model.config.update(lift_distance_m=.06, source_lift_distances_m={"/World/OperationArea/GlassRod": .12})
    qualified = []
    actual_qualify = model.qualify

    def qualify(waypoints, *args, **kwargs):
        qualified.append(waypoints)
        return actual_qualify(waypoints, *args, **kwargs)

    model.qualify = qualify
    route, _ = model.prepare(arguments)
    points = {stage: pose for pose, _, stage in qualified[0]}
    assert points["transport"][2, 3] - points["lower"][2, 3] == pytest.approx(.12)
    assert points["retreat"] == pytest.approx(points["transport"])
    assert route["operation"] == "place"
    assert model.config["lift_distance_m"] == pytest.approx(.06)


def test_place_drift_replanning_keeps_the_source_lift_and_qualification_failure(monkeypatch):
    model, arguments, commands, _ = _pour_correction_execution_fixture(monkeypatch)
    route = arguments["phase_route"]
    arguments["operation"] = route["operation"] = "place"
    model.config.update(lift_distance_m=.06, source_lift_distances_m={route["source_path"]: .12})
    model._test_positions_ref[7:] = [.018, .019]
    nominal = np.asarray(route["tcp_from_object"])
    shifted = pose_matrix([.012, 0., 0.], [0., 0., 0., 1.]) @ nominal
    route["start_object_pose"] = route["original_return_pose"]
    model.body_pose = lambda _source: model.tcp() @ (shifted if model.world.steps else nominal)
    point = route["steps"][0]
    route["steps"] = [dict(point, stage="transport", joints=[0., 0., .12, 0., 0., 0., 0.]),
                      dict(point, stage="lower", joints=np.zeros(7).tolist(), allow_contact=True)]
    qualified = []

    def qualify(waypoints, *_args, **_kwargs):
        qualified.append(waypoints)
        raise PhaseMotionError("payload_collision", "measured descent intersects the support")

    model.qualify = qualify
    result = model.execute(arguments, Event())
    assert len(qualified) == 1
    points = {stage: pose for pose, _, stage in qualified[0]}
    assert set(points) == {"lower", "release", "retreat"}
    assert points["retreat"][2, 3] - points["lower"][2, 3] == pytest.approx(.12)
    assert result["failure_code"] == "payload_collision"
    assert result["possession_state"] == "holding"
    assert all(command[7] < .035 for command in commands)
    assert model.config["lift_distance_m"] == pytest.approx(.06)


def test_tool_tip_target_accounts_for_rotated_grasp_offset():
    relation = pose_matrix([.03, .02, -.1], Rotation.from_euler("z", .6).as_quat())
    tip = np.array([0., 0., -.15])
    wanted = np.array([.2, -.1, .9])
    rotation = Rotation.from_euler("y", .8).as_matrix()
    tcp = held_tool_pose(relation, tip, wanted, rotation)
    object_pose = tcp @ relation
    assert object_pose[:3, 3] + object_pose[:3, :3] @ tip == pytest.approx(wanted)
    assert object_pose[:3, :3] == pytest.approx(rotation)


@pytest.mark.parametrize("direction,sign", [("ccw", 1), ("cw", -1)])
@pytest.mark.parametrize("radius,depth,turns,duration", [
    (.009, .04, 2., 4.),
    (.018, .04, 2., 4.),
    (.009, .055, 2., 4.),
    (.009, .04, 1., 4.),
    (.009, .04, 2., 7.),
    (.025, .06, 2., 4.),
])
def test_absolute_stir_circle_does_not_accumulate_positions(direction, sign, radius, depth, turns, duration):
    body = pose_matrix([.1, -.1, 1.], [0., 0., 0., 1.])
    tcp = pose_matrix([.1, -.1, 1.1], [0., 0., 0., 1.])
    relation = np.linalg.inv(tcp) @ body
    tip = np.array([0., 0., -.1])
    target = {"process_frame": {"origin_m": [.3, .05, .88], "axis": [0., 0., 1.]},
              "tool_frame": {"tip_offset_m": tip.tolist(), "tip_axis_local": [0., 0., -1.]}}
    before = deepcopy(target)
    points = process_waypoints("stir", {"radius_m": radius, "depth_m": depth, "turns": turns, "duration_s": duration, "direction": direction},
                               tcp, body, relation, target, config())
    actual = []
    for pose, _, stage in points:
        if stage == "process":
            placed = pose @ relation
            actual.append(placed[:3, 3] + placed[:3, :3] @ tip)
    actual = np.array(actual)
    assert np.linalg.norm(actual[:, :2] - [.3, .05], axis=1) == pytest.approx(np.full(len(actual), radius))
    assert actual[:, 2] == pytest.approx(np.full(len(actual), .88 - depth))
    assert target == before
    assert points[-1][2] == "exit"
    offsets = actual[:, :2] - [.3, .05]
    angles = np.unwrap(np.r_[np.pi / 2, np.arctan2(offsets[:, 1], offsets[:, 0])])
    assert angles[-1] - angles[0] == pytest.approx(sign * 2 * np.pi * (turns + config()["stir_entry_reserve_turns"]))
    assert sum(seconds for _, seconds, stage in points if stage == "process") == pytest.approx(
        duration * (turns + config()["stir_entry_reserve_turns"]) / turns)


@pytest.mark.parametrize("tilt,hold", [(.65, .6), (1.2, .6), (.65, 1.8), (1.5, .6)])
def test_pour_parameters_control_measured_body_tilt_and_hold(tilt, hold):
    body = pose_matrix([.1, -.1, 1.], Rotation.from_euler("z", .3).as_quat())
    tcp = pose_matrix([.13, -.08, 1.1], Rotation.from_euler("xy", [.2, -.1]).as_quat())
    relation = np.linalg.inv(tcp) @ body
    tip = np.array([.02, 0., .15])
    target = {"process_frame": {"origin_m": [.3, .05, .88], "axis": [0., 0., 1.]},
              "tool_frame": {"tip_offset_m": tip.tolist()}}
    points = process_waypoints("pour", {"tilt_rad": tilt, "hold_s": hold},
                               tcp, body, relation, target, config())
    process = [(pose @ relation, seconds) for pose, seconds, stage in points if stage == "process"]
    assert len(process) == 1
    placed, seconds = process[0]
    assert placed[:3, 3] + placed[:3, :3] @ tip == pytest.approx(
        [.3, .05, .88 + config()["pour_lip_clearance_m"]])
    upright = points[-1][0] @ relation
    assert Rotation.from_matrix(placed[:3, :3] @ upright[:3, :3].T).magnitude() == pytest.approx(tilt)
    assert seconds == pytest.approx(hold + config()["settle_s"])
    assert upright[:3, 2] == pytest.approx([0., 0., 1.])


def test_task_conditioned_pour_direction_controls_tilt_toward_destination():
    direction = np.asarray([.6, .8, 0.])
    body = np.eye(4)
    tcp = np.eye(4)
    relation = np.eye(4)
    target = {
        "process_frame": {"origin_m": [.3, .05, .88], "axis": [0., 0., 1.],
                          "pour_direction": direction.tolist()},
        "tool_frame": {"tip_offset_m": [.02, 0., .15]},
    }
    points = process_waypoints(
        "pour", {"tilt_rad": .87, "hold_s": .6}, tcp, body, relation, target, config(),
    )
    approach = points[0][0] @ relation
    tip = np.asarray(target["tool_frame"]["tip_offset_m"])
    process = next(pose @ relation for pose, _, stage in points if stage == "process")
    expected_approach = (np.asarray([.3, .05, .88]) + np.asarray([0., 0., 1.])
                         * config()["process_clearance_m"] - direction * config()["process_clearance_m"])
    assert approach[:3, 3] + approach[:3, :3] @ tip == pytest.approx(expected_approach)
    assert float(np.dot(process[:3, 2], direction)) == pytest.approx(np.sin(.87))


@pytest.mark.parametrize("directed", [False, True])
def test_pour_upright_exit_retraces_ingress_after_tip_pivot(directed):
    target = {"process_frame": {"origin_m": [.2, 0., .8], "axis": [0., 0., 1.]},
              "tool_frame": {"tip_offset_m": [.01, 0., .08]}}
    if directed:
        target["process_frame"]["pour_direction"] = [.6, .8, 0.]
    points = process_waypoints("pour", {"tilt_rad": 1., "hold_s": .2},
                               np.eye(4), np.eye(4), np.eye(4), target, config())
    assert points[-1][0] == pytest.approx(points[0][0])
    assert [stage for _, _, stage in points] == ["transport"] * 3 + ["process"] + ["exit"] * 3
    assert points[-2][0] == pytest.approx(points[1][0])
    assert points[-3][0] == pytest.approx(points[2][0])
    assert points[-2][0][:3, :3] == pytest.approx(points[0][0][:3, :3])


def _pour_preparation_fixture():
    # Real prepare/waypoint/qualify code with a reversible Cartesian test arm.
    model, arguments = _grasp_approach_probe_fixture()
    model.config = config()
    model.profile = SimpleNamespace(alignment_tolerance_m=.05)
    model.dt = .01
    initial = np.array([0., 0., .8, 0., 0., 0., 0.])
    model.joints = lambda: initial.copy()

    def tcp(joints=None):
        joints = initial if joints is None else joints
        return pose_matrix(joints[:3], Rotation.from_rotvec(joints[3:6]).as_quat())

    def inverse(_frame, position, quaternion, **_kwargs):
        rotation = Rotation.from_quat(np.roll(quaternion, -1)).as_rotvec()
        return np.r_[position, rotation, 0.], True

    model.tcp = tcp
    model.body_pose = lambda _path: tcp()
    model.solver.compute_inverse_kinematics = inverse
    target = arguments["manipulation_target"]
    target["destination_prim_path"] = "/World/beaker"
    target["process_frame"] = {"origin_m": [.2, 0., .8], "axis": [0., 0., 1.],
                               "pour_direction": [1., 0., 0.]}
    target["tool_frame"] = {"tip_offset_m": [.01, 0., .08]}
    arguments.update(operation="pour", held_invocation_ref="held://current",
                     phase_route={"original_return_pose": tcp().tolist()},
                     parameters={"tilt_rad": 1., "hold_s": .2})
    return model, arguments


def test_pour_centered_candidates_keep_priority_and_existing_ranking():
    model, arguments = _pour_preparation_fixture()
    before = deepcopy(arguments)
    actual_qualify, checked = model.qualify, []

    def qualify(points, *args, **kwargs):
        checked.append(points)
        return actual_qualify(points, *args, **kwargs)

    model.qualify = qualify
    route, _ = model.prepare(arguments)
    assert len(checked) == 24
    assert route["pour_yaw_rad"] == 0.
    assert route["pour_lip_clearance_m"] == pytest.approx(.048)
    assert route["pour_lip_offset_m"] == [0., 0., 0.]
    assert route["pour_retreat_strategy"] == "same_side_ingress"
    assert {point["stage"] for point in route["steps"]} == {"transport", "process", "exit"}
    assert arguments == before


def test_pour_lateral_fallback_stays_inside_3d_budget_and_only_translates_process():
    model, arguments = _pour_preparation_fixture()
    target = arguments["manipulation_target"]
    target["process_frame"].update(axis=[0., .6, .8], pour_direction=[1., 0., 0.])
    before = deepcopy(arguments)
    actual_qualify, checked = model.qualify, []

    def qualify(points, *args, **kwargs):
        checked.append(points)
        # A receiving-vessel obstacle blocks centered routes and two lateral
        # sides. The third must still pass actual full-route qualification.
        if len(checked) <= 26:
            raise PhaseMotionError("payload_collision", "process: receiving vessel")
        return actual_qualify(points, *args, **kwargs)

    model.qualify = qualify
    route, _ = model.prepare(arguments)
    assert len(checked) == 27  # All24 centered, then exactly three offsets.
    axis = np.array(target["process_frame"]["axis"])
    center = np.array(target["process_frame"]["origin_m"])
    tip = np.array(target["tool_frame"]["tip_offset_m"])
    budget = model.profile.alignment_tolerance_m - model.config["position_tolerance_m"]
    offsets = []
    for points in checked[24:]:
        for (base, hold, stage), (pose, moved_hold, moved_stage) in zip(checked[0], points, strict=True):
            assert (hold, stage) == (moved_hold, moved_stage)
            assert pose[:3, :3] == pytest.approx(base[:3, :3])
            if stage != "process":
                assert pose == pytest.approx(base)
            else:
                offset = pose[:3, 3] - base[:3, 3]
                offsets.append(offset)
                assert np.dot(offset, axis) == pytest.approx(0., abs=1e-12)
                assert np.linalg.norm(pose[:3, 3] + pose[:3, :3] @ tip - center) == pytest.approx(budget)
    assert np.linalg.norm(offsets[0]) == pytest.approx(np.sqrt(budget ** 2 - .04 ** 2))
    assert np.dot(offsets[0], offsets[1]) == pytest.approx(0., abs=1e-12)
    assert offsets[2] == pytest.approx(-offsets[1])
    assert route["pour_lip_offset_m"] == pytest.approx(offsets[-1])
    assert route["target"]["process_frame"]["origin_m"] == target["process_frame"]["origin_m"]
    assert {point["stage"] for point in route["steps"]} == {"transport", "process", "exit"}
    assert arguments == before  # No shifted target or caller-state mutation.


@pytest.mark.parametrize("failure", ["route_collision", "ik_discontinuity"])
def test_pour_every_candidate_still_rejects_exit_failure_and_keeps_offsets(monkeypatch, failure):
    model, arguments = _pour_preparation_fixture()
    actual_qualify = model.qualify
    actual_inverse = model.solver.compute_inverse_kinematics
    state = {"stage": None, "attempts": 0, "process_passes": 0}

    def qualify(points, *args, **kwargs):
        state["attempts"] += 1

        def progress(stage, status, **_details):
            state["stage"] = stage
            if stage == "process" and status == "completed":
                state["process_passes"] += 1

        return actual_qualify(points, *args, progress=progress, **kwargs)

    def collision(*_args, **_kwargs):
        if failure == "route_collision" and state["stage"] == "exit":
            raise PhaseMotionError("route_collision", "exit: receiver obstacle")

    def inverse(*args, **kwargs):
        goal, ok = actual_inverse(*args, **kwargs)
        if failure == "ik_discontinuity" and state["stage"] == "exit":
            goal[-1] = kwargs["warm_start"][-1] + .8
        return goal, ok

    model.qualify = qualify
    model._collisions = collision
    model.solver.compute_inverse_kinematics = inverse
    if failure == "ik_discontinuity":
        from isaacsim_lab.phase_motion import local_inverse_kinematics

        def local(forward, target, seed, *args):
            if state["stage"] == "exit":
                return seed.copy(), False
            return local_inverse_kinematics(forward, target, seed, *args)

        monkeypatch.setattr("isaacsim_lab.phase_motion.local_inverse_kinematics",
                            local)
    with pytest.raises(PhaseMotionError) as caught:
        model.prepare(arguments)
    assert caught.value.code == "pour_route_unavailable"
    assert state["attempts"] == state["process_passes"] == 60
    lines = str(caught.value).splitlines()
    assert len(lines) == 60
    assert all("offset_m=" in line and "exit" in line for line in lines)
    assert "offset_m=[0.0, 0.0, 0.0]" in lines[0]
    assert "offset_m=[0.0, 0.0, 0.0]" not in lines[-1]
    assert ("receiver obstacle" if failure == "route_collision" else "no solution in exit") in lines[-1]


@pytest.mark.parametrize("no_budget", [False, True])
def test_pour_skips_lateral_when_projection_or_budget_is_zero(no_budget):
    model, arguments = _pour_preparation_fixture()
    arguments["manipulation_target"]["tool_frame"]["tip_offset_m"] = [0., 0., 0.]
    if no_budget:
        model.profile.alignment_tolerance_m = .042
        model.config["pour_lip_clearance_m"] = .042 - model.config["position_tolerance_m"]
    attempts = []

    def blocked(points, *_args, **_kwargs):
        attempts.append(points)
        raise PhaseMotionError("route_collision", "process: receiver")

    model.qualify = blocked
    with pytest.raises(PhaseMotionError) as caught:
        model.prepare(arguments)
    assert caught.value.code == "pour_route_unavailable"
    assert len(attempts) == (12 if no_budget else 24)


@pytest.mark.parametrize("operation,parameters,code", [
    ("pour", {"tilt_rad": 1.51, "hold_s": .6}, "tilt_limit_exceeded"),
    ("stir", {"radius_m": .026, "depth_m": .04, "turns": 2., "duration_s": 4., "direction": "ccw"},
     "stir_geometry_limit_exceeded"),
    ("stir", {"radius_m": .009, "depth_m": .061, "turns": 2., "duration_s": 4., "direction": "cw"},
     "stir_geometry_limit_exceeded"),
])
def test_process_parameters_exceeding_deployment_bounds_are_rejected(operation, parameters, code):
    target = {"process_frame": {"origin_m": [.3, .05, .88], "axis": [0., 0., 1.]},
              "tool_frame": {"tip_offset_m": [0., 0., -.1], "tip_axis_local": [0., 0., -1.]}}
    with pytest.raises(PhaseMotionError) as error:
        process_waypoints(operation, parameters, np.eye(4), np.eye(4), np.eye(4), target, config())
    assert error.value.code == code


def test_grasp_aperture_uses_composed_finger_limits_and_rejects_oversized_candidate():
    from isaacsim_lab.phase_motion import IsaacPhaseMotion

    model = IsaacPhaseMotion.__new__(IsaacPhaseMotion)
    model.finger_geometry = [
        (1, None, None, None, 0, (0.0, 0.04)),
        (2, None, None, None, 0, (0.0, 0.04)),
    ]

    assert model.maximum_gripper_opening_m == pytest.approx(0.08)
    assert model.validate_grasp_aperture({
        "grasp_geometry": {"width_m": 0.077},
    }) == {
        "required_width_m": pytest.approx(0.077),
        "maximum_opening_m": pytest.approx(0.08),
    }
    with pytest.raises(PhaseMotionError, match="composed Franka limit") as captured:
        model.validate_grasp_aperture({"grasp_geometry": {"width_m": 0.1}})
    assert captured.value.code == "gripper_aperture_exceeded"


# minimum_joint_travel qualifies every staged variant: 3 clearances x
# (1 configured transport orientation + carry-as-grasped appended last).
# selected_index pins the configured-transport route for the geometry checks.
@pytest.mark.parametrize("policy,attempt_count,chosen,selected_index",
                         [(None, 6, .12, 2), ("first_feasible", 2, .08, 1)])
@pytest.mark.parametrize("timing", ["waypoint", "stage_continuous"])
def test_acquire_preparation_searches_clearances_and_selects_admissible_route(policy, attempt_count, chosen, selected_index, timing):
    model = object.__new__(IsaacPhaseMotion)
    model.config = {
        "approach_distance_m": .12,
        "acquire_transit_clearance_candidates_m": [.04, .08, .12],
        "acquire_transport_orientation_candidates_xyzw": [[1., 0., 0., 0.]],
        "acquire_axial_symmetry_angles_rad": [0., np.pi / 2],
        "acquire_carry_as_grasped_fallback": True,
        "lift_distance_m": .10,
        "settle_s": .6,
    }
    if policy is not None:
        model.config["acquire_route_selection"] = policy
    model.config["acquire_timing"] = timing
    model.scene = {"physics_evidence_ref": "artifact://labutopia/scene-physics/actual.json"}
    timed = []
    def retime(route):
        assert route["operation"] == "acquire"
        assert "tcp_from_object" in route and "original_return_pose" in route
        timed.append(route)
        route["execution_steps"] = list(route["steps"])
    model._time_acquire_route = retime
    model.validate_grasp_aperture = lambda _target: None
    current = np.eye(4)
    current[:3, 3] = [-.45, 0., 1.0]
    body = np.eye(4)
    body[:3, 3] = [-.27, -.36, .82]
    model.tcp = lambda: current.copy()
    model.observed_pose = lambda _source: body.copy()
    model.bind_observed_model = lambda *_args: (body.copy(), np.eye(4))
    model.body_pose = lambda _path: np.eye(4)
    artifacts = []
    model._artifact = lambda kind, data: artifacts.append((kind, data)) or "artifact://readiness/test.json"
    captured = []

    def qualify(waypoints, *_args, **_kwargs):
        captured.append(waypoints)
        clearance = waypoints[1][0][2, 3] - 1.0
        if clearance == pytest.approx(.04):
            raise PhaseMotionError("route_collision", "low route intersects scene geometry")
        travel = .4 if clearance == pytest.approx(.08) else .2
        return {"start_joints": [0.] * 7,
                "steps": [{"joints": [travel] + [0.] * 6, "stage": "lift"}]}

    model.qualify = qualify
    target = {
        "world_from_control": {
            "translation_m": [0., 0., 0.],
            "orientation_xyzw": [0., 0., 0., 1.],
        },
        "entity_prim_path": "/World/R03/Model",
        "destination_prim_path": "/World/BEAKER/Model",
        "object_pose": {
            "position_m": [-.27, -.36, .82],
            "orientation_xyzw": [0., 0., 0., 1.],
        },
        "grasp_frame": {
            "position_m": [-.27, -.36, .86],
            "orientation_xyzw": [0., 0., 0., 1.],
        },
        "approach_direction": {"vector": [0., -1., 0.]},
        "destination_pose": {
            "position_m": [-.08, 0., .8],
            "orientation_xyzw": [0., 0., 0., 1.],
        },
        "return_pose": {
            "position_m": [-.27, -.36, .82],
            "orientation_xyzw": [0., 0., 0., 1.],
        },
    }
    arguments = {
        "manipulation_target": target,
        "observation_model": {},
        "scene_revision": "scene",
    }

    route, _evidence = model.prepare(arguments)

    assert len(captured) == attempt_count
    selected = captured[selected_index]
    stages = [stage for _pose, _hold, stage in selected]
    assert stages[:6] == [
        "open", "transit_raise", "transit_orient", "transit_cross", "staging_reorient", "approach",
    ]
    raised, transport_ready, transported, staged, pre = [selected[index][0] for index in (1, 2, 3, 4, 5)]
    assert raised[:2, 3] == pytest.approx(current[:2, 3])
    assert transport_ready[:3, 3] == pytest.approx(raised[:3, 3])
    assert Rotation.from_matrix(transport_ready[:3, :3]).as_quat() == pytest.approx([1., 0., 0., 0.])
    assert transported[:2, 3] == pytest.approx(pre[:2, 3])
    assert transported[:3, :3] == pytest.approx(transport_ready[:3, :3])
    assert staged[:2, 3] == pytest.approx(pre[:2, 3])
    assert staged[:3, :3] == pytest.approx(pre[:3, :3])
    assert raised[2, 3] == pytest.approx(1.0 + chosen)
    assert staged[2, 3] == pytest.approx(1.0 + chosen)
    assert pre[:3, 3] == pytest.approx([-.27, -.24, .86])
    assert route["operation"] == "acquire"
    assert route["acquire_transit_clearance_m"] == pytest.approx(chosen)
    assert route["acquire_approach_distance_m"] == pytest.approx(.12)
    assert route["acquire_staging_backoff_m"] == pytest.approx(0.)
    assert route["acquire_staging_tangential_offset_m"] == pytest.approx(0.)
    assert [value for kind, value in artifacts if kind == "acquire-search"][0]["status"] == "started"
    attempts = [value for kind, value in artifacts if kind == "acquire-search" and value.get("stage") == "route"]
    assert attempts[1]["failure_code"] == "route_collision"
    assert attempts[-1]["status"] == "available"
    assert all(item["world_change_started"] is False for item in attempts)
    assert route["acquire_route_selection"] == (policy or "minimum_joint_travel")
    assert len(timed) == (1 if timing == "stage_continuous" else 0)
    readiness = [value for kind, value in artifacts if kind == "readiness"][-1]
    assert readiness["route"]["physics_evidence_ref"] == model.scene["physics_evidence_ref"]
    assert ("execution_steps" in readiness["route"]) == (timing == "stage_continuous")


@pytest.mark.parametrize("value", [None, "fast", False, 1, []])
def test_acquire_route_selection_rejects_invalid_policy(value):
    from isaacsim_lab.phase_motion import acquire_route_selection

    with pytest.raises(PhaseMotionError, match="route selection"):
        acquire_route_selection({"acquire_route_selection": value})


@pytest.mark.parametrize("value", [0., -1., float("nan"), float("inf"), True, "600"])
def test_acquire_route_search_timeout_rejects_invalid_configuration(value):
    with pytest.raises(PhaseMotionError) as captured:
        acquire_route_search_timeout({"acquire_route_search_timeout_s": value})
    assert captured.value.code == "invalid_motion_configuration"


def test_acquire_route_search_timeout_stops_before_transport_timeout(monkeypatch):
    import isaacsim_lab.phase_motion as phase_motion_module

    model = object.__new__(IsaacPhaseMotion)
    model.config = {
        "approach_distance_m": .12,
        "acquire_route_search_timeout_s": 1.,
        "acquire_route_strategies": ["direct", "staged"],
        "acquire_route_selection": "first_feasible",
        "acquire_transit_clearance_candidates_m": [.04, .08],
        "acquire_transport_orientation_candidates_xyzw": [[1., 0., 0., 0.]],
        "acquire_axial_symmetry_angles_rad": [0.],
        "acquire_carry_as_grasped_fallback": True,
        "lift_distance_m": .10,
        "settle_s": .6,
    }
    model.validate_grasp_aperture = lambda _target: None
    model.tcp = lambda: np.eye(4)
    model.observed_pose = lambda _source: np.eye(4)
    model.bind_observed_model = lambda *_args: (np.eye(4), np.eye(4))
    model.body_pose = lambda _path: np.eye(4)
    artifacts = []
    model._artifact = lambda kind, value: artifacts.append((kind, value)) or f"artifact://{kind}/{len(artifacts)}"
    clock = [10.]
    monkeypatch.setattr(phase_motion_module.time, "monotonic", lambda: clock[0])
    attempts = []

    def qualify(_waypoints, *_args, progress, **_kwargs):
        attempts.append("started")
        clock[0] = 11.1
        progress("approach", "started")
        raise AssertionError("timeout must interrupt the active route qualification")

    model.qualify = qualify
    target = {
        "world_from_control": {"translation_m": [0., 0., 0.], "orientation_xyzw": [0., 0., 0., 1.]},
        "entity_prim_path": "/World/source/Model",
        "destination_prim_path": "/World/destination/Model",
        "object_pose": {"position_m": [0., 0., 0.], "orientation_xyzw": [0., 0., 0., 1.]},
        "grasp_frame": {"position_m": [0., 0., .2], "orientation_xyzw": [0., 0., 0., 1.]},
        "approach_direction": {"vector": [0., -1., 0.]},
        "destination_pose": {"position_m": [.2, 0., 0.], "orientation_xyzw": [0., 0., 0., 1.]},
        "return_pose": {"position_m": [0., 0., 0.], "orientation_xyzw": [0., 0., 0., 1.]},
    }

    with pytest.raises(PhaseMotionError) as captured:
        model.prepare({"manipulation_target": target, "observation_model": {}, "scene_revision": "scene"})

    assert captured.value.code == "route_search_timeout"
    assert attempts == ["started"]
    assert captured.value.diagnostics == {
        "search_ref": "artifact://acquire-search/2",
        "attempted_count": 1,
        "pruned_count": 0,
        # direct: 1 corridor; staged: 2 clearances x (1 transport + carry-as-grasped).
        "variant_count": 5,
        "failed_prefix_count": 0,
        "last_stage": "approach",
        "failure_counts": {},
        "elapsed_s": pytest.approx(1.1),
        "timeout_s": 1.,
        "timeout_evidence_ref": "artifact://acquire-search/4",
    }
    timeout = artifacts[-1][1]
    assert timeout["status"] == "unavailable"
    assert timeout["failure_code"] == "route_search_timeout"
    assert timeout["motion_authorized"] is False
    assert timeout["world_change_started"] is False


def acquire_prefix_pruning_fixture(**config_overrides):
    model = object.__new__(IsaacPhaseMotion)
    model.config = {
        "approach_distance_m": .12,
        "acquire_route_search_timeout_s": 30.,
        "acquire_route_strategies": ["staged"],
        "acquire_route_selection": "first_feasible",
        "acquire_staging_corridor_candidates": [
            {"approach_distance_m": .12, "staging_backoff_m": 0., "tangential_offset_m": 0.},
            {"approach_distance_m": .18, "staging_backoff_m": .08, "tangential_offset_m": .06},
        ],
        "acquire_transit_clearance_candidates_m": [.04],
        "acquire_transport_orientation_candidates_xyzw": [[1., 0., 0., 0.]],
        "acquire_axial_symmetry_angles_rad": [0.],
        "lift_distance_m": .10,
        "settle_s": .6,
        **config_overrides,
    }
    model.validate_grasp_aperture = lambda _target: None
    current = pose_matrix([-.4, 0., 1.], [0., 0., 0., 1.])
    body = pose_matrix([0., 0., .8], [0., 0., 0., 1.])
    model.tcp = lambda: current.copy()
    model.observed_pose = lambda _source: body.copy()
    model.bind_observed_model = lambda *_args: (body.copy(), np.eye(4))
    model.body_pose = lambda _path: np.eye(4)
    artifacts = []
    model._artifact = lambda kind, value: artifacts.append((kind, value)) or f"artifact://{kind}/{len(artifacts)}"
    target = {
        "candidate_ref": "candidate://capture/r05-178",
        "world_from_control": {"translation_m": [0., 0., 0.], "orientation_xyzw": [0., 0., 0., 1.]},
        "entity_prim_path": "/World/source/Model",
        "destination_prim_path": "/World/destination/Model",
        "object_pose": {"position_m": [0., 0., .8], "orientation_xyzw": [0., 0., 0., 1.]},
        "grasp_frame": {"position_m": [0., 0., .9], "orientation_xyzw": [0., 0., 0., 1.]},
        "approach_direction": {"vector": [0., -1., 0.]},
        "destination_pose": {"position_m": [.2, 0., .8], "orientation_xyzw": [0., 0., 0., 1.]},
        "return_pose": {"position_m": [0., 0., .8], "orientation_xyzw": [0., 0., 0., 1.]},
    }
    arguments = {
        "manipulation_target": target,
        "observation_model": {},
        "scene_revision": "scene-prefix-pruning",
    }
    return model, arguments, artifacts


def test_acquire_preparation_prunes_identical_failed_prefix_without_motion():
    model, arguments, artifacts = acquire_prefix_pruning_fixture(
        acquire_carry_as_grasped_fallback=True,
    )
    qualified = []

    def reject(_waypoints, *_args, progress, **_kwargs):
        qualified.append("transit_orient")
        progress("transit_orient", "started")
        raise PhaseMotionError("self_collision", "transit_orient: repeated collision")

    model.qualify = reject
    with pytest.raises(PhaseMotionError) as captured:
        model.prepare(arguments)

    assert captured.value.code == "self_collision"
    # Both transport orientations are qualified once (the configured x-180
    # quaternion and the carry-as-grasped grasp orientation); their repeated
    # corridor prefixes are pruned without motion.
    assert qualified == ["transit_orient", "transit_orient"]
    assert captured.value.diagnostics["attempted_count"] == 2
    assert captured.value.diagnostics["pruned_count"] == 2
    pruned = [value for kind, value in artifacts if kind == "acquire-search" and value.get("status") == "pruned"]
    assert len(pruned) == 2
    assert pruned[0]["stage"] == "transit_orient"
    assert pruned[0]["source_failure_code"] == "self_collision"
    assert pruned[0]["source_attempt_ordinal"] == 1
    assert pruned[0]["motion_authorized"] is False
    assert pruned[0]["world_change_started"] is False


def test_acquire_preparation_does_not_prune_route_diverging_before_failed_stage():
    model, arguments, artifacts = acquire_prefix_pruning_fixture(
        acquire_carry_as_grasped_fallback=True,
        acquire_staging_corridor_candidates=[
            {"approach_distance_m": .12, "staging_backoff_m": 0., "tangential_offset_m": 0.},
        ],
        acquire_transit_clearance_candidates_m=[.04, .08],
    )
    raised_heights = []

    def reject(waypoints, *_args, progress, **_kwargs):
        raised_heights.append(float(waypoints[1][0][2, 3]))
        progress("transit_orient", "started")
        raise PhaseMotionError("self_collision", "transit_orient: clearance-specific collision")

    model.qualify = reject
    with pytest.raises(PhaseMotionError) as captured:
        model.prepare(arguments)

    # Both clearances are attempted for the configured transport orientation
    # and again for carry-as-grasped; no prefix repeats, so nothing is pruned.
    assert raised_heights == pytest.approx([1.04, 1.08, 1.04, 1.08])
    assert captured.value.diagnostics["attempted_count"] == 4
    assert captured.value.diagnostics["pruned_count"] == 0


def test_acquire_prefix_pruning_cache_is_scoped_to_one_prepare_call():
    model, arguments, _artifacts = acquire_prefix_pruning_fixture(
        acquire_carry_as_grasped_fallback=True,
    )
    qualified = []

    def reject(_waypoints, *_args, progress, **_kwargs):
        qualified.append("attempt")
        progress("transit_orient", "started")
        raise PhaseMotionError("self_collision", "transit_orient: repeated collision")

    model.qualify = reject
    for _ in range(2):
        with pytest.raises(PhaseMotionError) as captured:
            model.prepare(arguments)
        # Each transport orientation is attempted once per prepare call and its
        # repeated corridor prefix is pruned inside that same call only.
        assert captured.value.diagnostics["attempted_count"] == 2
        assert captured.value.diagnostics["pruned_count"] == 2
    assert qualified == ["attempt", "attempt", "attempt", "attempt"]


def test_acquire_prefix_pruning_reaches_later_feasible_orientation():
    preferred = [1., 0., 0., 0.]
    fallback = [0., 0., 0., 1.]
    model, arguments, _artifacts = acquire_prefix_pruning_fixture(
        acquire_transport_orientation_candidates_xyzw=[preferred, fallback],
    )
    qualified_orientations = []

    def qualify(waypoints, *_args, progress, **_kwargs):
        orientation = Rotation.from_matrix(waypoints[2][0][:3, :3]).as_quat()
        qualified_orientations.append(orientation)
        if np.allclose(orientation, preferred) or np.allclose(orientation, -np.asarray(preferred)):
            progress("transit_orient", "started")
            raise PhaseMotionError("self_collision", "transit_orient: preferred orientation blocked")
        return {"start_joints": [0.] * 7,
                "steps": [{"joints": [.2] + [0.] * 6, "stage": "lift"}]}

    model.qualify = qualify
    route, _evidence = model.prepare(arguments)

    assert len(qualified_orientations) == 2
    assert route["acquire_transport_orientation_xyzw"] == fallback
    assert route["acquire_route_attempted_count"] == 2
    assert route["acquire_route_pruned_count"] == 1


def test_acquire_staged_enumeration_honors_transport_priority_before_clearance():
    orientations = [[1., 0., 0., 0.], [0., 0., 0., 1.]]
    model, arguments, _artifacts = acquire_prefix_pruning_fixture(
        acquire_carry_as_grasped_fallback=True,
        acquire_staging_corridor_candidates=[
            {"approach_distance_m": .12, "staging_backoff_m": 0., "tangential_offset_m": 0.},
        ],
        acquire_transit_clearance_candidates_m=[.04, .08],
        acquire_transport_orientation_candidates_xyzw=orientations,
    )
    observed = []

    def reject(waypoints, *_args, progress, **_kwargs):
        quaternion = Rotation.from_matrix(waypoints[2][0][:3, :3]).as_quat()
        orientation_order = 0 if np.allclose(quaternion, orientations[0]) else 1
        clearance_height = float(waypoints[1][0][2, 3])
        observed.append((orientation_order, clearance_height))
        progress("lift", "started")
        raise PhaseMotionError("route_collision", "lift: unique full prefix")

    model.qualify = reject
    with pytest.raises(PhaseMotionError) as captured:
        model.prepare(arguments)

    assert [item[0] for item in observed] == [0, 0, 1, 1]
    assert observed[0][1] < observed[1][1]
    assert observed[2][1] < observed[3][1]
    assert captured.value.diagnostics["attempted_count"] == 4
    # The carry-as-grasped candidate repeats the identity-transport prefixes
    # (the grasp orientation is identity) and is pruned without qualification.
    assert captured.value.diagnostics["pruned_count"] == 2


def test_acquire_preparation_appends_carry_as_grasped_transport_last():
    model, arguments, artifacts = acquire_prefix_pruning_fixture(
        acquire_route_selection="minimum_joint_travel",
        acquire_carry_as_grasped_fallback=True,
        acquire_staging_corridor_candidates=[
            {"approach_distance_m": .12, "staging_backoff_m": 0., "tangential_offset_m": 0.},
        ],
    )
    model.config["acquire_transport_orientation_candidates_xyzw"] = [[0., 1., 0., 0.]]
    target = arguments["manipulation_target"]
    grasp_orientation = Rotation.from_euler("z", np.pi / 2).as_quat().tolist()
    target["grasp_frame"]["orientation_xyzw"] = grasp_orientation
    captured = []

    def qualify(waypoints, *_args, **_kwargs):
        captured.append(waypoints)
        return {"start_joints": [0.] * 7,
                "steps": [{"joints": [.4 - .1 * len(captured)] + [0.] * 6, "stage": "lift"}]}

    model.qualify = qualify
    route, _evidence = model.prepare(arguments)

    # The configured world-frame candidate is enumerated first and the
    # carry-as-grasped candidate is appended last with transport_order equal
    # to the number of configured candidates.
    assert len(captured) == 2
    assert captured[0][2][0][:3, :3] == pytest.approx(Rotation.from_quat([0., 1., 0., 0.]).as_matrix())
    assert captured[1][2][0][:3, :3] == pytest.approx(Rotation.from_quat(grasp_orientation).as_matrix())
    started = [value for kind, value in artifacts if kind == "acquire-search"
               and value.get("status") == "started"][0]
    assert started["variant_count"] == 2
    orders = [value["transport_order"] for kind, value in artifacts
              if kind == "acquire-search" and value.get("stage") == "route"
              and value.get("status") == "started"]
    assert orders == [0, 1]
    # The lower joint travel of the carry-as-grasped route selects it.
    assert route["acquire_route_attempted_count"] == 2
    assert route["acquire_transport_orientation_xyzw"] is None


def test_carry_as_grasped_fallback_requires_opt_in():
    model, arguments, artifacts = acquire_prefix_pruning_fixture(
        acquire_route_selection="minimum_joint_travel",
        acquire_staging_corridor_candidates=[
            {"approach_distance_m": .12, "staging_backoff_m": 0., "tangential_offset_m": 0.},
        ],
    )
    model.config["acquire_transport_orientation_candidates_xyzw"] = [[0., 1., 0., 0.]]
    target = arguments["manipulation_target"]
    target["grasp_frame"]["orientation_xyzw"] = Rotation.from_euler("z", np.pi / 2).as_quat().tolist()
    captured = []

    def qualify(waypoints, *_args, **_kwargs):
        captured.append(waypoints)
        return {"start_joints": [0.] * 7,
                "steps": [{"joints": [.4 - .1 * len(captured)] + [0.] * 6, "stage": "lift"}]}

    model.qualify = qualify
    route, _evidence = model.prepare(arguments)

    # Without the explicit fallback flag, only the configured world-frame
    # candidate is enumerated: no carry-as-grasped candidate is appended for
    # joint-travel-minimizing selection to silently outcompete it.
    assert len(captured) == 1
    assert captured[0][2][0][:3, :3] == pytest.approx(Rotation.from_quat([0., 1., 0., 0.]).as_matrix())
    started = [value for kind, value in artifacts if kind == "acquire-search"
               and value.get("status") == "started"][0]
    assert started["variant_count"] == 1
    assert route["acquire_route_attempted_count"] == 1
    assert route["acquire_transport_orientation_xyzw"] == [0., 1., 0., 0.]


def test_preselection_with_none_angle_falls_back():
    model, arguments, artifacts = acquire_prefix_pruning_fixture(
        acquire_route_selection="simulator_truth_preselected",
        acquire_axial_symmetry_angles_rad=[0., np.pi / 2],
    )
    arguments["observation_model"]["grasp_symmetry"] = {
        "kind": "axial", "axis_world": [0., 0., 1.], "origin_world": [0., 0., .8],
    }
    model._probe_variant_selection = {arguments["manipulation_target"]["candidate_ref"]: {
        "scene_revision": arguments["scene_revision"],
        "axial_symmetry_angle_rad": None,
        "approach_distance_m": .12,
    }}
    captured = []

    def qualify(waypoints, *_args, **_kwargs):
        captured.append(waypoints)
        return {"start_joints": [0.] * 7,
                "steps": [{"joints": [0.] * 7, "stage": "lift"}]}

    model.qualify = qualify
    route, _evidence = model.prepare(arguments)

    # A probe selection without a validated angle cannot match a variant, so
    # the collapse falls back to the first configured element instead of
    # raising a TypeError on the None angle.
    assert len(captured) == 1
    grasp = next(pose for pose, _hold, stage in captured[0] if stage == "grasp")
    assert grasp[:3, :3] == pytest.approx(np.eye(3))
    assert route["acquire_axial_symmetry_angle_rad"] == pytest.approx(0.)
    assert route["acquire_approach_distance_m"] == pytest.approx(.12)
    started = [value for kind, value in artifacts if kind == "acquire-search"
               and value.get("status") == "started"][0]
    assert started["variant_count"] == 1
    assert "acquire_search_fallback_ref" not in route
    assert not any(value.get("status") == "fallback" for _kind, value in artifacts)


@pytest.mark.parametrize("strategy", ["direct", "staged"])
@pytest.mark.parametrize("selection_scene,distance", [
    ("scene", .18), ("stale-scene", .12), (None, .12),
], ids=["fresh-probe", "stale-probe", "missing-probe"])
def test_rod_preselection_without_symmetry_keeps_only_fresh_probe_distance(
    strategy, selection_scene, distance,
):
    model, arguments = _pour_preparation_fixture()
    arguments.pop("held_invocation_ref")
    arguments["observation_model"] = {}
    target = arguments["manipulation_target"]
    target["entity_prim_path"] = "/World/OperationArea/GlassRod/Model/Cylinder"
    target["candidate_ref"] = arguments["candidate_ref"]
    model.config.update(acquire_route_selection="simulator_truth_preselected",
                        acquire_route_strategies=[strategy],
                        acquire_staging_corridor_candidates=[
                            {"approach_distance_m": .12, "staging_backoff_m": 0., "tangential_offset_m": 0.},
                            {"approach_distance_m": .18, "staging_backoff_m": .08, "tangential_offset_m": 0.},
                        ])
    model._probe_variant_selection = {} if selection_scene is None else {target["candidate_ref"]: {
        "scene_revision": selection_scene,
        "axial_symmetry_angle_rad": None,
        "approach_distance_m": .18,
    }}
    qualified = []
    actual_qualify = model.qualify

    def qualify(waypoints, *args, **kwargs):
        qualified.append(waypoints)
        return actual_qualify(waypoints, *args, **kwargs)

    model.qualify = qualify
    route, _evidence = model.prepare(arguments)

    assert len(qualified) == 1
    points = {stage: pose for pose, _hold, stage in qualified[0]}
    pregrasp_stage = "direct_pregrasp" if strategy == "direct" else "approach"
    assert np.linalg.norm(points[pregrasp_stage][:3, 3] - points["grasp"][:3, 3]) == pytest.approx(distance)
    assert route["acquire_approach_distance_m"] == pytest.approx(distance)
    assert "acquire_axial_symmetry_angle_rad" not in route
    assert route["acquire_route_strategy"] == strategy
    assert route["steps"]
    assert "acquire_search_fallback_ref" not in route


@pytest.mark.parametrize("timeout", [False, True], ids=["qualified-alternative", "shared-deadline"])
def test_rejected_preselected_route_searches_configured_alternatives(monkeypatch, timeout):
    import isaacsim_lab.phase_motion as phase_motion_module

    model, arguments, artifacts = acquire_prefix_pruning_fixture(
        acquire_route_selection="simulator_truth_preselected",
        acquire_route_search_timeout_s=1.,
        acquire_transport_orientation_candidates_xyzw=[[1., 0., 0., 0.], [0., 1., 0., 0.]],
    )
    clock = [10.]
    monkeypatch.setattr(phase_motion_module.time, "monotonic", lambda: clock[0])
    qualified = []

    def qualify(waypoints, *_args, progress, **_kwargs):
        transport = next(pose for pose, _hold, stage in waypoints if stage == "transit_orient")
        qualified.append(transport[:3, :3].copy())
        progress("transit_orient", "started")
        if len(qualified) == 1:
            clock[0] = 10.6
            raise PhaseMotionError("ik_discontinuity", "transit_orient: preselected route rejected")
        if timeout:
            clock[0] = 11.1
        return {"start_joints": [0.] * 7,
                "steps": [{"joints": [.1] + [0.] * 6, "stage": "lift"}]}

    model.qualify = qualify
    if timeout:
        with pytest.raises(PhaseMotionError) as captured:
            model.prepare(arguments)
        assert captured.value.code == "route_search_timeout"
        assert captured.value.diagnostics["elapsed_s"] == pytest.approx(1.1)
        assert not any(kind == "readiness" for kind, _value in artifacts)
        assert artifacts[-1][1]["motion_authorized"] is False
        fallback_ref = captured.value.diagnostics["fallback_ref"]
    else:
        route, _evidence = model.prepare(arguments)
        assert route["acquire_route_selection"] == "simulator_truth_preselected"
        assert route["acquire_transport_orientation_xyzw"] == [1., 0., 0., 0.]
        assert route["acquire_route_attempted_count"] == 2
        fallback_ref = route["acquire_search_fallback_ref"]

    assert len(qualified) == 2
    assert qualified[0] == pytest.approx(np.eye(3))
    assert qualified[1] == pytest.approx(Rotation.from_quat([1., 0., 0., 0.]).as_matrix())
    fallback_index, = (index for index, (kind, value) in enumerate(artifacts, start=1)
                       if kind == "acquire-search" and value.get("status") == "fallback")
    assert fallback_ref == f"artifact://acquire-search/{fallback_index}"
    fallback = artifacts[fallback_index - 1][1]
    assert fallback["variant_count"] == 4
    assert fallback["attempted_count"] == 1
    assert fallback["policy"] == "first_feasible"
    assert fallback["motion_authorized"] is False


def test_acquire_route_timeout_remains_fail_closed_for_unique_prefixes(monkeypatch):
    import isaacsim_lab.phase_motion as phase_motion_module

    model, arguments, artifacts = acquire_prefix_pruning_fixture(
        acquire_route_search_timeout_s=1.,
        acquire_staging_corridor_candidates=[
            {"approach_distance_m": .12, "staging_backoff_m": 0., "tangential_offset_m": 0.},
        ],
        acquire_transit_clearance_candidates_m=[.04, .08],
    )
    clock = [10.]
    monkeypatch.setattr(phase_motion_module.time, "monotonic", lambda: clock[0])
    qualified = []

    def reject(_waypoints, *_args, progress, **_kwargs):
        qualified.append("attempt")
        if len(qualified) == 1:
            progress("transit_orient", "started")
            clock[0] = 10.6
            raise PhaseMotionError("self_collision", "transit_orient: first unique prefix")
        clock[0] = 11.1
        progress("transit_orient", "started")
        raise AssertionError("deadline must stop the second unique prefix")

    model.qualify = reject
    with pytest.raises(PhaseMotionError) as captured:
        model.prepare(arguments)

    assert captured.value.code == "route_search_timeout"
    assert qualified == ["attempt", "attempt"]
    assert captured.value.diagnostics["attempted_count"] == 2
    assert captured.value.diagnostics["pruned_count"] == 0
    assert captured.value.diagnostics["failed_prefix_count"] == 1
    assert captured.value.diagnostics["last_stage"] == "transit_orient"
    timeout = artifacts[-1][1]
    assert timeout["failure_code"] == "route_search_timeout"
    assert timeout["motion_authorized"] is False
    assert timeout["world_change_started"] is False


@pytest.mark.parametrize("policy", ["minimum_joint_travel", "first_feasible"])
def test_acquire_preparation_preserves_zero_motion_when_all_clearances_fail(policy):
    model = object.__new__(IsaacPhaseMotion)
    model.config = {
        "acquire_route_selection": policy,
        "approach_distance_m": .12,
        "acquire_transit_clearance_candidates_m": [.04, .08],
        "acquire_transport_orientation_candidates_xyzw": [[1., 0., 0., 0.]],
        "acquire_axial_symmetry_angles_rad": [0.],
        "acquire_carry_as_grasped_fallback": True,
        "lift_distance_m": .10,
        "settle_s": .6,
    }
    model.validate_grasp_aperture = lambda _target: None
    model.tcp = lambda: np.eye(4)
    model.observed_pose = lambda _source: np.eye(4)
    model.bind_observed_model = lambda *_args: (np.eye(4), np.eye(4))
    model.body_pose = lambda _path: np.eye(4)
    model._artifact = lambda *_args: "artifact://search/failure.json"
    attempts = []

    def reject(waypoints, *_args, **_kwargs):
        attempts.append(waypoints[1][0][2, 3])
        code = "self_collision" if len(attempts) == 1 else "route_collision"
        raise PhaseMotionError(code, "candidate route rejected")

    model.qualify = reject
    target = {
        "world_from_control": {"translation_m": [0., 0., 0.], "orientation_xyzw": [0., 0., 0., 1.]},
        "entity_prim_path": "/World/R03/Model",
        "destination_prim_path": "/World/BEAKER/Model",
        "object_pose": {"position_m": [0., 0., 0.], "orientation_xyzw": [0., 0., 0., 1.]},
        "grasp_frame": {"position_m": [0., 0., .2], "orientation_xyzw": [0., 0., 0., 1.]},
        "approach_direction": {"vector": [0., 0., 1.]},
        "destination_pose": {"position_m": [.2, 0., 0.], "orientation_xyzw": [0., 0., 0., 1.]},
        "return_pose": {"position_m": [0., 0., 0.], "orientation_xyzw": [0., 0., 0., 1.]},
    }

    with pytest.raises(PhaseMotionError) as captured:
        model.prepare({"manipulation_target": target, "observation_model": {}, "scene_revision": "scene"})

    assert captured.value.code == "route_unavailable"
    # Every clearance is attempted for the configured orientation and again for
    # the appended carry-as-grasped candidate.
    assert attempts == pytest.approx([.24, .28, .24, .28])
    assert "clearance=0.04" in str(captured.value)
    assert "clearance=0.08" in str(captured.value)
    assert "self_collision" in str(captured.value)
    assert "route_collision" in str(captured.value)


def test_acquire_staging_corridors_falls_back_to_legacy_approach_distance():
    assert acquire_staging_corridors({"approach_distance_m": .12}) == ((.12, 0., 0.),)


def test_acquire_staging_corridors_deduplicates_without_reordering():
    first = {"approach_distance_m": .12, "staging_backoff_m": 0., "tangential_offset_m": 0.}
    second = {"approach_distance_m": .18, "staging_backoff_m": .08, "tangential_offset_m": -.06}
    assert acquire_staging_corridors({
        "acquire_staging_corridor_candidates": [first, second, first],
    }) == ((.12, 0., 0.), (.18, .08, -.06))


@pytest.mark.parametrize("values", [
    [],
    "corridor",
    [None],
    [{"approach_distance_m": 0., "staging_backoff_m": 0., "tangential_offset_m": 0.}],
    [{"approach_distance_m": .12, "staging_backoff_m": -.01, "tangential_offset_m": 0.}],
    [{"approach_distance_m": True, "staging_backoff_m": 0., "tangential_offset_m": 0.}],
    [{"approach_distance_m": .12, "staging_backoff_m": "0", "tangential_offset_m": 0.}],
    [{"approach_distance_m": .12, "staging_backoff_m": 0., "tangential_offset_m": float("nan")}],
])
def test_acquire_staging_corridors_reject_invalid_configuration(values):
    with pytest.raises(PhaseMotionError) as captured:
        acquire_staging_corridors({"acquire_staging_corridor_candidates": values})
    assert captured.value.code == "invalid_motion_configuration"


def test_acquire_route_waypoints_apply_backoff_and_tangential_offset_before_approach():
    tcp = pose_matrix([-.4, 0., 1.], [0., 0., 0., 1.])
    desired = pose_matrix([.4, .2, .8], [0., 0., 0., 1.])
    waypoints = acquire_route_waypoints(
        tcp,
        desired,
        np.asarray([0., -1., 0.]),
        .1,
        [1., 0., 0., 0.],
        (.18, .08, .06),
        {"lift_distance_m": .1, "settle_s": .6},
    )

    transported, staged, pre, grasp = [waypoints[index][0] for index in (3, 4, 5, 6)]
    assert pre[:3, 3] == pytest.approx([.4, .38, .8])
    assert staged[:3, 3] == pytest.approx([.46, .46, 1.1])
    assert transported[:2, 3] == pytest.approx(staged[:2, 3])
    assert grasp == pytest.approx(desired)


def test_acquire_route_waypoints_push_reorientation_outward_when_configured():
    tcp = pose_matrix([-.4, 0., 1.], Rotation.from_euler("xyz", [.1, .2, -.3]).as_quat())
    desired = pose_matrix([-.45, .2, .8], [0., 0., 0., 1.])
    waypoints = acquire_route_waypoints(
        tcp,
        desired,
        np.asarray([0., -1., 0.]),
        .1,
        [0., 0., 0., 1.],
        (.18, .08, .06),
        {"lift_distance_m": .1, "settle_s": .6, "acquire_min_reorient_radius_m": .7},
    )

    raised, transport_ready, transported, staged = [waypoints[index][0] for index in (1, 2, 3, 4)]
    pre, grasp, close, lifted = [waypoints[index][0] for index in (5, 6, 7, 8)]
    assert np.linalg.norm(raised[:2, 3]) == pytest.approx(.7)
    assert np.linalg.norm(staged[:2, 3]) == pytest.approx(.7)
    assert raised[:2, 3] == pytest.approx(tcp[:2, 3] * (.7 / .4))
    assert raised[2, 3] == pytest.approx(1.1)
    assert raised[:3, :3] == pytest.approx(tcp[:3, :3])
    assert transport_ready[:3, 3] == pytest.approx(raised[:3, 3])
    assert transported[:2, 3] == pytest.approx(staged[:2, 3])
    pre_legacy = desired.copy()
    pre_legacy[:3, 3] -= np.asarray([0., -1., 0.]) * .18
    assert pre[:3, 3] == pytest.approx(pre_legacy[:3, 3])
    assert grasp == pytest.approx(desired)
    assert lifted[2, 3] == pytest.approx(desired[2, 3] + .1)
    assert [stage for _pose, _hold, stage in waypoints] == [
        "open", "transit_raise", "transit_orient", "transit_cross",
        "staging_reorient", "approach", "grasp", "close", "lift",
    ]


def test_acquire_route_waypoints_keep_legacy_positions_without_reorient_radius():
    tcp = pose_matrix([-.4, 0., 1.], [0., 0., 0., 1.])
    desired = pose_matrix([.4, .2, .8], [0., 0., 0., 1.])
    waypoints = acquire_route_waypoints(
        tcp,
        desired,
        np.asarray([0., -1., 0.]),
        .1,
        [1., 0., 0., 0.],
        (.18, .08, .06),
        {"lift_distance_m": .1, "settle_s": .6},
    )

    raised, staged = waypoints[1][0], waypoints[4][0]
    assert raised[:2, 3] == pytest.approx([-.4, 0.])
    assert staged[:3, 3] == pytest.approx([.46, .46, 1.1])


def test_acquire_route_waypoints_carry_grasped_orientation_without_transport_quaternion():
    tcp = pose_matrix([-.4, 0., 1.], Rotation.from_euler("xyz", [.1, .2, -.3]).as_quat())
    desired = pose_matrix([-.45, .2, .8], Rotation.from_euler("xyz", [.4, -.2, .5]).as_quat())
    corridor = (.18, .08, .06)
    reorient_config = {"lift_distance_m": .1, "settle_s": .6, "acquire_min_reorient_radius_m": .7}
    carried = acquire_route_waypoints(
        tcp,
        desired,
        np.asarray([0., -1., 0.]),
        .1,
        None,
        corridor,
        reorient_config,
    )
    world = acquire_route_waypoints(
        tcp,
        desired,
        np.asarray([0., -1., 0.]),
        .1,
        [0., 1., 0., 0.],
        corridor,
        reorient_config,
    )

    assert [stage for _pose, _hold, stage in carried] == [stage for _pose, _hold, stage in world]
    for index in range(len(carried)):
        assert carried[index][0][:3, 3] == pytest.approx(world[index][0][:3, 3])
    assert carried[1][0][:3, :3] == pytest.approx(world[1][0][:3, :3])
    assert carried[4][0][:3, :3] == pytest.approx(world[4][0][:3, :3])
    assert carried[2][0][:3, :3] == pytest.approx(desired[:3, :3])
    assert carried[3][0][:3, :3] == pytest.approx(desired[:3, :3])
    assert world[2][0][:3, :3] == pytest.approx(Rotation.from_quat([0., 1., 0., 0.]).as_matrix())


def test_acquire_min_reorient_radius_validation():
    assert acquire_min_reorient_radius({}) == 0.
    assert acquire_min_reorient_radius({"acquire_min_reorient_radius_m": .55}) == pytest.approx(.55)
    for value in (-.1, True, "wide", float("nan")):
        with pytest.raises(PhaseMotionError) as captured:
            acquire_min_reorient_radius({"acquire_min_reorient_radius_m": value})
        assert captured.value.code == "invalid_motion_configuration"


def test_direct_acquire_route_uses_continuous_pregrasp_without_fixed_transport_orientation():
    tcp = pose_matrix([-.4, 0., 1.], Rotation.from_euler("xyz", [.2, -.1, .3]).as_quat())
    desired = pose_matrix([.2, -.1, .8], Rotation.from_euler("xyz", [-.3, .4, -.2]).as_quat())

    waypoints = acquire_direct_route_waypoints(
        tcp, desired, np.asarray([0., -1., 0.]), (.12, 0., 0.),
        {"lift_distance_m": .1, "settle_s": .6},
    )

    assert [stage for _pose, _hold, stage in waypoints] == [
        "open", "direct_pregrasp", "grasp", "close", "lift",
    ]
    assert waypoints[0][0] == pytest.approx(tcp)
    assert waypoints[1][0][:3, 3] == pytest.approx([.2, .02, .8])
    assert waypoints[1][0][:3, :3] == pytest.approx(desired[:3, :3])
    assert waypoints[2][0] == pytest.approx(desired)


@pytest.mark.parametrize("value", [[], ["unknown"], "direct", ["direct", 1]])
def test_acquire_route_strategies_reject_invalid_configuration(value):
    with pytest.raises(PhaseMotionError) as captured:
        acquire_route_strategies({"acquire_route_strategies": value})
    assert captured.value.code == "invalid_motion_configuration"


def test_acquire_preparation_prefers_fully_qualified_direct_route():
    model = object.__new__(IsaacPhaseMotion)
    model.config = {
        "approach_distance_m": .12,
        "acquire_route_strategies": ["direct", "staged"],
        "acquire_route_selection": "first_feasible",
        "acquire_transit_clearance_candidates_m": [.04],
        "acquire_transport_orientation_candidates_xyzw": [[1., 0., 0., 0.]],
        "acquire_axial_symmetry_angles_rad": [0.],
        "lift_distance_m": .10,
        "settle_s": .6,
    }
    model.validate_grasp_aperture = lambda _target: None
    current = pose_matrix([-.4, 0., 1.], [0., 0., 0., 1.])
    body = pose_matrix([0., 0., .8], [0., 0., 0., 1.])
    model.tcp = lambda: current.copy()
    model.observed_pose = lambda _source: body.copy()
    model.bind_observed_model = lambda *_args: (body.copy(), np.eye(4))
    model.body_pose = lambda _path: np.eye(4)
    artifacts = []
    model._artifact = lambda kind, value: artifacts.append((kind, value)) or "artifact://readiness/direct"
    attempted = []

    def qualify(waypoints, *_args, **_kwargs):
        attempted.append([stage for _pose, _hold, stage in waypoints])
        return {"start_joints": [0.] * 7,
                "steps": [{"joints": [.1] + [0.] * 6, "stage": "lift"}]}

    model.qualify = qualify
    target = {
        "world_from_control": {"translation_m": [0., 0., 0.], "orientation_xyzw": [0., 0., 0., 1.]},
        "entity_prim_path": "/World/source/Model",
        "destination_prim_path": "/World/destination/Model",
        "object_pose": {"position_m": [0., 0., .8], "orientation_xyzw": [0., 0., 0., 1.]},
        "grasp_frame": {"position_m": [0., 0., .9], "orientation_xyzw": [0., 0., 0., 1.]},
        "approach_direction": {"vector": [0., -1., 0.]},
        "destination_pose": {"position_m": [.2, 0., .8], "orientation_xyzw": [0., 0., 0., 1.]},
        "return_pose": {"position_m": [0., 0., .8], "orientation_xyzw": [0., 0., 0., 1.]},
    }

    route, _evidence = model.prepare({
        "manipulation_target": target, "observation_model": {}, "scene_revision": "scene",
    })

    assert attempted == [["open", "direct_pregrasp", "grasp", "close", "lift"]]
    assert route["acquire_route_strategy"] == "direct"
    assert "acquire_transport_orientation_xyzw" not in route
    attempts = [value for kind, value in artifacts if kind == "acquire-search" and value.get("stage") == "route"]
    assert attempts[-1]["route_strategy"] == "direct"
    assert attempts[-1]["status"] == "available"


def test_acquire_preparation_falls_back_to_staged_route_after_direct_rejection():
    model = object.__new__(IsaacPhaseMotion)
    model.config = {
        "approach_distance_m": .12,
        "acquire_route_strategies": ["direct", "staged"],
        "acquire_route_selection": "first_feasible",
        "acquire_transit_clearance_candidates_m": [.04],
        "acquire_transport_orientation_candidates_xyzw": [[1., 0., 0., 0.]],
        "acquire_axial_symmetry_angles_rad": [0.],
        "lift_distance_m": .10,
        "settle_s": .6,
    }
    model.validate_grasp_aperture = lambda _target: None
    current = pose_matrix([-.4, 0., 1.], [0., 0., 0., 1.])
    body = pose_matrix([0., 0., .8], [0., 0., 0., 1.])
    model.tcp = lambda: current.copy()
    model.observed_pose = lambda _source: body.copy()
    model.bind_observed_model = lambda *_args: (body.copy(), np.eye(4))
    model.body_pose = lambda _path: np.eye(4)
    artifacts = []
    model._artifact = lambda kind, value: artifacts.append((kind, value)) or "artifact://readiness/fallback"
    attempted = []

    def qualify(waypoints, *_args, **_kwargs):
        stages = [stage for _pose, _hold, stage in waypoints]
        attempted.append(stages)
        if "direct_pregrasp" in stages:
            raise PhaseMotionError("route_collision", "direct_pregrasp: direct path is blocked")
        return {"start_joints": [0.] * 7,
                "steps": [{"joints": [.2] + [0.] * 6, "stage": "lift"}]}

    model.qualify = qualify
    target = {
        "world_from_control": {"translation_m": [0., 0., 0.], "orientation_xyzw": [0., 0., 0., 1.]},
        "entity_prim_path": "/World/source/Model",
        "destination_prim_path": "/World/destination/Model",
        "object_pose": {"position_m": [0., 0., .8], "orientation_xyzw": [0., 0., 0., 1.]},
        "grasp_frame": {"position_m": [0., 0., .9], "orientation_xyzw": [0., 0., 0., 1.]},
        "approach_direction": {"vector": [0., -1., 0.]},
        "destination_pose": {"position_m": [.2, 0., .8], "orientation_xyzw": [0., 0., 0., 1.]},
        "return_pose": {"position_m": [0., 0., .8], "orientation_xyzw": [0., 0., 0., 1.]},
    }

    route, _evidence = model.prepare({
        "manipulation_target": target, "observation_model": {}, "scene_revision": "scene",
    })

    assert "direct_pregrasp" in attempted[0]
    assert attempted[1][:6] == [
        "open", "transit_raise", "transit_orient", "transit_cross", "staging_reorient", "approach",
    ]
    assert route["acquire_route_strategy"] == "staged"
    attempts = [value for kind, value in artifacts if kind == "acquire-search" and value.get("stage") == "route"]
    assert [attempt["route_strategy"] for attempt in attempts if attempt["status"] != "started"] == [
        "direct", "staged",
    ]


def test_acquire_route_waypoints_use_world_x_tangent_for_vertical_approach():
    desired = pose_matrix([.2, -.1, .8], [0., 0., 0., 1.])
    waypoints = acquire_route_waypoints(
        np.eye(4),
        desired,
        np.asarray([0., 0., 1.]),
        .1,
        [0., 0., 0., 1.],
        (.18, .08, .05),
        {"lift_distance_m": .1, "settle_s": .6},
    )

    staged, pre = waypoints[4][0], waypoints[5][0]
    assert pre[:3, 3] == pytest.approx([.2, -.1, .62])
    assert staged[:2, 3] == pytest.approx([.25, -.1])
    assert staged[2, 3] == pytest.approx(.9)


@pytest.mark.parametrize("approach", [[0., 0., 0.], [0., float("nan"), 1.]])
def test_acquire_route_waypoints_reject_invalid_approach(approach):
    with pytest.raises(PhaseMotionError) as captured:
        acquire_route_waypoints(
            np.eye(4),
            np.eye(4),
            np.asarray(approach),
            .1,
            [0., 0., 0., 1.],
            (.12, 0., 0.),
            {"lift_distance_m": .1, "settle_s": .6},
        )
    assert captured.value.code == "invalid_grasp_approach"


def test_acquire_preparation_qualifies_each_corridor_and_selects_offset_route():
    model = object.__new__(IsaacPhaseMotion)
    model.config = {
        "approach_distance_m": .12,
        "acquire_staging_corridor_candidates": [
            {"approach_distance_m": .12, "staging_backoff_m": 0., "tangential_offset_m": 0.},
            {"approach_distance_m": .18, "staging_backoff_m": .08, "tangential_offset_m": .06},
        ],
        "acquire_transit_clearance_candidates_m": [.04],
        "acquire_transport_orientation_candidates_xyzw": [[1., 0., 0., 0.]],
        "acquire_axial_symmetry_angles_rad": [0.],
        "acquire_carry_as_grasped_fallback": True,
        "lift_distance_m": .10,
        "settle_s": .6,
    }
    model.validate_grasp_aperture = lambda _target: None
    current = pose_matrix([-.4, 0., 1.], [0., 0., 0., 1.])
    body = pose_matrix([0., 0., .8], [0., 0., 0., 1.])
    model.tcp = lambda: current.copy()
    model.observed_pose = lambda _source: body.copy()
    model.bind_observed_model = lambda *_args: (body.copy(), np.eye(4))
    model.body_pose = lambda _path: np.eye(4)
    model._artifact = lambda *_args: "artifact://readiness/test.json"
    staged_positions = []

    def qualify(waypoints, *_args, **_kwargs):
        staged_positions.append(waypoints[4][0][:3, 3].copy())
        if waypoints[4][0][0, 3] == pytest.approx(0.):
            raise PhaseMotionError("route_collision", "direct corridor is blocked")
        return {"start_joints": [0.] * 7,
                "steps": [{"joints": [.2] + [0.] * 6, "stage": "lift"}]}

    model.qualify = qualify
    target = {
        "world_from_control": {"translation_m": [0., 0., 0.], "orientation_xyzw": [0., 0., 0., 1.]},
        "entity_prim_path": "/World/source/Model",
        "destination_prim_path": "/World/destination/Model",
        "object_pose": {"position_m": [0., 0., .8], "orientation_xyzw": [0., 0., 0., 1.]},
        "grasp_frame": {"position_m": [0., 0., .9], "orientation_xyzw": [0., 0., 0., 1.]},
        "approach_direction": {"vector": [0., -1., 0.]},
        "destination_pose": {"position_m": [.2, 0., .8], "orientation_xyzw": [0., 0., 0., 1.]},
        "return_pose": {"position_m": [0., 0., .8], "orientation_xyzw": [0., 0., 0., 1.]},
    }

    route, _evidence = model.prepare({
        "manipulation_target": target,
        "observation_model": {},
        "scene_revision": "scene",
    })

    # Two corridors x (one configured transport orientation + carry-as-grasped).
    assert len(staged_positions) == 4
    assert staged_positions[0][:2] == pytest.approx([0., .12])
    assert staged_positions[1][:2] == pytest.approx([.06, .26])
    assert route["acquire_approach_distance_m"] == pytest.approx(.18)
    assert route["acquire_staging_backoff_m"] == pytest.approx(.08)
    assert route["acquire_staging_tangential_offset_m"] == pytest.approx(.06)
    assert route["target"]["grasp_frame"]["position_m"] == target["grasp_frame"]["position_m"]
    assert route["target"]["grasp_frame"]["orientation_xyzw"] == target["grasp_frame"]["orientation_xyzw"]


def test_acquire_preparation_reports_each_failed_corridor_without_motion():
    model = object.__new__(IsaacPhaseMotion)
    model.config = {
        "approach_distance_m": .12,
        "acquire_staging_corridor_candidates": [
            {"approach_distance_m": .12, "staging_backoff_m": 0., "tangential_offset_m": 0.},
            {"approach_distance_m": .18, "staging_backoff_m": .08, "tangential_offset_m": .06},
        ],
        "acquire_transit_clearance_candidates_m": [.04],
        "acquire_transport_orientation_candidates_xyzw": [[1., 0., 0., 0.]],
        "acquire_axial_symmetry_angles_rad": [0.],
        "acquire_carry_as_grasped_fallback": True,
        "lift_distance_m": .10,
        "settle_s": .6,
    }
    model.validate_grasp_aperture = lambda _target: None
    model.tcp = lambda: np.eye(4)
    model.observed_pose = lambda _source: np.eye(4)
    model.bind_observed_model = lambda *_args: (np.eye(4), np.eye(4))
    model.body_pose = lambda _path: np.eye(4)
    model._artifact = lambda *_args: "artifact://search/failure.json"
    attempts = []

    def reject(waypoints, *_args, **_kwargs):
        attempts.append(waypoints[4][0][:3, 3].copy())
        raise PhaseMotionError("route_collision", "candidate route rejected")

    model.qualify = reject
    target = {
        "world_from_control": {"translation_m": [0., 0., 0.], "orientation_xyzw": [0., 0., 0., 1.]},
        "entity_prim_path": "/World/source/Model",
        "destination_prim_path": "/World/destination/Model",
        "object_pose": {"position_m": [0., 0., 0.], "orientation_xyzw": [0., 0., 0., 1.]},
        "grasp_frame": {"position_m": [0., 0., .2], "orientation_xyzw": [0., 0., 0., 1.]},
        "approach_direction": {"vector": [0., -1., 0.]},
        "destination_pose": {"position_m": [.2, 0., 0.], "orientation_xyzw": [0., 0., 0., 1.]},
        "return_pose": {"position_m": [0., 0., 0.], "orientation_xyzw": [0., 0., 0., 1.]},
    }

    with pytest.raises(PhaseMotionError) as captured:
        model.prepare({"manipulation_target": target, "observation_model": {}, "scene_revision": "scene"})

    assert captured.value.code == "route_collision"
    # Two corridors x (one configured transport orientation + carry-as-grasped).
    assert len(attempts) == 4
    assert "corridor=0" in str(captured.value)
    assert "corridor_counts={0: 2, 1: 2}" in str(captured.value)


def test_acquire_failure_summary_bounds_repeated_route_diagnostics():
    failures = []
    for corridor in range(4):
        for attempt in range(24):
            code = "ik_discontinuity" if attempt % 2 else "route_collision"
            stage = "staging_reorient" if code == "ik_discontinuity" else "approach"
            failures.append((
                .04 + .04 * (attempt % 3),
                attempt % 2,
                corridor,
                0.,
                PhaseMotionError(code, f"{stage}: " + "diagnostic " * 200),
            ))

    summary = acquire_failure_summary(failures)

    assert len(summary) < 2500
    assert "routes=96" in summary
    assert "ik_discontinuity[staging_reorient] count=48" in summary
    assert "route_collision[approach] count=48" in summary
    assert "corridor_counts={0: 12, 1: 12, 2: 12, 3: 12}" in summary
    assert "clearance_counts={0.04: 16, 0.08: 16, 0.12: 16}" in summary


@pytest.mark.parametrize("values", [[], [0.], [float("nan")], "0.04"])
def test_acquire_transit_clearances_reject_invalid_configuration(values):
    from isaacsim_lab.phase_motion import acquire_transit_clearances

    with pytest.raises(PhaseMotionError) as captured:
        acquire_transit_clearances({"acquire_transit_clearance_candidates_m": values})
    assert captured.value.code == "invalid_motion_configuration"


@pytest.mark.parametrize("values", [
    [],
    [[0., 0., 0., 0.]],
    [[1., 0., 0.]],
    [[float("nan"), 0., 0., 1.]],
    [[True, 0., 0., 0.]],
    [["bad", 0., 0., 1.]],
])
def test_acquire_transport_orientations_reject_invalid_configuration(values):
    from isaacsim_lab.phase_motion import acquire_transport_orientations

    with pytest.raises(PhaseMotionError) as captured:
        acquire_transport_orientations({"acquire_transport_orientation_candidates_xyzw": values})
    assert captured.value.code == "invalid_motion_configuration"


@pytest.mark.parametrize("values", [[], [float("nan")], [np.pi + .01], "0"])
def test_acquire_axial_symmetry_angles_reject_invalid_configuration(values):
    from isaacsim_lab.phase_motion import acquire_axial_symmetry_angles

    with pytest.raises(PhaseMotionError) as captured:
        acquire_axial_symmetry_angles({"acquire_axial_symmetry_angles_rad": values})
    assert captured.value.code == "invalid_motion_configuration"


def test_acquire_preparation_ranks_geometry_equivalent_grasps_after_full_qualification():
    model = object.__new__(IsaacPhaseMotion)
    model.config = {
        "approach_distance_m": .12,
        "acquire_transit_clearance_candidates_m": [.04],
        "acquire_transport_orientation_candidates_xyzw": [[1., 0., 0., 0.]],
        "acquire_axial_symmetry_angles_rad": [0., np.pi / 2],
        "acquire_carry_as_grasped_fallback": True,
        "lift_distance_m": .10,
        "settle_s": .6,
    }
    model.validate_grasp_aperture = lambda _target: None
    current = pose_matrix([-.4, 0., 1.], [0., 0., 0., 1.])
    body = pose_matrix([0., 0., .8], [0., 0., 0., 1.])
    model.tcp = lambda: current.copy()
    model.observed_pose = lambda _source: body.copy()
    model.bind_observed_model = lambda *_args: (body.copy(), np.eye(4))
    model.body_pose = lambda _path: np.eye(4)
    model._artifact = lambda *_args: "artifact://readiness/test.json"
    captured = []

    def qualify(waypoints, *_args, **_kwargs):
        captured.append(waypoints)
        grasp_position = waypoints[6][0][:3, 3]
        travel = .1 if grasp_position[1] > .05 else .4
        return {"start_joints": [0.] * 7,
                "steps": [{"joints": [travel] + [0.] * 6, "stage": "lift"}]}

    model.qualify = qualify
    target = {
        "world_from_control": {"translation_m": [0., 0., 0.], "orientation_xyzw": [0., 0., 0., 1.]},
        "entity_prim_path": "/World/R03/Model",
        "destination_prim_path": "/World/BEAKER/Model",
        "object_pose": {"position_m": [0., 0., .8], "orientation_xyzw": [0., 0., 0., 1.]},
        "grasp_frame": {"position_m": [.1, 0., .9], "orientation_xyzw": [0., 0., 0., 1.]},
        "approach_direction": {"vector": [1., 0., 0.]},
        "destination_pose": {"position_m": [.2, 0., .8], "orientation_xyzw": [0., 0., 0., 1.]},
        "return_pose": {"position_m": [0., 0., .8], "orientation_xyzw": [0., 0., 0., 1.]},
    }
    observation_model = {
        "grasp_symmetry": {"kind": "axial", "axis_world": [0., 0., 1.], "origin_world": [0., 0., .8]},
    }

    route, _evidence = model.prepare({
        "manipulation_target": target,
        "observation_model": observation_model,
        "scene_revision": "scene",
    })

    # Two symmetry variants x (one configured transport orientation + carry-as-grasped).
    assert len(captured) == 4
    assert route["acquire_axial_symmetry_angle_rad"] == pytest.approx(np.pi / 2)
    assert route["target"]["grasp_frame"]["position_m"] == pytest.approx([0., .1, .9])
    assert route["target"]["approach_direction"]["vector"] == pytest.approx([0., 1., 0.])
    selected = captured[1]
    assert selected[3][0][:3, :3] == pytest.approx(Rotation.from_quat([1., 0., 0., 0.]).as_matrix())
    assert selected[4][2] == "staging_reorient"
    assert selected[4][0][:3, :3] == pytest.approx(selected[5][0][:3, :3])


def _grasp_approach_probe_fixture():
    model = object.__new__(IsaacPhaseMotion)
    model.config = {
        "acquire_axial_symmetry_angles_rad": [0., np.pi / 2],
        "acquire_staging_corridor_candidates": [
            {"approach_distance_m": .12, "staging_backoff_m": 0., "tangential_offset_m": 0.},
            {"approach_distance_m": .18, "staging_backoff_m": .08, "tangential_offset_m": .06},
        ],
        "workspace_min_m": [-1., -1., 0.],
        "workspace_max_m": [1., 1., 2.],
        "position_tolerance_m": .005,
    }
    model.hand_from_tcp = np.eye(4)
    model.limits = np.tile([-3., 3.], (7, 1))
    model.joints = lambda: np.zeros(7)
    model.validate_grasp_aperture = lambda _target: None
    body = pose_matrix([0., 0., .8], [0., 0., 0., 1.])
    model.bind_observed_model = lambda *_args: (body.copy(), np.eye(4))
    model.observed_pose = lambda _source: body.copy()
    model.solver = SimpleNamespace(
        compute_inverse_kinematics=lambda *_args, **_kwargs: (np.zeros(7), True)
    )
    model._collisions = lambda *_args, **_kwargs: None
    model._artifact = lambda _kind, _value: "artifact://labutopia/grasp-approach/test.json"
    model.check_final_gripper_pose = lambda *_args: None
    target = {
        "world_from_control": {
            "translation_m": [0., 0., 0.],
            "orientation_xyzw": [0., 0., 0., 1.],
        },
        "entity_prim_path": "/World/R03/Model",
        "object_pose": {"position_m": [0., 0., .8], "orientation_xyzw": [0., 0., 0., 1.]},
        "grasp_frame": {"position_m": [.1, 0., .9], "orientation_xyzw": [0., 0., 0., 1.]},
        "approach_direction": {"vector": [1., 0., 0.]},
        "destination_pose": {"position_m": [.2, 0., .8], "orientation_xyzw": [0., 0., 0., 1.]},
        "return_pose": {"position_m": [0., 0., .8], "orientation_xyzw": [0., 0., 0., 1.]},
        "grasp_geometry": {"width_m": .02},
    }
    arguments = {
        "candidate_ref": "candidate://source/one",
        "observation_ref": "observation://scene/front",
        "scene_revision": "scene",
        "frame_id": "front",
        "calibration_ref": "artifact://calibration/front",
        "manipulation_target": target,
        "observation_model": {
            "grasp_symmetry": {
                "kind": "axial",
                "axis_world": [0., 0., 1.],
                "origin_world": [0., 0., .8],
            },
        },
    }
    return model, arguments


def test_grasp_approach_probe_selects_geometry_equivalent_feasible_orientation_without_motion():
    model, arguments = _grasp_approach_probe_fixture()
    checked = []

    def qualify(waypoints, *_args, initial_joints, initial_pose, **_kwargs):
        checked.append((waypoints, initial_joints.copy(), initial_pose.copy()))
        desired = waypoints[0][0]
        if desired[1, 3] < .05:
            raise PhaseMotionError("route_collision", "approach: adjacent vessel")
        return {
            "start_joints": initial_joints.tolist(),
            "steps": [{"joints": [0.1] + [0.] * 6, "stage": "grasp"}],
        }

    model.qualify = qualify
    result = model.qualify_grasp_approach(arguments)

    assert result["status"] == "available"
    assert result["candidate_ref"] == arguments["candidate_ref"]
    assert result["selected_axial_symmetry_angle_rad"] == pytest.approx(np.pi / 2)
    assert result["selected_approach_distance_m"] == pytest.approx(.12)
    assert result["motion_authorized"] is False
    assert result["world_change_started"] is False
    assert len(checked) == 4
    assert all(item[0][0][2] == "grasp" and item[0][1][2] == "close" for item in checked)


def test_grasp_approach_probe_fails_closed_when_all_final_approaches_are_unavailable():
    model, arguments = _grasp_approach_probe_fixture()
    model.qualify = lambda *_args, **_kwargs: (_ for _ in ()).throw(
        PhaseMotionError("ik_discontinuity", "approach: no continuous local solution")
    )

    result = model.qualify_grasp_approach(arguments)

    assert result["status"] == "unavailable"
    assert result["failure_code"] == "grasp_approach_unavailable"
    assert "ik_discontinuity" in result["error"]
    assert result["feasibility_ref"].startswith("artifact://")
    assert result["motion_authorized"] is False
    assert result["world_change_started"] is False


def test_grasp_approach_probe_rejects_terminal_pose_when_all_sampled_branches_collide():
    model, arguments = _grasp_approach_probe_fixture()
    qualified = []

    def qualify(*_args, **_kwargs):
        qualified.append(1)
        return {"start_joints": [0.] * 7, "steps": [{"joints": [0.] * 7, "stage": "grasp"}]}

    model.qualify = qualify

    def collisions(*_args, **_kwargs):
        raise PhaseMotionError("route_collision", "link5 overlaps /World/table/surface/mesh")

    model._collisions = collisions

    result = model.qualify_grasp_approach(arguments)

    assert result["status"] == "unavailable"
    assert result["failure_code"] == "grasp_approach_unavailable"
    assert "grasp_terminal_arm_infeasible" in result["error"]
    assert "terminal_arm_infeasible variants=2" in result["error"]
    assert qualified == []  # short-route qualification is skipped for doomed endpoints


def test_grasp_approach_probe_does_not_prune_when_terminal_sampling_finds_no_solution():
    model, arguments = _grasp_approach_probe_fixture()
    model.solver = SimpleNamespace(
        compute_inverse_kinematics=lambda *_args, **_kwargs: (np.zeros(0), False)
    )
    model.qualify = lambda *_args, **_kwargs: (_ for _ in ()).throw(
        PhaseMotionError("inverse_kinematics_failed", "no pre-grasp IK solution")
    )

    result = model.qualify_grasp_approach(arguments)

    assert result["status"] == "unavailable"
    assert "grasp_terminal_arm_infeasible" not in result["error"]
    assert "inverse_kinematics_failed" in result["error"]


def test_grasp_approach_probe_seeds_pregrasp_ik_from_collision_free_terminal_branch():
    model, arguments = _grasp_approach_probe_fixture()
    model.limits = np.tile([-2., 1.], (7, 1))
    warm_starts = []
    model.solver = SimpleNamespace(
        compute_inverse_kinematics=lambda *_args, **kwargs: (
            warm_starts.append(np.asarray(kwargs["warm_start"], dtype=float).copy()),
            (np.asarray(kwargs["warm_start"], dtype=float), True),
        )[1]
    )
    model.qualify = lambda waypoints, *_args, initial_joints, initial_pose, **_kwargs: {
        "start_joints": np.asarray(initial_joints).tolist(),
        "steps": [{"joints": np.asarray(initial_joints).tolist(), "stage": "grasp"}],
    }

    result = model.qualify_grasp_approach(arguments)

    assert result["status"] == "available"
    midpoint = np.full(7, -0.5)
    assert any(np.allclose(seed, midpoint) for seed in warm_starts[2:])


@pytest.mark.parametrize("value", [True, 0, 33, "8", 2.5])
def test_acquire_probe_terminal_seed_count_rejects_invalid_values(value):
    with pytest.raises(PhaseMotionError) as captured:
        acquire_probe_terminal_seed_count({"acquire_probe_terminal_seed_count": value})
    assert captured.value.code == "invalid_motion_configuration"


def test_obstructed_final_gripper_pose_rejects_before_any_ik_search():
    model, arguments = _grasp_approach_probe_fixture()
    checks, receipts = [], []

    def blocked(pose, source):
        checks.append((pose.copy(), source))
        raise PhaseMotionError("route_collision", "final_grasp: palm/table",
                               diagnostics={"stage": "final_grasp", "checked_tcp": pose.tolist()})

    model.check_final_gripper_pose = blocked
    model.solver.compute_inverse_kinematics = lambda *_a, **_k: pytest.fail("blocked endpoint must precede IK")
    model._artifact = lambda _kind, data: receipts.append(data) or "artifact://endpoint/check"
    result = model.qualify_grasp_approach(arguments)
    assert result["status"] == "unavailable" and result["world_change_started"] is False
    assert len(checks) == 2  # One preflight per axial orientation, reused across backoffs.
    assert len(receipts[0]["attempts"]) == 4
    for attempt in receipts[0]["attempts"]:
        assert attempt["collision_diagnostic"]["stage"] == "final_grasp"
        assert "checked_joints" not in attempt["collision_diagnostic"]
        assert np.array(attempt["grasp_pose_world"]).shape == (4, 4)


def test_clear_endpoint_still_requires_approach_qualification():
    model, arguments = _grasp_approach_probe_fixture()
    checks = []
    model.check_final_gripper_pose = lambda pose, _source: checks.append(pose.copy())
    model.qualify = lambda *_a, **_k: (_ for _ in ()).throw(PhaseMotionError("self_collision", "arm overlap"))
    result = model.qualify_grasp_approach(arguments)
    assert len(checks) == 2
    assert result["status"] == "unavailable"
    assert "self_collision" in result["error"]


def test_missing_palm_geometry_cannot_become_a_clear_endpoint():
    model, arguments = _grasp_approach_probe_fixture()
    model.check_final_gripper_pose = lambda *_a: (_ for _ in ()).throw(
        PhaseMotionError("palm_geometry_unavailable", "cooking failed"))
    model.solver.compute_inverse_kinematics = lambda *_a, **_k: pytest.fail("missing geometry must precede IK")
    result = model.qualify_grasp_approach(arguments)
    assert result["status"] == "unavailable"
    assert "palm_geometry_unavailable" in result["error"]


def test_approach_collision_geometry_stays_in_private_receipt():
    model, arguments = _grasp_approach_probe_fixture()
    diagnostic = {"evidence_kind": "collision_model_overlap", "frame_id": "world",
                  "checked_joints": [0.] * 7, "obstacle_path": "/World/table/mesh"}
    saved = []

    def collide(*_args, **_kwargs):
        raise PhaseMotionError("route_collision", "model overlaps /World/table/mesh", diagnostics=diagnostic)

    model._collisions = collide
    model._artifact = lambda _kind, value: saved.append(value) or "artifact://diagnostic/collision"
    result = model.qualify_grasp_approach(arguments)
    assert result["status"] == "unavailable"
    assert result["world_change_started"] is False
    assert all(item["collision_diagnostic"] == diagnostic for item in saved[0]["attempts"])
    assert "collision_diagnostic" not in result
    assert result["feasibility_ref"] == "artifact://diagnostic/collision"
    assert "/World/table/mesh" not in result["error"]
    assert "/World/table/mesh" in saved[0]["attempts"][0]["error"]


def test_route_qualification_can_start_from_probe_seed_without_reading_live_joints():
    model = IsaacPhaseMotion.__new__(IsaacPhaseMotion)
    model.config = config()
    model.hand_from_tcp = np.eye(4)
    model.limits = np.tile([-3., 3.], (7, 1))
    model.joints = lambda: (_ for _ in ()).throw(AssertionError("live joints should not be read"))
    model.tcp = lambda joints: pose_matrix([float(joints[0]), 0., 1.], [0., 0., 0., 1.])
    model.solver = SimpleNamespace(
        compute_inverse_kinematics=lambda _frame, position, *_args, **_kwargs:
        (np.r_[position[0], np.zeros(6)], True)
    )
    model._collisions = lambda *_args, **_kwargs: None
    initial = np.r_[.02, np.zeros(6)]
    pre = model.tcp(initial)
    desired = pose_matrix([.04, 0., 1.], [0., 0., 0., 1.])

    route = model.qualify(
        [(desired, 0., "grasp")],
        "/World/source",
        np.eye(4),
        "acquire",
        initial_joints=initial,
        initial_pose=pre,
    )

    assert route["start_joints"] == pytest.approx(initial)
    assert route["steps"][-1]["joints"][0] == pytest.approx(.04)


def test_grasp_probe_preserves_capture_and_real_workspace_rejection_before_ik():
    model, arguments = _grasp_approach_probe_fixture()
    model.config = config()
    target = arguments["manipulation_target"]
    target["grasp_frame"]["position_m"] = [-.262553, -.342018, .750917]
    target["approach_direction"]["vector"] = [.403409, -.659505, .634282]
    evidence = []
    model._artifact = lambda kind, value: evidence.append((kind, value)) or "artifact://probe/rejected"
    model.solver.compute_inverse_kinematics = lambda *_a, **_k: pytest.fail("workspace rejection precedes IK")
    model.qualify = lambda *_a, **_k: pytest.fail("no full route or controller call is allowed")

    result = model.qualify_grasp_approach(arguments)

    assert result["status"] == "unavailable"
    saved = evidence[0][1]
    for key in ("candidate_ref", "observation_ref", "scene_revision", "frame_id", "calibration_ref"):
        assert saved[key] == arguments[key]
    assert saved["failure_counts"] == {"workspace_violation": 8}
    assert saved["workspace_frame_id"] == "world"
    assert saved["motion_authorized"] is False
    assert saved["world_change_started"] is False
    assert len(saved["attempts"]) == 8
    heights = [attempt["pregrasp_position_world_m"][2] for attempt in saved["attempts"]]
    assert heights == pytest.approx([.674803, .636746] * 4, abs=1e-6)
    for attempt in saved["attempts"]:
        desired = pose_matrix(attempt["grasp_position_world_m"], [0., 0., 0., 1.])
        corridor = (attempt["approach_distance_m"], 0., 0.)
        route = acquire_route_waypoints(
            pose_matrix([0., 0., 1.], [0., 0., 0., 1.]), desired,
            attempt["approach_direction_world"], .04, [1., 0., 0., 0.], corridor, model.config,
        )
        full_pre = next(pose for pose, _, stage in route if stage == "approach")
        assert full_pre[:3, 3] == pytest.approx(attempt["pregrasp_position_world_m"])


def test_grasp_probe_uses_real_short_route_qualification_without_live_state_changes():
    model, arguments = _grasp_approach_probe_fixture()
    model.config = {**config(), "acquire_axial_symmetry_angles_rad": [0.]}
    arguments["observation_model"] = {}
    model.tcp = lambda joints: pose_matrix(joints[:3], [0., 0., 0., 1.])
    model.solver.compute_inverse_kinematics = lambda _frame, position, *_a, **_k: (
        np.r_[position, np.zeros(4)], True
    )
    checked = []
    model._collisions = lambda joints, *_a, **_k: checked.append(joints.copy())
    saved = []
    model._artifact = lambda _kind, value: saved.append(value) or "artifact://probe/accepted"
    before = deepcopy(arguments)

    result = model.qualify_grasp_approach(arguments)

    assert result["status"] == "available"
    assert arguments == before
    assert checked
    assert saved[0]["status"] == "available"
    assert saved[0]["motion_authorized"] is False
    assert saved[0]["world_change_started"] is False
    assert {s["stage"] for s in saved[0]["route"]["steps"]} == {"grasp", "close"}
    assert saved[0]["route"]["steps"][-1]["joints"][:3] == pytest.approx([.1, 0., .9])


def test_route_qualification_rejects_probe_seed_pose_that_disagrees_with_fk():
    model = IsaacPhaseMotion.__new__(IsaacPhaseMotion)
    model.config = config()
    model.hand_from_tcp = np.eye(4)
    model.limits = np.tile([-3., 3.], (7, 1))
    model.tcp = lambda _joints: pose_matrix([0., 0., 1.], [0., 0., 0., 1.])
    wrong = pose_matrix([.1, 0., 1.], [0., 0., 0., 1.])

    with pytest.raises(PhaseMotionError, match="same kinematic state") as captured:
        model.qualify(
            [(wrong, 0., "grasp")],
            "/World/source",
            np.eye(4),
            "acquire",
            initial_joints=np.zeros(7),
            initial_pose=wrong,
        )

    assert captured.value.code == "invalid_initial_motion_state"


def test_missing_measured_process_feature_is_rejected():
    with pytest.raises(PhaseMotionError, match="tip_offset_m"):
        process_waypoints("pour", {"tilt_rad": .87, "hold_s": .6}, np.eye(4), np.eye(4), np.eye(4),
                          {"process_frame": {}}, config())


def test_support_contact_window_covers_first_execution_interpolation_only():
    supported = pose_matrix([.1, 0., .8], [0., 0., 0., 1.])
    first = supported.copy()
    first[2, 3] += .001
    assert support_contact_allowed("lift", first, supported, .008)
    first[0, 3] += .012  # Closing/releasing may slide the object on its support.
    assert support_contact_allowed("lift", first, supported, .008)
    assert support_contact_allowed("lower", first, supported, .008)
    far = supported.copy()
    far[2, 3] += .012
    assert not support_contact_allowed("lift", far, supported, .008)
    below = supported.copy()
    below[2, 3] -= .004
    assert not support_contact_allowed("lower", below, supported, .008)
    assert not support_contact_allowed("transport", first, supported, .008)


def test_joint_segment_bounds_speed_and_acceleration():
    start = np.zeros(7)
    goal = np.array([.1, -.04, 0., 0., .03, .2, 0.])
    dt = .005
    samples = np.array([start, *smooth_joint_segment(start, goal, dt, .4, .8), goal])
    velocity = np.diff(samples, axis=0) / dt
    acceleration = np.diff(velocity, axis=0) / dt
    assert np.max(np.abs(velocity)) <= .4
    assert np.max(np.abs(acceleration)) <= .8
    assert samples[-2] == pytest.approx(goal)


def test_continuous_circle_retimes_limits_without_stopping_at_each_knot():
    from isaacsim_lab.phase_motion import continuous_joint_path

    angles = np.linspace(0., 4.5 * np.pi, 285)
    points = np.column_stack((.03 * np.cos(angles), .03 * np.sin(angles)))
    dt = 1 / 60
    frames = continuous_joint_path(points, dt, 4.5, .4, .8)
    samples = np.vstack((points[0], frames, frames[-1]))
    velocity = np.diff(samples, axis=0) / dt
    acceleration = np.diff(np.vstack((np.zeros((1, 2)), velocity)), axis=0) / dt
    assert np.max(np.abs(velocity)) <= .4
    assert np.max(np.abs(acceleration)) <= .8
    speed = np.linalg.norm(velocity, axis=1)
    assert np.min(speed[len(speed)//4:3*len(speed)//4]) > .01
    assert frames[-1] == pytest.approx(points[-1])


def test_measured_feature_target_removes_grip_tilt_bias_without_axial_roll_command():
    from isaacsim_lab.phase_motion import measured_feature_target

    tcp = pose_matrix([.2, .1, 1.], Rotation.from_euler("x", .4).as_quat())
    nominal = pose_matrix([0., 0., -.1], [0., 0., 0., 1.])
    measured = pose_matrix([.002, 0., -.1], Rotation.from_euler("xy", [.035, -.01]).as_quat())
    tool = {"tip_offset_m": [0., 0., -.125], "tip_axis_local": [0., 0., -1.]}
    goal = measured_feature_target(tcp, nominal, measured, tool)
    expected, actual = tcp @ nominal, goal @ measured
    tip, axis = np.asarray(tool["tip_offset_m"]), np.asarray(tool["tip_axis_local"])
    assert actual[:3, 3] + actual[:3, :3] @ tip == pytest.approx(expected[:3, 3] + expected[:3, :3] @ tip)
    assert actual[:3, :3] @ axis == pytest.approx(expected[:3, :3] @ axis)
    rolled = measured.copy()
    rolled[:3, :3] = measured[:3, :3] @ Rotation.from_euler("z", .8).as_matrix()
    assert measured_feature_target(tcp, nominal, rolled, tool) == pytest.approx(goal)


def test_payload_boxes_cover_only_observed_points_without_mesh_access():
    from isaacsim_lab.phase_motion import observed_point_boxes
    z = np.linspace(0., .1, 100)
    points = np.column_stack((.04-.3*z, np.zeros(100), z))
    boxes = observed_point_boxes(points)
    for sample in points:
        assert any(np.all(sample >= low) and np.all(sample <= high) for low, high in boxes)
    assert boxes[-1][1][0] < .014


def test_release_qualification_uses_expected_supported_body_without_scene_mutation():
    model = IsaacPhaseMotion.__new__(IsaacPhaseMotion)
    model.config = config()
    model.body_from_observed = {"/World/source": np.eye(4)}
    model.hand_from_tcp = np.eye(4)
    model.joints = lambda: np.zeros(7)
    model.tcp = lambda *_: pose_matrix([0., 0., 1.], [0., 0., 0., 1.])
    model.limits = np.tile([-3., 3.], (7, 1))
    model.solver = SimpleNamespace(compute_inverse_kinematics=lambda *_a, **_k: (np.zeros(7), True))
    calls = []
    model._collisions = lambda *args, **kwargs: calls.append((args, kwargs))
    supported = pose_matrix([.1, .1, .8], [0., 0., 0., 1.])
    model.qualify([(model.tcp(), .1, "release"), (model.tcp(), .1, "retreat")],
                  "/World/selected", np.eye(4), "place", supported)
    assert calls
    assert all(call[1]["released_pose"] is supported for call in calls)


def test_pose_interpolation_bounds_both_translation_and_rotation():
    start = np.eye(4)
    finish = pose_matrix([.04, .03, .02], Rotation.from_euler("z", .4).as_quat())
    poses = [start, *interpolate_pose(start, finish, .01, .04)]
    for previous, current in zip(poses, poses[1:]):
        assert np.linalg.norm(current[:3, 3] - previous[:3, 3]) <= .010001
        assert Rotation.from_matrix(previous[:3, :3].T @ current[:3, :3]).magnitude() <= .040001
    assert poses[-1] == pytest.approx(finish)


def test_collision_between_endpoints_rejects_entire_route():
    model = IsaacPhaseMotion.__new__(IsaacPhaseMotion)
    model.config = config()
    model.body_from_observed = {"/World/source": np.eye(4)}
    model.hand_from_tcp = np.eye(4)
    model.joints = lambda: np.zeros(7)
    model.tcp = lambda *_: pose_matrix([0., 0., 1.], [0., 0., 0., 1.])
    model.limits = np.tile([-3., 3.], (7, 1))
    def inverse(_frame, position, *_args, **_kwargs):
        return np.r_[position[0], np.zeros(6)], True
    model.solver = SimpleNamespace(compute_inverse_kinematics=inverse)
    samples = []
    def collide(joints, *_args, **_kwargs):
        samples.append(float(joints[0]))
        if .035 <= joints[0] <= .065:
            raise PhaseMotionError("route_collision", "obstacle between endpoints",
                                   diagnostics={"checked_joints": joints.tolist()})
    model._collisions = collide
    goal = pose_matrix([.1, 0., 1.], [0., 0., 0., 1.])
    progress = []
    with pytest.raises(PhaseMotionError, match="between endpoints") as captured:
        model.qualify([(goal, 0., "approach")], "/World/source", np.eye(4), "acquire",
                      progress=lambda stage, status, **details: progress.append((stage, status, details)))
    assert progress == [("approach", "started", {})]
    assert any(.035 <= value <= .065 for value in samples)
    assert max(samples) < .1
    assert "checked TCP=" in str(captured.value)
    assert "checked joints=" in str(captured.value)
    assert captured.value.diagnostics["checked_joints"][0] == pytest.approx(samples[-1])


def test_discontinuous_primary_ik_is_rejected_when_nearby_recovery_fails(monkeypatch):
    import isaacsim_lab.phase_motion as phase_motion

    model = IsaacPhaseMotion.__new__(IsaacPhaseMotion)
    model.config = config()
    model.hand_from_tcp = np.eye(4)
    model.joints = lambda: np.zeros(7)
    model.tcp = lambda joints=None: pose_matrix(
        [0. if joints is None else float(np.asarray(joints)[0]), 0., 1.],
        [0., 0., 0., 1.],
    )
    model.limits = np.tile([-5., 5.], (7, 1))
    model.solver = SimpleNamespace(compute_inverse_kinematics=lambda *_a, **_k:
                                   (np.r_[4.201, np.zeros(6)], True))
    monkeypatch.setattr(
        phase_motion,
        "local_inverse_kinematics",
        lambda *_a, **_k: (np.r_[.2, np.zeros(6)], False),
    )
    model._collisions = lambda *_a, **_k: pytest.fail("discontinuous IK must not reach collision sampling")

    target = pose_matrix([.01, 0., 1.], [0., 0., 0., 1.])
    with pytest.raises(PhaseMotionError) as captured:
        model.qualify([(target, 0., "transit_cross")], "/World/source", np.eye(4), "acquire")

    assert captured.value.code == "ik_discontinuity"
    assert "4.201000 rad" in str(captured.value)
    assert "configured maximum 0.500000 rad" in str(captured.value)


def test_nearby_ik_replaces_discontinuous_primary_solution(monkeypatch):
    import isaacsim_lab.phase_motion as phase_motion

    model = IsaacPhaseMotion.__new__(IsaacPhaseMotion)
    model.config = config()
    model.hand_from_tcp = np.eye(4)
    model.joints = lambda: np.zeros(7)
    model.tcp = lambda joints=None: pose_matrix(
        [0. if joints is None else float(np.asarray(joints)[0]), 0., 1.],
        [0., 0., 0., 1.],
    )
    model.limits = np.tile([-5., 5.], (7, 1))
    model.solver = SimpleNamespace(compute_inverse_kinematics=lambda *_a, **_k:
                                   (np.r_[4.201, np.zeros(6)], True))
    monkeypatch.setattr(
        phase_motion,
        "local_inverse_kinematics",
        lambda *_a, **_k: (np.r_[.1, np.zeros(6)], True),
    )
    checked = []
    model._collisions = lambda joints, *_a, **_k: checked.append(np.asarray(joints).copy())

    target = pose_matrix([.01, 0., 1.], [0., 0., 0., 1.])
    route = model.qualify([(target, 0., "transit_cross")], "/World/source", np.eye(4), "acquire")

    assert route["steps"][-1]["joints"] == pytest.approx([.1, 0., 0., 0., 0., 0., 0.])
    assert checked
    assert max(float(np.max(np.abs(value))) for value in checked) <= .1


@pytest.mark.parametrize("outcome", ["nearby", "unavailable", "discontinuous", "outside_limits", "collision"])
def test_place_transport_requalifies_a_primary_solution_outside_joint_limits(monkeypatch, outcome):
    import isaacsim_lab.phase_motion as phase_motion

    model = IsaacPhaseMotion.__new__(IsaacPhaseMotion)
    model.config = config()
    model.hand_from_tcp = np.eye(4)
    model.joints = lambda: np.zeros(7)
    model.tcp = lambda joints: pose_matrix([joints[0], 0., 1.], [0., 0., 0., 1.])
    model.limits = np.tile([-1., 1.], (7, 1))
    model.limits[-1, 1] = .1

    def inverse(_frame, position, *_args, **_kwargs):
        return np.r_[position[0], np.zeros(5), 0. if position[0] <= .015 else .11], True

    model.solver = SimpleNamespace(compute_inverse_kinematics=inverse)
    local = phase_motion.local_inverse_kinematics
    seeds, checked = [], []

    def solve(forward, target, seed, limits, tolerance):
        seeds.append(seed.copy())
        if outcome == "unavailable":
            return seed.copy(), False
        if outcome == "discontinuous":
            return np.r_[.02, .6, np.zeros(5)], True
        if outcome == "outside_limits":
            return np.r_[.02, np.zeros(5), .11], True
        return local(forward, target, seed, limits, tolerance)

    def collide(joints, _source, _contact, attached, *_args, **_kwargs):
        assert attached
        assert joints[-1] <= .1
        checked.append(joints.copy())
        if outcome == "collision" and joints[0] > .015:
            raise PhaseMotionError("route_collision", "transport obstacle")

    monkeypatch.setattr(phase_motion, "local_inverse_kinematics", solve)
    model._collisions = collide
    waypoints = [(model.tcp([x]), 0., "transport") for x in (.01, .02)]
    if outcome == "nearby":
        route = model.qualify(waypoints, "/World/source", np.eye(4), "place")
        assert route["steps"][-1]["joints"] == pytest.approx([.02, *np.zeros(6)])
        assert checked[-1][0] == pytest.approx(.02)
    else:
        with pytest.raises(PhaseMotionError) as captured:
            model.qualify(waypoints, "/World/source", np.eye(4), "place")
        assert captured.value.code == ("route_collision" if outcome == "collision" else "joint_limit_violation")
        if outcome != "collision":
            assert checked[-1][0] == pytest.approx(.01)
    assert len(seeds) == 1
    assert seeds[0] == pytest.approx([.01, *np.zeros(6)])


@pytest.mark.parametrize("stage", ["transport", "process"])
@pytest.mark.parametrize("blocked", [False, True])
def test_pour_tool_path_refines_coarse_warm_start_and_checks_corrected_sweep(stage, blocked):
    from isaacsim_lab.phase_motion import tool_feature_errors

    model, _arguments = _pour_preparation_fixture()
    model.config["joint_step_rad"] = .004
    seed = model.joints()
    desired = model.tcp(seed)
    desired[:3, :3] = Rotation.from_rotvec([.015, .015, .012]).as_matrix()
    tool = {"tip_offset_m": [0., 0., .06], "tip_axis_local": [0., 0., 1.]}
    before = tool_feature_errors(model.tcp(seed), desired, tool)
    assert before[0] < model.config["position_tolerance_m"]
    assert before[1] > .02
    primary_calls, checked = [], []

    def coarse_inverse(_frame, position, quaternion, *, warm_start, **_kwargs):
        # The native SDK can accept the seed at its coarse orientation tolerance
        # although the measured tool-axis angle still exceeds the final limit.
        primary_calls.append(warm_start.copy())
        target_rotation = Rotation.from_quat(np.roll(quaternion, -1))
        assert np.max(np.abs(target_rotation.as_rotvec())) < .02
        assert np.linalg.norm(np.asarray(position) - model.tcp(warm_start)[:3, 3]) < .002
        return warm_start.copy(), True

    def collision(joints, _source, _contact, attached, *_args, **kwargs):
        assert attached and kwargs["held_fingers"]
        checked.append(joints.copy())
        if blocked and joints[3] > .004:
            raise PhaseMotionError("payload_collision", "corrected swept payload meets the beaker")

    model.solver.compute_inverse_kinematics = coarse_inverse
    model._collisions = collision
    if blocked:
        with pytest.raises(PhaseMotionError, match="corrected swept payload") as error:
            model.qualify([(desired, .2, stage)], "/World/source", np.eye(4), "pour",
                          initial_joints=seed, path_tool_frame=tool)
        assert error.value.code == "payload_collision"
    else:
        route = model.qualify([(desired, .2, stage)], "/World/source", np.eye(4), "pour",
                              initial_joints=seed, path_tool_frame=tool)
        goal = np.asarray(route["steps"][-1]["joints"])
        assert model.tcp(goal) == pytest.approx(desired, abs=1e-6)
        assert tool_feature_errors(model.tcp(goal), desired, tool) == pytest.approx([0., 0.], abs=1e-6)
        assert route["steps"][-1]["hold_s"] == .2
        assert len(checked) >= 3
        assert checked[-1] == pytest.approx(goal)
    assert len(primary_calls) == 1
    assert checked and np.max(np.abs(checked[0] - seed)) <= .004
    assert model.joints() == pytest.approx(seed)


@pytest.mark.parametrize("primary_kind", ["nearby", "large_jump", "outside_limits", "failed"])
def test_pour_refinement_seeds_valid_nearby_primary_and_checks_from_measured(monkeypatch, primary_kind):
    import isaacsim_lab.phase_motion as phase_motion

    model, _arguments = _pour_preparation_fixture()
    start = model.joints()
    target_q = start.copy()
    target_q[0] = .009
    target_q[3:6] = [.01, -.01, .01]
    target = model.tcp(target_q)
    primary = target_q.copy()
    if primary_kind == "large_jump":
        primary[-1] = model.config["maximum_waypoint_joint_delta_rad"] + .1
    elif primary_kind == "outside_limits":
        model.limits[-1, 1] = .02
        primary[-1] = .03
    model.solver.compute_inverse_kinematics = lambda *_a, **_k: (primary, primary_kind != "failed")
    actual_local, seeds, checks = phase_motion.local_inverse_kinematics, [], []

    def local(forward, desired, seed, *args):
        seeds.append(seed.copy())
        return actual_local(forward, desired, seed, *args)

    model._collisions = lambda joints, *_a, **_k: checks.append(joints.copy())
    monkeypatch.setattr(phase_motion, "local_inverse_kinematics", local)
    route = model.qualify([(target, 0., "transport")], "/World/source", np.eye(4), "pour",
                          initial_joints=start, path_tool_frame={"tip_offset_m": [0., 0., .06]})
    assert len(seeds) == 1
    assert seeds[0] == pytest.approx(primary if primary_kind == "nearby" else start)
    goal = np.asarray(route["steps"][-1]["joints"])
    assert model.tcp(goal) == pytest.approx(target, abs=1e-6)
    assert checks[-1] == pytest.approx(goal)
    assert np.max(np.abs(goal - start)) <= model.config["maximum_waypoint_joint_delta_rad"]
    assert model.joints() == pytest.approx(start)


def test_dense_collision_sampling_does_not_add_execution_stops():
    model = IsaacPhaseMotion.__new__(IsaacPhaseMotion)
    model.config = config()
    model.body_from_observed = {"/World/source": np.eye(4)}
    model.hand_from_tcp = np.eye(4)
    model.joints = lambda: np.zeros(7)
    model.tcp = lambda *_: pose_matrix([0., 0., 1.], [0., 0., 0., 1.])
    model.limits = np.tile([-3., 3.], (7, 1))
    model.solver = SimpleNamespace(compute_inverse_kinematics=lambda _frame, p, *_a, **_k:
                                  (np.r_[p[0] * 10., np.zeros(6)], True))
    checks = []
    model._collisions = lambda joints, *_a, **_k: checks.append(joints.copy())
    target = pose_matrix([.02, 0., 1.], [0., 0., 0., 1.])
    coarse = model.qualify([(target, .6, "approach")], "/World/source", np.eye(4), "acquire")
    coarse_count = len(checks)
    checks.clear()
    model.config["joint_step_rad"] /= 10
    progress = []
    dense = model.qualify([(target, .6, "approach")], "/World/source", np.eye(4), "acquire",
                          progress=lambda stage, status, **details: progress.append((stage, status, details)))
    assert progress == [("approach", "started", {}), ("approach", "completed", {"qualified_steps": 2})]
    assert len(checks) > coarse_count
    assert dense == coarse
    assert len(dense["steps"]) == 2
    assert dense["steps"][-1]["hold_s"] == .6


def execution_fixture(monkeypatch):
    monkeypatch.setitem(sys.modules, "isaacsim.core.utils.types", SimpleNamespace(
        ArticulationAction=lambda **value: SimpleNamespace(**value)))
    model = IsaacPhaseMotion.__new__(IsaacPhaseMotion)
    model.config = config()
    model.scene = {
        "initial_joint_positions": np.zeros(7).tolist(),
        "initial_gripper_positions": [.04, .04],
    }
    model.body_from_observed = {"/World/source": np.eye(4)}
    model.dt = .01
    model.profile = SimpleNamespace(object_lift_threshold_m=.04)
    model.joint_indices = list(range(7))
    model.limits = np.tile([-3., 3.], (7, 1))
    positions = np.r_[np.zeros(7), .04, .04]
    commands, artifacts = [], []
    robot = SimpleNamespace()
    robot.get_joint_positions = lambda: positions.copy()
    robot.get_dof_index = lambda name: {"panda_finger_joint1": 7, "panda_finger_joint2": 8}[name]
    robot.apply_action = lambda action: commands.append(action.joint_positions.copy())
    robot.get_articulation_controller = lambda: robot
    world = SimpleNamespace(current_time=0., steps=0, play=lambda: None)
    callbacks = {}
    world.physics_callbacks = callbacks
    world.add_physics_callback = lambda name, callback: callbacks.update({name: callback})
    world.remove_physics_callback = lambda name: callbacks.pop(name)
    def step(**_kwargs):
        for callback in callbacks.values():
            callback(model.dt)
        positions[:] = commands[-1]
        world.current_time += model.dt
        world.steps += 1
    world.step = step
    model.world, model.robot = world, robot
    model._test_commands_ref = commands
    model._test_positions_ref = positions
    model.session = SimpleNamespace(current_scene_revision=lambda: "scene-1", resolve=lambda _key: None,
                                    app=SimpleNamespace(is_running=lambda: True))
    body = pose_matrix([.1, 0., .9], [0., 0., 0., 1.])
    tcp = pose_matrix([.1, 0., 1.], [0., 0., 0., 1.])
    model.tcp = lambda *_: tcp.copy()
    model._collisions = lambda *_, **__: None
    model.body_pose = lambda _: body.copy()
    model.body = lambda _: SimpleNamespace(prim_path="/World/source/mesh", get_linear_velocity=lambda: np.zeros(3))
    model._acquire_support_reader = lambda _: None
    # The fingers contact another object; this must not establish possession.
    model.sensors = [SimpleNamespace(get_current_frame=lambda: {
        "time": world.current_time, "contacts": [{"body0": "/World/wrong/mesh", "body1": "/World/Franka/finger", "impulse": [1., 0., 0.]}]})] * 2
    def artifact(kind, value):
        artifacts.append((kind, value))
        return "artifact://labutopia/phase-feedback/example.json"
    model._artifact = artifact
    arguments = {"operation": "acquire", "scene_revision": "scene-1", "entity_ref": "entity://source", "phase_route": {
        "operation": "acquire", "scene_revision": "scene-1", "start_joints": np.zeros(7).tolist(),
        "source_path": "/World/source", "original_return_pose": body.tolist(), "tcp_from_object": (np.linalg.inv(tcp) @ body).tolist(),
        "start_object_pose": body.tolist(), "target": {}, "body_from_observed": np.eye(4).tolist(),
        "steps": [{"joints": np.zeros(7).tolist(), "stage": "close", "hold_s": .1,
                   "allow_contact": True, "attached": False, "support_contact": False},
                  {"joints": [.1, 0., 0., 0., 0., 0., 0.], "stage": "lift", "hold_s": .1,
                   "allow_contact": True, "attached": True, "support_contact": False}]}}
    return model, arguments, commands, artifacts


def test_wrong_entity_contact_never_starts_lift(monkeypatch):
    model, arguments, commands, artifacts = execution_fixture(monkeypatch)
    result = model.execute(arguments, Event())
    assert result["failure_code"] == "grasp_not_confirmed"
    assert not result["operation_completed"]
    assert all(command[0] == 0. for command in commands)
    assert artifacts[-1][1]["failure_code"] == "grasp_not_confirmed"
    assert not model.world.physics_callbacks


def test_known_lost_grasp_opens_and_reverses_to_observation_home(monkeypatch):
    model, arguments, commands, artifacts = execution_fixture(monkeypatch)

    def contact_frame():
        arm_at_grasp = model._test_positions_ref[0] <= 1e-9
        fingers_closed = np.min(model._test_positions_ref[7:]) < .035
        contacts = ([{
            "body0": "/World/source/mesh",
            "body1": "/World/Franka/finger",
            "impulse": [1., 0., 0.],
        }] if arm_at_grasp and fingers_closed else [])
        return {"time": model.world.current_time, "contacts": contacts}

    model.sensors = [SimpleNamespace(get_current_frame=contact_frame)] * 2

    result = model.execute(arguments, Event())

    assert result["status"] == "failed"
    assert result["outcome_known"] is True
    assert result["failure_code"] == "physical_grasp_lost"
    assert result["possession_state"] == "empty"
    assert result["object_support_state"] == "on_support"
    assert result["returned_to_safe_pose"] is True
    assert result["observation_ready"] is True
    assert result["requires_replan"] is True
    assert result["recommended_action"] == "refresh_perception_before_motion"
    assert artifacts[-1][1]["returned_to_safe_pose"] is result["returned_to_safe_pose"]
    assert artifacts[-1][1]["observation_ready"] is result["observation_ready"]
    assert model._test_positions_ref[:7] == pytest.approx(np.zeros(7))
    assert model._test_positions_ref[7:] == pytest.approx([.04, .04])
    assert any(sample["stage"] == "recovery_retreat" for sample in artifacts[-1][1]["samples"])
    assert commands


@pytest.mark.parametrize("case", ["landed", "tipped", "unloaded_table", "stale_table", "retreat_blocked"])
def test_displaced_grasp_loss_replans_only_after_stable_supported_landing(monkeypatch, case):
    model, arguments, commands, artifacts = execution_fixture(monkeypatch)
    arguments["intent"] = {"task_id": "mixture"}
    model.config["settle_s"] = 3 * model.dt
    positions = model._test_positions_ref
    original = np.asarray(arguments["phase_route"]["original_return_pose"])
    dropped_at = None

    def contact_frame():
        nonlocal dropped_at
        if dropped_at is None and positions[0] > 0.:
            dropped_at = model.world.steps
        touching = dropped_at is None and np.min(positions[7:]) < .035
        contacts = ([{"body0": "/World/source/mesh", "body1": "/World/Franka/finger",
                      "impulse": [1., 0., 0.]}] if touching else [])
        return {"time": model.world.current_time, "contacts": contacts}

    def body_pose(_):
        pose = original.copy()
        if dropped_at is not None:
            pose[0, 3] += .06
            pose[2, 3] += .025 if model.world.steps - dropped_at < 2 else 0.
            pose[:3, :3] = Rotation.from_euler("x" if case == "tipped" else "z", .45).as_matrix()
        return pose

    def support(after):
        grounded = model.world.steps - dropped_at >= 2 and case != "unloaded_table"
        return {"upward_force_n": float(grounded), "weight_n": 1.,
                "timestamp_s": after if case == "stale_table" else model.world.current_time}

    def collisions(arm, source, allow_contact, *_args, **_kwargs):
        if dropped_at is not None:
            assert not allow_contact, "every recovery sweep must include the displaced bottle"
            if case == "retreat_blocked" and arm[0] < positions[0]:
                raise PhaseMotionError("route_collision", "displaced bottle obstructs return")

    model.body_pose = body_pose
    model.sensors = [SimpleNamespace(get_current_frame=contact_frame)] * 2
    model._acquire_support_reader = lambda _source: support
    model._collisions = collisions
    result = model.execute(arguments, Event())

    feedback = artifacts[-1][1]
    assert result["failure_code"] == "physical_grasp_lost"
    assert result["operation_completed"] is False
    landing = [s for s in feedback["samples"] if s["stage"] == "recovery_landing"]
    assert len(landing) >= 3
    assert all(s["joints"] == landing[0]["joints"] and s["finger_target_m"] == landing[0]["finger_target_m"]
               for s in landing)
    if case == "landed":
        assert result["requires_replan"] and result["observation_ready"]
        assert result["recommended_action"] == "refresh_perception_before_motion"
        assert result["possession_state"] == "empty" and result["object_support_state"] == "on_support"
        assert result["measurements"]["return_error_m"] == pytest.approx(.06)
        assert np.asarray(feedback["recovery_landing_pose"]) == pytest.approx(body_pose(None))
        assert all(s["support_contact"]["upward_force_n"] == 1. for s in landing[-3:])
        assert commands[-1] == pytest.approx(np.r_[np.zeros(7), .04, .04])
        site = model._recovery_return_sites[("mixture", "/World/source")]
        assert site["body_pose"] == pytest.approx(original)
        assert site["feedback_ref"] in result["artifact_refs"]
    else:
        assert not model._recovery_return_sites
        assert result["status"] == "unknown" and not result.get("requires_replan")
        if case == "retreat_blocked":
            assert feedback["recovery_failure_code"] == "route_collision"
        else:
            assert not any(s["stage"] == "recovery_open" for s in feedback["samples"])


def test_reacquire_uses_new_capture_and_places_at_first_site_in_new_model_frame():
    model, arguments = _pour_preparation_fixture()
    source = arguments["manipulation_target"]["entity_prim_path"]
    site = pose_matrix([0., 0., .8], Rotation.from_euler("z", .1).as_quat())
    measured_body = pose_matrix([.06, 0., .8], Rotation.from_euler("z", .4).as_quat())
    new_frame = pose_matrix([.004, .003, 0.], Rotation.from_euler("z", -.2).as_quat())
    captured = measured_body @ new_frame
    model._recovery_return_sites[("mixture", source)] = {
        "body_pose": site, "feedback_ref": "artifact://labutopia/phase-feedback/first.json",
    }
    model.bind_observed_model = lambda *_args: (captured.copy(), new_frame.copy())
    model.observed_pose = lambda _: captured.copy()
    model.body_pose = lambda _: measured_body.copy()
    model.config.update(acquire_route_strategies=["direct"], acquire_route_selection="first_feasible")
    arguments.pop("held_invocation_ref")
    arguments.pop("phase_route")
    arguments.update(observation_model={}, scene_revision="fresh", intent={"task_id": "mixture"})
    acquisition, _ = model.prepare(arguments)
    assert np.asarray(acquisition["original_return_pose"]) == pytest.approx(captured)
    assert np.asarray(acquisition["placement_return_pose"]) == pytest.approx(site @ new_frame)
    assert np.asarray(acquisition["start_object_pose"]) == pytest.approx(measured_body)

    other_task, _ = model.prepare({**arguments, "intent": {"task_id": "other"}})
    assert "placement_return_pose" not in other_task
    held_args = {**arguments, "held_invocation_ref": "held://new", "phase_route": acquisition}
    pour, _ = model.prepare({**held_args, "operation": "pour"})
    place, _ = model.prepare({**held_args, "operation": "place", "phase_route": pour})
    assert place["return_site_feedback_ref"] == model._recovery_return_sites[("mixture", source)]["feedback_ref"]
    assert np.asarray(place["original_return_pose"]) == pytest.approx(site @ new_frame)
    lower = next(step for step in reversed(place["steps"]) if step["stage"] == "lower")
    lowered_body = model.tcp(np.asarray(lower["joints"])) @ np.asarray(place["tcp_from_object"]) @ np.linalg.inv(new_frame)
    assert lowered_body == pytest.approx(site)


@pytest.mark.parametrize("outcome", [
    "clears", "loaded", "stale", "unsupported", "residual", "loaded_after_open", "moves_after_open",
])
def test_failed_lift_recovery_opens_at_fixed_pose_and_retreats_only_when_clear(monkeypatch, outcome):
    model, arguments, commands, artifacts = execution_fixture(monkeypatch)
    positions = model._test_positions_ref
    original = np.asarray(arguments["phase_route"]["original_return_pose"])
    model.tcp = lambda *_: pose_matrix([.1 + positions[0], 0., 1.], [0., 0., 0., 1.])

    def body_pose(_source):
        pose = original.copy()
        if outcome == "unsupported" and positions[0] > .008:
            pose[2, 3] -= .003
        if outcome == "moves_after_open" and positions[0] > .008 and min(positions[7:]) >= .035:
            pose[0, 3] += .012
        return pose

    def contact_frame(index):
        timestamp = model.world.current_time
        closed = min(positions[7:]) < .035
        contacts = []
        if closed or (positions[0] > .008 and index == 0 and outcome in {"residual", "loaded_after_open"}):
            impulse = float(positions[0] <= 1e-9 or (
                index == 0 and positions[0] > .008
                and (outcome == "loaded" or (outcome == "loaded_after_open" and not closed))
            ))
            contacts = [{"body0": "/World/source/mesh", "body1": "/World/Franka/finger",
                         "impulse": [impulse, 0., 0.]}]
        if outcome == "stale" and positions[0] > .008 and index == 0:
            timestamp -= 3 * model.dt
        return {"time": timestamp, "contacts": contacts}

    model.body_pose = body_pose
    model.sensors = [SimpleNamespace(get_current_frame=lambda index=index: contact_frame(index))
                     for index in range(2)]
    result = model.execute(arguments, Event())

    feedback = artifacts[-1][1]
    assert result["failure_code"] == "physical_grasp_lost"
    opening_samples = [sample for sample in feedback["samples"] if sample["stage"] == "recovery_open"]
    if outcome in {"loaded", "stale", "unsupported"}:
        assert feedback["recovery_failure_code"] == "acquire_recovery_possession_uncertain"
        assert not opening_samples
        assert min(commands[-1][7:]) < .035
    else:
        assert opening_samples
        assert all(sample["joints"] == opening_samples[0]["joints"] for sample in opening_samples)
        assert min(opening_samples[-1]["finger_positions_m"]) >= .035
        if outcome == "clears":
            assert result["status"] == "failed"
            assert result["outcome_known"] and result["returned_to_safe_pose"]
            assert result["possession_state"] == "empty"
            assert positions[:7] == pytest.approx(np.zeros(7))
            assert any(sample["stage"] == "recovery_retreat" for sample in feedback["samples"])
            start = next(sample for sample in feedback["samples"] if sample["stage"] == "recovery_check")
            assert start["contact_manifold_valid"] and not start["contact_load_valid"]
            assert start["selected_contact_impulse_ns"] == [0., 0.]
            return
        assert feedback["recovery_failure_code"] == "acquire_recovery_postcondition_failed"
    assert result["status"] == "unknown"
    assert result["possession_state"] == "uncertain"
    assert not any(sample["stage"] == "recovery_retreat" for sample in feedback["samples"])


@pytest.mark.parametrize("outcome", [
    "transient", "persistent", "support_lost", "held_again", "stale", "collision", "cancelled",
])
def test_failed_lift_samples_unload_before_opening_at_fixed_pose(monkeypatch, outcome):
    model, arguments, commands, artifacts = execution_fixture(monkeypatch)
    model.config["settle_s"] = 3 * model.dt
    positions = model._test_positions_ref
    original = np.asarray(arguments["phase_route"]["original_return_pose"])
    model.tcp = lambda *_: pose_matrix([.1 + positions[0], 0., 1.], [0., 0., 0., 1.])
    cancel = Event()
    stop_time = None
    apply_action = model.robot.apply_action

    def capture_stop(action):
        nonlocal stop_time
        if stop_time is None and positions[0] > .008 and np.array_equal(action.joint_positions, positions):
            stop_time = model.world.current_time
        apply_action(action)

    def after_stop():
        return stop_time is not None and model.world.current_time > stop_time

    def contact_frame(index):
        timestamp = model.world.current_time
        settled = after_stop()
        if settled and outcome == "stale" and index == 0:
            timestamp = stop_time
        if settled and outcome == "cancelled":
            cancel.set()
        contacts = []
        if min(positions[7:]) < .035:
            impulse = 1. if positions[0] <= 1e-9 else (
                .00328 if (index == 0 and positions[0] > .008
                           and (not settled or outcome in {"persistent", "cancelled"}))
                or (settled and outcome == "held_again") else 0.
            )
            contacts = [{"body0": "/World/source/mesh", "body1": "/World/Franka/finger",
                         "impulse": [impulse, 0., 0.]}]
        return {"time": timestamp, "contacts": contacts}

    def body_pose(_source):
        pose = original.copy()
        if after_stop():
            if outcome == "support_lost":
                pose[2, 3] -= .003
            if outcome == "held_again":
                pose[0, 3] += .003
        return pose

    def collisions(arm, *_args, held_fingers=False):
        if outcome == "collision" and stop_time is not None:
            assert not held_fingers  # The fixed command uses the full finger sweep.
            assert arm == pytest.approx(positions[:7])
            raise PhaseMotionError("route_collision", "stationary pose became obstructed")

    model.body_pose = body_pose
    model._collisions = collisions
    model.robot.apply_action = capture_stop
    model.sensors = [SimpleNamespace(get_current_frame=lambda index=index: contact_frame(index))
                     for index in range(2)]
    result = model.execute(arguments, cancel)

    feedback = artifacts[-1][1]
    samples = feedback["samples"]
    check = next(sample for sample in samples if sample["stage"] == "recovery_check")
    settling = [sample for sample in samples if sample["stage"] == "recovery_settle"]
    opening = [sample for sample in samples if sample["stage"] == "recovery_open"]
    assert result["failure_code"] == "physical_grasp_lost"
    assert check["selected_contact_impulse_ns"][0] >= .00328
    assert check["selected_contact_impulse_ns"][1] == 0.
    for sample in settling:
        assert sample["joints"] == check["joints"]
        assert sample["finger_positions_m"] == check["finger_positions_m"]
        assert sample["finger_target_m"] == check["finger_positions_m"]
    if outcome == "transient":
        assert len(settling) == 2
        assert settling[0]["selected_contact_impulse_ns"] == [.00328, 0.]
        assert settling[-1]["selected_contact_impulse_ns"] == [0., 0.]
        assert opening[0]["timestamp_s"] > settling[-1]["timestamp_s"]
        assert result["outcome_known"] and result["returned_to_safe_pose"]
        assert result["possession_state"] == "empty"
    else:
        assert result["status"] == "unknown"
        assert not opening
        assert commands[-1][7:] == pytest.approx(check["finger_positions_m"])
        expected_samples = {"persistent": 3, "collision": 0}.get(outcome, 1)
        assert len(settling) == expected_samples
        assert feedback["recovery_failure_code"] == {
            "collision": "route_collision", "cancelled": "cancelled",
        }.get(outcome, "acquire_recovery_possession_uncertain")


def test_acquire_support_reader_measures_only_enabled_external_support_colliders(monkeypatch):
    report_api = object()

    class CollisionAPI:
        def __new__(cls, item):
            return item

    def prim(path, *apis, valid=True, enabled=True):
        return SimpleNamespace(
            GetPath=lambda: path, HasAPI=apis.__contains__, IsValid=lambda: valid,
            GetCollisionEnabledAttr=lambda: SimpleNamespace(Get=lambda: enabled),
        )

    body = prim("/World/source/mesh", report_api, CollisionAPI)
    table = prim("/World/table")
    table.children = [
        table, prim("/World/table/shape", CollisionAPI),
        prim("/World/table/disabled", CollisionAPI, enabled=False),
        prim("/World/table/noncollider"),
    ]
    body.children = [body, prim("/World/source/mesh/body_shape", CollisionAPI)]
    prims = {item.GetPath(): item for item in [*table.children, *body.children]}
    monkeypatch.setitem(sys.modules, "pxr", SimpleNamespace(
        PhysxSchema=SimpleNamespace(PhysxContactReportAPI=report_api),
        Usd=SimpleNamespace(PrimRange=lambda root: root.children),
        UsdPhysics=SimpleNamespace(CollisionAPI=CollisionAPI),
    ))
    view = SimpleNamespace(num_shapes=1, num_filters=1, forces=[[[.1, .2, .98]]],
                           initialize=lambda _simulation_view: None)
    view.is_physics_handle_valid = lambda: view.valid
    view.valid = True
    force_calls = []

    def matrix(*, dt):
        force_calls.append(dt)
        return view.forces

    view.get_contact_force_matrix = matrix
    view_options = []

    def bind(**kwargs):
        view_options.append(kwargs)
        return view

    monkeypatch.setitem(sys.modules, "isaacsim.core.api.sensors", SimpleNamespace(RigidContactView=bind))
    model = IsaacPhaseMotion.__new__(IsaacPhaseMotion)
    model.body = lambda _: SimpleNamespace(prim_path=body.GetPath(), get_mass=lambda: .1)
    model.stage = SimpleNamespace(GetPrimAtPath=lambda path: prims.get(path, prim(path, valid=False)))
    model.config = {"support_collision_paths": [table.GetPath(), body.GetPath(), "/World/missing"]}
    model.world = SimpleNamespace(
        current_time=1., physics_sim_view=object(), get_physics_dt=lambda: .01,
        get_physics_context=lambda: SimpleNamespace(get_gravity=lambda: ([0., 0., -1.], 9.81)),
    )
    read = model._acquire_support_reader("/World/source")
    assert view_options == [{
        "prim_paths_expr": "/World/source/mesh", "filter_paths_expr": ["/World/table/shape"],
        "prepare_contact_sensors": False, "disable_stablization": False,
    }]
    assert read(1.) is None
    assert not force_calls
    sample = read(.99)
    assert sample["support_paths"] == ["/World/table/shape"]
    assert sample["upward_force_n"] == pytest.approx(.98)
    assert sample["weight_n"] == pytest.approx(.981)
    assert force_calls == [.01]
    view.forces = [[[.1, .2, float("nan")]]]
    assert read(.99) is None
    view.forces = [[0., 0., .98]]
    assert read(.99) is None
    view.valid = False
    assert read(.99) is None


@pytest.mark.parametrize("case", [
    "supported", "shared_support", "zero", "grazing", "stale", "moving", "bilateral",
    "support_lost", "grazing_during_open", "above_seat", "low_force_clear", "low_force_open_check",
    "stale_open_finger",
])
def test_persistent_grasp_loss_requires_bottle_weight_on_verified_support(monkeypatch, case):
    model, arguments, commands, artifacts = execution_fixture(monkeypatch)
    model.config["settle_s"] = 3 * model.dt
    positions = model._test_positions_ref
    model.tcp = lambda *_: pose_matrix([.1 + positions[0], 0., 1.], [0., 0., 0., 1.])
    stopped_fingers = None
    apply_action = model.robot.apply_action
    body_pose = model.body_pose

    def opening_started():
        return stopped_fingers is not None and any(positions[7:] > stopped_fingers)

    def measured_pose(source):
        pose = body_pose(source)
        if case == "above_seat" and opening_started():
            pose[2, 3] += .0006
        return pose

    def capture_stop(action):
        nonlocal stopped_fingers
        if stopped_fingers is None and positions[0] > .008 and np.array_equal(action.joint_positions, positions):
            stopped_fingers = positions[7:].copy()
        apply_action(action)

    def contact_frame(index):
        contacts = []
        timestamp = model.world.current_time
        if case == "stale_open_finger" and opening_started():
            return {"time": timestamp - model.dt if index else timestamp, "contacts": []}
        if min(positions[7:]) < .035:
            loaded = positions[0] <= 1e-9 or (positions[0] > .008 and (
                index == 0 or (case == "bilateral" and stopped_fingers is not None)
            ))
            contacts = [{"body0": "/World/source/mesh", "body1": "/World/Franka/finger",
                         "impulse": [.005 if loaded else 0., 0., 0.]}]
        return {"time": timestamp, "contacts": contacts}

    source_body = model.body("/World/source")
    source_body.get_linear_velocity = lambda: np.array([
        0., 0., .04 if case == "moving" and stopped_fingers is not None else 0.,
    ])
    model.body = lambda _: source_body
    model.body_pose = measured_pose
    model.robot.apply_action = capture_stop
    model.sensors = [SimpleNamespace(get_current_frame=lambda index=index: contact_frame(index))
                     for index in range(2)]
    support_reads = []
    last_read_time = None

    def read(after):
        nonlocal last_read_time
        now = model.world.current_time
        upward = {"grazing": .2, "zero": 0.}.get(case, .98)
        if opening_started():
            upward = {"support_lost": 0., "grazing_during_open": .7, "above_seat": .8}.get(case, upward)
            if (case == "shared_support" and min(positions[7:]) < .035
                    or case == "low_force_clear" and min(positions[7:]) >= .035
                    or case == "low_force_open_check" and now == last_read_time):
                upward = .8
        support_reads.append(upward)
        last_read_time = now
        return {"upward_force_n": upward, "weight_n": .981,
                "timestamp_s": after if case == "stale" else now}

    model._acquire_support_reader = lambda source: read
    result = model.execute(arguments, Event())
    feedback = artifacts[-1][1]
    samples = feedback["samples"]
    opened = [sample for sample in samples if sample["stage"] == "recovery_open"]
    retreated = [sample for sample in samples if sample["stage"] == "recovery_retreat"]
    forces = [sample["support_contact"]["upward_force_n"] for sample in opened]
    assert result["failure_code"] == "physical_grasp_lost"
    if case in {"supported", "shared_support"}:
        assert opened and retreated
        assert result["outcome_known"] and result["returned_to_safe_pose"]
        assert result["possession_state"] == "empty"
        assert set(forces) == ({.98} if case == "supported" else {.8, .98})
        opening_check = next(sample for sample in samples if sample["stage"] == "recovery_open_check")
        assert opening_check["support_contact"]["upward_force_n"] == .98
        assert len(support_reads) == len(opened) + 2
    else:
        assert not retreated
        assert result["status"] == "unknown" and result["possession_state"] == "uncertain"
        first_open_failure_force = {
            "support_lost": 0., "grazing_during_open": .7, "above_seat": .8, "stale_open_finger": .98,
        }
        if case in first_open_failure_force:
            assert forces == [first_open_failure_force[case]]
            assert feedback["recovery_failure_code"] == "acquire_recovery_support_lost"
        elif case == "low_force_clear":
            assert len(opened) > 1 and forces[-1] == .8
            assert opened[-1]["contact_manifold_valid"] is False
            assert feedback["recovery_failure_code"] == "acquire_recovery_support_lost"
        elif case == "low_force_open_check":
            assert opened and set(forces) == {.98}
            opening_check = next(sample for sample in samples if sample["stage"] == "recovery_open_check")
            assert opening_check["support_contact"]["upward_force_n"] == .8
            assert feedback["recovery_failure_code"] == "acquire_recovery_postcondition_failed"
        else:
            assert not opened
            assert feedback["recovery_failure_code"] == "acquire_recovery_possession_uncertain"


def test_closure_settling_walk_is_judged_at_lift_entry_not_per_frame(monkeypatch):
    model, arguments, commands, artifacts = execution_fixture(monkeypatch)

    def contact_frame():
        arm_at_grasp = model._test_positions_ref[0] <= 1e-9
        fingers_closed = np.min(model._test_positions_ref[7:]) < .035
        contacts = ([{
            "body0": "/World/source/mesh",
            "body1": "/World/Franka/finger",
            "impulse": [1., 0., 0.],
        }] if arm_at_grasp and fingers_closed else [])
        return {"time": model.world.current_time, "contacts": contacts}

    model.sensors = [SimpleNamespace(get_current_frame=contact_frame)] * 2

    # The body walks laterally while both pads keep holding it: contact-time
    # settling motion must not stop the closure frame by frame.
    base = np.array(arguments["phase_route"]["original_return_pose"], dtype=float)
    first_contact = {"step": None}

    def body_pose(_path):
        if min(model._test_positions_ref[7:]) < .035 and first_contact["step"] is None:
            first_contact["step"] = model.world.steps
        walked = (0.0 if first_contact["step"] is None
                  else (model.world.steps - first_contact["step"]) * .0011)
        drifted = base.copy()
        drifted[0, 3] += walked
        return drifted

    model.body_pose = body_pose
    result = model.execute(arguments, Event())

    assert result["failure_code"] == "grasp_transform_mismatch"
    samples = artifacts[-1][1]["samples"]
    settled = [sample for sample in samples if sample["stage"] == "close"
               and sample["contact_load_valid"] and sample["attachment_position_error_m"] > .008]
    assert len(settled) >= 2
    assert any(sample["stage"] == "grasp_check" for sample in samples)


def test_bilateral_contact_loss_during_closure_settling_fails(monkeypatch):
    model, arguments, commands, artifacts = execution_fixture(monkeypatch)
    state = {"contact_step": None}

    def contact_frame():
        arm_at_grasp = model._test_positions_ref[0] <= 1e-9
        fingers_closed = np.min(model._test_positions_ref[7:]) < .035
        if arm_at_grasp and fingers_closed and state["contact_step"] is None:
            state["contact_step"] = model.world.steps
        lost = (state["contact_step"] is not None
                and model.world.steps >= state["contact_step"] + 5)
        contacts = ([{
            "body0": "/World/source/mesh",
            "body1": "/World/Franka/finger",
            "impulse": [1., 0., 0.],
        }] if arm_at_grasp and fingers_closed and not lost else [])
        return {"time": model.world.current_time, "contacts": contacts}

    model.sensors = [SimpleNamespace(get_current_frame=contact_frame)] * 2
    result = model.execute(arguments, Event())

    assert result["failure_code"] == "physical_grasp_lost"
    assert artifacts[-1][1]["failure_detail"] == "bilateral contact lost during closure settling"


def test_recovery_collision_keeps_failed_acquire_outcome_unknown(monkeypatch):
    model, arguments, commands, artifacts = execution_fixture(monkeypatch)
    original_collisions = model._collisions

    def contact_frame():
        arm_at_grasp = model._test_positions_ref[0] <= 1e-9
        fingers_closed = np.min(model._test_positions_ref[7:]) < .035
        contacts = ([{
            "body0": "/World/source/mesh",
            "body1": "/World/Franka/finger",
            "impulse": [1., 0., 0.],
        }] if arm_at_grasp and fingers_closed else [])
        return {"time": model.world.current_time, "contacts": contacts}

    model.sensors = [SimpleNamespace(get_current_frame=contact_frame)] * 2

    def collisions(joints, *args, **kwargs):
        first_closed = next(
            (index for index, command in enumerate(commands) if np.min(command[7:]) < .035),
            None,
        )
        opened_after_failure = first_closed is not None and any(
            np.min(command[7:]) >= .035 for command in commands[first_closed + 1:]
        )
        if opened_after_failure and np.asarray(joints)[0] < model._test_positions_ref[0] - 1e-9:
            raise PhaseMotionError("route_collision", "recovery route became blocked")
        return original_collisions(joints, *args, **kwargs)

    model._collisions = collisions
    result = model.execute(arguments, Event())

    assert result["status"] == "unknown"
    assert result["outcome_known"] is False
    assert result["possession_state"] == "uncertain"
    assert result["failure_code"] == "physical_grasp_lost"
    assert artifacts[-1][1]["recovery_failure_code"] == "route_collision"


def test_recovery_residual_bilateral_manifold_keeps_outcome_unknown(monkeypatch):
    model, arguments, commands, artifacts = execution_fixture(monkeypatch)

    def contact_frame():
        arm_at_grasp = model._test_positions_ref[0] <= 1e-9
        fingers_closed = np.min(model._test_positions_ref[7:]) < .035
        opened_after_close = any(np.min(command[7:]) < .035 for command in commands) and (
            np.min(model._test_positions_ref[7:]) >= .035
        )
        contacts = []
        if arm_at_grasp and fingers_closed:
            contacts = [{
                "body0": "/World/source/mesh",
                "body1": "/World/Franka/finger",
                "impulse": [1., 0., 0.],
            }]
        elif arm_at_grasp and opened_after_close:
            contacts = [{
                "body0": "/World/source/mesh",
                "body1": "/World/Franka/finger",
                "impulse": [0., 0., 0.],
            }]
        return {"time": model.world.current_time, "contacts": contacts}

    model.sensors = [SimpleNamespace(get_current_frame=contact_frame)] * 2
    result = model.execute(arguments, Event())

    assert result["status"] == "unknown"
    assert result["outcome_known"] is False
    assert result["possession_state"] == "uncertain"
    assert artifacts[-1][1]["recovery_failure_code"] == (
        "acquire_recovery_postcondition_failed"
    )


def test_recovery_never_invents_unqualified_path_from_route_start_to_home(monkeypatch):
    model, arguments, commands, artifacts = execution_fixture(monkeypatch)
    model.scene["initial_joint_positions"] = [.5, 0., 0., 0., 0., 0., 0.]

    def contact_frame():
        arm_at_grasp = model._test_positions_ref[0] <= 1e-9
        fingers_closed = np.min(model._test_positions_ref[7:]) < .035
        contacts = ([{
            "body0": "/World/source/mesh",
            "body1": "/World/Franka/finger",
            "impulse": [1., 0., 0.],
        }] if arm_at_grasp and fingers_closed else [])
        timestamp = model.world.current_time if commands else model.world.current_time - model.dt * 3
        return {"time": timestamp, "contacts": contacts}

    model.sensors = [SimpleNamespace(get_current_frame=contact_frame)] * 2
    result = model.execute(arguments, Event())

    assert result["status"] == "unknown"
    assert result["possession_state"] == "uncertain"
    assert artifacts[-1][1]["recovery_failure_code"] == "acquire_recovery_start_not_safe_pose"
    assert not any(command[0] == pytest.approx(.5) for command in commands)


@pytest.mark.parametrize("entry_state", ["clear", "closed", "source_contact", "missing_raw",
                                         "start_collision", "return_collision"])
def test_recovery_uses_only_the_acquire_routes_measured_non_home_start(monkeypatch, entry_state):
    model, arguments, commands, artifacts = execution_fixture(monkeypatch)
    start, grasp, lift = .12, .14, .20
    positions = model._test_positions_ref
    positions[0] = start
    if entry_state == "closed":
        positions[7:] = .03
    route = arguments["phase_route"]
    route["start_joints"][0] = start
    route["steps"][0]["joints"][0] = grasp
    route["steps"][1]["joints"][0] = lift
    route["steps"].insert(0, {**route["steps"][0], "stage": "open", "allow_contact": False,
                              "joints": route["start_joints"], "hold_s": 0.})
    model.world.current_time = 1.
    collision_checks = []

    def collide(joints, _source, allow_contact, attached, *_args, **_kwargs):
        if joints[0] == pytest.approx(start) and not allow_contact and not attached:
            first_check = not collision_checks
            collision_checks.append(len(commands))
            if ((entry_state == "start_collision" and first_check)
                    or (entry_state == "return_collision" and any(command[0] > grasp for command in commands))):
                raise PhaseMotionError("route_collision", "route-start collision fixture")

    def contact_frame():
        at_entry = not commands
        if at_entry and entry_state == "missing_raw":
            return {"time": model.world.current_time}
        contacts = [{
            "body0": "/World/source/mesh",
            "body1": "/World/Franka/finger",
            "impulse": [0. if at_entry else 1., 0., 0.],
        }] if (
            at_entry and entry_state == "source_contact"
            or abs(positions[0] - grasp) < 1e-6 and np.min(positions[7:]) < .035
        ) else []
        return {"time": model.world.current_time - (model.dt / 2 if at_entry else 0.),
                "contacts": contacts, "in_contact": bool(contacts)}

    model._collisions = collide
    model.sensors = [SimpleNamespace(get_current_frame=contact_frame)] * 2
    result = model.execute(arguments, Event())

    assert result["failure_code"] == "physical_grasp_lost"
    assert any(command[0] > grasp for command in commands)
    assert all(command[0] >= start - 1e-9 for command in commands)
    feedback = artifacts[-1][1]
    if entry_state == "clear":
        assert result["status"] == "failed"
        assert result["outcome_known"] and result["observation_ready"]
        assert result["possession_state"] == "empty"
        assert positions[0] == pytest.approx(start)
        assert positions[7:] == pytest.approx([.04, .04])
        assert feedback["recovery_endpoint"] == "qualified_route_start"
        assert feedback["recovery_start_evidence"]["joints_rad"] == route["start_joints"]
        assert feedback["recovery_start_evidence"]["contact_frame_timestamps_s"] == [.995, .995]
        assert feedback["recovery_start_evidence"]["collision_check"] == "pass"
        assert "recovery_home_joint_error_rad" not in result["measurements"]
        assert result["measurements"]["recovery_route_start_joint_error_rad"] == pytest.approx(0.)
        assert collision_checks[-1] == len(commands)
    else:
        assert result["status"] == "unknown"
        assert not result["outcome_known"] and not result.get("observation_ready")
        assert feedback["recovery_failure_code"] == (
            "route_collision" if entry_state == "return_collision" else "acquire_recovery_start_not_safe_pose"
        )
        assert bool(feedback["recovery_start_evidence"]) == (entry_state == "return_collision")


def test_measured_holding_failure_never_opens_or_retreats(monkeypatch):
    model, arguments, commands, artifacts = execution_fixture(monkeypatch)
    model.config["acquire_failure_recovery_codes"].append("route_collision")

    def contact_frame():
        contacts = ([{
            "body0": "/World/source/mesh",
            "body1": "/World/Franka/finger",
            "impulse": [1., 0., 0.],
        }] if np.min(model._test_positions_ref[7:]) < .035 else [])
        return {"time": model.world.current_time, "contacts": contacts}

    model.sensors = [SimpleNamespace(get_current_frame=contact_frame)] * 2

    def collisions(*_args, **_kwargs):
        if model.world.steps and np.min(model._test_positions_ref[7:]) < .035:
            raise PhaseMotionError("route_collision", "obstacle entered after contact")

    model._collisions = collisions
    result = model.execute(arguments, Event())

    assert result["status"] == "unknown"
    assert result["possession_state"] == "uncertain"
    assert result["failure_code"] == "route_collision"
    assert np.min(model._test_positions_ref[7:]) < .035
    first_closed = next(
        index for index, command in enumerate(commands) if np.min(command[7:]) < .035
    )
    assert not any(np.min(command[7:]) >= .035 for command in commands[first_closed + 1:])
    assert artifacts[-1][1]["recovery_failure_code"] == "acquire_recovery_possession_uncertain"


@pytest.mark.parametrize("value", ["physical_grasp_lost", [""], ["x", "x"]])
def test_acquire_failure_recovery_codes_reject_invalid_configuration(value):
    cfg = config()
    cfg["acquire_failure_recovery_codes"] = value
    with pytest.raises(PhaseMotionError) as error:
        acquire_failure_recovery_codes(cfg)
    assert error.value.code == "invalid_motion_configuration"


@pytest.mark.parametrize("final_kind,expected", [("unloaded", True), ("missing", False), ("other", False), ("stale", False)])
def test_contact_window_requires_current_pair_and_current_interval_load(final_kind, expected):
    from isaacsim_lab.phase_motion import GripContactWindow

    world = SimpleNamespace(current_time=1.)
    frame = {"time": 1., "contacts": [{"body0": "/rod", "body1": "/finger", "impulse": [0., 0., .02]}]}
    sensor = SimpleNamespace(get_current_frame=lambda: frame)
    window = GripContactWindow(world, [sensor, sensor], "/rod", 1 / 60)
    window.capture()
    world.current_time += 1 / 960
    frame["time"] = world.current_time
    frame["contacts"][0]["impulse"] = [0., 0., 0.]
    if final_kind == "missing":
        frame["contacts"] = []
    elif final_kind == "other":
        frame["contacts"][0]["body0"] = "/other"
    elif final_kind == "stale":
        frame["time"] -= 1.
    assert window.valid() is expected
    assert window.fresh_bilateral_manifolds() is (final_kind == "unloaded")
    assert window.evidence()["selected_contact_impulse_ns"] == pytest.approx([.02, .02])
    window.begin()
    # The preceding interval must not carry load forward, but a current static
    # selected-body manifold remains a separate, truthful observation.
    assert not window.valid()
    assert window.fresh_bilateral_manifolds() is (final_kind == "unloaded")


def test_contact_window_deduplicates_substeps_and_rejects_sampling_errors():
    from isaacsim_lab.phase_motion import GripContactWindow

    world = SimpleNamespace(current_time=1.)
    frame = {"time": 1., "contacts": [{"body0": "/rod", "body1": "/finger", "impulse": [.02, 0., 0.]}]}
    sensor = SimpleNamespace(get_current_frame=lambda: frame)
    window = GripContactWindow(world, [sensor, sensor], "/rod", 1 / 60)
    window.capture()
    window.capture()
    assert window.valid()
    assert window.evidence()["selected_contact_impulse_ns"] == pytest.approx([.02, .02])
    def failed():
        raise RuntimeError("contact provider unavailable")
    sensor.get_current_frame = failed
    window.capture()
    with pytest.raises(PhaseMotionError, match="contact provider unavailable"):
        window.valid()


def test_stir_transport_is_continuous_and_bounded_before_insertion(monkeypatch):
    from isaacsim_lab.phase_motion import smooth_joint_segment

    model, arguments, commands, _ = execution_fixture(monkeypatch)
    route = arguments["phase_route"]
    route["target"] = {"tool_frame": {"tip_offset_m": [0., 0., -.125], "tip_axis_local": [0., 0., -1.]}}
    point = dict(route["steps"][0], attached=True, hold_s=0.)
    goals = [np.full(7, value) for value in (.05, .10, .15)]
    route["steps"] = [dict(point, stage="transport", joints=goal.tolist()) for goal in goals]
    streamed = list(model._stir_execution_points(route, []))
    assert all(point["continuous"] and point["attached"] for point in streamed)
    samples = np.asarray([model.joints(), *[point["joints"] for point in streamed]])
    assert samples[-1] == pytest.approx(goals[-1])
    velocity = np.diff(samples, axis=0) / model.dt
    acceleration = np.diff(velocity, axis=0) / model.dt
    assert np.max(np.abs(velocity)) <= model.config["joint_velocity_rad_s"]
    assert np.max(np.abs(acceleration)) <= model.config["joint_acceleration_rad_s2"]
    stopped_frames = sum(len(list(smooth_joint_segment(start, goal, model.dt,
        model.config["joint_velocity_rad_s"], model.config["joint_acceleration_rad_s2"])))
        for start, goal in zip([model.joints(), *goals[:-1]], goals))
    assert len(samples) - 1 < stopped_frames
    assert commands == []


@pytest.mark.parametrize("stage,sign", [("insert", -1), ("exit", 1)])
def test_stir_vertical_travel_passes_interior_knots_and_settles_at_endpoint(monkeypatch, stage, sign):
    model, arguments, _, artifacts = execution_fixture(monkeypatch)
    route = arguments["phase_route"]
    route["target"] = {"tool_frame": {"tip_offset_m": [0., 0., -.125], "tip_axis_local": [0., 0., -1.]}}
    points = []
    for height in np.linspace(.01, .22, 23):
        target = model.tcp()
        target[2, 3] += sign * height
        joints = model.joints()
        joints[2] = sign * height
        points.append(dict(route["steps"][0], stage=stage, joints=joints.tolist(),
                           target_tcp=target.tolist(), hold_s=0., attached=True))
    points[-1]["hold_s"] = .6
    route["steps"] = points
    refs = []

    def qualify(targets, source, relation, operation, supported, tool_frame):
        assert [stage for _, _, stage in targets] == [stage] * len(points)
        assert np.array([hold for _, hold, _ in targets]) == pytest.approx([p["hold_s"] for p in points])
        return {"start_joints": model.joints().tolist(), "steps": points}

    model.qualify = qualify
    streamed = list(model._stir_execution_points(route, refs))
    assert all(p["continuous"] and p["attached"] for p in streamed)
    assert [p["hold_s"] for p in streamed if p["hold_s"]] == [.6]
    assert streamed[-1]["hold_s"] == .6
    samples = np.array([model.joints(), *[p["joints"] for p in streamed]])
    assert samples[-1] == pytest.approx(points[-1]["joints"])
    velocity = sign * np.diff(samples[:, 2]) / model.dt
    assert (velocity >= 0.).all()
    # Exclude intentional acceleration/deceleration at the physical endpoints.
    interior = (sign * samples[1:, 2] >= .01) & (sign * samples[1:, 2] <= .21)
    assert np.min(velocity[interior]) > .005
    assert np.max(velocity) <= model.config["joint_velocity_rad_s"]
    assert np.max(np.abs(np.diff(velocity)) / model.dt) <= model.config["joint_acceleration_rad_s2"]
    assert refs and artifacts[-1][1]["stage"] == stage


def test_stir_circle_requalification_reads_grip_after_insertion_without_commands(monkeypatch):
    model, arguments, commands, artifacts = execution_fixture(monkeypatch)
    route = arguments["phase_route"]
    route["target"] = {"tool_frame": {"tip_offset_m": [0., 0., -.125], "tip_axis_local": [0., 0., -1.]}}
    point = dict(route["steps"][0], attached=True)
    route["steps"] = [dict(point, stage="insert"), dict(point, stage="process", hold_s=1.)]
    calls = []
    def qualify(targets, source, relation, operation, supported, **kwargs):
        calls.append((targets, relation))
        return {"start_joints": np.zeros(7).tolist(),
                "steps": [dict(point, stage=targets[0][2], hold_s=targets[0][1])]}
    model.qualify = qualify
    refs = []
    stream = model._stir_execution_points(route, refs)
    assert next(stream)["stage"] == "insert"
    assert [targets[0][2] for targets, _ in calls] == ["insert"]
    current_body = model.body_pose("/World/source")
    current_body[0, 3] += .005  # Drift during insertion, after the original preparation.
    model.body_pose = lambda _: current_body.copy()
    assert list(stream)
    assert [targets[0][2] for targets, _ in calls] == ["insert", "process"]
    target, relation = calls[-1][0][0][0], calls[-1][1]
    expected = model.tcp() @ np.asarray(route["tcp_from_object"])
    actual = target @ relation
    tip = np.array([0., 0., -.125])
    assert actual[:3, 3] + actual[:3, :3] @ tip == pytest.approx(expected[:3, 3] + expected[:3, :3] @ tip)
    assert relation == pytest.approx(np.linalg.inv(model.tcp()) @ current_body)
    assert commands == []
    assert artifacts[-1][0] == "readiness"
    assert refs


def test_measured_circle_preserves_cartesian_targets_and_entry_derivative_bounds(monkeypatch):
    model, arguments, _, _ = execution_fixture(monkeypatch)
    route = arguments["phase_route"]
    route["target"] = {"tool_frame": {"tip_offset_m": [0., 0., -.125], "tip_axis_local": [0., 0., -1.]}}
    # The insertion error needs a separate rest-to-rest entry. Later equally spaced
    # knots describe a smooth circle, with the qualified joint FK allowed to differ.
    joint_circle = []
    poses = []
    for angle in np.linspace(0., 4 * np.pi, 160):
        joints = model.joints().copy()
        joints[:2] += .02 * np.array([np.cos(angle), np.sin(angle)])
        joint_circle.append(joints)
        pose = np.eye(4)
        pose[:2, 3] = .009 * np.array([np.cos(angle), np.sin(angle)])
        poses.append(pose)
    point = dict(route["steps"][0], stage="process", hold_s=4./len(poses), attached=True)
    route["steps"] = [dict(point, joints=joints.tolist(), target_tcp=pose.tolist())
                      for joints, pose in zip(joint_circle, poses)]
    def qualify(targets, source, relation, operation, supported, **kwargs):
        tip = np.array(route["target"]["tool_frame"]["tip_offset_m"])
        nominal = np.asarray(route["tcp_from_object"])
        for (target, hold, stage), pose in zip(targets, poses, strict=True):
            actual, expected = target @ relation, pose @ nominal
            assert actual[:3, 3] + actual[:3, :3] @ tip == pytest.approx(expected[:3, 3] + expected[:3, :3] @ tip)
        return {"start_joints": model.joints().tolist(), "steps": route["steps"]}
    model.qualify = qualify
    samples = np.array([model.joints(), *[x["joints"] for x in model._stir_execution_points(route, [])]])
    duration = (len(samples) - 1) * model.dt
    assert 4. <= duration < 15.
    assert np.max(np.abs(np.diff(samples, axis=0))) <= model.config["joint_velocity_rad_s"] * model.dt
    assert np.max(np.abs(np.diff(samples, n=2, axis=0))) <= model.config["joint_acceleration_rad_s2"] * model.dt**2
    assert samples[-1] == pytest.approx(joint_circle[-1])


def test_tool_ik_reaches_tip_and_axis_when_full_axial_angle_is_unreachable():
    from isaacsim_lab.phase_motion import local_inverse_kinematics, local_tool_inverse_kinematics

    def forward(joints):
        return pose_matrix(np.array([0., 0., 1.]) + joints[:3], Rotation.from_rotvec([joints[3], joints[4], 0.]).as_quat())
    target = pose_matrix([.2, .1, 1.], Rotation.from_euler("z", .7).as_quat())
    limits = np.tile([-.5, .5], (7, 1))
    tool = {"tip_offset_m": [0., 0., -.125], "tip_axis_local": [0., 0., -1.]}
    _, full = local_inverse_kinematics(forward, target, np.zeros(7), limits, .002)
    assert not full
    joints, valid = local_tool_inverse_kinematics(forward, target, np.eye(4), tool, np.zeros(7), limits, .002)
    assert valid
    actual = forward(joints)
    tip, axis = np.asarray(tool["tip_offset_m"]), np.asarray(tool["tip_axis_local"])
    assert actual[:3, 3] + actual[:3, :3] @ tip == pytest.approx([.2, .1, .875], abs=.002)
    assert actual[:3, :3] @ axis == pytest.approx([0., 0., -1.], abs=.002)


def test_lift_contact_uses_measured_grasp_pose_and_preserves_return_target(monkeypatch):
    model, arguments, _, _ = execution_fixture(monkeypatch)
    original = deepcopy(arguments["phase_route"]["original_return_pose"])
    def tcp(joints=None):
        joints = model.robot.get_joint_positions() if joints is None else joints
        shift = .006 if model.world.steps else 0.  # Within the unchanged 8 mm pre-lift drift limit.
        return pose_matrix([.1 + shift, 0., 1. + joints[0]], [0., 0., 0., 1.])
    model.tcp = tcp
    def body_pose(_source):
        pose = tcp()
        pose[2, 3] -= .1
        return pose
    model.body_pose = body_pose
    model.sensors = [SimpleNamespace(get_current_frame=lambda: {
        "time": model.world.current_time,
        "contacts": [{"body0": "/World/source/mesh", "body1": "/World/Franka/finger", "impulse": [1., 0., 0.]}]})] * 2
    contact_checks = []
    def collisions(joints, _source, _contact, attached, relation, support, **_kwargs):
        if attached:
            height = (tcp(joints) @ relation)[2, 3] - .9
            contact_checks.append((height, support))
    model._collisions = collisions
    result = model.execute(arguments, Event())
    assert result["operation_completed"]
    assert any(support for height, support in contact_checks if height < .008)
    assert all(not support for height, support in contact_checks if height > .008)
    assert arguments["phase_route"]["original_return_pose"] == original
    assert result["measurements"]["return_error_m"] == pytest.approx(np.hypot(.006, .1))


def test_cylindrical_grasp_axis_allows_roll_but_rejects_tilt_and_translation():
    from isaacsim_lab.phase_motion import grasp_pose_errors

    reference = np.eye(4)
    rolled = pose_matrix([0., 0., 0.], Rotation.from_euler("z", .5).as_quat())
    assert grasp_pose_errors(reference, rolled)[1] == pytest.approx(.5)
    assert grasp_pose_errors(reference, rolled, [0., 0., 1.]) == pytest.approx((0., 0.))
    tilted = pose_matrix([0., 0., 0.], Rotation.from_euler("x", .081).as_quat())
    assert grasp_pose_errors(reference, tilted, [0., 0., 1.])[1] > .08
    rolled[2, 3] = .009
    assert grasp_pose_errors(reference, rolled, [0., 0., 1.])[0] > .008


def test_grasp_anchor_drift_tracks_the_named_anchor_not_the_world_origin():
    from isaacsim_lab.phase_motion import grasp_anchor_drift

    rest = pose_matrix([-.27, .36, .77], np.array([0., 0., 0., 1.]))
    assert grasp_anchor_drift([0., 0., .09], rest, rest) == pytest.approx(0.)

    moved = pose_matrix([-.269, .361, .7702], np.array([0., 0., 0., 1.]))
    assert grasp_anchor_drift([0., 0., .09], rest, moved) == pytest.approx(np.linalg.norm([.001, .001, .0002]))

    # A touch-induced rotation about the object origin must move the grasp
    # anchor by |anchor|*theta, not by the world-origin lever |translation|.
    nudged = pose_matrix([-.27, .36, .77], Rotation.from_euler("y", .015).as_quat())
    assert grasp_anchor_drift([0., 0., .09], rest, nudged) == pytest.approx(.09 * .015, rel=1e-3)
    from isaacsim_lab.phase_motion import grasp_pose_errors
    assert grasp_pose_errors(rest, nudged)[0] > .011


@pytest.mark.parametrize("axial", [False, True])
def test_return_axial_freedom_is_limited_to_declared_fixture(monkeypatch, axial):
    model, arguments, _, _ = execution_fixture(monkeypatch)
    arguments["operation"] = arguments["phase_route"]["operation"] = "place"
    route = arguments["phase_route"]
    route["target"] = {"tool_frame": {"tip_axis_local": [0., 0., 1.]}}
    route["steps"] = [dict(route["steps"][0], stage="retreat")]
    current = pose_matrix([.1, 0., .9], Rotation.from_euler("z", .4).as_quat())
    route["start_object_pose"] = current.tolist()
    model.body_pose = lambda _: current.copy()
    model.config["axial_grip_paths"] = ["/World/source"] if axial else []
    result = model.execute(arguments, Event())
    assert result["operation_completed"] is axial
    assert result["measurements"]["full_return_rotation_error_rad"] == pytest.approx(.4)
    assert result["measurements"]["return_rotation_error_rad"] == pytest.approx(0. if axial else .4)


def test_cancel_before_first_step_issues_no_command(monkeypatch):
    model, arguments, commands, _ = execution_fixture(monkeypatch)
    cancel = Event()
    cancel.set()
    result = model.execute(arguments, cancel)
    assert result["status"] == "cancelled"
    assert result["world_change_started"] is False
    assert commands == []
    assert model.world.steps == 0


def test_unexpected_execution_failure_keeps_partial_evidence_and_unknown(monkeypatch):
    model, arguments, commands, artifacts = execution_fixture(monkeypatch)
    def fail(**_kwargs):
        raise RuntimeError("plant connection lost")
    model.world.step = fail
    result = model.execute(arguments, Event())
    assert result["status"] == "unknown"
    assert result["outcome_known"] is False
    assert result["world_change_started"] is True
    assert result["artifact_refs"]
    assert artifacts[-1][1]["error"] == "plant connection lost"
    assert all(command[0] == 0. for command in commands)


def test_new_obstacle_stops_before_first_command(monkeypatch):
    model, arguments, commands, artifacts = execution_fixture(monkeypatch)
    def blocked(*_args, **_kwargs):
        raise PhaseMotionError("route_collision", "obstacle moved into the route")
    model._collisions = blocked
    result = model.execute(arguments, Event())
    assert result["failure_code"] == "route_collision"
    assert not result["world_change_started"]
    assert commands == []
    assert model.world.steps == 0
    assert artifacts[-1][1]["failure_code"] == "route_collision"


def test_changed_object_is_rejected_before_any_command(monkeypatch):
    model, arguments, commands, _ = execution_fixture(monkeypatch)
    arguments["phase_route"]["start_object_pose"][0][3] += .03
    with pytest.raises(PhaseMotionError) as error:
        model.execute(arguments, Event())
    assert error.value.code == "object_state_changed"
    assert commands == []
    assert model.world.steps == 0


def test_terminal_measurement_failure_retains_evidence(monkeypatch):
    model, arguments, commands, artifacts = execution_fixture(monkeypatch)
    original = model.body_pose
    calls = 0
    def fail_terminal(path):
        nonlocal calls
        calls += 1
        if calls > 1:
            raise RuntimeError("terminal sensor unavailable")
        return original(path)
    model.body_pose = fail_terminal
    cancel = Event()
    cancel.set()
    result = model.execute(arguments, cancel)
    assert result["status"] == "unknown"
    assert not result["world_change_started"]
    assert result["artifact_refs"]
    assert artifacts[-1][1]["original_failure_code"] == "cancelled"
    assert commands == []


def test_failed_phase_keeps_video_without_extra_physics_steps(monkeypatch, tmp_path):
    pytest.importorskip("cv2")
    model, arguments, _, _ = execution_fixture(monkeypatch)
    model.artifact_root = tmp_path
    model.profile.video_sensor_refs = ()
    model.profile.video_overlay = True
    model.session.resolve = lambda _key: {"sensor://front": SimpleNamespace(get_rgba=lambda: np.zeros((32, 32, 4), dtype=np.uint8))}
    result = model.execute(arguments, Event())
    assert result["failure_code"] == "grasp_not_confirmed"
    assert result["video_frame_count"] == model.world.steps
    video_ref = next(ref for ref in result["artifact_refs"] if ref.endswith(".mp4"))
    assert (tmp_path / video_ref.removeprefix("artifact://labutopia/")).stat().st_size > 0


def test_measured_fingers_keep_gap_and_bound_opening_uncertainty():
    from itertools import product

    model = IsaacPhaseMotion.__new__(IsaacPhaseMotion)
    model.config = config()
    model.body_from_observed = {"/World/source": np.eye(4)}
    model.robot = SimpleNamespace(get_joint_positions=lambda: np.array([.013, .013]),
                                  get_dof_index=lambda name: int(name[-1]) - 1)
    corners = np.array(list(product((-.01, .01), (0., .02), (0., .05))))
    second = pose_matrix([0., 0., 0.], Rotation.from_euler("z", np.pi).as_quat())
    model.finger_geometry = [(1, corners, np.eye(4), np.eye(4), 1, (0., .04)),
                             (2, corners, second, np.eye(4), 1, (0., .04))]
    first, second = list(model.finger_boxes(measured=True))
    assert first[0][1] == pytest.approx(.011)
    assert second[1][1] == pytest.approx(-.011)
    assert first[1][1] < list(model.finger_boxes())[0][1][1]


def test_closure_freezes_finger_target_at_measured_contact(monkeypatch):
    blocked = .0251

    def run(**config_extra):
        model, arguments, commands, _artifacts = execution_fixture(monkeypatch)
        model.config.update(config_extra)
        positions = model._test_positions_ref

        def step(**_kwargs):
            for callback in model.world.physics_callbacks.values():
                callback(model.dt)
            positions[:] = commands[-1]
            # The grasped body's surface stops both fingers at the measured
            # block, whatever deeper closure the command requests.
            positions[7:] = np.clip(positions[7:], blocked, .04)
            model.world.current_time += model.dt
            model.world.steps += 1

        model.world.step = step

        def contact_frame():
            fingers_at_object = np.max(positions[7:]) <= blocked + 1e-9
            contacts = ([{
                "body0": "/World/source/mesh",
                "body1": "/World/Franka/finger",
                "impulse": [1., 0., 0.],
            }] if fingers_at_object else [])
            return {"time": model.world.current_time, "contacts": contacts}

        model.sensors = [SimpleNamespace(get_current_frame=contact_frame)] * 2
        # The grasped body rises with the arm during lift so the measured
        # grasp relation stays constant while the object leaves its support.
        rise = lambda: max(0., float(positions[0]))
        model.tcp = lambda *_: pose_matrix([.1, 0., 1. + rise()], [0., 0., 0., 1.])
        model.body_pose = lambda _path: pose_matrix([.1, 0., .9 + rise()], [0., 0., 0., 1.])
        model.observed_pose = model.body_pose
        result = model.execute(arguments, Event())
        return result, [np.asarray(command) for command in commands]

    def freeze_index(commands):
        # The closure trajectory strictly decreases the finger command every
        # frame; the frozen grip is the final constant run of finger commands.
        fingers = np.asarray([command[7] for command in commands])
        changed = np.where(np.diff(fingers) != 0.)[0]
        return changed[-1] + 1

    result, commands = run()
    assert result["status"] == "succeeded"
    assert result["possession_state"] == "holding"
    # The closure trajectory issues exactly one squeeze command below the
    # measured contact position; the grip then freezes at that measured
    # position instead of continuing the trajectory toward full closure.
    squeeze = [index for index, command in enumerate(commands) if np.min(command[7:]) < blocked]
    assert len(squeeze) == 1
    frozen = freeze_index(commands)
    assert commands[frozen - 1][7] < blocked
    assert all(command[7:] == pytest.approx([blocked, blocked])
               for command in commands[frozen:])

    result, commands = run(finger_retain_overshoot_m=.0005)
    assert result["status"] == "succeeded"
    # A configured retain overshoot backs the frozen target off the measured
    # contact position instead of pressing into it.
    frozen = freeze_index(commands)
    assert all(command[7:] == pytest.approx([blocked - .0005] * 2)
               for command in commands[frozen:])


def recession_hold_fixture(monkeypatch, *, follow=False, retain=.0005, decay=.0003,
                           lose_grip_after=None):
    """The freeze-test mock with a receding grasped surface.

    Mirrors test_closure_freezes_finger_target_at_measured_contact's robot and
    contact construction; after both pads reach the surface the measured finger
    positions sink a fixed ``decay`` further on every step (a taper letting the
    pads track the receding surface), whatever the command requests.
    """
    model, arguments, commands, _artifacts = execution_fixture(monkeypatch)
    model.config.update({"finger_retain_overshoot_m": retain})
    if follow:
        model.config["finger_hold_follow"] = True
    blocked = .0251
    positions = model._test_positions_ref
    surface = {"reached": False, "steps": 0}
    grip = {"lost": False}
    measured = []

    def step(**_kwargs):
        if lose_grip_after is not None and surface["steps"] >= lose_grip_after:
            grip["lost"] = True
        for callback in model.world.physics_callbacks.values():
            callback(model.dt)
        positions[:] = commands[-1]
        positions[7:] = np.clip(positions[7:], blocked, .04)
        if not grip["lost"] and np.max(positions[7:]) <= blocked + 1e-9:
            surface["reached"] = True
        if surface["reached"] and not grip["lost"]:
            surface["steps"] += 1
            positions[7:] = np.maximum(np.full(2, blocked) - decay * surface["steps"], 0.)
        measured.append(positions[7:].copy())
        model.world.current_time += model.dt
        model.world.steps += 1

    model.world.step = step

    def contact_frame():
        fingers_at_object = (not grip["lost"]
                             and np.max(positions[7:]) <= blocked + 1e-9)
        contacts = ([{
            "body0": "/World/source/mesh",
            "body1": "/World/Franka/finger",
            "impulse": [1., 0., 0.],
        }] if fingers_at_object else [])
        return {"time": model.world.current_time, "contacts": contacts}

    model.sensors = [SimpleNamespace(get_current_frame=contact_frame)] * 2
    # The grasped body rises with the arm during lift so the measured grasp
    # relation stays constant while the object leaves its support.
    rise = lambda: max(0., float(positions[0]))
    model.tcp = lambda *_: pose_matrix([.1, 0., 1. + rise()], [0., 0., 0., 1.])
    model.body_pose = lambda _path: pose_matrix([.1, 0., .9 + rise()], [0., 0., 0., 1.])
    model.observed_pose = model.body_pose
    return model, arguments, commands, blocked, measured


def recession_squeeze_index(commands, blocked):
    # The closure trajectory strictly decreases the finger command every frame;
    # the first command below the surface stop opens the held sequence.
    return next(index for index, command in enumerate(commands) if np.min(command[7:]) < blocked)


def test_default_hold_keeps_first_frozen_target_under_finger_recession(monkeypatch):
    decay, retain = .0003, .0005
    model, arguments, commands, blocked, measured = recession_hold_fixture(monkeypatch, retain=retain)
    result = model.execute(arguments, Event())
    assert result["status"] == "succeeded"
    assert result["possession_state"] == "holding"
    squeeze = recession_squeeze_index(commands, blocked)
    # The one-time freeze reads the measured pads of the first held step, by
    # which point the surface has already receded one decay increment.
    frozen = blocked - decay - retain
    assert all(command[7:] == pytest.approx([frozen, frozen])
               for command in commands[squeeze + 1:squeeze + 11])
    # The mock's pads keep receding well below the frozen target while the
    # command stays put: the legacy hold must not follow the recession.
    assert min(float(value[0]) for value in measured[squeeze + 4:]) < frozen


def test_finger_hold_follow_refreezes_target_on_measured_recession(monkeypatch):
    decay, retain = .0003, .0005
    model, arguments, commands, blocked, measured = recession_hold_fixture(
        monkeypatch, follow=True, retain=retain, decay=decay)
    result = model.execute(arguments, Event())
    assert result["status"] == "succeeded"
    assert result["possession_state"] == "holding"
    squeeze = recession_squeeze_index(commands, blocked)
    # Every held command re-freezes at the previous step's measured pads minus
    # retain, so the commanded target sinks one decay per step in lockstep with
    # the receding surface instead of staying at the first frozen value.
    for index in range(squeeze + 1, squeeze + 11):
        expected = blocked - (index - squeeze) * decay - retain
        assert commands[index][7:] == pytest.approx([expected, expected])
    assert min(float(value[0]) for value in measured[squeeze + 4:]) < blocked - 2 * decay - retain


def test_finger_hold_follow_clamps_target_at_zero(monkeypatch):
    decay, retain = .002, .02
    model, arguments, commands, blocked, _measured = recession_hold_fixture(
        monkeypatch, follow=True, retain=retain, decay=decay)
    result = model.execute(arguments, Event())
    assert result["status"] == "succeeded"
    assert result["possession_state"] == "holding"
    squeeze = recession_squeeze_index(commands, blocked)
    # The earliest re-freezes still command positive travel.
    assert commands[squeeze + 1][7:] == pytest.approx([blocked - decay - retain] * 2)
    assert commands[squeeze + 2][7:] == pytest.approx([blocked - 2 * decay - retain] * 2)
    # Once the receded pads sit closer to closure than retain, the commanded
    # target clamps at zero instead of requesting negative finger travel.
    assert all(command[7:] == pytest.approx([0., 0.])
               for command in commands[squeeze + 3:squeeze + 9])


def test_finger_hold_follow_lost_bilateral_hold_reports_physical_grasp_lost(monkeypatch):
    model, arguments, commands, blocked, _measured = recession_hold_fixture(
        monkeypatch, follow=True, lose_grip_after=3)
    result = model.execute(arguments, Event())
    assert result["status"] == "failed"
    assert result["outcome_known"] is True
    # Re-freezing the hold never masks a lost bilateral grip: the established
    # failure code and its recovery boundary stay exactly as before.
    assert result["failure_code"] == "physical_grasp_lost"


def lift_start_index(commands):
    # The close stage holds the arm at its zero goal; the first moving arm
    # command opens the attached lift segment.
    return next(index for index, command in enumerate(commands) if command[0] > 1e-9)


def test_finger_hold_follow_tracks_recession_during_lift(monkeypatch):
    decay, retain = .0003, .0005
    model, arguments, commands, blocked, measured = recession_hold_fixture(
        monkeypatch, follow=True, retain=retain, decay=decay)
    result = model.execute(arguments, Event())
    assert result["status"] == "succeeded"
    assert result["possession_state"] == "holding"
    squeeze = recession_squeeze_index(commands, blocked)
    lift_start = lift_start_index(commands)
    assert lift_start > squeeze
    # During attached lift every held command re-freezes at that step's
    # measured pads minus retain, tracking the taper instead of holding the
    # close-stage frozen value while the surface recedes away under it.
    for index in range(lift_start, lift_start + 6):
        expected = float(measured[index - 1][0]) - retain
        assert commands[index][7:] == pytest.approx([expected, expected])
        assert expected == pytest.approx(blocked - (index - squeeze) * decay - retain)
    assert min(float(value[0]) for value in measured[lift_start:lift_start + 6]) < blocked - decay - retain


def test_finger_hold_follow_disabled_keeps_lift_target_frozen(monkeypatch):
    decay, retain = .0003, .0005
    model, arguments, commands, blocked, measured = recession_hold_fixture(
        monkeypatch, retain=retain, decay=decay)
    result = model.execute(arguments, Event())
    assert result["status"] == "succeeded"
    assert result["possession_state"] == "holding"
    squeeze = recession_squeeze_index(commands, blocked)
    lift_start = lift_start_index(commands)
    assert lift_start > squeeze
    # Without the follow flag the one-time close-stage freeze persists through
    # lift even though the mock's pads keep sinking below the held target.
    frozen = blocked - decay - retain
    assert all(command[7:] == pytest.approx([frozen, frozen])
               for command in commands[lift_start:lift_start + 6])
    assert min(float(value[0]) for value in measured[lift_start:lift_start + 6]) < frozen


def test_finger_hold_follow_does_not_override_release_opening(monkeypatch):
    model, arguments, commands, blocked, measured = recession_hold_fixture(monkeypatch, follow=True)
    arguments["phase_route"]["steps"] = [
        arguments["phase_route"]["steps"][0],
        {"joints": np.zeros(7).tolist(), "stage": "release", "hold_s": .1,
         "allow_contact": False, "attached": False, "support_contact": False}]
    result = model.execute(arguments, Event())
    # A synthetic acquire route without a lift cannot meet the held-and-lifted
    # postcondition; the release-stage behavior is what this test pins down.
    assert result["failure_code"] == "measured_postcondition_failed"
    squeeze = recession_squeeze_index(commands, blocked)
    # The release stage retargets the gripper open at stage start; the follow
    # re-freeze must never pull that opening target back onto the pads.
    release_start = next(index for index, command in enumerate(commands)
                         if index > squeeze and np.min(command[7:]) >= .04 - 1e-9)
    assert all(command[7:] == pytest.approx([.04, .04])
               for command in commands[release_start:release_start + 8])
    # The pads kept receding against those open commands, so only the stage
    # exclusion stopped the re-freeze from overriding the opening target.
    assert min(float(value[0]) for value in measured[release_start:]) < blocked


def test_local_ik_finds_nearby_solution_and_rejects_unreachable_target():
    from isaacsim_lab.phase_motion import local_inverse_kinematics

    def forward(q):
        return pose_matrix(q[:3], Rotation.from_rotvec(q[3:]).as_quat())
    limits = np.tile([-.5, .5], (6, 1))
    target = forward(np.array([.1, -.1, .2, .05, .1, -.1]))
    q, ok = local_inverse_kinematics(forward, target, np.zeros(6), limits, .002)
    assert ok
    assert forward(q) == pytest.approx(target, abs=.002)
    target[0, 3] = 2.
    _, ok = local_inverse_kinematics(forward, target, np.zeros(6), limits, .002)
    assert not ok


def test_measured_collision_stops_before_next_command(monkeypatch):
    model, arguments, commands, artifacts = execution_fixture(monkeypatch)
    read_positions = model.robot.get_joint_positions

    def measured_positions():
        positions = read_positions()
        if model.world.steps:
            # Drift is within tracking tolerance but crosses an obstacle.
            positions[0] += .005
        return positions

    model.robot.get_joint_positions = measured_positions
    def collision(joints, *_args, **_kwargs):
        if joints[0] > .004:
            raise PhaseMotionError("route_collision", "measured arm touches obstacle")
    model._collisions = collision
    result = model.execute(arguments, Event())
    assert result["failure_code"] == "route_collision"
    assert result["world_change_started"] is True
    assert result["operation_completed"] is False
    assert len(commands) == 2  # First command and terminal hold only.
    assert "measured arm" in artifacts[-1][1]["failure_detail"]


def test_stir_settlement_preserves_requested_direction(monkeypatch):
    from pick_place_workflow import cycle_protocol

    model, arguments, _, _ = execution_fixture(monkeypatch)
    arguments["operation"] = arguments["phase_route"]["operation"] = "stir"
    arguments["parameters"] = {"direction": "cw"}
    route = arguments["phase_route"]
    route["target"] = {"tool_frame": {"tip_offset_m": [0, 0, 0]},
                       "process_frame": {"origin_m": [0, 0, 0], "axis": [0, 0, 1]}}
    route["steps"] = [{**route["steps"][0], "stage": "process", "attached": True, "hold_s": 0}]
    model.sensors = [SimpleNamespace(get_current_frame=lambda: {
        "time": model.world.current_time, "contacts": [{"body0": "/World/source/mesh",
        "body1": "/World/Franka/finger", "impulse": [1, 0, 0]}]})] * 2
    model.profile.evaluation_profile = lambda: {}
    def evaluate(operation, samples, parameters, _profile):
        assert operation == "stir_cycle"
        assert samples and parameters["direction"] == "cw"
        return {"process_completed": True}
    monkeypatch.setattr(cycle_protocol, "evaluate_process_feedback", evaluate)
    assert model.execute(arguments, Event())["operation_completed"] is True


def test_pour_tracks_original_object_pose_after_measured_grip_drift(monkeypatch):
    from pick_place_workflow import cycle_protocol

    model, arguments, commands, _ = execution_fixture(monkeypatch)
    model.joints = lambda: model.robot.get_joint_positions()[:7]
    def tcp(joints=None):
        joints = model.joints() if joints is None else joints
        return pose_matrix(np.array([.1, 0., 1.]) + joints[:3],
                           Rotation.from_rotvec(joints[3:6]).as_quat())
    model.tcp = tcp
    nominal_relation = np.asarray(arguments['phase_route']['tcp_from_object'])
    drift = pose_matrix([.003, 0., 0.], Rotation.from_euler('y', .015).as_quat())
    model.body_pose = lambda _: tcp() @ (drift if model.world.steps else np.eye(4)) @ nominal_relation
    model.sensors = [SimpleNamespace(get_current_frame=lambda: {
        'time': model.world.current_time, 'contacts': [{'body0': '/World/source/mesh',
        'body1': '/World/Franka/finger', 'impulse': [1, 0, 0]}]})] * 2
    arguments['operation'] = arguments['phase_route']['operation'] = 'pour'
    arguments['parameters'] = {'tilt_rad': 1.3, 'hold_s': .1}
    route = arguments['phase_route']
    route['target'] = {'tool_frame': {'tip_offset_m': [0., 0., .1], 'tip_axis_local': [0., 0., 1.]},
                       'process_frame': {'origin_m': [.15, 0., 1.], 'axis': [0., 0., 1.]}}
    route['steps'] = [dict(route['steps'][0], stage=stage, attached=True, hold_s=0.,
                           joints=[x, 0., 0., 0., 0., 0., 0.])
                       for stage, x in [('transport', .01), ('process', .05), ('exit', 0.)]]
    model.profile.alignment_tolerance_m = .05
    model.profile.evaluation_profile = lambda: {}
    monkeypatch.setattr(cycle_protocol, 'evaluate_process_feedback', lambda *_:
                        {'process_completed': True, 'qualified_tilt_hold_s': .1})
    result = model.execute(arguments, Event())
    assert result['operation_completed'] is True
    assert result['measurements']['final_tool_tip_error_m'] < .002
    assert result['measurements']['final_tool_axis_error_rad'] < .002
    assert commands[-1][4] == pytest.approx(-.015, abs=.002)
    assert route['tcp_from_object'] == nominal_relation.tolist()


def _pour_correction_execution_fixture(monkeypatch):
    from pick_place_workflow import cycle_protocol

    model, arguments, commands, artifacts = execution_fixture(monkeypatch)
    model.joints = lambda: model.robot.get_joint_positions()[:7]

    def tcp(joints=None):
        joints = model.joints() if joints is None else joints
        return pose_matrix(np.array([.1, 0., 1.]) + joints[:3],
                           Rotation.from_rotvec(joints[3:6]).as_quat())

    model.tcp = tcp
    route = arguments["phase_route"]
    nominal_relation = np.asarray(route["tcp_from_object"])
    drift = pose_matrix([.003, 0., 0.], Rotation.from_euler("y", .015).as_quat())
    model.body_pose = lambda _source: tcp() @ drift @ nominal_relation
    route["start_object_pose"] = model.body_pose(None).tolist()
    model.sensors = [SimpleNamespace(get_current_frame=lambda: {
        "time": model.world.current_time, "contacts": [{"body0": "/World/source/mesh",
        "body1": "/World/Franka/finger", "impulse": [1., 0., 0.]}]})] * 2
    arguments["operation"] = route["operation"] = "pour"
    arguments["parameters"] = {"tilt_rad": 1., "hold_s": .1}
    route["target"] = {"tool_frame": {"tip_offset_m": [.01, 0., .1], "tip_axis_local": [0., 0., 1.]},
                       "process_frame": {"origin_m": [.15, 0., 1.], "axis": [0., 0., 1.]}}
    route["steps"] = [dict(route["steps"][0], stage="process", attached=True, hold_s=0.,
                           joints=[.02, 0., 0., 0., 0., 0., 0.])]
    model.profile.alignment_tolerance_m = .05
    model.profile.evaluation_profile = lambda: {}
    monkeypatch.setattr(cycle_protocol, "evaluate_process_feedback", lambda *_:
                        {"process_completed": True, "qualified_tilt_hold_s": .1})
    return model, arguments, commands, artifacts


@pytest.mark.parametrize("follow", [False, True])
def test_held_pour_retains_configured_preload_at_phase_entry(monkeypatch, follow):
    model, arguments, commands, _ = _pour_correction_execution_fixture(monkeypatch)
    model._test_positions_ref[7:] = [.018, .019]
    model.config.update(finger_hold_follow=follow, finger_retain_overshoot_m=.002)

    result = model.execute(arguments, Event())

    assert result["operation_completed"] is True
    expected = [.016, .017] if follow else [.018, .019]
    assert len(commands) > 1
    assert all(command[7:] == pytest.approx(expected) for command in commands)


def test_held_place_releases_after_entering_with_preload(monkeypatch):
    model, arguments, commands, artifacts = _pour_correction_execution_fixture(monkeypatch)
    route = arguments["phase_route"]
    arguments["operation"] = route["operation"] = "place"
    route["original_return_pose"] = route["start_object_pose"]
    route["tcp_from_object"] = (np.linalg.inv(model.tcp()) @ model.observed_pose(route["source_path"])).tolist()
    model._test_positions_ref[7:] = [.018, .019]
    model.config.update(finger_hold_follow=True, finger_retain_overshoot_m=.002)
    lower = dict(route["steps"][0], stage="lower", hold_s=.03, joints=np.zeros(7).tolist())
    route["steps"] = [
        lower,
        dict(lower, stage="release", attached=False),
        dict(lower, stage="retreat", attached=False),
    ]
    loaded_frame = model.sensors[0].get_current_frame
    for sensor in model.sensors:
        sensor.get_current_frame = lambda: (
            loaded_frame() if not commands or commands[-1][7] < .035
            else {"time": model.world.current_time, "contacts": []})

    result = model.execute(arguments, Event())

    assert result["operation_completed"] is True
    assert commands[0][7:] == pytest.approx([.016, .017])
    assert commands[-1][7:] == pytest.approx([.04, .04])
    assert result["returned_to_safe_pose"] is artifacts[-1][1]["returned_to_safe_pose"] is False
    assert result["observation_ready"] is artifacts[-1][1]["observation_ready"] is True


@pytest.mark.parametrize("drift,reject", [(False, False), (True, False), (True, True)])
def test_place_qualifies_descent_again_only_after_measured_drift(monkeypatch, drift, reject):
    model, arguments, commands, artifacts = _pour_correction_execution_fixture(monkeypatch)
    route = arguments["phase_route"]
    arguments["operation"] = route["operation"] = "place"
    nominal = np.asarray(route["tcp_from_object"])
    rest = np.asarray(route["original_return_pose"])
    shifted = pose_matrix([.012, 0., 0.], Rotation.from_euler("y", .24).as_quat()) @ nominal
    model._test_positions_ref[7:] = [.018, .019]
    route["start_object_pose"] = rest.tolist()
    above = [0., 0., model.config["lift_distance_m"], 0., 0., 0., 0.]
    waypoint = route["steps"][0]
    route["steps"] = [
        dict(waypoint, stage="transport", joints=above),
        dict(waypoint, stage="lower", joints=np.zeros(7).tolist(), allow_contact=True),
        dict(waypoint, stage="release", joints=np.zeros(7).tolist(), attached=False),
        dict(waypoint, stage="retreat", joints=above, attached=False),
    ]
    saved_route = deepcopy(route)
    released = None

    def body_pose(_source):
        relation = shifted if drift and model.world.steps else nominal
        pose = model.tcp() @ relation
        return released if released is not None else pose

    model.body_pose = body_pose
    apply_action = model.robot.apply_action

    def command(action):
        nonlocal released
        if action.joint_positions[7] >= .035 and released is None:
            released = body_pose(route["source_path"])
        apply_action(action)

    model.robot.apply_action = command
    loaded_frame = model.sensors[0].get_current_frame
    model.sensors[0].get_current_frame = lambda: (
        loaded_frame() if released is None else {"time": model.world.current_time, "contacts": []})

    def solve(_link, position, orientation, **_kwargs):
        return np.r_[position - [.1, 0., 1.],
                     Rotation.from_quat(np.roll(orientation, -1)).as_rotvec(), 0.], True

    model.hand_from_tcp = np.eye(4)
    model.solver = SimpleNamespace(compute_inverse_kinematics=solve)
    qualification_calls = []
    original_qualify = model.qualify

    def qualify(waypoints, source, relation, operation, supported_pose, **kwargs):
        assert supported_pose == pytest.approx(rest)
        assert relation == pytest.approx(shifted)
        assert kwargs["initial_joints"] == pytest.approx(above)
        assert [stage for _, _, stage in waypoints] == ["lower", "release", "retreat"]
        qualification_calls.append(waypoints)
        if reject:
            raise PhaseMotionError("payload_collision", "requalified lower hits the support")
        return original_qualify(waypoints, source, relation, operation, supported_pose, **kwargs)

    model.qualify = qualify
    result = model.execute(arguments, Event())

    assert len(qualification_calls) == int(drift)
    assert route == saved_route
    if reject:
        assert result["failure_code"] == "payload_collision"
        assert result["possession_state"] == "holding"
        assert all(command[7] < .035 for command in commands)
        assert {sample["stage"] for sample in artifacts[-1][1]["samples"]} == {"transport"}
    else:
        assert result["operation_completed"] is True
        assert released == pytest.approx(rest)
        if drift:
            assert np.asarray(commands[-1][:7]) != pytest.approx(above)


def test_pour_failed_current_seed_retries_same_full_pose_with_planned_seed(monkeypatch):
    from isaacsim_lab.phase_motion import local_inverse_kinematics

    model, arguments, commands, _ = _pour_correction_execution_fixture(monkeypatch)
    calls = []

    def solve(forward, target, seed, limits, tolerance):
        calls.append((target.copy(), seed.copy()))
        if len(calls) == 1:
            return seed.copy(), False  # Reproduce the measured local branch failure.
        return local_inverse_kinematics(forward, target, seed, limits, tolerance)

    monkeypatch.setattr("isaacsim_lab.phase_motion.local_inverse_kinematics", solve)
    result = model.execute(arguments, Event())
    assert result["operation_completed"] is True
    assert len(calls) == 2
    assert calls[0][0] == pytest.approx(calls[1][0])
    assert calls[0][1] == pytest.approx(np.zeros(7))
    route = arguments["phase_route"]
    assert calls[1][1] == pytest.approx(route["steps"][0]["joints"])
    wanted_body = model.tcp(np.asarray(route["steps"][0]["joints"])) @ np.asarray(route["tcp_from_object"])
    actual_body = model.observed_pose(route["source_path"])
    assert actual_body[:3, 3] == pytest.approx(wanted_body[:3, 3], abs=.002)
    assert Rotation.from_matrix(wanted_body[:3, :3].T @ actual_body[:3, :3]).magnitude() < .02
    assert result["measurements"]["final_tool_tip_error_m"] < .002
    assert result["measurements"]["final_tool_axis_error_rad"] < .02
    assert commands


@pytest.mark.parametrize("stage", ["process", "transport"])
def test_pour_failed_correction_or_distant_nominal_stops_before_any_command(monkeypatch, stage):
    model, arguments, commands, artifacts = _pour_correction_execution_fixture(monkeypatch)
    point = arguments["phase_route"]["steps"][0]
    point["stage"] = stage
    if stage == "transport":
        point["joints"][0] = .6
    calls = []

    def solve(_forward, target, seed, _limits, _tolerance):
        calls.append((target.copy(), seed.copy()))
        return seed.copy(), False

    monkeypatch.setattr("isaacsim_lab.phase_motion.local_inverse_kinematics", solve)
    monkeypatch.setattr("isaacsim_lab.phase_motion.local_tool_inverse_kinematics",
                        lambda _forward, _target, _relation, _tool, seed, *_: (seed.copy(), False))
    result = model.execute(arguments, Event())
    assert result["failure_code"] == ("ik_discontinuity" if stage == "transport" else "inverse_kinematics_failed")
    assert not commands and model.world.steps == 0
    assert not result["operation_completed"] and not result["world_change_started"]
    detail = artifacts[-1][1]["failure_detail"]
    assert ("transport: qualified pour waypoint joint delta 0.600000" if stage == "transport"
            else "measured pour-pose correction is unreachable") in detail
    if stage == "transport":
        assert not calls
        assert "maximum 0.500000" in detail
    else:
        assert len(calls) == 2
        assert calls[0][0] == pytest.approx(calls[1][0])


@pytest.mark.parametrize(("stage", "first_seed_fails", "branch_jump"),
                         [("process", False, False), ("exit", True, False), ("process", False, True)])
def test_pour_tip_axis_fallback_uses_measured_grip_and_checks_joint_delta(
    monkeypatch, stage, first_seed_fails, branch_jump
):
    from isaacsim_lab.phase_motion import local_tool_inverse_kinematics

    model, arguments, commands, _ = _pour_correction_execution_fixture(monkeypatch)
    route = arguments["phase_route"]
    point = route["steps"][0]
    point["stage"] = stage
    planned = np.asarray(point["joints"])
    expected_body = model.tcp(planned) @ np.asarray(route["tcp_from_object"])
    expected_relation = np.linalg.inv(model.tcp()) @ model.observed_pose(route["source_path"])
    full_seeds, tool_seeds = [], []

    def fail_full_pose(_forward, _target, seed, *_):
        full_seeds.append(seed.copy())
        return seed.copy(), False

    def solve_tip_axis(forward, target, relation, tool, seed, limits, tolerance):
        tool_seeds.append(seed.copy())
        assert target == pytest.approx(expected_body)
        assert relation == pytest.approx(expected_relation)
        if first_seed_fails and len(tool_seeds) == 1:
            return seed.copy(), False
        if branch_jump:
            return np.array([.6, 0., 0., 0., 0., 0., 0.]), True
        return local_tool_inverse_kinematics(forward, target, relation, tool, seed, limits, tolerance)

    monkeypatch.setattr("isaacsim_lab.phase_motion.local_inverse_kinematics", fail_full_pose)
    monkeypatch.setattr("isaacsim_lab.phase_motion.local_tool_inverse_kinematics", solve_tip_axis)
    result = model.execute(arguments, Event())

    assert np.asarray(full_seeds) == pytest.approx(np.array([np.zeros(7), planned]))
    expected_seeds = [np.zeros(7), planned] if first_seed_fails or branch_jump else [np.zeros(7)]
    assert np.asarray(tool_seeds) == pytest.approx(np.asarray(expected_seeds))
    if branch_jump:
        assert result["failure_code"] == "ik_discontinuity"
        assert not commands and model.world.steps == 0
    else:
        assert result["operation_completed"] is True
        assert result["measurements"]["final_tool_tip_error_m"] <= .002
        assert result["measurements"]["final_tool_axis_error_rad"] <= .02
        assert commands


@pytest.mark.parametrize(("outcome", "derived_tip"), [(value, False) for value in [
    "passes", "qualification_collision", "live_collision", "grasp_lost",
    "terminal_corrected", "terminal_collision", "terminal_still_drifted",
    "terminal_twice_corrected", "terminal_second_collision", "terminal_second_grasp_lost",
    "terminal_second_cancelled",
]] + [("terminal_corrected", True)])
def test_pour_requalifies_remaining_exit_after_discontinuous_solutions(monkeypatch, outcome, derived_tip):
    from isaacsim_lab.phase_motion import (
        GripContactWindow,
        local_tool_inverse_kinematics,
        tool_feature_errors,
    )

    model, arguments, commands, artifacts = _pour_correction_execution_fixture(monkeypatch)
    cancel = Event()
    second_check = []
    original_contact_valid = GripContactWindow.valid

    def measure_features(*args):
        errors = tool_feature_errors(*args)
        if len(terminal_checks) == 1 and errors[1] > .02:
            second_check.append((len(commands), model.joints().copy()))
            if outcome == "terminal_second_cancelled":
                cancel.set()
        return errors

    monkeypatch.setattr("isaacsim_lab.phase_motion.tool_feature_errors", measure_features)
    monkeypatch.setattr(GripContactWindow, "valid", lambda window: (
        False if outcome == "terminal_second_grasp_lost" and second_check else original_contact_valid(window)))
    route = arguments["phase_route"]
    if derived_tip:
        _install_prepared_derived_tip(arguments)
    transport = dict(route["steps"][0], stage="transport")
    route["steps"] = [transport,
                      dict(transport, stage="exit", joints=[.05, 0., .02, 0., .1, 0., 0.], hold_s=.03),
                      dict(transport, stage="exit", joints=[.08, 0., .04, 0., .05, 0., 0.])]
    original_steps = deepcopy(route["steps"])
    relation = np.linalg.inv(model.tcp()) @ model.observed_pose(route["source_path"])
    nominal = np.asarray(route["tcp_from_object"])
    first_joints = np.asarray(transport["joints"])
    far = first_joints + np.array([.6, 0., 0., 0., 0., 0., 0.])
    attempts, qualification_points = [], []
    loaded_frame = model.sensors[0].get_current_frame
    terminal_checks = []
    terminal_waypoint = None
    terminal_drift = pose_matrix([.003, 0., 0.], Rotation.from_euler("y", .15).as_quat()) @ relation
    def further_drift(attempt):
        return pose_matrix([.003 + .003 * attempt, 0., 0.],
                           Rotation.from_euler("y", .15 + .04 * attempt).as_quat()) @ relation
    body_pose = model.body_pose

    def observed_pose(source):
        if terminal_waypoint is not None and np.allclose(model.joints(), terminal_waypoint, atol=1e-9):
            return model.tcp() @ terminal_drift
        if terminal_checks and (outcome == "terminal_twice_corrected" or outcome.startswith("terminal_second")):
            return model.tcp() @ further_drift(1)
        if outcome == "terminal_still_drifted" and terminal_checks:
            return model.tcp() @ further_drift(len(terminal_checks))
        if terminal_checks:
            return model.tcp() @ terminal_drift
        return body_pose(source)

    model.body_pose = observed_pose

    def contact_frame():
        if outcome == "grasp_lost" and attempts:
            return {"time": model.world.current_time, "contacts": []}
        return loaded_frame()

    model.sensors[0].get_current_frame = contact_frame

    def distant_full_pose(_forward, _target, seed, *_):
        attempts.append(seed.copy())
        return far.copy(), True

    def tool_solver(*args):
        if derived_tip:
            assert args[3]["tip_offset_m"] == route["pour_lip_selection"]["derived_tip_local_m"]
        if not qualification_points:
            attempts.append(args[4].copy())
            return far.copy(), True
        return local_tool_inverse_kinematics(*args)

    model.hand_from_tcp = np.eye(4)
    model.solver = SimpleNamespace(compute_inverse_kinematics=lambda _link, position, orientation, **_kwargs: (
        np.r_[position - [.1, 0., 1.], Rotation.from_quat(np.roll(orientation, -1)).as_rotvec(), 0.], True))
    original_qualify = model.qualify
    original_correct = model._pour_corrected_joints
    qualifying = False

    def qualify(waypoints, source, measured, operation, supported_pose, **kwargs):
        nonlocal qualifying, terminal_waypoint
        assert kwargs["initial_joints"] == pytest.approx(first_joints)
        assert measured == pytest.approx(relation)
        qualification_points.extend(waypoints)
        qualifying = True
        try:
            qualified = original_qualify(waypoints, source, measured, operation, supported_pose, **kwargs)
            if outcome.startswith("terminal_"):
                terminal_waypoint = np.asarray(qualified["steps"][-1]["joints"])
            return qualified
        finally:
            qualifying = False

    def correct(start, planned, target, measured, tool, stage):
        if terminal_waypoint is not None:
            if not terminal_checks:
                assert start == pytest.approx(terminal_waypoint)
                assert measured == pytest.approx(terminal_drift)
            else:
                assert measured == pytest.approx(further_drift(len(terminal_checks)))
            assert target == pytest.approx(model.tcp(original_steps[-1]["joints"]) @ nominal)
            terminal_checks.append(len(commands))
        return original_correct(start, planned, target, measured, tool, stage)

    def collide(joints, _source, _allow_contact, attached, measured, *_args, **_kwargs):
        assert attached
        if not outcome.startswith("terminal_"):
            assert measured == pytest.approx(relation)
        if ((outcome == "terminal_collision" and terminal_checks)
                or (outcome == "terminal_second_collision" and len(terminal_checks) == 2)):
            raise PhaseMotionError("payload_collision", "terminal correction hits receiver")
        if ((qualifying and outcome == "qualification_collision")
                or (not qualifying and qualification_points and outcome == "live_collision")):
            raise PhaseMotionError("payload_collision", "exit hits receiver")

    model.qualify = qualify
    model._pour_corrected_joints = correct
    model._collisions = collide
    monkeypatch.setattr("isaacsim_lab.phase_motion.local_inverse_kinematics", distant_full_pose)
    monkeypatch.setattr("isaacsim_lab.phase_motion.local_tool_inverse_kinematics", tool_solver)
    result = model.execute(arguments, cancel)

    assert route["steps"] == original_steps
    if derived_tip:
        assert result["operation_completed"], artifacts[-1][1].get("failure_detail")
    assert np.asarray(attempts[:4]) == pytest.approx(
        np.asarray([first_joints.tolist(), original_steps[1]["joints"]] * 2))
    if outcome == "grasp_lost":
        assert not qualification_points
        assert result["failure_code"] == "physical_grasp_lost"
        assert all(command[0] <= first_joints[0] for command in commands)
        assert {sample["stage"] for sample in artifacts[-1][1]["samples"]} == {"transport"}
        return
    assert len(qualification_points) == 2
    for (target, hold, stage), point in zip(qualification_points, original_steps[1:], strict=True):
        assert target @ relation == pytest.approx(model.tcp(point["joints"]) @ nominal)
        assert (hold, stage) == (point["hold_s"], "exit")
    readiness, = [artifact for kind, artifact in artifacts if kind == "readiness"]
    assert readiness["trigger_code"] == "ik_discontinuity"
    feedback = artifacts[-1][1]
    if outcome.startswith("terminal_"):
        correction = feedback["terminal_exit_correction"]
        assert correction["attempt_count"] == len(terminal_checks)
        assert correction["axis_error_before_rad"] == pytest.approx(.15)
        assert correction["tip_error_before_m"] > 0.
        if derived_tip:
            expected = model.tcp(original_steps[-1]["joints"]) @ nominal
            drifted = model.tcp(terminal_waypoint) @ terminal_drift
            derived_error = tool_feature_errors(drifted, expected, route["target"]["tool_frame"])[0]
            old_error = tool_feature_errors(drifted, expected, arguments["manipulation_target"]["tool_frame"])[0]
            assert correction["tip_error_before_m"] == pytest.approx(derived_error)
            assert abs(derived_error - old_error) > .0001
        assert correction["axis_error_after_rad"] == result["measurements"]["final_tool_axis_error_rad"]
        assert correction["tip_error_after_m"] == result["measurements"]["final_tool_tip_error_m"]
    else:
        assert "terminal_exit_correction" not in feedback
    if outcome in {"passes", "terminal_corrected", "terminal_twice_corrected"}:
        assert readiness["qualification"] == "passed"
        assert result["operation_completed"] is True
        assert result["measurements"]["final_tool_tip_error_m"] <= .002
        assert result["measurements"]["final_tool_axis_error_rad"] <= .02
        assert len(terminal_checks) == {"passes": 0, "terminal_corrected": 1, "terminal_twice_corrected": 2}[outcome]
    elif outcome in {"terminal_collision", "terminal_still_drifted"}:
        assert len(terminal_checks) == (3 if outcome == "terminal_still_drifted" else 1)
        assert result["operation_completed"] is False
        assert result["possession_state"] == "holding"
        if outcome == "terminal_collision":
            assert result["failure_code"] == "payload_collision"
            assert len(commands) == terminal_checks[0] + 1  # Existing terminal hold only.
            assert commands[-1][:7] == pytest.approx(terminal_waypoint)
        else:
            assert result["failure_code"] == "measured_postcondition_failed"
            assert result["measurements"]["final_tool_axis_error_rad"] > .02
    elif outcome.startswith("terminal_second"):
        assert result["operation_completed"] is False
        assert result["failure_code"] == {
            "terminal_second_collision": "payload_collision",
            "terminal_second_grasp_lost": "physical_grasp_lost",
            "terminal_second_cancelled": "cancelled",
        }[outcome]
        assert len(terminal_checks) == (1 if outcome == "terminal_second_grasp_lost" else 2)
        command_count, stopped_joints = second_check[0]
        assert len(commands) == command_count + 1  # Existing stop hold; no new motion.
        assert commands[-1][:7] == pytest.approx(stopped_joints)
    else:
        assert readiness["qualification"] == ("rejected" if outcome == "qualification_collision" else "passed")
        assert result["failure_code"] == "payload_collision"
        assert result["possession_state"] == "holding"
        assert all(command[0] <= first_joints[0] for command in commands)
        assert {sample["stage"] for sample in artifacts[-1][1]["samples"]} == {"transport"}


@pytest.mark.parametrize("derived_tip", [False, True])
def test_pour_transport_uses_planned_waypoint_then_measures_hold_with_grip_drift(monkeypatch, derived_tip):
    from pick_place_workflow.cycle_protocol import evaluate_process_feedback
    from isaacsim_lab.phase_motion import local_inverse_kinematics

    model, arguments, commands, artifacts = _pour_correction_execution_fixture(monkeypatch)
    monkeypatch.setattr("pick_place_workflow.cycle_protocol.evaluate_process_feedback", evaluate_process_feedback)
    route = arguments["phase_route"]
    if derived_tip:
        _install_prepared_derived_tip(arguments)
    transport = dict(route["steps"][0], stage="transport")
    process = dict(transport, stage="process", hold_s=.2, joints=[.05, 0., 0., 0., 1., 0., 0.])
    route["steps"] = [transport, *(
        dict(process, hold_s=0., joints=[.05, 0., 0., 0., angle, 0., 0.]) for angle in (.3, .65)
    ), process]
    nominal_relation = np.asarray(route["tcp_from_object"])
    drift = pose_matrix([.003, 0., 0.], Rotation.from_euler("y", .1).as_quat())
    model.body_pose = lambda _source: model.tcp() @ drift @ nominal_relation
    route["start_object_pose"] = model.body_pose(None).tolist()
    tool = route["target"]["tool_frame"]
    wanted_body = model.tcp(np.asarray(process["joints"])) @ nominal_relation
    route["target"]["process_frame"]["origin_m"] = (
        wanted_body[:3, 3] + wanted_body[:3, :3] @ tool["tip_offset_m"]).tolist()
    model.profile.evaluation_profile = lambda: {
        "max_sample_gap_s": .02, "alignment_tolerance_m": .05,
        "tilt_tolerance_rad": .02, "maximum_tilt_rad": 1.2,
    }
    calls = []

    def solve(forward, target, seed, limits, tolerance):
        calls.append(seed.copy())
        return local_inverse_kinematics(forward, target, seed, limits, tolerance)

    monkeypatch.setattr("isaacsim_lab.phase_motion.local_inverse_kinematics", solve)
    result = model.execute(arguments, Event())
    assert result["operation_completed"] is True, (result, artifacts[-1])
    assert result["measurements"]["qualified_tilt_hold_s"] >= .1
    assert len(calls) == 3 and calls[0] == pytest.approx(transport["joints"])
    assert any(command[:7] == pytest.approx(transport["joints"]) for command in commands)
    process_samples = [sample for sample in artifacts[-1][1]["samples"] if sample["stage"] == "process"]
    assert process_samples
    assert all(sample["attachment_rotation_error_rad"] > model.config["grasp_rotation_tolerance_rad"]
               and sample["grasp_valid"] for sample in process_samples)

    if derived_tip:
        old_tip = arguments["manipulation_target"]["tool_frame"]["tip_offset_m"]
        for sample in process_samples:
            body = np.asarray(sample["object_pose"])
            origin = np.asarray(route["target"]["process_frame"]["origin_m"])
            expected = np.linalg.norm(body[:3, 3] + body[:3, :3] @ tool["tip_offset_m"] - origin)
            old_alignment = np.linalg.norm(body[:3, 3] + body[:3, :3] @ old_tip - origin)
            assert sample["alignment_error_m"] == pytest.approx(expected)
            assert abs(old_alignment - expected) > .001


@pytest.mark.parametrize("stage", ["process", "transport"])
def test_pour_measured_payload_collision_rejects_before_apply(monkeypatch, stage):
    from isaacsim_lab.phase_motion import local_inverse_kinematics

    model, arguments, commands, artifacts = _pour_correction_execution_fixture(monkeypatch)
    arguments["phase_route"]["steps"][0]["stage"] = stage
    calls, checked = [], []

    def solve(forward, target, seed, limits, tolerance):
        calls.append(seed.copy())
        return ((seed.copy(), False) if len(calls) == 1
                else local_inverse_kinematics(forward, target, seed, limits, tolerance))

    def collide(joints, _source, _allow_contact, attached, relation, *_args, **_kwargs):
        assert attached
        observed_relation = np.linalg.inv(model.tcp()) @ model.observed_pose("/World/source")
        assert relation == pytest.approx(observed_relation)
        checked.append(joints.copy())
        raise PhaseMotionError("route_collision", "corrected path hits receiver")

    monkeypatch.setattr("isaacsim_lab.phase_motion.local_inverse_kinematics", solve)
    model._collisions = collide
    result = model.execute(arguments, Event())
    assert len(calls) == (2 if stage == "process" else 0)
    assert checked
    assert result["failure_code"] == "route_collision"
    assert "corrected path hits receiver" in artifacts[-1][1]["failure_detail"]
    assert not commands and model.world.steps == 0


def test_grasp_error_is_independent_of_object_coordinate_origin():
    from isaacsim_lab.phase_motion import grasp_pose_errors

    reference = pose_matrix([.01, .02, .15], Rotation.from_euler('z', .4).as_quat())
    motion = pose_matrix([.003, 0, 0], Rotation.from_euler('x', .05).as_quat())
    current = motion @ reference
    reframe = pose_matrix([2, 1, -.7], Rotation.from_euler('xyz', [.3, -.2, .1]).as_quat())
    assert grasp_pose_errors(reference, current) == pytest.approx((.003, .05))
    assert grasp_pose_errors(reference @ reframe, current @ reframe) == pytest.approx((.003, .05))
    # The old body-origin displacement changes despite identical physical motion.
    assert np.linalg.norm((current @ reframe)[:3, 3] - (reference @ reframe)[:3, 3]) > .008


@pytest.mark.parametrize('translation,angle,index,threshold', [
    (.009, .01, 0, .008), (0., .081, 1, .08),
])
def test_grasp_anchor_still_rejects_true_translation_and_rotation(translation, angle, index, threshold):
    from isaacsim_lab.phase_motion import grasp_pose_errors

    reference = pose_matrix([0, 0, .15], [0, 0, 0, 1])
    motion = pose_matrix([translation, 0, 0], Rotation.from_euler('x', angle).as_quat())
    assert grasp_pose_errors(reference, motion @ reference)[index] > threshold


def test_observed_frame_tracks_body_displacement_without_using_body_origin_as_tool_origin():
    model = IsaacPhaseMotion.__new__(IsaacPhaseMotion)
    captured_body = pose_matrix([3., 2., 1.], Rotation.from_euler('z', .6).as_quat())
    observed_frame = pose_matrix([.1, .2, 1.1], [0, 0, 0, 1])
    body_from_observed = np.linalg.inv(captured_body) @ observed_frame
    motion = pose_matrix([.01, .02, .04], Rotation.from_euler('x', .2).as_quat())
    model.body_from_observed = {'object': body_from_observed}
    model.body_pose = lambda _: motion @ captured_body
    assert model.observed_pose('object') == pytest.approx(motion @ observed_frame)


@pytest.mark.parametrize("kind", ["panda_link0", "panda_link2", "finger", "payload"])
@pytest.mark.parametrize("explicit_mount", [False, True])
def test_internal_mount_collider_is_checked_except_at_link0_connection(monkeypatch, kind, explicit_mount):
    import sys
    import types

    mount = "/World/Ridgebase/arm_mount_link/elevation_column"
    model = IsaacPhaseMotion.__new__(IsaacPhaseMotion)
    model.config = config()
    model.config["mount_collision_paths"] = [mount]
    model.robot = SimpleNamespace(prim_path="/World/Ridgebase")
    model.hand_from_tcp = np.eye(4)
    model.tcp = lambda _q: pose_matrix([0., 0., 1.], [0., 0., 0., 1.])
    model.solver = SimpleNamespace(compute_forward_kinematics=lambda _link, _q: (np.array([0., 0., 1.]), np.eye(3)))
    model.spheres = [{kind: [{"center": [0., 0., 0.], "radius": .02}]}] if kind.startswith("panda_link") else []
    box = (np.array([-.01, -.01, -.01]), np.array([.01, .01, .01]))
    model.finger_boxes = lambda **_kw: [box] if kind == "finger" else []
    model.payload_geometry = {"/source": [box]}
    carb = types.ModuleType("carb")
    carb.Float3 = carb.Float4 = lambda *args: tuple(args)
    monkeypatch.setitem(sys.modules, "carb", carb)
    physx = types.ModuleType("omni.physx")
    queried = []

    def overlap(*args):
        path = mount if explicit_mount else "/World/Ridgebase/panda_link2/geometry"
        queried.append(path)
        args[-2](SimpleNamespace(collision=path))

    physx.get_physx_scene_query_interface = lambda: SimpleNamespace(overlap_box=overlap, overlap_sphere=overlap)
    monkeypatch.setitem(sys.modules, "omni.physx", physx)

    def check():
        model._collisions(np.zeros(7), "/source", False, kind == "payload", np.eye(4))

    if explicit_mount and kind != "panda_link0":
        with pytest.raises(PhaseMotionError) as caught:
            check()
        assert caught.value.code == ("payload_collision" if kind == "payload" else "route_collision")
        assert mount in str(caught.value)
    else:
        check()
    assert queried


def _circular_pour_fixture():
    model, arguments = _pour_preparation_fixture()
    arguments.update(entity_ref="entity://source", process_feature_candidate_set_ref="features://fresh",
                     process_feature_refs=["feature://source", "feature://receiver"])
    arguments["manipulation_target"]["tool_frame"]["tip_offset_m"] = [.02, 0., .08]
    arguments["manipulation_target"]["tool_frame"]["tip_axis_local"] = [0., 0., 1.]
    capture = pose_matrix([.4, -.2, .9], Rotation.from_euler("z", .3).as_quat())
    context = {
        **{key: arguments[key] for key in ("entity_ref", "observation_ref", "scene_revision", "frame_id",
                                          "calibration_ref", "process_feature_candidate_set_ref")},
        "selected_feature_ref": "feature://source", "geometry_ref": "geometry://fresh",
        "entity_prim_path": arguments["manipulation_target"]["entity_prim_path"],
        "qualification": "task_conditioned_opening_projection", "opening_source_role": "opening",
        "geometry_qualification": "validated_observation", "captured_body_pose": capture.tolist(),
        "center_world": (capture[:3, :3] @ [0., 0., .08] + capture[:3, 3]).tolist(),
        "selected_tip_world": (capture[:3, :3] @ [.02, 0., .08] + capture[:3, 3]).tolist(),
        "axis_world": [0., 0., 1.], "radius_m": .02,
    }
    arguments["observation_model"].update(pour_opening=context, observation_ref="observation://acquire-old",
                                          captured_body_pose=np.eye(4).tolist(), geometry_ref="geometry://acquire-old")
    state = {"stage": None, "attempts": [], "completed": []}
    actual_qualify = model.qualify

    def qualify(points, *args, **kwargs):
        state["attempts"].append(points)

        def progress(stage, status, **_details):
            state["stage"] = stage
            if status == "completed":
                state["completed"].append(stage)

        return actual_qualify(points, *args, progress=progress, **kwargs)

    def collide(joints, _source, _contact, _attached, relation, *_args, **_kwargs):
        if state["stage"] != "process":
            return
        body = model.tcp(joints) @ relation
        # Cartesian fixture receiver: only the opposite-side tilted approach
        # clears its rim, and the complete source opening must stay above it.
        radial_down = -body[:3, :3].T @ np.array([0., 0., 1.])
        radial_down[2] = 0.
        lowest = np.array([0., 0., .08]) + .02 * radial_down / np.linalg.norm(radial_down)
        height = (body[:3, :3] @ lowest + body[:3, 3])[2] - .8
        if body[0, 2] > -.5 or height < .038:
            raise PhaseMotionError("payload_collision", "process: source rim overlaps receiver")

    model.qualify = qualify
    model._collisions = collide
    return model, arguments, state


def test_circular_pour_fallback_uses_consistent_tip_and_real_qualification():
    model, arguments, state = _circular_pour_fixture()
    before = deepcopy(arguments)
    route, _ = model.prepare(arguments)
    selection = route["pour_lip_selection"]
    assert len(state["attempts"]) == 62  # Existing24 centered +36 offsets, then two same-grid fallbacks.
    assert selection["strategy"] == "upright_pivot_lowest_qualified_opening_rim"
    assert selection["original_tip_local_m"] == [.02, 0., .08]
    assert selection["derived_tip_local_m"] == pytest.approx([-.02, 0., .08])
    assert route["target"]["tool_frame"]["tip_offset_m"] == selection["derived_tip_local_m"]
    assert selection["source_lineage"]["observation_ref"] == arguments["observation_ref"]
    assert selection["opening_center_local_m"] == pytest.approx([0., 0., .08])
    original, fallback = state["attempts"][1], state["attempts"][-1]
    for (old_pose, hold, stage), (pose, new_hold, new_stage) in zip(original, fallback, strict=True):
        assert (hold, stage) == (new_hold, new_stage)
        assert pose[:3, :3] == pytest.approx(old_pose[:3, :3])
        old_body = old_pose @ np.asarray(route["tcp_from_object"])
        body = pose @ np.asarray(route["tcp_from_object"])
        old_tip = old_body[:3, 3] + old_body[:3, :3] @ selection["original_tip_local_m"]
        new_tip = body[:3, 3] + body[:3, :3] @ selection["derived_tip_local_m"]
        assert new_tip == pytest.approx(old_tip)
    assert state["completed"][-7:] == ["transport"] * 3 + ["process"] + ["exit"] * 3
    assert {p["stage"] for p in route["steps"]} == {"transport", "process", "exit"}
    assert arguments == before


@pytest.mark.parametrize("change", ["missing", "observation_ref", "scene_revision", "calibration_ref",
                                     "entity_ref", "selected_feature_ref", "spout", "nan", "zero_radius",
                                     "selected_tip_mismatch"])
def test_circular_pour_missing_or_invalid_context_does_not_enable_fallback(change):
    model, arguments, state = _circular_pour_fixture()
    opening = arguments["observation_model"]["pour_opening"]
    if change == "missing":
        arguments["observation_model"].pop("pour_opening")
    elif change == "spout":
        opening["opening_source_role"] = "spout"
    elif change == "nan":
        opening["center_world"][0] = float("nan")
    elif change == "zero_radius":
        opening["radius_m"] = 0.
    elif change == "selected_tip_mismatch":
        opening["selected_tip_world"][0] += .03
    else:
        opening[change] = "stale://wrong"
    with pytest.raises(PhaseMotionError, match="source rim overlaps receiver") as error:
        model.prepare(arguments)
    assert error.value.code == "pour_route_unavailable"
    assert len(state["attempts"]) == 60


@pytest.mark.parametrize("failure", ["route_collision", "ik_discontinuity"])
def test_circular_pour_fallback_cannot_bypass_exit_checks(monkeypatch, failure):
    model, arguments, state = _circular_pour_fixture()
    collisions = model._collisions
    inverse = model.solver.compute_inverse_kinematics

    def collide(*args, **kwargs):
        collisions(*args, **kwargs)
        if state["stage"] == "exit" and failure == "route_collision":
            raise PhaseMotionError(failure, "exit receiver")

    def solve(*args, **kwargs):
        q, ok = inverse(*args, **kwargs)
        if state["stage"] == "exit" and failure == "ik_discontinuity":
            q[-1] = kwargs["warm_start"][-1] + .8
        return q, ok

    model._collisions = collide
    model.solver.compute_inverse_kinematics = solve
    if failure == "ik_discontinuity":
        from isaacsim_lab.phase_motion import local_inverse_kinematics

        def local(forward, target, seed, *args):
            if state["stage"] == "exit":
                return seed.copy(), False
            return local_inverse_kinematics(forward, target, seed, *args)

        monkeypatch.setattr("isaacsim_lab.phase_motion.local_inverse_kinematics",
                            local)
    with pytest.raises(PhaseMotionError) as error:
        model.prepare(arguments)
    assert error.value.code == "pour_route_unavailable"
    assert "process" in state["completed"]
    assert len(state["attempts"]) == 84
    assert "exit" in str(error.value)


def _install_prepared_derived_tip(arguments):
    preparation, request, _state = _circular_pour_fixture()
    prepared, _evidence = preparation.prepare(request)
    route = arguments["phase_route"]
    arguments["manipulation_target"] = deepcopy(prepared["target"])
    arguments["manipulation_target"]["tool_frame"]["tip_offset_m"] = prepared["pour_lip_selection"]["original_tip_local_m"]
    route["target"]["tool_frame"] = deepcopy(prepared["target"]["tool_frame"])
    route["pour_lip_selection"] = deepcopy(prepared["pour_lip_selection"])


def test_pour_arrives_upright_pivots_at_lip_then_rights_before_retreat():
    relation = pose_matrix([.03, -.02, -.1], Rotation.from_euler('z', .3).as_quat())
    body = np.eye(4)
    target = {'process_frame': {'origin_m': [.2, 0, .8], 'axis': [0., 0., 1.]},
              'tool_frame': {'tip_offset_m': [.01, .02, .08]}}
    points = process_waypoints('pour', {'tilt_rad': 1., 'hold_s': 2.},
                               np.linalg.inv(relation), body, relation, target, config())
    pivot = next(i for i, p in enumerate(points) if p[2] == 'process')
    tip = np.array(target['tool_frame']['tip_offset_m'])
    poses = [p[0] @ relation for p in points]
    for pose in poses[:pivot-1]:
        assert pose[:3, 2] == pytest.approx([0, 0, 1])
    assert poses[pivot+2][:3, 2] == pytest.approx([0, 0, 1])
    positions = [p[:3, 3] + p[:3, :3] @ tip for p in poses]
    assert positions[pivot-2] == pytest.approx(positions[pivot-1])
    assert positions[pivot+1] == pytest.approx(positions[pivot+2])
    assert positions[pivot-1][2] > positions[pivot][2]
    assert positions[pivot+1][2] > positions[pivot][2]
    assert points[pivot][1] == pytest.approx(2. + config()['settle_s'])


@pytest.mark.parametrize('operation', ['pour', 'place'])
def test_phase_retiming_preserves_hold_and_contact_boundaries(monkeypatch, operation):
    model, args, _, _ = execution_fixture(monkeypatch)
    route = args['phase_route']
    route['operation'] = operation
    point = dict(route['steps'][0], stage='transport', attached=True, hold_s=0., allow_contact=False)
    def q(x):
        return [x, 0., 0., 0., 0., 0., 0.]
    route['steps'] = [dict(point, joints=q(.01)), dict(point, joints=q(.02), hold_s=.2),
                      dict(point, joints=q(.03)),
                      dict(point, stage='process' if operation == 'pour' else 'lower', joints=q(.04), hold_s=.3),
                      dict(point, stage='exit' if operation == 'pour' else 'release', joints=q(.04),
                           attached=operation == 'pour', hold_s=.1)]
    if operation == 'place':
        route['steps'].append(dict(point, stage='retreat', joints=q(.01), attached=False))
    model._time_phase_route(route)
    steps = route['execution_steps']
    assert sum(p['hold_s'] for p in steps) == pytest.approx(.6)
    held = next(i for i, p in enumerate(steps) if p['hold_s'] == .2)
    assert steps[held]['joints'] == pytest.approx(q(.02))
    assert steps[held+1]['joints'][0] > .02
    assert all(p.get('continuous') for p in steps if p['stage'] != 'release')
    if operation == 'place':
        release = next(p for p in steps if p['stage'] == 'release')
        assert not release.get('continuous') and not release['attached']
    samples = np.array([route['start_joints'], *[p['joints'] for p in steps]])
    velocity = np.diff(samples, axis=0)/model.dt
    assert np.max(np.abs(velocity)) <= model.config['joint_velocity_rad_s']


def test_retiming_checks_new_interior_collision_and_released_body(monkeypatch):
    model, args, _, _ = execution_fixture(monkeypatch)
    route = args['phase_route']
    route['operation'] = 'place'
    route['steps'] = [dict(route['steps'][1], stage='retreat', attached=False, hold_s=0.,
                           joints=[.02, 0., 0., 0., 0., 0., 0.])]
    checked = []
    def collision(q, *_args, **kwargs):
        assert kwargs['released_pose'] == pytest.approx(np.asarray(route['original_return_pose']))
        checked.append(q[0])
        if .004 < q[0] < .006:
            raise PhaseMotionError('route_collision', 'new retimed interior intersects released body')
    model._collisions = collision
    with pytest.raises(PhaseMotionError, match='retimed interior'):
        model._time_phase_route(route)
    assert any(.004 < value < .006 for value in checked)
    assert 'execution_steps' not in route


def _retimed_pour_execution_fixture(monkeypatch):
    model, args, commands, artifacts = _pour_correction_execution_fixture(monkeypatch)
    for sensor in model.sensors:
        raw_frame = sensor.get_current_frame
        sensor.get_current_frame = lambda raw_frame=raw_frame: dict(raw_frame(), in_contact=True)
    def inverse(_link, position, orientation, **_kwargs):
        return np.r_[position - [.1, 0., 1.],
                     Rotation.from_quat(np.roll(orientation, -1)).as_rotvec(), 0.], True
    model.hand_from_tcp = np.eye(4)
    model.solver = SimpleNamespace(compute_inverse_kinematics=inverse)
    route = args['phase_route']
    first = dict(route['steps'][0], joints=[.02, 0., 0., 0., .3, 0., 0.], hold_s=.04)
    route['steps'] = [first, dict(first, stage='exit', joints=np.zeros(7).tolist(), hold_s=.02)]
    model._time_phase_route(route)
    return model, args, commands, artifacts


def test_pour_entry_accepts_fresh_substep_raw_load_without_advancing_world(monkeypatch):
    model, args, commands, artifacts = _retimed_pour_execution_fixture(monkeypatch)
    model.world.current_time = 1.
    model.sensors = [SimpleNamespace(get_current_frame=lambda: {
        'time': model.world.current_time - model.dt/16, 'in_contact': True,
        'contacts': [{'body0': '/World/source/mesh', 'body1': '/World/Franka/finger',
                      'impulse': [1., 0., 0.]}]}) for _ in range(2)]
    execute = model._execute_motion
    def empty_entry(arguments, cancel, record_frame, window):
        assert window.frames == [{}, {}] and window.latest == [None, None]
        return execute(arguments, cancel, record_frame, window)
    model._execute_motion = empty_entry
    artifact = model._artifact
    def capture(kind, value):
        if value.get('kind') == 'measured_pour_entry_contact':
            assert model.world.steps == 0 and model.world.current_time == 1. and not commands
        return artifact(kind, value)
    model._artifact = capture
    result = model.execute(args, Event())
    assert result['operation_completed'], result
    evidence = next(value for _, value in artifacts if value.get('kind') == 'measured_pour_entry_contact')
    assert evidence['contact_window_start_s'] == pytest.approx(1.-2*model.dt)
    assert evidence['contact_window_end_s'] == 1.
    assert evidence['selected_contact_impulse_ns'] == [1., 1.]
    assert evidence['contact_substep_samples'] == [1, 1]
    assert [v[0]['timestamp_s'] for v in evidence['selected_contacts']] == pytest.approx([1.-model.dt/16]*2)
    feedback = artifacts[-1][1]
    assert feedback['samples'][0]['contact_window_start_s'] == 1.
    assert feedback['samples'][0]['contact_window_end_s'] == pytest.approx(1.+model.dt)


@pytest.mark.parametrize('invalid', ['stale', 'future', 'missing', 'unilateral', 'other_body', 'zero_load'])
def test_pour_entry_rejects_invalid_raw_load_before_first_command(monkeypatch, invalid):
    model, args, commands, artifacts = _retimed_pour_execution_fixture(monkeypatch)
    model.world.current_time = 1.
    frames = [{'time': 1.-model.dt/16, 'in_contact': True,
               'contacts': [{'body0': '/World/source/mesh', 'body1': '/World/Franka/finger',
                             'impulse': [1., 0., 0.]}]} for _ in range(2)]
    if invalid == 'stale':
        frames[0]['time'] = 1.-2.01*model.dt
    elif invalid == 'future':
        frames[0]['time'] = 1.+model.dt/16
    elif invalid == 'missing':
        frames[0].pop('contacts')
    elif invalid == 'unilateral':
        frames[0]['contacts'] = []
    elif invalid == 'other_body':
        frames[0]['contacts'][0]['body0'] = '/World/other/mesh'
    else:
        frames[0]['contacts'][0]['impulse'] = [0., 0., 0.]
    model.sensors = [SimpleNamespace(get_current_frame=lambda frame=frame: frame) for frame in frames]
    result = model.execute(args, Event())
    assert not result['operation_completed']
    assert result['failure_code'] == ('PhaseMotionError' if invalid == 'missing' else 'physical_grasp_lost')
    if invalid == 'missing':
        # Existing terminal readback preserves an unknown outcome when the
        # sampling failure also prevents a final possession measurement.
        assert artifacts[-1][1]['original_failure_code'] == 'contact_sampling_failed'
        assert result['status'] == 'unknown' and not result['outcome_known']
    assert model.world.current_time == 1. and model.world.steps == 0 and not commands
    assert not result['world_change_started']
    assert artifacts[-1][1]['failure_code'] == result['failure_code']


def test_retimed_pour_requalifies_measured_stages_without_single_frame_ik_jump(monkeypatch):
    model, args, commands, artifacts = _retimed_pour_execution_fixture(monkeypatch)
    calls = []
    qualify = model.qualify
    def measured(*positional, **kwargs):
        calls.append((model.joints().copy(), deepcopy(kwargs), len(commands)))
        assert kwargs['initial_joints'] == pytest.approx(model.joints())
        return qualify(*positional, **kwargs)
    model.qualify = measured
    result = model.execute(args, Event())
    assert result['operation_completed'], result
    assert len(calls) > 2
    assert all(b[2] > a[2] for a, b in zip(calls, calls[1:]))
    receipts = [v for _, v in artifacts if v.get('kind') == 'measured_pour_stage_requalification']
    assert list(dict.fromkeys(v['stage'] for v in receipts)) == ['process', 'exit']
    assert all(v['nominal_window_end'] >= v['nominal_progress'] for v in receipts)
    assert all(v['route']['execution_steps'] for v in receipts)
    assert all(p['continuous'] for v in receipts for p in v['route']['execution_steps'])
    samples = np.array([np.zeros(7), *[q[:7] for q in commands], commands[-1][:7]])
    velocity = np.diff(samples, axis=0)/model.dt
    acceleration = np.diff(np.vstack([np.zeros(7), velocity]), axis=0)/model.dt
    assert np.max(np.abs(velocity)) <= model.config['joint_velocity_rad_s']
    assert np.max(np.abs(acceleration)) <= model.config['joint_acceleration_rad_s2']
    expected = model.tcp(np.zeros(7)) @ np.asarray(args['phase_route']['tcp_from_object'])
    from isaacsim_lab.phase_motion import tool_feature_errors
    tip, axis = tool_feature_errors(model.observed_pose('/World/source'), expected,
                                   args['phase_route']['target']['tool_frame'])
    assert tip < model.config['position_tolerance_m'] and axis < .02


@pytest.mark.parametrize("servo_response", [1., .85])
def test_pour_windows_finish_with_continuous_drift_and_servo_lag(monkeypatch, servo_response):
    from isaacsim_lab.phase_motion import tool_feature_errors

    model, args, commands, artifacts = _retimed_pour_execution_fixture(monkeypatch)
    route = args['phase_route']
    base = route['steps'][0]
    knots = [
        ('transport', False, [.03, 0., .02, 0., 0., 0., 0.], 0.),
        ('transport', True, [.03, 0., .02, 0., .3, 0., 0.], 0.),
        ('process', False, [.03, 0., 0., 0., .3, 0., 0.], .15),
        ('exit', False, [.03, 0., .02, 0., .3, 0., 0.], 0.),
        ('exit', True, [.03, 0., .02, 0., 0., 0., 0.], 0.),
        ('exit', False, [0., 0., .02, 0., 0., 0., 0.], .04),
    ]
    route['steps'] = [dict(base, stage=stage, rotation_segment=rotation, joints=q, hold_s=hold)
                      for stage, rotation, q, hold in knots]
    model._time_phase_route(route)
    nominal_count = len(route['execution_steps'])
    nominal_relation = np.asarray(route['tcp_from_object'])
    def drifting_body(_source):
        time = model.world.current_time
        drift = pose_matrix([.003 + .00015*time, 0., 0.],
                            Rotation.from_euler('y', .015 + .008*time).as_quat())
        return model.tcp() @ drift @ nominal_relation
    model.body_pose = drifting_body
    route['start_object_pose'] = drifting_body(None).tolist()
    raw_step = model.world.step
    lag = []
    def lagged_step(**kwargs):
        previous = model.joints().copy()
        raw_step(**kwargs)
        model._test_positions_ref[:7] = previous + servo_response*(commands[-1][:7]-previous)
        lag.append(float(np.max(np.abs(commands[-1][:7]-model.joints()))))
    model.world.step = lagged_step
    result = model.execute(args, Event())
    assert result['operation_completed'], {k: result.get(k) for k in ('failure_code', 'failure_detail')}
    assert model.world.steps < model.config['max_execution_steps']
    records = [v for _, v in artifacts if v.get('kind') == 'measured_pour_stage_requalification']
    assert set(r['stage'] for r in records) == {'transport', 'process', 'exit'}
    groups = []
    for r in records:
        if r['window'] == 0:
            groups.append([])
        groups[-1].append(r['nominal_progress'])
    assert len(groups) == 6
    assert all(all(b >= a for a, b in zip(g, g[1:])) for g in groups)
    issued = np.array([np.zeros(7), *[q[:7] for q in commands], commands[-1][:7], commands[-1][:7]])
    velocity = np.diff(issued, axis=0)/model.dt
    acceleration = np.diff(np.vstack([np.zeros(7), velocity]), axis=0)/model.dt
    assert np.max(np.abs(velocity)) <= model.config['joint_velocity_rad_s'] + 1e-9
    assert np.max(np.abs(acceleration)) <= model.config['joint_acceleration_rad_s2'] + 1e-9
    feedback = artifacts[-1][1]
    process = [p for p in feedback['samples'] if p['stage'] == 'process']
    expected = model.tcp(np.asarray(knots[2][2])) @ nominal_relation
    final_aligned = []
    for p in process:
        if all(e <= limit for e, limit in zip(
                tool_feature_errors(np.asarray(p['object_pose']), expected, route['target']['tool_frame']),
                [model.config['position_tolerance_m'], .02])):
            final_aligned.append(p)
        else:
            final_aligned = []
    assert final_aligned[-1]['timestamp_s'] - final_aligned[0]['timestamp_s'] >= .15-model.dt-1e-9
    assert tool_feature_errors(model.observed_pose(route['source_path']),
                              model.tcp(np.asarray(knots[-1][2])) @ nominal_relation,
                              route['target']['tool_frame'])[0] <= model.config['position_tolerance_m']
    if servo_response < 1.:
        assert max(lag) > 1e-5
    assert len(commands) < nominal_count * 1.8
    def near_stops(q):
        slow = np.max(np.abs(np.diff(q, axis=0)/model.dt), axis=1) < .005
        edges = np.flatnonzero(np.diff(np.r_[False, slow, False]))
        return int(sum(b-a >= 3 for a, b in zip(edges[::2], edges[1::2])))
    print({'servo_response': servo_response, 'commands': len(commands),
           'seconds': model.world.current_time, 'nominal_steps': nominal_count,
           'ratio': len(commands)/nominal_count, 'max_servo_lag_rad': max(lag),
           'max_velocity': float(np.max(np.abs(velocity))),
           'max_acceleration': float(np.max(np.abs(acceleration))),
           'near_stops': near_stops(issued),
           'nominal_near_stops': near_stops(np.array([np.zeros(7), *[
               p['joints'] for p in route['execution_steps']]]))})


@pytest.mark.parametrize("failure", ["workspace_violation", "payload_collision"])
def test_pour_window_checks_retimed_interior_before_issuing_motion(monkeypatch, failure):
    model, args, commands, artifacts = _retimed_pour_execution_fixture(monkeypatch)
    qualified = []
    original_qualify = model.qualify
    def qualify(*positional, **kwargs):
        route = original_qualify(*positional, **kwargs)
        qualified.append(route)
        return route
    model.qualify = qualify
    if failure == 'payload_collision':
        def collision(q, *_args, **_kwargs):
            if qualified:
                assert not any(np.allclose(q, p['joints'], atol=1e-8)
                               for p in qualified[-1]['steps'])
                raise PhaseMotionError('payload_collision', 'new continuous interior hits vessel')
        model._collisions = collision
    else:
        tcp = model.tcp
        def bounded_tcp(q=None):
            pose = tcp(q)
            if q is not None and qualified:
                pose[2, 3] = model.config['workspace_min_m'][2] - .01
            return pose
        model.tcp = bounded_tcp
    result = model.execute(args, Event())
    assert result['failure_code'] == failure
    assert qualified and not commands
    assert not result['operation_completed']


@pytest.mark.parametrize('failure', ['cancelled', 'physical_grasp_lost', 'payload_collision'])
def test_retimed_pour_preserves_cancel_contact_and_qualification_failure(monkeypatch, failure):
    model, args, commands, artifacts = _retimed_pour_execution_fixture(monkeypatch)
    cancel = Event()
    if failure == 'payload_collision':
        def reject(*_args, **_kwargs):
            raise PhaseMotionError(failure, 'measured attachment collides before correction')
        model.qualify = reject
    else:
        step = model.world.step
        def interrupt(**kwargs):
            step(**kwargs)
            if model.world.steps == 4:
                if failure == 'cancelled':
                    cancel.set()
                else:
                    for sensor in model.sensors:
                        sensor.get_current_frame = lambda: {
                            'time': model.world.current_time, 'contacts': []}
        model.world.step = interrupt
    result = model.execute(args, cancel)
    assert result['failure_code'] == failure
    assert not result['operation_completed']
    assert model.world.steps <= 5
    if failure == 'payload_collision':
        assert not commands
    assert artifacts[-1][1]['failure_code'] == failure


def test_body_readback_preserves_authored_transforms_and_caches_wrapper(monkeypatch):
    pytest.importorskip('pxr.Usd')
    from pxr import Usd, UsdGeom, UsdPhysics

    stage = Usd.Stage.CreateInMemory()
    root = UsdGeom.Xform.Define(stage, '/Alternative/Vessel')
    root.AddRotateXYZOp().Set((20., 30., 40.))
    root.AddScaleOp().Set((.006, .006, .0067))
    mesh = UsdGeom.Mesh.Define(stage, '/Alternative/Vessel/mesh')
    mesh.AddTranslateOp().Set((.1, .2, .3))
    UsdPhysics.RigidBodyAPI.Apply(mesh.GetPrim())
    calls = []
    def wrapper(path, **kwargs):
        assert kwargs == {'reset_xform_properties': False}
        calls.append(path)
        return SimpleNamespace(initialize=lambda: None)
    monkeypatch.setitem(sys.modules, 'isaacsim.core.prims', SimpleNamespace(SingleRigidPrim=wrapper))
    model = IsaacPhaseMotion.__new__(IsaacPhaseMotion)
    model.stage, model.bodies = stage, {}
    before = stage.GetRootLayer().ExportToString()
    first = model.body('/Alternative/Vessel')
    assert model.body('/Alternative/Vessel') is first
    assert calls == ['/Alternative/Vessel/mesh']
    assert stage.GetRootLayer().ExportToString() == before


def _r03_exit_continuation_input():
    # Native Lula reconstruction of 223017's unrecorded next correction.
    # History is window23's issued samples[3:6], reconstructed from control
    # flow, not a persisted command log. FK/readback differs by 23.169 um.
    points = np.array([
        [.290303871917814, .8505478542462293, -.6927820411650744, -1.382463639729577, 1.1399459687336575, 1.8223274901439344, 2.064596636733894],
        [.28444569553930327, .850587125108341, -.6907456063199866, -1.388182972506842, 1.1706899757871563, 1.8152465158201863, 2.043695843620259],
        [.278628280469477, .8504884220685258, -.6886108173186526, -1.3948577561233895, 1.2030353178558455, 1.807991210458048, 2.0216448048072486],
        [.27231513508058997, .8512850245989838, -.6864750718739817, -1.400245678113534, 1.235068871925385, 1.7987752830597907, 2.0002299516547875],
        [.2660384794611774, .8523384799995141, -.684334514492213, -1.4055684134221837, 1.2669596556260505, 1.7889542522558493, 1.979095249395817],
        [.2597645959911331, .8537605512407374, -.6822447114314438, -1.4106707397364115, 1.2987342916207676, 1.7783244438095875, 1.9582717489061827],
        [.25318668115535525, .8557678805770946, -.6800484186875496, -1.4150520955368908, 1.3301435235346122, 1.7664375243290242, 1.9380281418658851],
    ])
    history = np.array([
        [.2926492764767543, .8506405545216564, -.693543374343673, -1.3799311560844467, 1.1270341086829372, 1.8250014337850557, 2.0733714319448313],
        [.2915032259533886, .8505745524952577, -.6931699409009457, -1.381219016935153, 1.1334374449395013, 1.8237237793216259, 2.069012065211843],
        [.290303871917814, .8505478542462293, -.6927820411650744, -1.382463639729577, 1.1399459687336575, 1.8223274901439344, 2.064596636733894],
    ])
    return points, history


@pytest.mark.parametrize('stop_at_end', [False, True])
def test_continued_joint_path_smooths_dense_r03_exit_with_original_derivative_limits(monkeypatch, stop_at_end):
    import isaacsim_lab.phase_motion as phase_motion

    points, history = _r03_exit_continuation_input()
    if stop_at_end:
        # The recorded window is nonterminal. Exercise stopping with a
        # synthetic half-speed approach, not an asserted historical endpoint.
        history = history[-1] + .5*(history-history[-1])
    dt = 1 / 60
    original = phase_motion.BPoly.from_derivatives
    candidates = []
    def construct(clock, derivatives):
        spline = original(clock, derivatives)
        candidates.append((np.asarray(clock), derivatives, spline))
        return spline
    monkeypatch.setattr(phase_motion.BPoly, 'from_derivatives', construct)
    samples, clock = phase_motion.continued_joint_path(points, history, dt, .4, .8, 12000, .5,
                                                     stop_at_end=stop_at_end)
    candidate_clock, derivatives, selected = candidates[-1]
    if not stop_at_end:
        first_endpoint = next(index for index, candidate in enumerate(candidates) if len(candidate[0]) == 2)
        assert first_endpoint > 1  # The complete original dense search failed.
        assert all(len(candidate[0]) == len(points) for candidate in candidates[:first_endpoint])
        assert candidates[first_endpoint][0][-1] == pytest.approx(.5)
        assert len(candidate_clock) == 2
    assert derivatives[0][0] == pytest.approx(history[-1])
    assert derivatives[0][1] == pytest.approx((history[-1] - history[-2]) / dt)
    assert derivatives[0][2] == pytest.approx((history[-1] - 2*history[-2] + history[-3]) / dt**2)
    assert selected(0.) == pytest.approx(history[-1])
    assert samples[-1] == pytest.approx(points[-1])
    issued = np.vstack([history, samples, *([samples[-1]]*2 if stop_at_end else [])])
    speeds = np.diff(issued, axis=0) / dt
    acceleration = np.diff(speeds, axis=0) / dt
    assert np.max(np.abs(speeds)) <= .4 + 1e-10
    assert np.max(np.abs(acceleration)) <= .8 + 1e-10
    assert clock[-1] == pytest.approx(1.)
    if stop_at_end:
        assert selected(candidate_clock[-1], 1) == pytest.approx(np.zeros(7), abs=1e-12)
        assert selected(candidate_clock[-1], 2) == pytest.approx(np.zeros(7), abs=1e-12)
        assert np.max(np.abs(speeds[-3])) <= .8*dt
    else:
        assert np.max(np.abs(selected(candidate_clock[-1], 1))) > .1
        assert len(samples) == 36


def test_continued_joint_path_preserves_feasible_piecewise_curve(monkeypatch):
    import isaacsim_lab.phase_motion as phase_motion

    points = np.linspace(np.zeros(2), [.01, -.005], 7)
    history = np.zeros((3, 2))
    candidates = []
    original = phase_motion.BPoly.from_derivatives
    def construct(clock, derivatives):
        curve = original(clock, derivatives)
        candidates.append((np.asarray(clock), curve))
        return curve
    monkeypatch.setattr(phase_motion.BPoly, 'from_derivatives', construct)
    samples, clock = phase_motion.continued_joint_path(points, history, 1/60, .4, .8, 12000, 2.,
                                                     stop_at_end=False)
    assert len(candidates) == 1 and len(candidates[0][0]) == len(points)
    assert samples == pytest.approx(candidates[0][1](clock*2.))


def test_continued_joint_path_rejects_when_both_candidates_violate_existing_history(monkeypatch):
    import isaacsim_lab.phase_motion as phase_motion

    history = np.array([[0.], [.02], [.04]])  # Already exceeds .4 rad/s at 60 Hz.
    candidates = []
    original = phase_motion.BPoly.from_derivatives
    def construct(clock, derivatives):
        candidates.append((len(clock), float(clock[-1])))
        return original(clock, derivatives)
    monkeypatch.setattr(phase_motion.BPoly, 'from_derivatives', construct)
    with pytest.raises(PhaseMotionError, match='existing timing budget') as error:
        phase_motion.continued_joint_path([[.04], [.05], [.06]], history, 1/60, .4, .8, 60, .5,
                                         stop_at_end=True)
    assert error.value.code == 'execution_bound_reached'
    half = len(candidates) // 2
    assert half > 0 and [count for count, _ in candidates] == [3]*half + [2]*half
    assert [duration for _, duration in candidates[:half]] == [duration for _, duration in candidates[half:]]


@pytest.mark.parametrize('failure', ['workspace_violation', 'payload_collision'])
def test_smooth_continuation_fallback_checks_actual_interior_before_command(monkeypatch, failure):
    import isaacsim_lab.phase_motion as phase_motion

    model, args, commands, _artifacts = _retimed_pour_execution_fixture(monkeypatch)
    qualify = model.qualify
    qualified, fallback = [], {}
    def dense_qualification(*positional, **kwargs):
        route = qualify(*positional, **kwargs)
        start, end = np.asarray(route['start_joints']), np.asarray(route['steps'][-1]['joints'])
        base = route['steps'][-1]
        route['steps'] = []
        for index, fraction in enumerate(np.linspace(0., 1., 7)[1:]):
            q = start + fraction*(end-start)
            if index < 5:
                q[-1] += .1*(-1)**index  # Dense IK nullspace knots, same endpoints.
            route['steps'].append(dict(base, joints=q.tolist()))
        qualified.append(route)
        return route
    model.qualify = dense_qualification
    original_curve = phase_motion.BPoly.from_derivatives
    candidate_sizes = []
    def construct(clock, derivatives):
        candidate_sizes.append(len(clock))
        return original_curve(clock, derivatives)
    monkeypatch.setattr(phase_motion.BPoly, 'from_derivatives', construct)
    continuation = phase_motion.continued_joint_path
    def timed(*positional, **kwargs):
        # Bound this continuation only, not the fixture's prepared full route.
        # Dense oscillations need792 frames; their endpoint curve fits381.
        positional = list(positional)
        positional[5] = 480
        samples, clock = continuation(*positional, **kwargs)
        assert candidate_sizes[-1] == 2
        fallback['interior'] = samples[2].copy()
        assert not any(np.allclose(samples[2], p['joints'], atol=1e-8)
                       for p in qualified[-1]['steps'])
        return samples, clock
    monkeypatch.setattr(phase_motion, 'continued_joint_path', timed)
    collision, tcp = model._collisions, model.tcp
    checked = []
    def is_interior(q):
        return q is not None and 'interior' in fallback and np.allclose(q, fallback['interior'], atol=1e-10)
    def collide(q, *positional, **kwargs):
        if is_interior(q) and failure == 'payload_collision':
            checked.append(q.copy())
            raise PhaseMotionError(failure, 'smooth fallback interior intersects receiver')
        return collision(q, *positional, **kwargs)
    def bounded_tcp(q=None):
        pose = tcp(q)
        if is_interior(q) and failure == 'workspace_violation':
            checked.append(q.copy())
            pose[2, 3] = model.config['workspace_min_m'][2] - .01
        return pose
    model._collisions, model.tcp = collide, bounded_tcp
    result = model.execute(args, Event())
    assert result['failure_code'] == failure
    assert fallback and checked and not commands and model.world.steps == 0
    assert not result['operation_completed'] and not result['world_change_started']


def _r05_rotation_window21_continuation_input():
    # 214123 readiness167813042d3d468eac915adda1bc910a, transport rotation
    # window21. History is reconstructed from prior saved first-six commands,
    # not a persisted command log. Interleaved timing chose30, old dense36.
    points = np.array([
        [-0.00895411461337568,0.7135546121990761,-0.3377585423092504,-1.6635464795478845,1.602167882789018,1.7535829133072012,1.8147117925369307],
        [-0.0033441046057609077,0.706427722373441,-0.33978631307572493,-1.661717426023508,1.5740939939480783,1.7713260451442183,1.8473823807762768],
        [0.0023016876173281996,0.6997318790830639,-0.34173963147410014,-1.6590575889028398,1.5443434736515969,1.788406352298262,1.882002768687208],
        [0.0077117317721198545,0.6936613444934667,-0.34344893208001653,-1.6556630658093574,1.5137851164749747,1.8042597367694642,1.917421824015997],
        [0.012974293374178918,0.6882453202519421,-0.3450558482537884,-1.6515289922570875,1.4825141499597285,1.8187491410526475,1.9536037043966545],
        [0.018213840454992983,0.6833795832927503,-0.3466657782342551,-1.6468767696244728,1.4508072131494252,1.8319857243586546,1.990226721989775],
    ])
    history = np.array([
        [-0.010374243501187458,0.7152954420609633,-0.3372366386355754,-1.664392189114656,1.6098761852277235,1.7490169605796586,1.8051161412405194],
        [-0.009673961016563992,0.7144400546603263,-0.33749352702315344,-1.663960854119952,1.6060532630668898,1.7512728347177182,1.8098866098701551],
        [-0.00895411461337568,0.7135546121990761,-0.3377585423092504,-1.6635464795478845,1.602167882789018,1.7535829133072012,1.8147117925369307],
    ])
    return points, history


def test_continued_joint_path_preserves_feasible_longer_dense_r05_rotation(monkeypatch):
    import isaacsim_lab.phase_motion as phase_motion

    points, history = _r05_rotation_window21_continuation_input()
    dt, duration = 1 / 60, 36 / 60
    knots = np.linspace(0., 1., len(points))
    geometry = phase_motion.CubicSpline(knots, points, axis=0, bc_type='natural')
    derivatives = [[q, geometry(u, 1) / duration, geometry(u, 2) / duration**2]
                   for u, q in zip(knots, points, strict=True)]
    derivatives[0] = [history[-1], (history[-1] - history[-2]) / dt,
                      (history[-1] - 2*history[-2] + history[-3]) / dt**2]
    original = phase_motion.BPoly.from_derivatives
    expected = original(knots * duration, derivatives)(np.arange(1, 37) * dt)
    candidates = []
    def construct(clock, boundary):
        candidates.append((len(clock), float(clock[-1])))
        return original(clock, boundary)
    monkeypatch.setattr(phase_motion.BPoly, 'from_derivatives', construct)
    samples, clock = phase_motion.continued_joint_path(points, history, dt, .4, .8, 12000, .5,
                                                     stop_at_end=False)
    assert len(samples) == 36
    assert candidates == [(len(points), .5), (len(points), .6)]
    np.testing.assert_array_equal(samples, expected)
    np.testing.assert_array_equal(clock, np.arange(1, 37) * dt / duration)


def _stationary_pour_hold_fixture(monkeypatch):
    model, args, commands, artifacts = _retimed_pour_execution_fixture(monkeypatch)
    route = args['phase_route']
    route['steps'] = [dict(route['steps'][0], hold_s=.6)]
    model._time_phase_route(route)
    nominal = np.asarray(route['tcp_from_object'])
    state = {'windows': [], 'qualifications': 0, 'held_steps': 0, 'extra_tip': 0., 'extra_axis': 0.}

    def body(_source):
        # Continual sub-tolerance sensor/attachment variation remains measurable.
        time = model.world.current_time
        drift = pose_matrix([.003 + .00004*np.sin(time*13) + state['extra_tip'], 0., 0.],
                            Rotation.from_euler('y', .015 + .0002*np.sin(time*11)
                                                + state['extra_axis']).as_quat())
        return model.tcp() @ drift @ nominal

    model.body_pose = body
    route['start_object_pose'] = body(None).tolist()
    qualify = model.qualify
    def counted(*positional, **kwargs):
        state['qualifications'] += 1
        return qualify(*positional, **kwargs)
    model.qualify = counted
    artifact = model._artifact
    def capture(kind, value):
        if value.get('kind') == 'measured_pour_stage_requalification':
            assert value['simulation_time_s'] == model.world.current_time
            state['windows'].append({'receipt': value, 'command_start': len(commands),
                                     'qualifications': state['qualifications'],
                                     'time': model.world.current_time})
        return artifact(kind, value)
    model._artifact = capture
    step = model.world.step
    def measured_step(**kwargs):
        step(**kwargs)
        if state['windows'] and state['windows'][-1]['receipt'].get('tracking_mode') == 'stationary_hold':
            state['held_steps'] += 1
    model.world.step = measured_step
    return model, args, commands, artifacts, state


def test_pour_stationary_hold_keeps_commands_fixed_under_small_persistent_drift(monkeypatch):
    model, args, commands, artifacts, state = _stationary_pour_hold_fixture(monkeypatch)
    result = model.execute(args, Event())
    assert result['operation_completed'], result
    holds = [w for w in state['windows'] if w['receipt'].get('tracking_mode') == 'stationary_hold']
    assert len(holds) >= 2
    assert state['qualifications'] == sum(w['receipt']['tracking_mode'] == 'pose_tracking'
                                        for w in state['windows'])
    for window in holds:
        start = window['command_start']
        assert commands[start][:7] == pytest.approx(commands[start-1][:7], abs=1e-14)
        assert all(command[:7] == pytest.approx(commands[start-1][:7], abs=1e-14)
                   for command in commands[start:start+round(.1/model.dt)])
        receipt = window['receipt']
        assert receipt['entry_tool_tip_error_m'] <= model.config['position_tolerance_m']
        assert receipt['entry_tool_axis_error_rad'] <= .02
        assert np.ptp([p['joints'] for p in receipt['route']['execution_steps']], axis=0) == pytest.approx(np.zeros(7))
    issued = np.array([np.zeros(7), *[q[:7] for q in commands], commands[-1][:7]])
    velocity = np.diff(issued, axis=0)/model.dt
    acceleration = np.diff(np.vstack([np.zeros(7), velocity]), axis=0)/model.dt
    assert np.max(np.abs(velocity)) <= model.config['joint_velocity_rad_s'] + 1e-9
    assert np.max(np.abs(acceleration)) <= model.config['joint_acceleration_rad_s2'] + 1e-9
    assert result['returned_to_safe_pose'] is artifacts[-1][1]['returned_to_safe_pose'] is True
    assert result['observation_ready'] is artifacts[-1][1]['observation_ready'] is False


@pytest.mark.parametrize('drift_kind', ['tip', 'axis'])
def test_pour_stationary_hold_drift_exits_immediately_and_restarts_continuous_timer(monkeypatch, drift_kind):
    from isaacsim_lab.phase_motion import tool_feature_errors

    model, args, commands, artifacts, state = _stationary_pour_hold_fixture(monkeypatch)
    step = model.world.step
    disrupted = []
    def disturb(**kwargs):
        step(**kwargs)
        if not disrupted and state['held_steps'] == 2:
            state['extra_tip' if drift_kind == 'tip' else 'extra_axis'] = .004 if drift_kind == 'tip' else .04
            disrupted.append(len(commands))
    model.world.step = disturb
    result = model.execute(args, Event())
    assert result['operation_completed'], result
    assert disrupted
    following = next(w for w in state['windows'] if w['command_start'] == disrupted[0])
    interrupted = state['windows'][state['windows'].index(following)-1]
    elapsed = following['receipt']['simulation_time_s']-interrupted['receipt']['simulation_time_s']
    assert elapsed == pytest.approx(2*model.dt)
    assert elapsed < round(.1/model.dt)*model.dt
    assert following['receipt']['tracking_mode'] == 'pose_tracking'
    assert following['receipt']['entry_tool_tip_error_m'] > model.config['position_tolerance_m'] or following['receipt']['entry_tool_axis_error_rad'] > .02
    route = args['phase_route']
    endpoint = model.tcp(np.asarray(route['steps'][-1]['joints'])) @ np.asarray(route['tcp_from_object'])
    aligned_since = None
    records = artifacts[-1][1]['samples']
    for sample in records:
        tip, axis = tool_feature_errors(np.asarray(sample['object_pose']), endpoint, route['target']['tool_frame'])
        if tip <= model.config['position_tolerance_m'] and axis <= .02:
            if aligned_since is None:
                aligned_since = sample['timestamp_s']
        else:
            aligned_since = None
    assert aligned_since is not None
    assert records[-1]['timestamp_s']-aligned_since >= route['steps'][0]['hold_s']-model.dt-1e-9
    assert any(w['receipt']['tracking_mode'] == 'stationary_hold' and w['command_start'] > disrupted[0]
               for w in state['windows'])
    issued = np.array([np.zeros(7), *[q[:7] for q in commands], commands[-1][:7]])
    speeds = np.diff(issued, axis=0)/model.dt
    assert np.max(np.abs(np.diff(np.vstack([np.zeros(7), speeds]), axis=0)/model.dt)) <= model.config['joint_acceleration_rad_s2'] + 1e-9


def test_pour_stationary_hold_waits_for_issued_velocity_to_settle(monkeypatch):
    model, args, commands, _, state = _stationary_pour_hold_fixture(monkeypatch)
    result = model.execute(args, Event())
    assert result['operation_completed'], result
    moving_aligned = []
    for w in state['windows']:
        i, receipt = w['command_start'], w['receipt']
        if i < 2:
            continue
        speed = np.max(np.abs(commands[i-1][:7]-commands[i-2][:7]))/model.dt
        if (receipt.get('entry_tool_tip_error_m', float('inf')) <= model.config['position_tolerance_m']
                and receipt.get('entry_tool_axis_error_rad', float('inf')) <= .02
                and speed > model.config['joint_acceleration_rad_s2']*model.dt):
            moving_aligned.append(w)
            assert receipt['tracking_mode'] == 'pose_tracking'
        if receipt.get('tracking_mode') == 'stationary_hold':
            assert speed <= model.config['joint_acceleration_rad_s2']*model.dt + 1e-10
    assert moving_aligned


@pytest.mark.parametrize('failure', ['cancelled', 'physical_grasp_lost', 'payload_collision'])
def test_pour_stationary_hold_retains_live_cancel_contact_and_collision_checks(monkeypatch, failure):
    model, args, commands, artifacts, state = _stationary_pour_hold_fixture(monkeypatch)
    cancel = Event()
    step = model.world.step
    trigger = []
    def interrupt(**kwargs):
        step(**kwargs)
        if not trigger and state['held_steps'] == 2:
            trigger.append(len(commands))
            if failure == 'cancelled':
                cancel.set()
            elif failure == 'physical_grasp_lost':
                for sensor in model.sensors:
                    sensor.get_current_frame = lambda: {'time': model.world.current_time, 'in_contact': False, 'contacts': []}
            else:
                def reject(*_args, **_kwargs):
                    raise PhaseMotionError('payload_collision', 'fresh obstacle during stationary hold')
                model._collisions = reject
    model.world.step = interrupt
    result = model.execute(args, cancel)
    assert trigger
    assert result['failure_code'] == failure
    assert not result['operation_completed']
    assert len(commands) <= trigger[0]+1
    assert artifacts[-1][1]['failure_code'] == failure
    assert result['returned_to_safe_pose'] is artifacts[-1][1]['returned_to_safe_pose'] is False
    assert result['observation_ready'] is artifacts[-1][1]['observation_ready'] is False


@pytest.mark.parametrize('source,distance', [('/tool', .12), ('/other', .06)])
@pytest.mark.parametrize('tilt_deg,upright', [(0., True), (25., True), (89.99, False), (90., False)])
def test_measured_acquire_extraction_centers_upright_shaft_at_grasp_height(source, distance, tilt_deg, upright):
    original = pose_matrix([.06125, -.07928, .84339], Rotation.from_euler('zy', [17., tilt_deg], degrees=True).as_quat())
    observed = original.copy()
    observed[:3, :3] = Rotation.from_euler('x', 2., degrees=True).as_matrix() @ original[:3, :3]
    observed[:3, 3] += [.0002, .0015, .00005]
    tcp = pose_matrix([.0642, -.0787, .89346], Rotation.from_euler('y', .6).as_quat())
    tool = {'tip_axis_local': np.array([0., 0., -2.]), 'tip_offset_m': [0., 0., -.125]}
    settings = {'lift_distance_m': .06, 'settle_s': .6, 'source_lift_distances_m': {'/tool': .12}}
    originals = [value.copy() for value in (original, observed, tcp, tool['tip_axis_local'])]
    original_settings = deepcopy(settings)
    relation = np.linalg.inv(tcp) @ observed
    local_tcp = (np.linalg.inv(observed) @ tcp)[:3, 3]
    anchor = np.array([0., 0., local_tcp[2]])
    world_anchor = observed[:3, 3] + observed[:3, :3] @ anchor

    waypoints = measured_acquire_extraction_waypoints(
        observed, tcp, original, tool, source_motion_config(settings, source))

    assert len(waypoints) == 6
    target = world_anchor.copy()
    if upright:
        target[0] = original[0, 3] + (world_anchor[2] - original[2, 3]) * np.tan(np.radians(tilt_deg))
        target[1] = original[1, 3]
    for fraction, (pose, hold, stage) in zip(np.linspace(.2, 1., 5), waypoints[:5]):
        body = pose @ relation
        expected = world_anchor + fraction * (target - world_anchor)
        assert body[:3, 3] + body[:3, :3] @ anchor == pytest.approx(expected, abs=1e-12)
        assert hold == 0. and stage == 'lift'
    corrected = waypoints[4][0] @ relation
    lifted = waypoints[5][0] @ relation
    assert corrected[:3, :3] == pytest.approx(original[:3, :3], abs=1e-12)
    assert lifted[:3, :3] == pytest.approx(original[:3, :3], abs=1e-12)
    assert lifted[:3, 3] - corrected[:3, 3] == pytest.approx([0., 0., distance])
    assert waypoints[-1][1:] == (.6, 'lift')
    for actual, expected in zip((original, observed, tcp, tool['tip_axis_local']), originals):
        assert np.array_equal(actual, expected)
    assert settings == original_settings


def _measured_extraction_execution_fixture(monkeypatch, *, axial=True, failure=None, cancel=None, tilt_deg=2.):
    model, arguments, commands, artifacts = execution_fixture(monkeypatch)
    model.config.update(lift_distance_m=.06, settle_s=.02,
                        source_lift_distances_m={'/World/source': .12},
                        axial_grip_paths=['/World/source'] if axial else [])
    positions = model._test_positions_ref
    route = arguments['phase_route']
    route['target']['tool_frame'] = {'tip_axis_local': [0., 0., -1.], 'tip_offset_m': [0., 0., -.125]}
    original = np.asarray(route['original_return_pose'])
    base_tcp = model.tcp()
    close_body = original.copy()
    close_body[:3, :3] = Rotation.from_euler('x', tilt_deg, degrees=True).as_matrix()
    close_body[:3, 3] = base_tcp[:3, 3] - close_body[:3, :3] @ np.array([0., 0., .1])
    close_relation = np.linalg.inv(base_tcp) @ close_body
    blocked = .0251

    def tcp(joints=None):
        joints = positions[:7] if joints is None else np.asarray(joints)
        pose = base_tcp.copy()
        pose[:3, :3] = Rotation.from_rotvec(joints[1:4]).as_matrix()
        pose[:3, 3] += [joints[4], joints[5], joints[0]]
        return pose

    step = model.world.step
    def physical_step(**kwargs):
        step(**kwargs)
        positions[7:] = np.clip(positions[7:], blocked, .04)
    model.world.step = physical_step
    model.tcp = tcp
    model.body_pose = lambda _: tcp() @ close_relation if max(positions[7:]) <= blocked + 1e-9 else original.copy()
    model.observed_pose = model.body_pose

    def contact_frame():
        contacts = ([{'body0': '/World/source/mesh', 'body1': '/World/Franka/finger', 'impulse': [1., 0., 0.]}]
                    if max(positions[7:]) <= blocked + 1e-9 else [])
        return {'time': model.world.current_time, 'contacts': contacts}
    model.sensors = [SimpleNamespace(get_current_frame=contact_frame)] * 2
    calls = []

    def qualify(waypoints, source, relation, operation, supported_pose, **kwargs):
        calls.append({'time': model.world.current_time, 'command_count': len(commands),
                      'relation': relation.copy(), 'supported_pose': supported_pose.copy(),
                      'waypoints': waypoints, 'kwargs': kwargs})
        assert source == '/World/source' and operation == 'acquire'
        assert max(positions[7:]) <= blocked + 1e-9
        assert all(np.array_equal(command[:7], np.zeros(7)) for command in commands)
        if failure == 'qualify':
            raise PhaseMotionError('payload_collision', 'fresh extraction overlaps rack')
        if cancel is not None:
            cancel.set()
        points = []
        for pose, hold, stage in waypoints:
            joints = np.zeros(7)
            joints[0] = pose[2, 3] - base_tcp[2, 3]
            joints[1:4] = Rotation.from_matrix(pose[:3, :3]).as_rotvec()
            joints[4:6] = pose[:2, 3] - base_tcp[:2, 3]
            points.append(dict(joints=joints.tolist(), stage=stage, hold_s=hold, allow_contact=True,
                               attached=True, support_contact=True))
        return {'start_joints': kwargs['initial_joints'].tolist(), 'steps': points}
    model.qualify = qualify
    if failure == 'retime':
        def reject_retime(_route):
            raise PhaseMotionError('payload_collision', 'retimed extraction overlaps rack')
        model._time_phase_route = reject_retime
    return model, arguments, commands, artifacts, calls, close_body


def test_acquire_requalifies_measured_extraction_after_grasp_check_and_uses_fresh_endpoint(monkeypatch):
    model, arguments, commands, artifacts, calls, measured = _measured_extraction_execution_fixture(monkeypatch)
    original_arguments = deepcopy(arguments)
    result = model.execute(arguments, Event())

    assert result['status'] == 'succeeded' and result['operation_completed']
    assert result['possession_state'] == 'holding'
    assert len(calls) == 1
    feedback = artifacts[-1][1]
    grasp_check = next(sample for sample in feedback['samples'] if sample['stage'] == 'grasp_check')
    first_lift = next(sample for sample in feedback['samples'] if sample['stage'] == 'lift')
    assert calls[0]['time'] == grasp_check['timestamp_s'] < first_lift['timestamp_s']
    assert grasp_check['grasp_valid'] and grasp_check['contact_load_valid']
    assert calls[0]['supported_pose'] == pytest.approx(measured)
    assert calls[0]['kwargs']['initial_joints'] == pytest.approx(np.zeros(7))
    assert calls[0]['kwargs']['initial_pose'] == pytest.approx(np.asarray(grasp_check['tcp_pose']))
    assert calls[0]['kwargs']['path_tool_frame'] == arguments['phase_route']['target']['tool_frame']
    readiness = next(value for kind, value in artifacts if kind == 'readiness')
    assert readiness['kind'] == 'measured_acquire_extraction'
    assert readiness['observed_model_pose'] == pytest.approx(measured)
    assert readiness['tcp_from_object'] == pytest.approx(calls[0]['relation'])
    assert readiness['original_return_pose'] == original_arguments['phase_route']['original_return_pose']
    assert readiness['route']['original_return_pose'] == pytest.approx(measured)
    assert readiness['route']['timing']['method'] == 'stage_continuous'
    assert readiness['route']['execution_steps']
    assert commands[-1][0] == pytest.approx(.12)
    assert model.body_pose('/World/source')[:3, :3] == pytest.approx(np.eye(3), abs=1e-12)
    assert result['measurements']['final_tcp_position_error_m'] == pytest.approx(0., abs=1e-12)
    assert np.linalg.norm(model.tcp()[:3, 3] - model.tcp(arguments['phase_route']['steps'][-1]['joints'])[:3, 3]) > .019
    assert arguments == original_arguments


@pytest.mark.parametrize('failure', ['qualify', 'retime'])
def test_acquire_extraction_rejection_issues_no_lift_and_retains_holding(monkeypatch, failure):
    model, arguments, commands, artifacts, calls, _ = _measured_extraction_execution_fixture(
        monkeypatch, failure=failure)
    result = model.execute(arguments, Event())
    assert len(calls) == 1
    assert result['status'] == 'failed' and result['failure_code'] == 'payload_collision'
    assert result['possession_state'] == 'holding' and not result['operation_completed']
    assert all(np.array_equal(command[:7], np.zeros(7)) for command in commands)
    assert not any(sample['stage'] == 'lift' for sample in artifacts[-1][1]['samples'])
    assert not any(kind == 'readiness' for kind, _ in artifacts)


def test_acquire_extraction_does_not_bypass_failed_grasp_check(monkeypatch):
    model, arguments, commands, artifacts, calls, _ = _measured_extraction_execution_fixture(
        monkeypatch)
    initial_tcp = model.tcp()
    displaced = np.asarray(arguments['phase_route']['original_return_pose'])
    displaced[:3, :3] = Rotation.from_euler('x', 6., degrees=True).as_matrix()
    displaced[:3, 3] = initial_tcp[:3, 3] - displaced[:3, :3] @ np.array([0., 0., .1])
    bad_relation = np.linalg.inv(initial_tcp) @ displaced
    measured_pose = model.observed_pose
    first_contact = []
    def settled_pose(source):
        if max(model._test_positions_ref[7:]) <= .0251 + 1e-9:
            if not first_contact:
                first_contact.append(model.world.steps)
            if model.world.steps >= first_contact[0] + 3:
                return model.tcp() @ bad_relation
        return measured_pose(source)
    model.body_pose = model.observed_pose = settled_pose
    result = model.execute(arguments, Event())
    assert calls == []
    assert result['failure_code'] == 'grasp_transform_mismatch'
    assert all(np.array_equal(command[:7], np.zeros(7)) for command in commands)
    assert any(sample['stage'] == 'grasp_check' for sample in artifacts[-1][1]['samples'])


def test_acquire_extraction_cancellation_after_qualification_issues_no_lift(monkeypatch):
    cancel = Event()
    model, arguments, commands, artifacts, calls, _ = _measured_extraction_execution_fixture(monkeypatch, cancel=cancel)
    result = model.execute(arguments, cancel)
    assert len(calls) == 1
    assert result['status'] == 'cancelled' and result['failure_code'] == 'cancelled'
    assert result['possession_state'] == 'holding' and not result['operation_completed']
    assert all(np.array_equal(command[:7], np.zeros(7)) for command in commands)
    assert not any(sample['stage'] == 'lift' for sample in artifacts[-1][1]['samples'])


def test_non_axial_acquire_keeps_original_lift_without_requalification(monkeypatch):
    model, arguments, commands, artifacts, calls, _ = _measured_extraction_execution_fixture(monkeypatch, axial=False)
    result = model.execute(arguments, Event())
    assert result['status'] == 'succeeded' and result['operation_completed']
    assert calls == []
    assert commands[-1][0] == pytest.approx(.1)
    assert not any(kind == 'readiness' for kind, _ in artifacts)


def _drifting_extraction_execution_fixture(monkeypatch, *, drift_m=.00298, failure=None, cancel=None):
    model, arguments, commands, artifacts, calls, _ = _measured_extraction_execution_fixture(
        monkeypatch, tilt_deg=0.)
    positions = model._test_positions_ref
    original = np.asarray(arguments['phase_route']['original_return_pose'])
    base_tcp = model.tcp()
    initial_relation = np.linalg.inv(base_tcp) @ original
    slip = {'distance': 0., 'steps': 0, 'trigger_commands': None}
    body_pose = model.body_pose
    step = model.world.step

    def physical_step(**kwargs):
        step(**kwargs)
        if calls:
            slip['steps'] += 1
            slip['distance'] = min(drift_m, slip['steps'] * .0002)
    model.world.step = physical_step

    def observed_pose(source):
        if not calls:
            return body_pose(source)
        relation = initial_relation.copy()
        relation[1, 3] -= slip['distance']
        return model.tcp() @ relation
    model.observed_pose = model.body_pose = observed_pose
    qualify_initial = model.qualify

    def qualify(waypoints, source, relation, operation, supported_pose, **kwargs):
        if not calls:
            return qualify_initial(waypoints, source, relation, operation, supported_pose, **kwargs)
        slip['trigger_commands'] = len(commands)
        calls.append({'time': model.world.current_time, 'command_count': len(commands),
                      'relation': relation.copy(), 'supported_pose': supported_pose.copy(),
                      'waypoints': deepcopy(waypoints), 'kwargs': deepcopy(kwargs)})
        if failure == 'qualify':
            raise PhaseMotionError('payload_collision', 'fresh extraction correction overlaps rack')
        points = []
        for pose, hold, stage in waypoints:
            joints = np.zeros(7)
            joints[0] = pose[2, 3] - base_tcp[2, 3]
            joints[1:4] = Rotation.from_matrix(pose[:3, :3]).as_rotvec()
            joints[4:6] = pose[:2, 3] - base_tcp[:2, 3]
            points.append(dict(joints=joints.tolist(), stage=stage, hold_s=hold, allow_contact=True,
                               attached=True, support_contact=True))
        if cancel is not None:
            cancel.set()
        return {'start_joints': kwargs['initial_joints'].tolist(), 'steps': points}
    model.qualify = qualify
    retime = model._time_phase_route

    def timed(route):
        if len(calls) > 1 and failure == 'retime':
            raise PhaseMotionError('payload_collision', 'retimed extraction correction overlaps rack')
        return retime(route)
    model._time_phase_route = timed

    def collisions(joints, _source, _allow_contact, attached, relation, _support, **_kwargs):
        if attached:
            body = model.tcp(np.asarray(joints)) @ relation
            if body[2, 3] - original[2, 3] > .04 and abs(body[1, 3] - original[1, 3]) > .0025:
                raise PhaseMotionError('payload_collision', 'held shaft overlaps rack guide after4cm lift')
    model._collisions = collisions
    return model, arguments, commands, artifacts, calls, slip


def test_acquire_extraction_rebinds_held_slip_before_rack_departure(monkeypatch):
    model, arguments, commands, artifacts, calls, slip = _drifting_extraction_execution_fixture(monkeypatch)
    before = deepcopy(arguments)
    result = model.execute(arguments, Event())
    assert result['status'] == 'succeeded', result
    assert result['operation_completed'] and result['possession_state'] == 'holding'
    assert len(calls) == 2
    assert slip['distance'] == pytest.approx(.00298)
    ready = [value for kind, value in artifacts if kind == 'readiness']
    initial, rebound = ready
    assert rebound['kind'] == 'measured_acquire_extraction_requalification'
    assert rebound['tip_error_before_m'] > model.config['position_tolerance_m']
    assert rebound['axis_error_before_rad'] == pytest.approx(0.)
    assert rebound['previous_tcp_from_object'] == pytest.approx(calls[0]['relation'])
    assert rebound['tcp_from_object'] == pytest.approx(calls[1]['relation'])
    assert calls[1]['relation'][1, 3] < calls[0]['relation'][1, 3] - .002
    assert calls[1]['kwargs']['initial_pose'] == pytest.approx(np.asarray(rebound['tcp_pose']))
    assert calls[1]['kwargs']['initial_joints'] == pytest.approx(commands[calls[1]['command_count'] - 1][:7])
    old_steps = initial['route']['execution_steps']
    consumed = calls[1]['command_count'] - calls[0]['command_count']
    next_command = old_steps[consumed]
    remaining = [next_command, *initial['route']['steps'][next_command['next_geometric_step']:]]
    assert len(calls[1]['waypoints']) == len(remaining) < len(old_steps) - consumed
    assert old_steps[-1]['next_geometric_step'] == len(initial['route']['steps'])
    tool = arguments['phase_route']['target']['tool_frame']
    for old, (target, hold, stage) in zip(remaining, calls[1]['waypoints'], strict=True):
        expected = model.tcp(np.asarray(old['joints'])) @ calls[0]['relation']
        actual = target @ calls[1]['relation']
        assert tool_feature_errors(actual, expected, tool) == pytest.approx((0., 0.), abs=1e-12)
        assert (hold, stage) == (old['hold_s'], old['stage'])
    assert calls[1]['waypoints'][-1][1] == model.config['settle_s']
    assert result['measurements']['final_tcp_position_error_m'] == pytest.approx(0., abs=1e-12)
    assert np.linalg.norm(model.tcp()[:3, 3] - model.tcp(old_steps[-1]['joints'])[:3, 3]) > .002
    lift = [sample for sample in artifacts[-1][1]['samples'] if sample['stage'] == 'lift']
    assert all(sample['grasp_valid'] and sample['contact_load_valid'] for sample in lift)
    assert arguments == before


@pytest.mark.parametrize('drift_m', [0., .0015])
def test_acquire_extraction_does_not_rebind_below_existing_tolerance(monkeypatch, drift_m):
    model, arguments, _commands, artifacts, calls, _slip = _drifting_extraction_execution_fixture(
        monkeypatch, drift_m=drift_m)
    result = model.execute(arguments, Event())
    assert result['status'] == 'succeeded' and result['operation_completed']
    assert len(calls) == 1
    assert not any(value.get('kind') == 'measured_acquire_extraction_requalification'
                   for kind, value in artifacts if kind == 'readiness')


@pytest.mark.parametrize('failure', ['qualify', 'retime'])
def test_acquire_extraction_rebind_rejection_issues_no_unqualified_commands(monkeypatch, failure):
    model, arguments, commands, artifacts, calls, slip = _drifting_extraction_execution_fixture(
        monkeypatch, failure=failure)
    result = model.execute(arguments, Event())
    assert len(calls) == 2
    assert result['status'] == 'failed' and result['failure_code'] == 'payload_collision'
    assert result['possession_state'] == 'holding' and not result['operation_completed']
    assert len(commands) == slip['trigger_commands'] + 1  # Existing stop command only.
    assert commands[-1][:7] == pytest.approx(commands[-2][:7])
    assert not any(value.get('kind') == 'measured_acquire_extraction_requalification'
                   for kind, value in artifacts if kind == 'readiness')


def test_acquire_extraction_rebind_cancellation_issues_no_corrected_command(monkeypatch):
    cancel = Event()
    model, arguments, commands, _artifacts, calls, slip = _drifting_extraction_execution_fixture(
        monkeypatch, cancel=cancel)
    result = model.execute(arguments, cancel)
    assert len(calls) == 2
    assert result['status'] == 'cancelled' and result['failure_code'] == 'cancelled'
    assert result['possession_state'] == 'holding' and not result['operation_completed']
    assert len(commands) == slip['trigger_commands'] + 1
    assert commands[-1][:7] == pytest.approx(commands[-2][:7])


def test_acquire_extraction_drift_never_bypasses_lost_bilateral_contact(monkeypatch):
    model, arguments, commands, _artifacts, calls, slip = _drifting_extraction_execution_fixture(monkeypatch)
    frame = model.sensors[0].get_current_frame
    lost_at = []
    def contact_frame():
        if slip['distance'] > .002:
            if not lost_at:
                lost_at.append(len(commands))
            return {'time': model.world.current_time, 'contacts': []}
        return frame()
    model.sensors = [SimpleNamespace(get_current_frame=contact_frame)] * 2
    result = model.execute(arguments, Event())
    assert result['status'] == 'failed' and result['failure_code'] == 'physical_grasp_lost'
    assert not result['operation_completed'] and len(calls) == 1
    assert lost_at
    stopped = commands[lost_at[0] - 1][:7]
    assert all(np.max(np.abs(command[:7])) <= np.max(np.abs(stopped)) + 1e-12
               for command in commands[lost_at[0]:])
    assert result['possession_state'] == 'empty'
    assert result['returned_to_safe_pose'] and result['observation_ready']
