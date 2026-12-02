"""Sensor/model substitution tests: no Isaac imports, meshes or rule grasps."""
import io
import json
from copy import deepcopy
from types import SimpleNamespace
from unittest.mock import Mock

import numpy as np
import pytest
from PhyAgentOS.forge.artifacts import LocalFilesystemArtifactResolver
from PhyAgentOS.forge.capability_runtime.grasp_proposal import GraspProposalEndpoint
from PhyAgentOS.forge.capability_runtime.understanding import SceneUnderstandingEndpoint
from pick_place_workflow.perception_binding import grasp_geometry_artifacts
from PIL import Image
from robotwin20_adapter.geometry_recovery import GeometryRecoveryResult
from robotwin20_adapter.grasp_proposal import GraspNetProposalProvider
from scipy.spatial.transform import Rotation

from isaacsim_lab.simulator_truth_perception import (
    axial_grasp_symmetry,
    object_point_cloud,
    process_feature_candidates,
    process_feature_candidates_by_component,
)
from isaacsim_lab.visual_geometry import candidate_world_pose, pixel_to_world, process_features
from isaacsim_lab.visual_perception import (
    LabArtifactStore,
    LabGraspTaskAffordanceProvider,
    LabVisualPerception,
    RecordedGraspProvider,
    RGBLabelPointInference,
    _task_conditioned_pour_feature,
)

CONVENTION = np.array([[0, 0, 1, 0], [0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 0, 1.]])


def test_final_mesh_axial_symmetry_requires_covered_body_slices():
    angles = np.linspace(0., 2 * np.pi, 32, endpoint=False)
    levels = np.linspace(.4, .9, 12)
    cylinder = np.asarray([
        [.04 * np.cos(angle), .04 * np.sin(angle), level]
        for level in levels for angle in angles
    ])

    symmetry = axial_grasp_symmetry(cylinder, [0., 0., .9], [0., 0., 1.])

    assert symmetry["kind"] == "axial"
    assert symmetry["axis_world"] == pytest.approx([0., 0., 1.])
    assert symmetry["validated_slices"] >= 3
    with pytest.raises(ValueError, match="does not prove axial grasp symmetry"):
        axial_grasp_symmetry(cylinder[cylinder[:, 0] >= 0.], [0., 0., .9], [0., 0., 1.])


def test_execution_context_projects_only_provider_declared_grasp_symmetry():
    visual = object.__new__(LabVisualPerception)
    source_ref = "entity://source"
    source = {
        "entity_ref": source_ref,
        "category": "reagent_bottle",
        "points_ref": "artifact://points/source",
        "world_from_camera": np.eye(4).tolist(),
        "geometry_ref": "artifact://geometry/source",
    }
    visual._records = lambda _binding: {source_ref: source}
    visual.identities = {"artifact://calibration/front": {
        source_ref: {"captured_body_pose": np.eye(4).tolist()},
    }}
    declared = {"kind": "axial", "axis_world": [0., 0., 1.], "origin_world": [0., 0., .7]}
    visual._selected_feature_records = lambda *_args: ({"grasp_symmetry": declared}, {"feature_kind": "rim"})
    binding = {
        "entity_ref": source_ref,
        "destination_ref": "destination://beaker",
        "observation_ref": "observation://scene/front",
        "calibration_ref": "artifact://calibration/front",
        "process_feature_candidate_set_ref": "process-feature-set://scene/current",
        "process_feature_refs": ["process-feature://source/rim", "process-feature://beaker/rim"],
    }

    context = visual.execution_context(binding)

    assert context["grasp_symmetry"] == declared
    del binding["process_feature_refs"]
    assert "grasp_symmetry" not in visual.execution_context(binding)


@pytest.mark.parametrize("destination_ref", [None, "", "destination://", "entity://beaker"])
def test_execution_context_requires_nonempty_destination_binding(destination_ref):
    visual = object.__new__(LabVisualPerception)
    source_ref = "entity://source"
    source = {
        "entity_ref": source_ref,
        "category": "reagent_bottle",
        "points_ref": "artifact://points/source",
        "world_from_camera": np.eye(4).tolist(),
        "geometry_ref": "artifact://geometry/source",
    }
    visual._records = lambda _binding: {source_ref: source}
    visual.identities = {"artifact://calibration/front": {
        source_ref: {"captured_body_pose": np.eye(4).tolist()},
    }}
    visual._selected_feature_records = Mock(side_effect=AssertionError("invalid destination must not be resolved"))
    binding = {
        "entity_ref": source_ref,
        "destination_ref": destination_ref,
        "observation_ref": "observation://scene/front",
        "calibration_ref": "artifact://calibration/front",
        "process_feature_candidate_set_ref": "process-feature-set://scene/current",
        "process_feature_refs": ["process-feature://source/rim", "process-feature://beaker/rim"],
    }

    assert "grasp_symmetry" not in visual.execution_context(binding)


def test_depth_projection_uses_optical_frame_calibration():
    calibration = {"intrinsics": [[100., 0., 2.], [0., 100., 2.], [0., 0., 1.]],
                   "camera_pose_world": {"position_m": [1., 2., 3.], "orientation_wxyz": [1., 0., 0., 0.]}}
    world, _ = pixel_to_world([3., 2.], np.full((5, 5), 2.), calibration)
    assert world == pytest.approx([1.02, 2., 5.])
    with pytest.raises(ValueError, match="no measured depth"):
        pixel_to_world([2., 2.], np.zeros((5, 5)), calibration)
    with pytest.raises(ValueError, match="outside"):
        pixel_to_world([-1., 2.], np.ones((5, 5)), calibration)


def test_process_features_require_explicit_visible_support():
    theta = np.linspace(0, 2*np.pi, 100)
    rim = np.column_stack((.04*np.cos(theta)+.2, .04*np.sin(theta)-.1, np.ones(100)))
    points = np.concatenate([rim, rim-[0, 0, .1]])
    with pytest.raises(ValueError, match="explicit"):
        process_features(points, "mixing_vessel")
    support = {"kind": "rim", "points_world": rim.tolist(), "fully_visible": True}
    features = process_features(points, "mixing_vessel", support=support)
    assert features['tip_world'] == pytest.approx([.2, -.1, 1.])
    assert not any('grasp' in key for key in features)
    rod = np.column_stack((np.linspace(0., .2, 100), .0001*np.sin(theta), .001*np.cos(theta)))
    support = {"kind": "rod_endpoints", "points_world": [[0, 0, 0], [.2, 0, 0]], "fully_visible": False}
    with pytest.raises(ValueError, match="visible"):
        process_features(rod, 'stir_tool', support=support)
    support['fully_visible'] = True
    features = process_features(rod, 'stir_tool', support=support)
    assert features['tip_world'] == [.2, 0, 0]
    assert features['axis_world'] == [1, 0, 0]


def test_simulator_truth_geometry_derives_rim_and_preserves_rod_endpoint_ambiguity():
    theta = np.linspace(0, 2*np.pi, 128, endpoint=False)
    ring = np.column_stack((.04*np.cos(theta), .04*np.sin(theta), np.full(len(theta), .2)))
    side = np.column_stack((.04*np.cos(theta), .04*np.sin(theta), np.linspace(0, .2, len(theta))))
    shell = np.vstack((ring, side))
    edges = np.stack((ring, np.roll(ring, -1, axis=0)), axis=1)
    vessel = process_feature_candidates(shell, edges, 'mixing_vessel')
    assert vessel[0]['feature_kind'] == 'rim'
    assert vessel[0]['feature_role'] == 'opening'
    assert vessel[0]['tip_world'] == pytest.approx([0., 0., .2], abs=1e-4)
    assert vessel[0]['source'] == 'final_composed_usd_mesh'

    z = np.linspace(0., .3, 100)
    rod = np.column_stack((np.zeros_like(z), np.zeros_like(z), z))
    candidates = process_feature_candidates(rod, [], 'stir_tool')
    assert len(candidates) == 2
    assert {item['feature_role'] for item in candidates} == {'endpoint_a', 'endpoint_b'}
    assert candidates[0]['origin_world'] == pytest.approx(candidates[1]['tip_world'])
    assert candidates[1]['origin_world'] == pytest.approx(candidates[0]['tip_world'])


def test_simulator_truth_object_cloud_prefers_final_mesh_over_transparent_support_points():
    calibration = {
        'intrinsics': [[100., 0., 2.], [0., 100., 2.], [0., 0., 1.]],
        'camera_pose_world': {
            'position_m': [1., -2., .5],
            'orientation_wxyz': [1., 0., 0., 0.],
        },
    }
    rendered = np.array([
        [1.00, 2.00, .20],
        [1.02, 2.00, .20],
        [1.00, 2.02, .20],
        [1.01, 2.01, .35],
    ])
    mesh_world = np.array([
        [1.00, 0.00, .70],
        [1.02, 0.00, .72],
        [1.00, .02, .74],
        [1.02, .02, .76],
    ])
    bounds = {
        'min_xyz_world_m': [.99, -.01, .69],
        'max_xyz_world_m': [1.03, .03, .77],
        'mesh_points_world_m': mesh_world.tolist(),
    }

    points = object_point_cloud(calibration, rendered, bounds)

    expected = mesh_world - np.array(calibration['camera_pose_world']['position_m'])
    assert points == pytest.approx(expected)
    assert not np.allclose(points, rendered)


def test_simulator_truth_object_cloud_bounds_only_fallback_keeps_same_capture_points():
    calibration = {
        'intrinsics': np.eye(3).tolist(),
        'camera_pose_world': {
            'position_m': [0., 0., 0.],
            'orientation_wxyz': [1., 0., 0., 0.],
        },
    }
    rendered = np.array([
        [0., 0., 1.],
        [.05, 0., 1.],
        [0., .05, 1.],
        [.5, .5, 1.],
    ])
    bounds = {
        'min_xyz_world_m': [-.1, -.1, .9],
        'max_xyz_world_m': [.1, .1, 1.1],
    }

    points = object_point_cloud(calibration, rendered, bounds)

    assert points == pytest.approx(rendered[:3])


def test_simulator_truth_geometry_qualifies_lateral_pour_lip_from_mesh_support():
    theta = np.linspace(0, 2 * np.pi, 96, endpoint=False)
    ring = np.column_stack((.04 * np.cos(theta), .04 * np.sin(theta), np.full(len(theta), .2)))
    wall = np.column_stack((.04 * np.cos(theta), .04 * np.sin(theta), np.linspace(.08, .2, len(theta))))
    lip_x = np.linspace(.045, .095, 16)
    lip = np.column_stack((lip_x, np.zeros_like(lip_x), np.full(len(lip_x), .2)))
    lip += np.column_stack((np.zeros(len(lip)), np.linspace(-.006, .006, len(lip)), np.zeros(len(lip))))
    shell = np.vstack((ring, wall, lip))
    ring_edges = np.stack((ring, np.roll(ring, -1, axis=0)), axis=1)
    lip_edges = np.stack((lip[:-1], lip[1:]), axis=1)
    edges = np.concatenate((ring_edges, lip_edges), axis=0)

    candidates = process_feature_candidates_by_component(shell, [edges], 'reagent_bottle')

    assert len(candidates) == 1
    assert candidates[0]['feature_role'] == 'pour_lip'
    assert candidates[0]['pour_direction_world'] == pytest.approx([1., 0., 0.], abs=0.08)
    assert candidates[0]['tip_world'][0] > .07
    assert candidates[0]['lip_support_count'] >= 6


def test_simulator_truth_geometry_does_not_use_mesh_only_extension_as_pour_lip():
    theta = np.linspace(0, 2 * np.pi, 96, endpoint=False)
    ring = np.column_stack((.04 * np.cos(theta), .04 * np.sin(theta), np.full(len(theta), .2)))
    wall = np.column_stack((.04 * np.cos(theta), .04 * np.sin(theta), np.linspace(.08, .2, len(theta))))
    extension = np.linspace(.045, .095, 16)
    mesh_only_lip = np.column_stack((extension, np.zeros_like(extension), np.full(len(extension), .2)))
    shell = np.vstack((ring, wall, mesh_only_lip))
    edges = np.stack((ring, np.roll(ring, -1, axis=0)), axis=1)

    candidates = process_feature_candidates(shell, edges, 'reagent_bottle')

    assert candidates[0]['feature_role'] == 'opening'
    assert 'pour_direction_world' not in candidates[0]


def test_simulator_truth_geometry_does_not_merge_independent_lip_components():
    theta = np.linspace(0, 2 * np.pi, 96, endpoint=False)
    ring = np.column_stack((.04 * np.cos(theta), .04 * np.sin(theta), np.full(len(theta), .2)))
    wall = np.column_stack((.04 * np.cos(theta), .04 * np.sin(theta), np.linspace(.08, .2, len(theta))))
    extension = np.linspace(.045, .095, 12)
    positive = np.column_stack((extension, np.zeros_like(extension), np.full(len(extension), .2)))
    negative = np.column_stack((-extension, np.zeros_like(extension), np.full(len(extension), .2)))
    ring_edges = np.stack((ring, np.roll(ring, -1, axis=0)), axis=1)
    positive_edges = np.stack((positive[:-1], positive[1:]), axis=1)
    negative_edges = np.stack((negative[:-1], negative[1:]), axis=1)
    points = np.vstack((ring, wall, positive, negative))

    with pytest.raises(ValueError, match='multiple independent pour-lip candidates'):
        process_feature_candidates_by_component(
            points, [np.concatenate((ring_edges, positive_edges)),
                     np.concatenate((ring_edges, negative_edges))], 'reagent_bottle',
        )


def test_simulator_truth_geometry_rejects_symmetric_lateral_extensions_as_ambiguous():
    theta = np.linspace(0, 2 * np.pi, 96, endpoint=False)
    ring = np.column_stack((.04 * np.cos(theta), .04 * np.sin(theta), np.full(len(theta), .2)))
    wall = np.column_stack((.04 * np.cos(theta), .04 * np.sin(theta), np.linspace(.08, .2, len(theta))))
    extension = np.linspace(.045, .095, 12)
    positive = np.column_stack((extension, np.zeros_like(extension), np.full(len(extension), .2)))
    negative = np.column_stack((-extension, np.zeros_like(extension), np.full(len(extension), .2)))
    shell = np.vstack((ring, wall, positive, negative))
    ring_edges = np.stack((ring, np.roll(ring, -1, axis=0)), axis=1)
    positive_edges = np.stack((positive[:-1], positive[1:]), axis=1)
    negative_edges = np.stack((negative[:-1], negative[1:]), axis=1)
    edges = np.concatenate((ring_edges, positive_edges, negative_edges), axis=0)

    candidates = process_feature_candidates(shell, edges, 'reagent_bottle')

    assert len(candidates) == 1
    assert candidates[0]['feature_role'] == 'opening'
    assert 'pour_direction_world' not in candidates[0]


def test_task_conditioned_pour_feature_uses_same_capture_openings_and_rejects_axial_target():
    source = {
        "feature_kind": "rim", "feature_role": "opening",
        "tip_world": [-0.2700059745, -0.5600003466, 0.8094660674],
        "axis_world": [0., 0., 1.], "rim_radius_m": 0.0175283518,
        "origin_world": [-0.2700010555, -0.5600003543, 0.7611485997],
        "size_m": [0.0771, 0.0771, 0.0975],
    }
    destination = {
        "feature_kind": "rim", "feature_role": "opening",
        "tip_world": [-0.0785390240, -0.0000037604, 0.8014708974],
        "axis_world": [0., 0., 1.], "rim_radius_m": 0.0300393408,
    }
    feature = _task_conditioned_pour_feature(source, destination)
    expected = np.asarray(destination["tip_world"]) - np.asarray(source["tip_world"])
    expected[2] = 0.
    expected /= np.linalg.norm(expected)
    assert feature["feature_role"] == "pour_lip"
    assert feature["qualification"] == "task_conditioned_opening_projection"
    assert feature["opening_source_role"] == "opening"
    assert feature["opening_center_world"] == source["tip_world"]
    assert np.asarray(feature["pour_direction_world"]) == pytest.approx(expected)
    assert np.asarray(feature["tip_world"]) == pytest.approx(
        np.asarray(source["tip_world"]) + expected * source["rim_radius_m"]
    )
    assert source["feature_role"] == "opening"
    assert _task_conditioned_pour_feature(source, {**destination, "tip_world": [*source["tip_world"][:2], 0.7]}) is None


def test_process_feature_query_emits_task_directed_rim_as_opaque_candidate():
    identity = {
        "observation_ref": "observation://scene/front", "scene_revision": "scene",
        "frame_id": "front", "calibration_ref": "artifact://calibration/front",
    }
    source = {
        "tip_world": [0., 0., 1.], "origin_world": [0., 0., .8],
        "axis_world": [0., 0., 1.], "size_m": [.1, .1, .4],
        "feature_kind": "rim", "feature_role": "opening", "rim_radius_m": .02,
        "source": "final_composed_usd_mesh",
    }
    destination = {
        "tip_world": [.3, .4, 1.], "origin_world": [.3, .4, .8],
        "axis_world": [0., 0., 1.], "size_m": [.06, .06, .1],
        "feature_kind": "rim", "feature_role": "opening", "rim_radius_m": .03,
    }
    bottle_ref, beaker_ref = "entity://bottle", "entity://beaker"
    visual = object.__new__(LabVisualPerception)
    visual.engine = None
    visual.observations = {identity["calibration_ref"]: {
        bottle_ref: {**identity, "entity_ref": bottle_ref, "category": "reagent_bottle",
                     "process_feature_candidates": [source]},
        beaker_ref: {**identity, "entity_ref": beaker_ref, "category": "mixing_vessel",
                     "process_feature_candidates": [destination]},
    }}
    visual.process_feature_sets = {}
    request = {**identity, "operation": "pour", "entity_refs": [bottle_ref, beaker_ref]}
    result = visual.propose(request)
    assert len(result["candidates"]) == 2
    directed = next(item for item in result["candidates"] if item["entity_ref"] == bottle_ref)
    assert directed["feature_role"] == "pour_lip"
    assert directed["feature_ref"].startswith("process-feature://")
    private = visual.process_feature_sets[result["candidate_set_ref"]]["candidates"][directed["feature_ref"]][2]
    assert private["pour_target_tip_world"] == destination["tip_world"]
    assert private["source"] == "final_composed_usd_mesh"
    selection = visual.validate_selection({
        **identity, "operation": "pour", "entity_refs": [bottle_ref, beaker_ref],
        "candidate_set_ref": result["candidate_set_ref"],
        "selected_feature_refs": [directed["feature_ref"], next(
            item["feature_ref"] for item in result["candidates"] if item["entity_ref"] == beaker_ref
        )],
    })
    assert selection["status"] == "available"


def _live_process_feature_provider():
    identity = {"observation_ref": "observation://scene:0/front", "scene_revision": "scene:0",
                "frame_id": "front", "calibration_ref": "artifact://calibration/scene0"}
    backend = SimpleNamespace(current_scene_revision=Mock(return_value="scene:0"))
    visual = LabVisualPerception(SimpleNamespace(backend=backend), None, None, segmentation=None,
                                 geometry=None, store=None, grasps=None, provider_from_tcp=np.eye(4))
    rim = {"feature_kind": "rim", "feature_role": "opening", "axis_world": [0., 0., 1.],
           "rim_radius_m": .02, "origin_world": [0., 0., .8], "size_m": [.1, .1, .2]}
    visual.observations[identity["calibration_ref"]] = {
        ref: {**identity, "entity_ref": ref, "process_feature_candidates": [
            {**rim, "tip_world": [x, 0., 1.]}]}
        for ref, x in (("entity://bottle", 0.), ("entity://beaker", .3))}
    request = {**identity, "operation": "pour", "entity_refs": ["entity://bottle", "entity://beaker"],
               "freshness_ms": 740, "max_age_ms": 1000}
    return visual, backend, request


def test_process_features_require_live_scene_and_recover_after_fresh_capture():
    from pick_place_workflow.process_features import ProcessFeatureQueryEndpoint

    visual, backend, request = _live_process_feature_provider()
    endpoint = ProcessFeatureQueryEndpoint(visual)
    assert endpoint.invoke(request)["status"] == "available"
    before = deepcopy(visual.process_feature_sets)
    backend.current_scene_revision.return_value = "scene:3"

    stale = endpoint.invoke(request)

    assert stale["status"] == "stale"
    assert stale["candidate_set_ref"] == "process-feature-set://unavailable"
    assert stale["candidates"] == [] and stale["motion_authorized"] is False
    assert stale["error"] == "process feature capture differs from the current scene revision"
    assert all(stale[key] == request[key] for key in (
        "observation_ref", "scene_revision", "frame_id", "calibration_ref"))
    assert visual.process_feature_sets == before
    # Historical acquisition records remain readable despite the current Query being stale.
    historical = visual._records(request)
    fresh = {**request, "scene_revision": "scene:3", "observation_ref": "observation://scene:3/front",
             "calibration_ref": "artifact://calibration/scene3"}
    visual.observations[fresh["calibration_ref"]] = {
        ref: {**deepcopy(record), **{key: fresh[key] for key in (
            "observation_ref", "scene_revision", "frame_id", "calibration_ref")}}
        for ref, record in historical.items()}
    assert endpoint.invoke(fresh)["status"] == "available"
    assert len(visual.process_feature_sets) == len(before) + 1
    assert visual._records(request) == historical


@pytest.mark.parametrize("revision", [None, "", " "])
def test_process_features_missing_live_revision_is_unavailable_without_candidates(revision):
    from pick_place_workflow.process_features import ProcessFeatureQueryEndpoint

    visual, backend, request = _live_process_feature_provider()
    backend.current_scene_revision.return_value = revision
    result = ProcessFeatureQueryEndpoint(visual).invoke(request)
    assert result["status"] == "unavailable"
    assert result["error"] == "current scene revision is unavailable"
    assert result["observation_ref"] == request["observation_ref"]
    assert result["candidates"] == [] and result["motion_authorized"] is False
    assert visual.process_feature_sets == {}


def test_process_features_live_revision_exception_uses_existing_endpoint_failure():
    from pick_place_workflow.process_features import ProcessFeatureQueryEndpoint

    visual, backend, request = _live_process_feature_provider()
    backend.current_scene_revision.side_effect = RuntimeError("backend is offline")
    with pytest.raises(RuntimeError, match="backend is offline"):
        visual.propose(request)
    result = ProcessFeatureQueryEndpoint(visual).invoke(request)
    assert result["status"] == "unavailable"
    assert result["error"] == "process feature provider failed"
    assert result["observation_ref"] == "observation://unknown/unknown"
    assert result["candidates"] == [] and result["motion_authorized"] is False
    assert visual.process_feature_sets == {}


def test_offline_process_features_keep_historical_capture_behavior():
    from pick_place_workflow.process_features import ProcessFeatureQueryEndpoint

    visual, backend, request = _live_process_feature_provider()
    visual.engine = None
    backend.current_scene_revision.side_effect = AssertionError("offline must not query a live revision")
    assert ProcessFeatureQueryEndpoint(visual).invoke(request)["status"] == "available"
    backend.current_scene_revision.assert_not_called()


def test_truth_manifest_discards_legacy_functional_coordinates(tmp_path):
    from isaacsim_lab.simulator_truth_perception import load_truth_manifest

    path = tmp_path / 'truth.json'
    path.write_text(json.dumps({'objects': [{
        'label': 'ROD', 'category': 'stir_tool', 'prim_path': '/World/Rod',
        'origin_world': [90, 90, 90], 'tip_world': [-90, -90, -90],
        'axis_world': [1, 0, 0], 'size_m': [99, 99, 99],
    }]}), encoding='utf-8')
    item = load_truth_manifest(path)['objects']['ROD']
    assert item == {'label': 'ROD', 'category': 'stir_tool', 'prim_path': '/World/Rod'}


def test_simulator_truth_geometry_rejects_open_or_nonmanifold_rim_boundary():
    theta = np.linspace(0, 2*np.pi, 64, endpoint=False)
    ring = np.column_stack((.03*np.cos(theta), .03*np.sin(theta), np.full(len(theta), .2)))
    side = np.column_stack((.03*np.cos(theta), .03*np.sin(theta), np.linspace(0, .2, len(theta))))
    shell = np.vstack((ring, side))
    edges = np.stack((ring[:-1], ring[1:]), axis=1)
    with pytest.raises(ValueError, match='open or non-manifold'):
        process_feature_candidates(shell, edges, 'reagent_bottle')


def test_simulator_truth_geometry_keeps_valid_rim_when_unrelated_boundary_is_open():
    theta = np.linspace(0, 2*np.pi, 32, endpoint=False)
    ring = np.column_stack((.03*np.cos(theta), .03*np.sin(theta), np.full(len(theta), .2)))
    branch = np.asarray([[.2, .2, .1], [.21, .2, .1], [.22, .2, .1], [.21, .21, .1]])
    ring_edges = np.stack((ring, np.roll(ring, -1, axis=0)), axis=1)
    branch_edges = np.asarray([[branch[0], branch[index]] for index in (1, 2, 3)])
    features = process_feature_candidates(
        np.vstack((ring, branch)), np.concatenate((ring_edges, branch_edges)), 'mixing_vessel'
    )
    assert len(features) == 1
    assert features[0]['feature_kind'] == 'rim'
    assert features[0]['tip_world'] == pytest.approx([0., 0., .2], abs=1e-4)


def test_simulator_truth_geometry_rejects_duplicate_nonmanifold_boundary_edges():
    theta = np.linspace(0, 2*np.pi, 32, endpoint=False)
    ring = np.column_stack((.03*np.cos(theta), .03*np.sin(theta), np.full(len(theta), .2)))
    edges = np.stack((ring, np.roll(ring, -1, axis=0)), axis=1)
    with pytest.raises(ValueError, match='open or non-manifold'):
        process_feature_candidates(ring, np.concatenate((edges, edges)), 'mixing_vessel')


def test_simulator_truth_geometry_keeps_coincident_mesh_component_candidates_separate():
    theta = np.linspace(0, 2*np.pi, 32, endpoint=False)
    ring = np.column_stack((.03*np.cos(theta), .03*np.sin(theta), np.full(len(theta), .2)))
    edges = np.stack((ring, np.roll(ring, -1, axis=0)), axis=1)
    unsupported_top = np.column_stack((np.linspace(-.1, .1, 24), np.linspace(.1, -.1, 24), np.full(24, .3)))
    candidates = process_feature_candidates_by_component(
        np.vstack((ring, unsupported_top)), [edges, edges.copy()], 'mixing_vessel'
    )
    assert len(candidates) == 2
    assert [item['mesh_component_index'] for item in candidates] == [0, 1]
    assert all(item['feature_kind'] == 'rim' for item in candidates)


def test_simulator_truth_geometry_ignores_degenerate_boundary_edges():
    theta = np.linspace(0, 2*np.pi, 32, endpoint=False)
    ring = np.column_stack((.03*np.cos(theta), .03*np.sin(theta), np.full(len(theta), .2)))
    degenerate = np.repeat(ring[:1, None, :], 2, axis=1)
    with pytest.raises(ValueError, match='open or non-manifold'):
        process_feature_candidates(ring, degenerate, 'mixing_vessel')


def test_simulator_truth_geometry_uses_fully_covered_top_mesh_ring_when_edges_degenerate():
    theta = np.linspace(0, 2*np.pi, 96, endpoint=False)
    rim = np.column_stack((.03*np.cos(theta)-.08, .03*np.sin(theta), np.full(len(theta), .8)))
    wall = np.column_stack((.03*np.cos(theta)-.08, .03*np.sin(theta), np.linspace(.72, .8, len(theta))))
    points = np.vstack((rim, wall))
    degenerate_edges = np.repeat(rim[:1, None, :], 2, axis=1)

    candidates = process_feature_candidates_by_component(
        points, [degenerate_edges], 'mixing_vessel'
    )

    assert len(candidates) == 1
    assert candidates[0]['feature_kind'] == 'rim'
    assert candidates[0]['tip_world'] == pytest.approx([-.08, 0., .8], abs=1e-5)
    assert candidates[0]['rim_radius_m'] == pytest.approx(.03, abs=1e-5)
    assert candidates[0]['coverage'] == 'top_mesh_vertex_ring'


def test_simulator_truth_geometry_does_not_fit_an_incomplete_top_mesh_arc():
    theta = np.linspace(0, np.pi / 2, 24)
    rim = np.column_stack((.03*np.cos(theta), .03*np.sin(theta), np.full(len(theta), .8)))
    wall = np.column_stack((.03*np.cos(theta), .03*np.sin(theta), np.linspace(.72, .8, len(theta))))
    with pytest.raises(ValueError, match='fully covered circular rim'):
        process_feature_candidates_by_component(
            np.vstack((rim, wall)), [], 'mixing_vessel'
        )


def fixture(tmp_path):
    store = LabArtifactStore(tmp_path)
    rgb_ref = 'artifact://labutopia/rgb/test.png'
    store.path(rgb_ref).parent.mkdir(parents=True)
    Image.new('RGB', (32, 32)).save(store.path(rgb_ref))
    depth_ref = store.write('depth', 1 + np.indices((32, 32))[0] * .0001)
    calibration_ref = store.write('calibration', {'scene_revision': 'scene', 'frame_id': 'front',
        'intrinsics': [[1000, 0, 16], [0, 1000, 16], [0, 0, 1]],
        'camera_pose_world': {'position_m': [0, 0, 0], 'orientation_wxyz': [1, 0, 0, 0]}})
    request = {'observation_ref': 'observation://scene/front', 'scene_revision': 'scene', 'frame_id': 'front',
               'calibration_ref': calibration_ref, 'freshness_ms': 0, 'max_age_ms': 1000,
               'artifacts': [rgb_ref, depth_ref]}
    mask = np.zeros((32, 32), dtype=bool)
    mask[5:27, 14:18] = True
    segmentation = Mock()
    segmentation.segment.return_value = SimpleNamespace(mask=mask)
    inference = Mock()
    inference.infer.return_value = {'objects': [{'category': 'stir_tool', 'label': 'ROD',
        'pixel_xy': [16, 16], 'bbox_xyxy': [14, 5, 18, 27], 'confidence': .95}], 'ambiguities': []}
    engine = Mock()
    engine.bind_observed_entities.return_value = {'status': 'available', 'capabilities': {},
        'records': [{'entity_ref': 'entity://rod', 'prim_path': '/World/private-rod',
                     'captured_body_pose': np.eye(4).tolist()}]}
    worker = Mock()
    def predict(payload):
        assert np.load(payload['point_cloud_path']).shape[1] == 3
        matrices = [np.eye(4), np.eye(4)]
        matrices[1][0, 3] = .02
        return {'request_id': payload['request_id'], 'status': 'available',
                'candidates': [{'matrix': m.tolist(), 'score': .9-i*.1} for i, m in enumerate(matrices)],
                'funnel': {'decoded': 2, 'canonicalized': 2, 'deduplicated': 2, 'retained': 2}}
    worker.request.side_effect = predict
    grasp = RecordedGraspProvider(GraspNetProposalProvider(worker, artifact_store=store), store)
    geometry = Mock()
    geometry.recover.return_value = GeometryRecoveryResult(
        depth_m=np.full((32, 32), .8, dtype=np.float32),
        metadata={"method": "test_recovery", "unit": "m", "geometry_qualification": "unverified_estimate"})
    visual = LabVisualPerception(engine, LocalFilesystemArtifactResolver({'labutopia': tmp_path}), inference,
        segmentation=segmentation, geometry=geometry, store=store, grasps=grasp, provider_from_tcp=CONVENTION)
    return visual, grasp, request, worker


def test_sensor_segmentation_cloud_pass_real_understanding_and_grasp_endpoints(tmp_path):
    visual, grasp, request, worker = fixture(tmp_path)
    result = SceneUnderstandingEndpoint(visual).invoke(request)
    assert result['status'] == 'available', result
    assert '/World' not in str(result)
    assert [x['kind'] for x in result['derived_artifacts']] == ['instance_mask', 'object_point_cloud']
    entity = result['entities'][0]
    proposal = {k: v for k, v in request.items() if k != 'artifacts'}
    proposal['targets'] = [{**{k: entity[k] for k in ('entity_ref', 'category', 'confidence')},
                            'geometry_artifacts': grasp_geometry_artifacts(result, entity['entity_ref'])}]
    predicted = GraspProposalEndpoint(grasp).invoke(proposal)
    assert predicted['status'] == 'available', predicted
    assert len(predicted['candidates']) == 2
    index_key = (predicted['candidate_set_ref'], predicted['calibration_ref'])
    assert grasp.candidate_sets[index_key]['candidate_set_ref'] == predicted['candidate_set_ref']
    assert grasp.candidate_sets[index_key]['observation_ref'] == predicted['observation_ref']
    candidate = predicted['candidates'][1]
    binding = {**proposal, 'candidate_ref': candidate['candidate_ref'], 'grasp_candidate': candidate}
    assert grasp.candidate(binding) == candidate
    altered = deepcopy(binding)
    altered['grasp_candidate']['grasp_frame']['position_m'][0] += .01
    with pytest.raises(ValueError, match='differs'):
        grasp.candidate(altered)
    world = np.eye(4)
    world[:3, 3] = [1, 2, 3]
    target, approach = candidate_world_pose(candidate, world, CONVENTION)
    assert target[:3, 3] == pytest.approx([1.02, 2, 3])
    assert target[:3, 2] == pytest.approx(approach)
    with pytest.raises(ValueError, match='convention'):
        candidate_world_pose(candidate, world, np.eye(4))
    assert worker.request.call_count == 1


def test_recorded_grasp_index_isolated_by_calibration_and_merges_same_capture(tmp_path):
    store = LabArtifactStore(tmp_path)
    provider = Mock()
    provider.propose.side_effect = lambda request: {
        'candidates': [{'entity_ref': request['targets'][0]['entity_ref'], 'provenance': []}]
    }
    recorded = RecordedGraspProvider(provider, store)
    public_ref = 'candidate-set://scene/front'

    def proposal(label, calibration_ref, observation_ref='observation://scene/front'):
        return recorded.propose({
            'observation_ref': observation_ref, 'scene_revision': 'scene', 'frame_id': 'front',
            'calibration_ref': calibration_ref,
            'targets': [{'entity_ref': f'entity://{label}'}],
        })

    first = proposal('R01', 'artifact://calibration/r01')
    proposal('R02', 'artifact://calibration/r02')
    proposal('GLASS_ROD', 'artifact://calibration/rod')
    repeated = proposal('R01-repeat', 'artifact://calibration/r01')

    first_key = (public_ref, 'artifact://calibration/r01')
    first_set = recorded.candidate_sets[first_key]
    assert first_set['observation_ref'] == 'observation://scene/front'
    assert first_set['entities'] == {'entity://R01', 'entity://R01-repeat'}
    assert first_set['candidate_refs'] == {
        first['candidates'][0]['candidate_ref'], repeated['candidates'][0]['candidate_ref'],
    }
    assert (public_ref, 'artifact://calibration/r02') in recorded.candidate_sets
    assert (public_ref, 'artifact://calibration/rod') in recorded.candidate_sets
    assert len(recorded.candidate_sets) == 3

    with pytest.raises(ValueError, match='identity changed'):
        proposal('R01-later-observation', 'artifact://calibration/r01', 'observation://other/front')
    assert recorded.candidate_sets[first_key] is first_set


def test_visual_capture_mismatch_and_identity_pixel_outside_mask(tmp_path):
    visual, _, request, _ = fixture(tmp_path)
    visual.understand(request)
    with pytest.raises(ValueError, match='does not match'):
        visual._records({**request, 'observation_ref': 'observation://other/front'})
    visual.inference.infer.return_value['objects'][0]['pixel_xy'] = [0, 0]
    calibration = json.loads(visual.store.path(request['calibration_ref']).read_text())
    request = {**request, 'observation_ref': 'observation://new/front',
               'calibration_ref': visual.store.write('calibration', calibration)}
    result = visual.understand(request)
    assert not result['entities']
    assert 'not inside' in result['ambiguities'][0]['message']
    assert visual.segmentation.release.call_count == 2


def test_rgb_inference_preserves_unresolved_objects_for_geometry():
    objects = [{'category': 'reagent_bottle', 'label': 'REAGENT A', 'pixel_xy': [1, 1], 'bbox_xyxy': [0, 0, 2, 2],
                'confidence': .95, 'identity_resolved': True},
               {'category': 'stir_tool', 'label': None, 'pixel_xy': [2, 2], 'bbox_xyxy': [1, 1, 3, 3],
                'confidence': .72, 'identity_resolved': False}]
    client = Mock()
    client.responses.create.return_value.output_text = json.dumps({'objects': objects, 'ambiguities': ['Rod occluded']})
    data = io.BytesIO()
    Image.new('RGB', (4, 4)).save(data, format='PNG')
    result = RGBLabelPointInference(client, model='test').infer(SimpleNamespace(data=data.getvalue(), media_type='image/png'))
    assert [item['label'] for item in result['objects']] == ['REAGENT A', None]
    assert result['ambiguities'] == ['Rod occluded']
    assert client.responses.create.call_args.kwargs['max_output_tokens'] == 4096


def test_rgb_inference_records_bounded_json_decode_context():
    client = Mock()
    output = '{"objects": [],\n' + (' ' * 1000) + 'not-json'
    client.responses.create.return_value.output_text = output
    data = io.BytesIO()
    Image.new('RGB', (4, 4)).save(data, format='PNG')
    with pytest.raises(json.JSONDecodeError) as caught:
        RGBLabelPointInference(client, model='test').infer(
            SimpleNamespace(data=data.getvalue(), media_type='image/png'))
    diagnostics = caught.value.response_diagnostics
    assert diagnostics['output_length'] == len(output)
    assert diagnostics['line'] == 2
    assert diagnostics['column'] > 1
    assert len(diagnostics['excerpt']) <= 640
    assert 'not-json' in diagnostics['excerpt']


def test_malformed_model_response_context_is_persisted(tmp_path):
    visual, _, request, _ = fixture(tmp_path)
    output = '{"objects": [],\nnot-json'
    with pytest.raises(json.JSONDecodeError) as caught:
        json.loads(output)
    caught.value.response_diagnostics = {'output_length': len(output), 'line': caught.value.lineno,
                                         'column': caught.value.colno, 'position': caught.value.pos,
                                         'excerpt': output}
    visual.inference.infer.side_effect = caught.value
    result = SceneUnderstandingEndpoint(visual).invoke(request)
    assert result['status'] != 'available'
    diagnostics = list(visual.store.root.glob('perception-failure/*.json'))
    failure = json.loads(diagnostics[0].read_text())
    assert failure['error_type'] == 'JSONDecodeError'
    assert failure['response_diagnostics']['excerpt'] == output


def test_recovered_surface_is_not_truncated_by_a_raw_depth_seed_filter(tmp_path):
    visual, _, request, _ = fixture(tmp_path)
    depth = visual.geometry.recover.return_value.depth_m
    depth[:, 16:] = 1.2
    result = visual.understand(request)
    cloud = next(a for a in result['derived_artifacts'] if a['kind'] == 'object_point_cloud')
    points = np.load(visual.store.path(cloud['artifact_ref']))
    assert len(points) == int(visual.segmentation.segment.return_value.mask.sum())
    assert points[:, 2].min() == pytest.approx(.8)
    assert points[:, 2].max() == pytest.approx(1.2)


def test_predictions_for_two_queries_at_same_capture_are_not_overwritten(tmp_path):
    visual, grasp, request, _ = fixture(tmp_path)
    result = visual.understand(request)
    entity = result['entities'][0]
    proposal = {k: v for k, v in request.items() if k != 'artifacts'}
    proposal['targets'] = [{**{k: entity[k] for k in ('entity_ref', 'category', 'confidence')},
                           'geometry_artifacts': grasp_geometry_artifacts(result, entity['entity_ref'])}]
    first = grasp.propose(proposal)['candidates'][0]
    second = grasp.propose(proposal)['candidates'][0]
    assert first['candidate_ref'] != second['candidate_ref']
    for candidate in (first, second):
        assert grasp.candidate({**request, 'candidate_ref': candidate['candidate_ref'], 'grasp_candidate': candidate}) == candidate


def test_recovered_cloud_reaches_grasp_without_simulator_identity(tmp_path):
    visual, grasp, request, worker = fixture(tmp_path)
    result = visual.understand(request)
    visual.engine.bind_observed_entities.assert_not_called()
    cloud = next(a for a in result['derived_artifacts'] if a['kind'] == 'object_point_cloud')
    assert np.load(visual.store.path(cloud['artifact_ref']))[:, 2] == pytest.approx(.8)
    assert cloud['descriptor']['confidence'] is None
    assert result['spatial_envelopes'] == []
    record = visual.observations[request['calibration_ref']][result['entities'][0]['entity_ref']]
    evidence = json.loads(visual.store.path(record['geometry_ref']).read_text())
    assert evidence['geometry_qualification'] == 'unverified_estimate'
    assert evidence['process_features'] is None
    assert visual.understand(request) == result
    assert visual.geometry.recover.call_count == 1


def test_geometry_failure_persists_diagnostics_and_does_not_use_raw_depth(tmp_path):
    visual, _, request, worker = fixture(tmp_path)
    visual.geometry.recover.side_effect = RuntimeError('missing trained checkpoint')
    result = SceneUnderstandingEndpoint(visual).invoke(request)
    assert result['status'] != 'available'
    assert visual.diagnostic_summary()['reason'] == 'provider_failure'
    diagnostics = list(visual.store.root.glob('perception-failure/*.json'))
    assert 'missing trained checkpoint' in diagnostics[0].read_text()
    worker.request.assert_not_called()
    visual.geometry.release.assert_called_once()


def test_one_bad_object_does_not_discard_other_masks(tmp_path):
    visual, _, request, _ = fixture(tmp_path)
    valid = visual.inference.infer.return_value['objects'][0]
    visual.inference.infer.return_value['objects'].append({**valid, 'pixel_xy': [0, 0]})
    result = visual.understand(request)
    assert len(result['entities']) == 1
    assert any('not inside' in a['message'] for a in result['ambiguities'])


def test_ambiguous_labels_do_not_create_duplicate_identity(tmp_path):
    visual, _, request, _ = fixture(tmp_path)
    valid = visual.inference.infer.return_value['objects'][0]
    visual.inference.infer.return_value['objects'].append(dict(valid))
    result = visual.understand(request)
    assert len({e['entity_ref'] for e in result['entities']}) == 2
    assert all('label' not in e for e in result['entities'])


def test_private_execution_uses_recovered_points_and_rejects_stale_evidence(tmp_path):
    from isaacsim_lab.execution_identity import association_points
    visual, _, request, _ = fixture(tmp_path)
    result = visual.understand(request)
    entity = result['entities'][0]['entity_ref']
    record = visual.observations[request['calibration_ref']][entity]
    claim = {'entity_ref': entity, 'points_ref': record['points_ref']}
    assert association_points(visual.store, claim, request)[:, 2] == pytest.approx(.8)
    with pytest.raises(ValueError, match='different observation'):
        association_points(visual.store, claim, {**request, 'scene_revision': 'new'})


def test_prepare_rejects_missing_process_features_before_simulator_binding(tmp_path):
    visual, _, request, _ = fixture(tmp_path)
    result = visual.understand(request)
    entity = result['entities'][0]['entity_ref']
    visual.grasps.candidate = Mock(return_value={'entity_ref': entity,
        'grasp_frame': {'frame_id': request['frame_id'], 'position_m': [0, 0, .8], 'orientation_xyzw': [0, 0, 0, 1]},
        'approach_direction': {'vector': [1, 0, 0]}})
    binding = {**request, 'entity_ref': entity, 'destination_ref': entity.replace('entity://', 'destination://')}
    with pytest.raises(ValueError, match='lack observed process features'):
        visual.resolve(binding, {})
    visual.engine.bind_observed_entities.assert_not_called()


def test_held_refresh_requires_current_source_and_preserves_acquisition_grasp(tmp_path):
    visual, _, request, _ = fixture(tmp_path)
    result = visual.understand(request)
    source = result['entities'][0]['entity_ref']
    destination = 'entity://receiver'
    records = visual.observations[request['calibration_ref']]
    records[destination] = {**deepcopy(records[source]), 'entity_ref': destination}
    arguments = {**request, 'entity_ref': source, 'destination_ref': 'destination://receiver'}
    target = {'entity_prim_path': '/private/source', 'destination_prim_path': '/private/destination',
              'candidate_ref': 'candidate://source/acquired', 'grasp_frame': {'unchanged': True}}
    context = {'geometry_ref': 'artifact://history/geometry'}
    route = {'body_from_observed': np.eye(4).tolist()}
    with pytest.raises(ValueError, match='current source and destination'):
        visual.refresh_process(arguments, target, observation_model=context, phase_route=route)
    # Test qualified upstream evidence as a substitute; it is not produced by
    # the unverified model worker or a claim about our scene's qualification.
    for record in records.values():
        record['geometry_qualification'] = 'validated_observation'
        record['features'] = {'tip_world': [1., 0., 1.2], 'axis_world': [0, 0, 1]}
    pose = np.eye(4)
    pose[:3, 3] = [1, 0, 1]
    visual._bind_execution = Mock(return_value={source: {'prim_path': '/private/source', 'captured_body_pose': pose.tolist()},
                                               destination: {'prim_path': '/private/destination'}})
    refreshed = visual.refresh_process(arguments, target, observation_model=context, phase_route=route)
    assert refreshed['tool_frame']['tip_offset_m'] == pytest.approx([0, 0, .2])
    assert refreshed['grasp_frame'] == target['grasp_frame']
    assert refreshed['candidate_ref'] == target['candidate_ref']
    assert refreshed['process_frame']['origin_m'] == [1., 0., 1.2]


def test_simulator_truth_injection_skips_model_workers_and_preserves_capture_lineage(tmp_path):
    store = LabArtifactStore(tmp_path)
    rgb_ref = 'artifact://labutopia/rgb/truth.png'
    store.path(rgb_ref).parent.mkdir(parents=True)
    Image.new('RGB', (16, 16)).save(store.path(rgb_ref))
    depth_ref = store.write('depth', np.ones((16, 16), dtype=np.float32))
    cloud = np.zeros((16, 16, 3), dtype=np.float32)
    cloud[..., 2] = 1.0
    cloud[..., 0] = np.linspace(-.1, .1, 16)[None, :]
    cloud[..., 1] = np.linspace(-.1, .1, 16)[:, None]
    cloud_ref = store.write('point_cloud', cloud)
    state_ref = store.write('state', _truth_state())
    calibration_ref = store.write('calibration', {'scene_revision': 'scene', 'frame_id': 'front',
        'intrinsics': [[100., 0., 8.], [0., 100., 8.], [0., 0., 1.]],
        'camera_pose_world': {'position_m': [0, 0, 0], 'orientation_wxyz': [1, 0, 0, 0]}})
    request = {'observation_ref': 'observation://scene/front', 'scene_revision': 'scene', 'frame_id': 'front',
               'calibration_ref': calibration_ref, 'freshness_ms': 0, 'max_age_ms': 1000,
               'artifacts': [rgb_ref, depth_ref, cloud_ref, state_ref]}
    manifest = {'objects': {
        'R01': {'label': 'R01', 'category': 'reagent_bottle', 'prim_path': '/World/R01',
                'origin_world': [-.04, 0., 1.], 'tip_world': [-.04, 0., 1.1],
                'axis_world': [0., 0., 1.], 'size_m': [.1, .1, .2]},
        'BEAKER': {'label': 'BEAKER', 'category': 'mixing_vessel', 'prim_path': '/World/Beaker',
                   'origin_world': [.04, 0., 1.], 'tip_world': [.04, 0., 1.1],
                   'axis_world': [0., 0., 1.], 'size_m': [.2, .2, .2]},
    }}
    segmentation, geometry, inference = Mock(), Mock(), Mock()
    grasps = Mock()
    visual = LabVisualPerception(Mock(), LocalFilesystemArtifactResolver({'labutopia': tmp_path}), inference,
        segmentation=segmentation, geometry=geometry, store=store, grasps=grasps,
        provider_from_tcp=CONVENTION, truth_manifest=manifest)
    result = visual.understand(request)
    assert {item['label'] for item in result['entities']} == {'R01', 'BEAKER'}
    assert len(result['spatial_envelopes']) == 2
    assert all(item['provenance'] == [state_ref] for item in result['spatial_envelopes'])
    assert not segmentation.segment.called
    assert not geometry.recover.called
    for entity in result['entities']:
        record = visual.observations[calibration_ref][entity['entity_ref']]
        assert record['geometry_qualification'] == 'simulator_ground_truth'
        assert record['features'] is None
        evidence = json.loads(store.path(record['geometry_ref']).read_text())
        assert evidence['source_refs'][0].startswith('artifact://labutopia/simulator-truth/')
        assert evidence['process_features'] is None


def test_simulator_truth_extracts_private_mesh_candidates_without_manifest_coordinates(tmp_path):
    store = LabArtifactStore(tmp_path)
    rgb_ref = 'artifact://labutopia/rgb/truth-mesh.png'
    store.path(rgb_ref).parent.mkdir(parents=True)
    Image.new('RGB', (16, 16)).save(store.path(rgb_ref))
    depth_ref = store.write('depth', np.ones((16, 16), dtype=np.float32))
    cloud = np.zeros((16, 16, 3), dtype=np.float32)
    cloud[..., 0] = np.linspace(.03, .09, 16)[None, :]
    cloud[..., 1] = np.linspace(-.08, .08, 16)[:, None]
    cloud[..., 2] = 1.
    cloud_ref = store.write('point_cloud', cloud)
    theta = np.linspace(0, 2*np.pi, 64, endpoint=False)
    ring = np.column_stack((.04*np.cos(theta), .04*np.sin(theta), np.full(len(theta), 1.1)))
    side = np.column_stack((.04*np.cos(theta), .04*np.sin(theta), np.linspace(1., 1.1, len(theta))))
    shell = np.vstack((ring, side))
    edges = np.stack((ring, np.roll(ring, -1, axis=0)), axis=1).tolist()
    state = _truth_state(schema='labutopia-simulator-world-geometry/v1',
                         source='final_composed_usd_world_geometry')
    state['objects'][0].update({'mesh_points_world_m': shell.tolist(), 'boundary_edges_world_m': edges})
    state_ref = store.write('state', state)
    calibration_ref = store.write('calibration', {'scene_revision': 'scene', 'frame_id': 'front',
        'intrinsics': [[100., 0., 8.], [0., 100., 8.], [0., 0., 1.]],
        'camera_pose_world': {'position_m': [0, 0, 0], 'orientation_wxyz': [1, 0, 0, 0]}})
    request = {'observation_ref': 'observation://scene/front', 'scene_revision': 'scene', 'frame_id': 'front',
               'calibration_ref': calibration_ref, 'freshness_ms': 0, 'max_age_ms': 1000,
               'artifacts': [rgb_ref, depth_ref, cloud_ref, state_ref]}
    manifest = {'objects': {
        'R01': {'label': 'R01', 'category': 'reagent_bottle', 'prim_path': '/World/R01'},
        'BEAKER': {'label': 'BEAKER', 'category': 'mixing_vessel', 'prim_path': '/World/Beaker'},
    }}
    state['objects'][1].update({'mesh_points_world_m': shell.tolist(), 'boundary_edges_world_m': edges})
    state_ref = store.write('state', state)
    request['artifacts'][-1] = state_ref
    visual = LabVisualPerception(Mock(), LocalFilesystemArtifactResolver({'labutopia': tmp_path}), Mock(),
        segmentation=Mock(), geometry=Mock(), store=store, grasps=Mock(),
        provider_from_tcp=CONVENTION, truth_manifest=manifest)
    visual.understand(request)
    beaker = visual.observations[calibration_ref]['entity://simulator-truth-BEAKER']
    assert len(beaker['process_feature_candidates']) == 1
    assert beaker['process_feature_candidates'][0]['feature_kind'] == 'rim'
    assert beaker['features'] is None
    evidence = json.loads(store.path(beaker['geometry_ref']).read_text())
    assert evidence['process_features'] is None
    assert evidence['process_feature_candidates'][0]['source'] == 'final_composed_usd_mesh'


def test_simulator_truth_bounds_do_not_qualify_process_landmarks_for_preparation(tmp_path):
    store = LabArtifactStore(tmp_path)
    rgb_ref = 'artifact://labutopia/rgb/truth-process.png'
    store.path(rgb_ref).parent.mkdir(parents=True)
    Image.new('RGB', (16, 16)).save(store.path(rgb_ref))
    depth_ref = store.write('depth', np.ones((16, 16), dtype=np.float32))
    cloud = np.zeros((16, 16, 3), dtype=np.float32)
    cloud[..., 0] = np.linspace(-.1, .1, 16)[None, :]
    cloud[..., 1] = np.linspace(-.1, .1, 16)[:, None]
    cloud[..., 2] = 1.
    cloud_ref = store.write('point_cloud', cloud)
    state_ref = store.write('state', _truth_state())
    calibration_ref = store.write('calibration', {
        'scene_revision': 'scene', 'frame_id': 'front',
        'intrinsics': [[100., 0., 8.], [0., 100., 8.], [0., 0., 1.]],
        'camera_pose_world': {'position_m': [0, 0, 0], 'orientation_wxyz': [1, 0, 0, 0]},
    })
    request = {
        'observation_ref': 'observation://scene/front', 'scene_revision': 'scene',
        'frame_id': 'front', 'calibration_ref': calibration_ref, 'freshness_ms': 0,
        'max_age_ms': 1000, 'artifacts': [rgb_ref, depth_ref, cloud_ref, state_ref],
    }
    manifest = {'objects': {
        'R01': {'label': 'R01', 'category': 'reagent_bottle', 'prim_path': '/World/R01',
                'origin_world': [90., 90., 90.], 'tip_world': [91., 91., 91.],
                'axis_world': [0., 1., 0.], 'size_m': [9., 9., 9.]},
        'BEAKER': {'label': 'BEAKER', 'category': 'mixing_vessel', 'prim_path': '/World/Beaker',
                   'origin_world': [-90., -90., -90.], 'tip_world': [-91., -91., -91.],
                   'axis_world': [1., 0., 0.], 'size_m': [8., 8., 8.]},
    }}
    engine = Mock()
    visual = LabVisualPerception(
        engine, LocalFilesystemArtifactResolver({'labutopia': tmp_path}), Mock(),
        segmentation=Mock(), geometry=Mock(), store=store, grasps=Mock(),
        provider_from_tcp=CONVENTION, truth_manifest=manifest,
    )
    result = visual.understand(request)
    source = next(entity for entity in result['entities'] if entity['label'] == 'R01')
    destination = next(entity for entity in result['entities'] if entity['label'] == 'BEAKER')
    visual.grasps.candidate = Mock(return_value={
        'entity_ref': source['entity_ref'],
        'grasp_frame': {'frame_id': 'front', 'position_m': [0, 0, 1], 'orientation_xyzw': [0, 0, 0, 1]},
        'approach_direction': {'vector': [1, 0, 0]},
    })
    binding = {**request, 'entity_ref': source['entity_ref'],
               'destination_ref': destination['entity_ref'].replace('entity://', 'destination://')}

    with pytest.raises(ValueError, match='lack observed process features'):
        visual.resolve(binding, {})
    with pytest.raises(ValueError, match='current source and destination feature evidence'):
        visual.refresh_process(binding, {}, observation_model={'geometry_ref': 'artifact://geometry'},
                               phase_route={'body_from_observed': np.eye(4).tolist()})
    engine.bind_observed_entities.assert_not_called()


def _task_affordance_fixture(tmp_path, *, operation, grasp_position, source_category, source_points,
                             source_features, grasp_geometry=None, grasp_orientation=None,
                             provider_from_tcp=None, pad_span_offset_m=0.0):
    store = LabArtifactStore(tmp_path)
    identity = {
        "observation_ref": "observation://scene/front", "scene_revision": "scene",
        "frame_id": "front", "calibration_ref": "artifact://calibration/front",
    }
    source_ref, destination_ref = "entity://source", "entity://beaker"
    points_ref = store.write("object-point-cloud", np.asarray(source_points, dtype=np.float32))
    records = {
        source_ref: {**identity, "entity_ref": source_ref, "category": source_category,
                     "world_from_camera": np.eye(4).tolist(), "points_ref": points_ref},
        destination_ref: {**identity, "entity_ref": destination_ref, "category": "mixing_vessel",
                          "world_from_camera": np.eye(4).tolist(), "points_ref": points_ref},
    }
    grasp_ref = "candidate://source/grasp-1"
    if grasp_orientation is None:
        grasp_orientation = Rotation.from_matrix(np.asarray([
            [0., 1., 0.],
            [0., 0., 1.],
            [1., 0., 0.],
        ])).as_quat().tolist()
    if grasp_geometry is None:
        grasp_geometry = ({"width_m": .11, "height_m": .02, "depth_m": .04}
                          if source_category == "reagent_bottle"
                          else {"width_m": .02, "height_m": .02, "depth_m": .02})
    grasp = {"candidate_ref": grasp_ref, "entity_ref": source_ref,
             "grasp_frame": {"frame_id": "front", "position_m": grasp_position,
                             "orientation_xyzw": grasp_orientation},
             "approach_direction": {"frame_id": "front", "vector": [0., 1., 0.]},
             "grasp_geometry": grasp_geometry}
    process_candidates = {}
    selected_refs = []
    for feature_ref, entity_ref, feature in source_features:
        process_candidates[feature_ref] = (entity_ref, len(process_candidates), feature)
        selected_refs.append(feature_ref)
    rim_ref = "process-feature://beaker/rim"
    rim = {"feature_kind": "rim", "feature_role": "opening", "tip_world": [0., 0., .8],
           "axis_world": [0., 0., 1.], "rim_radius_m": .03}
    process_candidates[rim_ref] = (destination_ref, len(process_candidates), rim)
    selected_refs.append(rim_ref)
    perception = SimpleNamespace(
        store=store,
        provider_from_tcp=np.eye(4) if provider_from_tcp is None else provider_from_tcp,
        observations={identity["calibration_ref"]: records},
        grasps=SimpleNamespace(
            candidate_sets={("candidate-set://scene/source", identity["calibration_ref"]): {
                **identity, "candidate_set_ref": "candidate-set://scene/source",
                "entities": {source_ref}, "candidate_refs": {grasp_ref}}},
            captures={identity["calibration_ref"]: {grasp_ref: grasp}},
        ),
        process_feature_sets={"process-feature-set://scene/current": {
            **identity, "candidate_set_ref": "process-feature-set://scene/current",
            "entity_refs": (source_ref, destination_ref), "candidates": process_candidates,
        }},
        _records=lambda _request: records,
    )
    request = {
        "operation": operation, "entity_refs": [source_ref, destination_ref],
        "grasp_candidate_set_ref": "candidate-set://scene/source",
        "process_feature_candidate_set_ref": "process-feature-set://scene/current",
        "selected_process_feature_refs": selected_refs, **identity,
    }
    return LabGraspTaskAffordanceProvider(perception, bottle_pad_span_offset_m=pad_span_offset_m), request, grasp_ref


def test_task_affordance_provider_qualifies_bottle_body_grasp_and_revalidates(tmp_path):
    theta = np.linspace(0, 2 * np.pi, 24, endpoint=False)
    points = np.asarray([[.05 * np.cos(angle), .05 * np.sin(angle), z]
                         for z in np.linspace(.45, .95, 16) for angle in theta])
    bottle_rim = {"feature_kind": "rim", "feature_role": "pour_lip", "tip_world": [0., 0., 1.],
                  "axis_world": [0., 0., 1.], "pour_direction_world": [1., 0., 0.], "rim_radius_m": .02}
    provider, request, grasp_ref = _task_affordance_fixture(
        tmp_path, operation="pour", grasp_position=[0., 0., .6833333333], source_category="reagent_bottle",
        source_points=points, source_features=[("process-feature://bottle/rim", "entity://source", bottle_rim)],
    )
    query = provider.propose(request)
    assert query["status"] == "available"
    assert len(query["candidates"]) == 1
    assert query["candidates"][0]["grasp_candidate_ref"] == grasp_ref
    cross_capture = provider.propose({**request, "calibration_ref": "artifact://calibration/other"})
    assert cross_capture["status"] == "stale"
    assert cross_capture["error"] == "grasp/process evidence is not from the same capture"
    prep_request = {key: request[key] for key in ("process_feature_candidate_set_ref", "observation_ref",
        "scene_revision", "frame_id", "calibration_ref")}
    prep_request.update(candidate_set_ref=query["candidate_set_ref"],
                        selected_combination_ref=query["candidates"][0]["combination_ref"])
    prepared = provider.validate_selection(prep_request)
    assert prepared["status"] == "available"
    assert prepared["selected"]["grasp_candidate_ref"] == grasp_ref
    assert prepared["qualified_grasp_candidate_refs"] == [grasp_ref]

    alternative_ref = "candidate://source/grasp-2"
    provider.perception.grasps.candidate_sets[(
        request["grasp_candidate_set_ref"], request["calibration_ref"]
    )]["candidate_refs"].add(alternative_ref)
    provider.perception.grasps.captures[request["calibration_ref"]][alternative_ref] = {
        **provider.perception.grasps.captures[request["calibration_ref"]][grasp_ref],
        "candidate_ref": alternative_ref,
    }
    alternative_combination_ref = "grasp-affordance://alternative"
    provider.candidate_sets[query["candidate_set_ref"]]["combinations"][alternative_combination_ref] = {
        **query["candidates"][0],
        "combination_ref": alternative_combination_ref,
        "grasp_candidate_ref": alternative_ref,
    }
    incompatible_ref = "candidate://source/grasp-3"
    provider.perception.grasps.candidate_sets[(
        request["grasp_candidate_set_ref"], request["calibration_ref"]
    )]["candidate_refs"].add(incompatible_ref)
    provider.perception.grasps.captures[request["calibration_ref"]][incompatible_ref] = {
        **provider.perception.grasps.captures[request["calibration_ref"]][grasp_ref],
        "candidate_ref": incompatible_ref,
    }
    provider.candidate_sets[query["candidate_set_ref"]]["combinations"][
        "grasp-affordance://incompatible-process-end"
    ] = {
        **query["candidates"][0],
        "combination_ref": "grasp-affordance://incompatible-process-end",
        "grasp_candidate_ref": incompatible_ref,
        "process_feature_refs": ["process-feature://beaker/rim"],
    }
    alternative = provider.validate_selection({
        **prep_request,
        "selected_combination_ref": alternative_combination_ref,
    })
    assert alternative["status"] == "available"
    assert alternative["qualified_grasp_candidate_refs"] == [alternative_ref, grasp_ref]
    assert incompatible_ref not in alternative["qualified_grasp_candidate_refs"]
    stale = provider.validate_selection({**prep_request, "scene_revision": "new-scene"})
    assert stale["status"] == "stale"
    fabricated = provider.validate_selection({**prep_request, "selected_combination_ref": "grasp-affordance://fabricated"})
    assert fabricated["status"] == "stale"
    del provider.perception.process_feature_sets[request["process_feature_candidate_set_ref"]]
    missing_evidence = provider.validate_selection(prep_request)
    assert missing_evidence["status"] == "stale"


def test_task_affordance_provider_keeps_only_no_motion_feasible_opaque_grasps(tmp_path):
    theta = np.linspace(0, 2 * np.pi, 24, endpoint=False)
    points = np.asarray([[.05 * np.cos(angle), .05 * np.sin(angle), z]
                         for z in np.linspace(.45, .95, 16) for angle in theta])
    bottle_rim = {
        "feature_kind": "rim",
        "feature_role": "pour_lip",
        "tip_world": [0., 0., 1.],
        "axis_world": [0., 0., 1.],
        "pour_direction_world": [1., 0., 0.],
        "rim_radius_m": .02,
    }
    provider, request, grasp_ref = _task_affordance_fixture(
        tmp_path,
        operation="pour",
        grasp_position=[0., 0., .6833333333],
        source_category="reagent_bottle",
        source_points=points,
        source_features=[("process-feature://bottle/rim", "entity://source", bottle_rim)],
    )
    probes = []
    rejected_ref = "candidate://source/unreachable"
    captured = provider.perception.grasps.captures[request["calibration_ref"]]
    captured[rejected_ref] = {**captured[grasp_ref], "candidate_ref": rejected_ref}
    provider.perception.grasps.candidate_sets[(
        request["grasp_candidate_set_ref"], request["calibration_ref"]
    )]["candidate_refs"].add(rejected_ref)

    def feasible(probe):
        probes.append(probe)
        return {
            "status": "available" if probe["candidate_ref"] == grasp_ref else "unavailable",
            "candidate_ref": probe["candidate_ref"],
            **{key: probe[key] for key in (
                "observation_ref", "scene_revision", "frame_id", "calibration_ref"
            )},
            "feasibility_ref": "artifact://labutopia/grasp-approach/one.json",
            "motion_authorized": False,
            "world_change_started": False,
        }

    provider.approach_feasibility = feasible
    query = provider.propose(request)

    assert query["status"] == "available"
    assert [item["grasp_candidate_ref"] for item in query["candidates"]] == [grasp_ref]
    assert len(probes) == 2
    assert {probe["binding"]["candidate_ref"] for probe in probes} == {grasp_ref, rejected_ref}
    assert all(probe["binding"]["process_feature_refs"] == request["selected_process_feature_refs"] for probe in probes)
    assert all("entity_prim_path" not in probe["binding"] for probe in probes)
    prep_request = {
        "candidate_set_ref": query["candidate_set_ref"],
        "selected_combination_ref": query["candidates"][0]["combination_ref"],
        "process_feature_candidate_set_ref": request["process_feature_candidate_set_ref"],
        **{key: request[key] for key in (
            "observation_ref", "scene_revision", "frame_id", "calibration_ref"
        )},
    }
    assert provider.validate_selection(prep_request)["qualified_grasp_candidate_refs"] == [grasp_ref]
    receipt = provider.candidate_sets[query["candidate_set_ref"]]["feasibility"][grasp_ref]
    receipt["feasibility_ref"] = "not-an-artifact"
    assert provider.validate_selection(prep_request)["status"] == "stale"
    provider.candidate_sets[query["candidate_set_ref"]]["feasibility"].clear()
    stale = provider.validate_selection(prep_request)
    assert stale["status"] == "stale"
    assert "feasibility" in stale["error"]


def test_task_affordance_provider_fails_closed_for_unavailable_or_stale_approach_probe(tmp_path):
    theta = np.linspace(0, 2 * np.pi, 24, endpoint=False)
    points = np.asarray([[.05 * np.cos(angle), .05 * np.sin(angle), z]
                         for z in np.linspace(.45, .95, 16) for angle in theta])
    bottle_rim = {
        "feature_kind": "rim",
        "feature_role": "pour_lip",
        "tip_world": [0., 0., 1.],
        "axis_world": [0., 0., 1.],
        "pour_direction_world": [1., 0., 0.],
        "rim_radius_m": .02,
    }
    provider, request, _grasp_ref = _task_affordance_fixture(
        tmp_path,
        operation="pour",
        grasp_position=[0., 0., .6833333333],
        source_category="reagent_bottle",
        source_points=points,
        source_features=[("process-feature://bottle/rim", "entity://source", bottle_rim)],
    )
    provider.approach_feasibility = lambda probe: {
        "status": "unavailable",
        "failure_code": "grasp_approach_unavailable",
        "candidate_ref": probe["candidate_ref"],
        **{key: probe[key] for key in (
            "observation_ref", "scene_revision", "frame_id", "calibration_ref"
        )},
        "motion_authorized": False,
        "world_change_started": False,
    }
    unavailable = provider.propose(request)
    assert unavailable["status"] == "unavailable"
    assert unavailable["candidates"] == []
    assert "feasible final orientation" in unavailable["error"]

    provider.approach_feasibility = lambda probe: {
        "status": "available",
        "candidate_ref": probe["candidate_ref"],
        **{key: ("other-scene" if key == "scene_revision" else probe[key]) for key in (
            "observation_ref", "scene_revision", "frame_id", "calibration_ref"
        )},
        "feasibility_ref": "artifact://labutopia/grasp-approach/stale.json",
        "motion_authorized": False,
        "world_change_started": False,
    }
    stale = provider.propose(request)
    assert stale["status"] == "stale"
    assert stale["candidates"] == []


@pytest.mark.parametrize("mode,expected_status,reason", [
    ("exception", "unavailable", "grasp_approach_provider_error"),
    ("non_mapping", "unavailable", "invalid_grasp_approach_probe_result"),
    ("missing_receipt", "unavailable", "missing_grasp_approach_evidence"),
    ("motion", "unavailable", "invalid_grasp_approach_probe_result"),
    ("world_change", "unavailable", "invalid_grasp_approach_probe_result"),
    ("wrong_ref", "stale", "changed candidate identity"),
    ("other_capture", "stale", "not from the current capture"),
    ("stale_revision", "stale", "stale_scene_revision"),
    ("unsupported", "unavailable", "grasp_approach_probe_not_supported"),
])
def test_task_affordance_probe_failure_reasons_remain_distinct(tmp_path, mode, expected_status, reason):
    theta = np.linspace(0, 2 * np.pi, 24, endpoint=False)
    points = [[.05 * np.cos(a), .05 * np.sin(a), z]
              for z in np.linspace(.45, .95, 16) for a in theta]
    rim = {"feature_kind": "rim", "feature_role": "pour_lip", "tip_world": [0., 0., 1.],
           "axis_world": [0., 0., 1.], "pour_direction_world": [1., 0., 0.], "rim_radius_m": .02}
    provider, request, grasp_ref = _task_affordance_fixture(
        tmp_path, operation="pour", grasp_position=[0., 0., .6833333333],
        source_category="reagent_bottle", source_points=points,
        source_features=[("process-feature://bottle/rim", "entity://source", rim)],
    )

    def replacement(probe):
        if mode == "exception":
            raise RuntimeError("backend unavailable")
        if mode == "non_mapping":
            return None
        result = {key: probe[key] for key in (
            "candidate_ref", "observation_ref", "scene_revision", "frame_id", "calibration_ref"
        )}
        result.update(status="available", feasibility_ref="artifact://independent/receipt",
                      motion_authorized=False, world_change_started=False)
        if mode == "missing_receipt":
            result.pop("feasibility_ref")
        elif mode == "motion":
            result["motion_authorized"] = True
        elif mode == "world_change":
            result["world_change_started"] = True
        elif mode == "wrong_ref":
            result["candidate_ref"] = "candidate://different"
        elif mode == "other_capture":
            result["calibration_ref"] = "artifact://calibration/other"
        elif mode == "stale_revision":
            result.update(status="invalid", failure_code="stale_scene_revision")
        elif mode == "unsupported":
            result.update(status="unavailable", failure_code="grasp_approach_probe_not_supported")
        return result

    provider.approach_feasibility = replacement
    result = provider.propose(request)
    assert result["status"] == expected_status
    assert result["candidates"] == []
    assert reason in result["error"]
    if expected_status == "unavailable":
        receipt = provider.candidate_sets[result["candidate_set_ref"]]["feasibility"][grasp_ref]
        assert receipt["feasibility_ref"].startswith("artifact://")


def test_visual_grasp_approach_probe_resolves_private_target_without_widening_query_contract():
    from isaacsim_lab.visual_perception import LabVisualPerception

    visual = object.__new__(LabVisualPerception)
    calls = []
    visual.engine = SimpleNamespace(qualify_grasp_approach=lambda arguments: calls.append(arguments) or {
        "status": "available",
        "candidate_ref": arguments["candidate_ref"],
        "observation_ref": arguments["observation_ref"],
        "scene_revision": arguments["scene_revision"],
        "frame_id": arguments["frame_id"],
        "calibration_ref": arguments["calibration_ref"],
        "feasibility_ref": "artifact://labutopia/grasp-approach/one.json",
        "motion_authorized": False,
        "world_change_started": False,
    })
    target = {"entity_prim_path": "/World/private/source"}
    context = {"geometry_ref": "artifact://labutopia/geometry/source.json"}
    visual.resolve = lambda binding, request: (
        target if binding["candidate_ref"] == "candidate://source/one"
        and request["process_type"] == "pour" else None
    )
    visual.execution_context = lambda _binding: context
    binding = {
        "candidate_ref": "candidate://source/one",
        "process_feature_candidate_set_ref": "process-feature-set://scene/current",
        "process_feature_refs": ["process-feature://source/rim", "process-feature://beaker/rim"],
    }
    result = visual.qualify_grasp_approach({
        "operation": "pour",
        "binding": binding,
        "candidate_ref": binding["candidate_ref"],
        "observation_ref": "observation://scene/front",
        "scene_revision": "scene",
        "frame_id": "front",
        "calibration_ref": "artifact://calibration/front",
    })

    assert result["status"] == "available"
    assert calls[0]["manipulation_target"] is target
    assert calls[0]["observation_model"] is context
    assert "motion_authorized" not in calls[0]


def test_visual_grasp_approach_probe_persists_target_resolution_failure_without_engine_call():
    from isaacsim_lab.visual_perception import LabVisualPerception

    visual = object.__new__(LabVisualPerception)
    writes = []
    visual.store = SimpleNamespace(write=lambda kind, value: writes.append((kind, value)) or
                                   "artifact://labutopia/grasp-approach/failure.json")
    visual.engine = SimpleNamespace(
        qualify_grasp_approach=lambda _arguments: pytest.fail("engine probe must not run")
    )
    visual.resolve = lambda *_args, **_kwargs: (_ for _ in ()).throw(
        ValueError("selected process feature is stale")
    )
    request = {
        "operation": "pour",
        "binding": {
            "candidate_ref": "candidate://source/one",
            "process_feature_candidate_set_ref": "process-feature-set://scene/current",
            "process_feature_refs": ["process-feature://source/rim", "process-feature://beaker/rim"],
        },
        "candidate_ref": "candidate://source/one",
        "observation_ref": "observation://scene/front",
        "scene_revision": "scene",
        "frame_id": "front",
        "calibration_ref": "artifact://calibration/front",
    }

    result = visual.qualify_grasp_approach(request)

    assert result["status"] == "unavailable"
    assert result["failure_code"] == "grasp_approach_target_unavailable"
    assert result["feasibility_ref"].startswith("artifact://")
    assert writes[0][0] == "grasp-approach-feasibility"
    assert writes[0][1]["world_change_started"] is False


def test_task_affordance_provider_fails_closed_for_opening_grasp_and_ambiguous_rod_end(tmp_path):
    theta = np.linspace(0, 2 * np.pi, 24, endpoint=False)
    bottle_points = np.asarray([[.05 * np.cos(angle), .05 * np.sin(angle), z]
                                for z in np.linspace(.45, .95, 16) for angle in theta])
    rim = {"feature_kind": "rim", "feature_role": "opening", "tip_world": [0., 0., 1.],
           "axis_world": [0., 0., 1.], "rim_radius_m": .02}
    provider, request, _ = _task_affordance_fixture(
        tmp_path / "bottle", operation="pour", grasp_position=[0., 0., .99],
        source_category="reagent_bottle", source_points=bottle_points,
        source_features=[("process-feature://bottle/rim", "entity://source", rim)],
    )
    assert provider.propose(request)["status"] == "unavailable"

    rod = np.asarray([[x, y, z] for x in np.linspace(0., .3, 80)
                      for y in (-.001, .001) for z in (-.001, .001)])
    endpoints = [
        ("process-feature://rod/a", "entity://source", {"feature_kind": "rod_endpoint_pair",
         "feature_role": "endpoint_a", "origin_world": [0., 0., 0.], "tip_world": [.3, 0., 0.]}),
        ("process-feature://rod/b", "entity://source", {"feature_kind": "rod_endpoint_pair",
         "feature_role": "endpoint_b", "origin_world": [.3, 0., 0.], "tip_world": [0., 0., 0.]}),
    ]
    rod_provider, rod_request, _ = _task_affordance_fixture(
        tmp_path / "rod", operation="stir", grasp_position=[.15, 0., 0.],
        source_category="stir_tool", source_points=rod, source_features=endpoints,
    )
    assert rod_provider.propose(rod_request)["status"] == "ambiguous"


def test_task_affordance_provider_rejects_bottle_grasp_near_support_end(tmp_path):
    theta = np.linspace(0, 2 * np.pi, 24, endpoint=False)
    bottle_points = np.asarray([[.05 * np.cos(angle), .05 * np.sin(angle), z]
                                for z in np.linspace(.45, .55, 16) for angle in theta])
    rim = {"feature_kind": "rim", "feature_role": "pour_lip", "tip_world": [0., 0., .6],
           "axis_world": [0., 0., 1.], "pour_direction_world": [1., 0., 0.], "rim_radius_m": .01}
    provider, request, _ = _task_affordance_fixture(
        tmp_path, operation="pour", grasp_position=[.05, 0., .49], source_category="reagent_bottle",
        source_points=bottle_points,
        source_features=[("process-feature://bottle/rim", "entity://source", rim)],
        grasp_geometry={"width_m": .04, "height_m": .02, "depth_m": .08},
    )

    result = provider.propose(request)

    assert result["status"] == "unavailable"
    assert "too close to the support end" in result["error"]


def test_task_affordance_provider_records_gate_funnel_statistics(tmp_path):
    theta = np.linspace(0, 2 * np.pi, 24, endpoint=False)
    bottle_points = np.asarray([[.05 * np.cos(angle), .05 * np.sin(angle), z]
                                for z in np.linspace(.45, .55, 16) for angle in theta])
    rim = {"feature_kind": "rim", "feature_role": "pour_lip", "tip_world": [0., 0., .6],
           "axis_world": [0., 0., 1.], "pour_direction_world": [1., 0., 0.], "rim_radius_m": .01}
    provider, request, _ = _task_affordance_fixture(
        tmp_path, operation="pour", grasp_position=[.05, 0., .49], source_category="reagent_bottle",
        source_points=bottle_points,
        source_features=[("process-feature://bottle/rim", "entity://source", rim)],
        grasp_geometry={"width_m": .04, "height_m": .02, "depth_m": .08},
    )

    result = provider.propose(request)

    assert result["status"] == "unavailable"
    candidate_set = provider.candidate_sets[result["candidate_set_ref"]]
    funnel_ref = candidate_set["funnel_ref"]
    assert funnel_ref.startswith("artifact://labutopia/grasp-affordance-funnel/")
    funnel = json.loads(provider.perception.store.path(funnel_ref).read_bytes())
    assert funnel["evaluated"] == 1
    assert funnel["geometry_qualified"] == 0
    assert funnel["qualified"] == 0
    assert funnel["gate_rejects"] == {"bottle grasp is too close to the support end": 1}
    assert funnel["probe_rejects"] == {}


def _bottle_opening_gate_cloud():
    theta = np.linspace(0, 2 * np.pi, 24, endpoint=False)
    points = np.asarray([[.05 * np.cos(angle), .05 * np.sin(angle), z]
                         for z in np.linspace(.50, .80, 31) for angle in theta])
    # Extent 0.3 and rim radius 0.015 make the opening clearance exactly
    # max(2 x 0.015, 0.08 x 0.3) = 0.03 below the rim tip at z = 0.8.
    rim = {"feature_kind": "rim", "feature_role": "pour_lip", "tip_world": [0., 0., .8],
           "axis_world": [0., 0., 1.], "pour_direction_world": [1., 0., 0.], "rim_radius_m": .015}
    return points, rim


# The deployed calibration and the oracle provider column convention: the
# provider z axis spans the vessel axis and the TCP approach rides the first
# column after the provider_from_tcp permutation.
_PRODUCTION_PROVIDER_FROM_TCP = np.array(
    [[0, 0, 1, 0], [0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 0, 1]], dtype=float)
_SPAN_ALONG_Z_ORIENTATION = Rotation.from_matrix(np.array(
    [[0., -1., 0.], [1., 0., 0.], [0., 0., 1.]])).as_quat().tolist()


def test_task_affordance_opening_gate_anchors_at_pre_offset_band_point(tmp_path):
    """run20 regression: the on-axis placement raised the TCP above the pad band.

    The opening-clearance gate must judge the commanded contact band, not the
    raised TCP position: with the pad-span offset configured, a candidate whose
    band clears the rim while the raised TCP sits inside the old clearance
    window is legal and must qualify.
    """
    points, rim = _bottle_opening_gate_cloud()
    provider, request, grasp_ref = _task_affordance_fixture(
        tmp_path, operation="pour", grasp_position=[0., 0., .781], source_category="reagent_bottle",
        source_points=points, source_features=[("process-feature://bottle/rim", "entity://source", rim)],
        grasp_orientation=_SPAN_ALONG_Z_ORIENTATION,
        provider_from_tcp=_PRODUCTION_PROVIDER_FROM_TCP, pad_span_offset_m=0.014,
    )
    # The band 0.033 below the rim clears the 0.03 clearance; the raised TCP
    # position 0.019 below the rim does not.

    result = provider.propose(request)

    assert result["status"] == "available"
    assert [item["grasp_candidate_ref"] for item in result["candidates"]] == [grasp_ref]
    assert "error" not in result


def test_task_affordance_opening_gate_still_rejects_band_inside_clearance(tmp_path):
    points, rim = _bottle_opening_gate_cloud()
    provider, request, grasp_ref = _task_affordance_fixture(
        tmp_path, operation="pour", grasp_position=[0., 0., .794], source_category="reagent_bottle",
        source_points=points, source_features=[("process-feature://bottle/rim", "entity://source", rim)],
        grasp_orientation=_SPAN_ALONG_Z_ORIENTATION,
        provider_from_tcp=_PRODUCTION_PROVIDER_FROM_TCP, pad_span_offset_m=0.014,
    )
    # The band 0.02 below the rim sits inside the 0.03 clearance.

    result = provider.propose(request)

    assert result["status"] == "unavailable"
    assert "bottle grasp is too close to the opening" in result["error"]


def test_task_affordance_zero_pad_span_offset_keeps_tcp_anchor(tmp_path):
    points, rim = _bottle_opening_gate_cloud()
    provider, request, grasp_ref = _task_affordance_fixture(
        tmp_path, operation="pour", grasp_position=[0., 0., .6], source_category="reagent_bottle",
        source_points=points, source_features=[("process-feature://bottle/rim", "entity://source", rim)],
        grasp_orientation=_SPAN_ALONG_Z_ORIENTATION,
        provider_from_tcp=_PRODUCTION_PROVIDER_FROM_TCP,
    )
    # Without a pad-span offset the gate keeps anchoring at the TCP position:
    # 0.019 below the rim stays rejected exactly as before the offset landed.
    raised_ref = "candidate://source/raised-without-offset"
    captured = provider.perception.grasps.captures[request["calibration_ref"]]
    captured[raised_ref] = {**captured[grasp_ref], "candidate_ref": raised_ref,
                            "grasp_frame": {**captured[grasp_ref]["grasp_frame"],
                                            "position_m": [0., 0., .781]}}
    provider.perception.grasps.candidate_sets[(
        request["grasp_candidate_set_ref"], request["calibration_ref"]
    )]["candidate_refs"].add(raised_ref)

    result = provider.propose(request)

    assert result["status"] == "available"
    assert [item["grasp_candidate_ref"] for item in result["candidates"]] == [grasp_ref]
    funnel_ref = provider.candidate_sets[result["candidate_set_ref"]]["funnel_ref"]
    funnel = json.loads(provider.perception.store.path(funnel_ref).read_bytes())
    assert funnel["gate_rejects"] == {"bottle grasp is too close to the opening": 1}


def test_task_affordance_opening_gate_verdicts_are_pad_span_offset_invariant(tmp_path):
    """run19->run20 regression: the pad-span offset must cancel itself in the gates.

    The oracle raises the TCP by pad_span_offset_m above the commanded band, so
    anchoring the clearance gates on the raised position made the verdicts
    depend on the calibrated offset. With the band anchor the same cloud and
    depth fractions must produce identical verdicts for every offset.
    """
    points, rim = _bottle_opening_gate_cloud()
    fractions = (0.05, 0.09, 0.11, 0.15, 0.3, 0.5)
    extent, tip_z = .3, .8
    verdicts = {}
    for offset in (0.00787, 0.0139, 0.02):
        provider, request, _ = _task_affordance_fixture(
            tmp_path / f"offset-{offset}", operation="pour",
            grasp_position=[0., 0., tip_z - extent * fractions[0] + offset],
            source_category="reagent_bottle", source_points=points,
            source_features=[("process-feature://bottle/rim", "entity://source", rim)],
            grasp_orientation=_SPAN_ALONG_Z_ORIENTATION,
            provider_from_tcp=_PRODUCTION_PROVIDER_FROM_TCP, pad_span_offset_m=offset,
        )
        captured = provider.perception.grasps.captures[request["calibration_ref"]]
        candidate_set = provider.perception.grasps.candidate_sets[(
            request["grasp_candidate_set_ref"], request["calibration_ref"])]
        for index, fraction in enumerate(fractions):
            if index == 0:
                continue
            ref = f"candidate://source/d-{index}"
            captured[ref] = {**captured["candidate://source/grasp-1"], "candidate_ref": ref,
                             "grasp_frame": {**captured["candidate://source/grasp-1"]["grasp_frame"],
                                             "position_m": [0., 0., tip_z - extent * fraction + offset]}}
            candidate_set["candidate_refs"].add(ref)
        result = provider.propose(request)
        assert result["status"] == "available"
        funnel_ref = provider.candidate_sets[result["candidate_set_ref"]]["funnel_ref"]
        funnel = json.loads(provider.perception.store.path(funnel_ref).read_bytes())
        verdicts[offset] = (sorted(item["grasp_candidate_ref"] for item in result["candidates"]),
                            funnel["evaluated"], funnel["gate_rejects"], funnel["probe_rejects"])
    assert verdicts[0.00787] == verdicts[0.0139] == verdicts[0.02]
    qualified, evaluated, gate_rejects, probe_rejects = verdicts[0.0139]
    # Fractions 0.05/0.09 keep their bands inside the 0.03 clearance for every
    # offset; 0.11/0.15/0.3/0.5 qualify for every offset and no other gate flips.
    assert evaluated == 6
    assert gate_rejects == {"bottle grasp is too close to the opening": 2}
    assert probe_rejects == {}
    assert qualified == [f"candidate://source/d-{index}" for index in (2, 3, 4, 5)]


@pytest.mark.parametrize("value", [0, .5, float("nan"), "invalid"])
def test_task_affordance_provider_rejects_invalid_bottle_support_clearance(value):
    with pytest.raises((TypeError, ValueError), match="task-affordance|support-clearance"):
        LabGraspTaskAffordanceProvider(Mock(), bottle_support_clearance_ratio=value)


@pytest.mark.parametrize("field,value", [
    ("bottle_max_closing_axis_dot", 0.),
    ("bottle_max_closing_axis_dot", 1.),
    ("bottle_min_finger_axis_dot", float("nan")),
    ("bottle_contact_center_ratio", .5),
])
def test_task_affordance_provider_rejects_invalid_bottle_stability_threshold(field, value):
    with pytest.raises(ValueError, match="task-affordance|bottle"):
        LabGraspTaskAffordanceProvider(Mock(), **{field: value})


def test_task_affordance_provider_rejects_off_center_bottle_sidewall_grasp(tmp_path):
    theta = np.linspace(0, 2 * np.pi, 48, endpoint=False)
    points = np.asarray([[.05 * np.cos(angle), .05 * np.sin(angle), z]
                         for z in np.linspace(.45, .95, 31) for angle in theta])
    rim = {"feature_kind": "rim", "feature_role": "pour_lip", "tip_world": [0., 0., 1.],
           "axis_world": [0., 0., 1.], "pour_direction_world": [1., 0., 0.], "rim_radius_m": .02}
    provider, request, _ = _task_affordance_fixture(
        tmp_path, operation="pour", grasp_position=[.025, 0., .7], source_category="reagent_bottle",
        source_points=points,
        source_features=[("process-feature://bottle/rim", "entity://source", rim)],
    )

    result = provider.propose(request)

    assert result["status"] == "unavailable"
    assert "asymmetric finger clearance" in result["error"]


def test_task_affordance_provider_rejects_bottle_axis_closing_grasp(tmp_path):
    theta = np.linspace(0, 2 * np.pi, 48, endpoint=False)
    points = np.asarray([[.05 * np.cos(angle), .05 * np.sin(angle), z]
                         for z in np.linspace(.45, .95, 31) for angle in theta])
    rim = {"feature_kind": "rim", "feature_role": "pour_lip", "tip_world": [0., 0., 1.],
           "axis_world": [0., 0., 1.], "pour_direction_world": [1., 0., 0.], "rim_radius_m": .02}
    closing_along_axis = Rotation.from_matrix(np.asarray([
        [-1., 0., 0.],
        [0., 0., 1.],
        [0., 1., 0.],
    ])).as_quat().tolist()
    provider, request, _ = _task_affordance_fixture(
        tmp_path, operation="pour", grasp_position=[0., 0., .7], source_category="reagent_bottle",
        source_points=points,
        source_features=[("process-feature://bottle/rim", "entity://source", rim)],
        grasp_orientation=closing_along_axis,
    )

    result = provider.propose(request)

    assert result["status"] == "unavailable"
    assert "closes along the bottle axis" in result["error"]


def test_task_affordance_provider_orders_equally_stable_opaque_grasps_deterministically(tmp_path):
    theta = np.linspace(0, 2 * np.pi, 48, endpoint=False)
    points = np.asarray([[.05 * np.cos(angle), .05 * np.sin(angle), z]
                         for z in np.linspace(.45, .95, 31) for angle in theta])
    rim = {"feature_kind": "rim", "feature_role": "pour_lip", "tip_world": [0., 0., 1.],
           "axis_world": [0., 0., 1.], "pour_direction_world": [1., 0., 0.], "rim_radius_m": .02}
    provider, request, grasp_ref = _task_affordance_fixture(
        tmp_path, operation="pour", grasp_position=[0., 0., .7], source_category="reagent_bottle",
        source_points=points,
        source_features=[("process-feature://bottle/rim", "entity://source", rim)],
    )
    preferred_ref = "candidate://source/grasp-0"
    captured = provider.perception.grasps.captures[request["calibration_ref"]]
    captured[preferred_ref] = {**captured[grasp_ref], "candidate_ref": preferred_ref}
    provider.perception.grasps.candidate_sets[(
        request["grasp_candidate_set_ref"], request["calibration_ref"]
    )]["candidate_refs"].add(preferred_ref)

    result = provider.propose(request)

    assert [item["grasp_candidate_ref"] for item in result["candidates"]] == [preferred_ref, grasp_ref]


def test_task_affordance_ranks_equal_radius_band_above_tapered_band_with_better_centering(tmp_path):
    theta = np.linspace(0, 2 * np.pi, 24, endpoint=False)
    cylinder = [[.05 * np.cos(angle), .05 * np.sin(angle), z]
                for z in np.linspace(.45, .56, 12) for angle in theta]
    cone = [[(.05 - .125 * (z - .6)) * np.cos(angle), (.05 - .125 * (z - .6)) * np.sin(angle), z]
            for z in np.linspace(.64, .80, 17) for angle in theta]
    rim = {"feature_kind": "rim", "feature_role": "pour_lip", "tip_world": [0., 0., 1.],
           "axis_world": [0., 0., 1.], "pour_direction_world": [1., 0., 0.], "rim_radius_m": .02}
    provider, request, cylinder_ref = _task_affordance_fixture(
        tmp_path, operation="pour", grasp_position=[.004, 0., .505], source_category="reagent_bottle",
        source_points=np.asarray(cylinder + cone),
        source_features=[("process-feature://bottle/rim", "entity://source", rim)],
    )
    cone_ref = "candidate://source/cone-band-grasp"
    captured = provider.perception.grasps.captures[request["calibration_ref"]]
    captured[cone_ref] = {
        **captured[cylinder_ref], "candidate_ref": cone_ref,
        "grasp_frame": {**captured[cylinder_ref]["grasp_frame"], "position_m": [0., 0., .72]},
    }
    provider.perception.grasps.candidate_sets[(
        request["grasp_candidate_set_ref"], request["calibration_ref"]
    )]["candidate_refs"].add(cone_ref)

    result = provider.propose(request)

    # The cone-band grasp is better centered, but its local radius slope must rank it after
    # the equal-radius band grasp at the same approach fit.
    assert result["status"] == "available"
    assert [item["grasp_candidate_ref"] for item in result["candidates"]] == [cylinder_ref, cone_ref]


def test_task_affordance_taper_tie_keeps_centering_as_secondary_order_key(tmp_path):
    theta = np.linspace(0, 2 * np.pi, 24, endpoint=False)
    points = np.asarray([[.05 * np.cos(angle), .05 * np.sin(angle), z]
                         for z in np.linspace(.45, .95, 51) for angle in theta])
    rim = {"feature_kind": "rim", "feature_role": "pour_lip", "tip_world": [0., 0., 1.],
           "axis_world": [0., 0., 1.], "pour_direction_world": [1., 0., 0.], "rim_radius_m": .02}
    provider, request, centered_ref = _task_affordance_fixture(
        tmp_path, operation="pour", grasp_position=[0., 0., .70], source_category="reagent_bottle",
        source_points=points,
        source_features=[("process-feature://bottle/rim", "entity://source", rim)],
    )
    off_center_ref = "candidate://source/off-center-grasp"
    captured = provider.perception.grasps.captures[request["calibration_ref"]]
    captured[off_center_ref] = {
        **captured[centered_ref], "candidate_ref": off_center_ref,
        "grasp_frame": {**captured[centered_ref]["grasp_frame"], "position_m": [.004, 0., .70]},
    }
    provider.perception.grasps.candidate_sets[(
        request["grasp_candidate_set_ref"], request["calibration_ref"]
    )]["candidate_refs"].add(off_center_ref)

    result = provider.propose(request)

    # Both grasps sit on the same equal-radius band, so the order must degrade to the
    # previous secondary key (centering quality).
    assert result["status"] == "available"
    assert [item["grasp_candidate_ref"] for item in result["candidates"]] == [centered_ref, off_center_ref]


def test_task_affordance_keeps_candidate_with_insufficient_taper_neighborhood_ranked_last(tmp_path):
    theta = np.linspace(0, 2 * np.pi, 24, endpoint=False)
    dense = [[.05 * np.cos(angle), .05 * np.sin(angle), z]
             for z in np.linspace(.45, .56, 12) for angle in theta]
    sparse = [[.05 * np.cos(angle), .05 * np.sin(angle), z] for z in (.689, .711) for angle in theta]
    rim = {"feature_kind": "rim", "feature_role": "pour_lip", "tip_world": [0., 0., 1.],
           "axis_world": [0., 0., 1.], "pour_direction_world": [1., 0., 0.], "rim_radius_m": .02}
    provider, request, dense_ref = _task_affordance_fixture(
        tmp_path, operation="pour", grasp_position=[0., 0., .53], source_category="reagent_bottle",
        source_points=np.asarray(dense + sparse),
        source_features=[("process-feature://bottle/rim", "entity://source", rim)],
    )
    sparse_ref = "candidate://source/sparse-neighborhood-grasp"
    captured = provider.perception.grasps.captures[request["calibration_ref"]]
    captured[sparse_ref] = {
        **captured[dense_ref], "candidate_ref": sparse_ref,
        "grasp_frame": {**captured[dense_ref]["grasp_frame"], "position_m": [0., 0., .70]},
    }
    provider.perception.grasps.candidate_sets[(
        request["grasp_candidate_set_ref"], request["calibration_ref"]
    )]["candidate_refs"].add(sparse_ref)

    result = provider.propose(request)

    # No observed point lies within +-10 mm of the sparse grasp along the bottle axis; it
    # must stay qualified (worst taper evidence) instead of being rejected or dropped.
    assert result["status"] == "available"
    assert [item["grasp_candidate_ref"] for item in result["candidates"]] == [dense_ref, sparse_ref]


def test_task_affordance_selects_rod_endpoint_opposite_the_shaft_grasp(tmp_path):
    rod = np.asarray([[x, y, z] for x in np.linspace(0., .3, 80)
                      for y in (-.001, .001) for z in (-.001, .001)])
    endpoints = [
        ("process-feature://rod/a", "entity://source", {"feature_kind": "rod_endpoint_pair",
         "feature_role": "endpoint_a", "origin_world": [0., 0., 0.], "tip_world": [.3, 0., 0.], "axis_world": [1., 0., 0.]}),
        ("process-feature://rod/b", "entity://source", {"feature_kind": "rod_endpoint_pair",
         "feature_role": "endpoint_b", "origin_world": [.3, 0., 0.], "tip_world": [0., 0., 0.], "axis_world": [-1., 0., 0.]}),
    ]
    provider, request, _ = _task_affordance_fixture(
        tmp_path, operation="stir", grasp_position=[.09, 0., 0.], source_category="stir_tool",
        source_points=rod, source_features=endpoints,
    )
    result = provider.propose(request)
    assert result["status"] == "available"
    assert result["candidates"][0]["process_feature_refs"] == [
        "process-feature://rod/a", "process-feature://beaker/rim",
    ]
    selected_ref = result["candidates"][0]["process_feature_refs"][0]
    selected = next(feature for ref, _entity, feature in endpoints if ref == selected_ref)
    tip, origin = np.asarray(selected["tip_world"]), np.asarray(selected["origin_world"])
    assert np.linalg.norm(tip - [.09, 0., 0.]) > np.linalg.norm(origin - [.09, 0., 0.])
    assert selected["axis_world"] == pytest.approx((tip - origin) / np.linalg.norm(tip - origin))


def _rod_working_end_execution_fixture(tmp_path):
    rod = np.asarray([[x, y, z] for x in np.linspace(0., .3, 80)
                      for y in (-.001, .001) for z in (-.001, .001)])
    endpoints = [
        ("process-feature://rod/a", "entity://source", {"feature_kind": "rod_endpoint_pair",
         "feature_role": "endpoint_a", "origin_world": [0., 0., 0.], "tip_world": [.3, 0., 0.],
         "axis_world": [1., 0., 0.], "size_m": [.3, .002, .002]}),
        ("process-feature://rod/b", "entity://source", {"feature_kind": "rod_endpoint_pair",
         "feature_role": "endpoint_b", "origin_world": [.3, 0., 0.], "tip_world": [0., 0., 0.],
         "axis_world": [-1., 0., 0.], "size_m": [.3, .002, .002]}),
    ]
    provider, request, grasp_ref = _task_affordance_fixture(
        tmp_path, operation="stir", grasp_position=[.09, 0., 0.], source_category="stir_tool",
        source_points=rod, source_features=endpoints,
    )
    visual = object.__new__(LabVisualPerception)
    visual.__dict__.update({key: value for key, value in vars(provider.perception).items()
                            if key != "_records"})
    grasps = object.__new__(RecordedGraspProvider)
    grasps.__dict__.update(vars(visual.grasps))
    visual.grasps = grasps
    identity = {key: request[key] for key in ("observation_ref", "scene_revision", "frame_id", "calibration_ref")}
    visual.captures = {request["calibration_ref"]: (identity, {})}
    visual.identities, visual.capabilities = {}, {}
    for record in visual.observations[request["calibration_ref"]].values():
        record.update(geometry_qualification="validated_observation", geometry_ref="artifact://labutopia/geometry/rod")
    candidates = visual.process_feature_sets[request["process_feature_candidate_set_ref"]]["candidates"]
    candidates["process-feature://beaker/rim"][2].update(origin_world=[0., 0., .7], size_m=[.06, .06, .1])
    calls = []

    def bind_entities(arguments):
        return {"status": "available", "records": [
            {"entity_ref": claim["entity_ref"], "prim_path": "/World/" + claim["entity_ref"].removeprefix("entity://"),
             "captured_body_pose": np.eye(4).tolist()} for claim in arguments["claims"]], "capabilities": {}}

    def probe(arguments):
        calls.append(arguments)
        return {"status": "available", "candidate_ref": arguments["candidate_ref"], **identity,
                "feasibility_ref": "artifact://labutopia/grasp-approach/working-end.json",
                "motion_authorized": False, "world_change_started": False}

    visual.engine = SimpleNamespace(bind_observed_entities=bind_entities, qualify_grasp_approach=probe)
    provider.perception = visual
    provider.approach_feasibility = visual.qualify_grasp_approach
    return provider, request, grasp_ref, calls


def test_stir_affordance_selected_far_tip_reaches_native_probe_with_public_two_end_contract(tmp_path):
    from pick_place_workflow.process_features import ProcessFeaturePreparationEndpoint

    provider, request, _grasp_ref, calls = _rod_working_end_execution_fixture(tmp_path)
    public_request = {key: value for key, value in request.items()
                      if key not in {"grasp_candidate_set_ref", "process_feature_candidate_set_ref", "selected_process_feature_refs"}}
    public_request.update(candidate_set_ref=request["process_feature_candidate_set_ref"],
                          selected_feature_refs=request["selected_process_feature_refs"], freshness_ms=0, max_age_ms=1000)
    endpoint = ProcessFeaturePreparationEndpoint(provider.perception)
    assert endpoint.invoke(public_request)["status"] == "available"
    assert endpoint.invoke({**public_request, "selected_feature_refs": [
        "process-feature://rod/a", "process-feature://beaker/rim"]})["status"] == "ambiguous"

    result = provider.propose(request)

    assert result["status"] == "available"
    assert result["candidates"][0]["process_feature_refs"] == ["process-feature://rod/a", "process-feature://beaker/rim"]
    assert len(calls) == 1
    target = calls[0]["manipulation_target"]
    origin = np.asarray(target["object_pose"]["position_m"])
    tip = origin + target["tool_frame"]["tip_offset_m"]
    assert origin == pytest.approx([.15, 0., 0.])
    assert tip == pytest.approx([.3, 0., 0.])
    assert target["tool_frame"]["tip_axis_local"] == pytest.approx([1., 0., 0.])
    assert np.linalg.norm(tip - target["grasp_frame"]["position_m"]) == pytest.approx(.21)
    assert calls[0]["observation_model"]["geometry_ref"] == "artifact://labutopia/geometry/rod"


@pytest.mark.parametrize("reverse", [False, True])
@pytest.mark.parametrize("failure", [None, "stale", "ambiguous", "missing"])
def test_held_stir_refresh_matches_acquired_end_after_rotation(tmp_path, reverse, failure):
    provider, request, _, calls = _rod_working_end_execution_fixture(tmp_path)
    assert provider.propose(request)["status"] == "available"
    target = calls[0]["manipulation_target"]
    visual = provider.perception
    model_pose = np.eye(4)
    model_pose[:3, :3] = Rotation.from_euler("z", 130., degrees=True).as_matrix()
    model_pose[:3, 3] = [.6, -.3, 1.]
    arguments = {**request, "process_type": "stir", "entity_ref": "entity://source",
                 "destination_ref": "destination://beaker",
                 "process_feature_refs": list(request["selected_process_feature_refs"])}
    if reverse:
        arguments["process_feature_refs"].reverse()
    capture = visual.process_feature_sets[request["process_feature_candidate_set_ref"]]
    for ref, local_x in [("process-feature://rod/a", -.15), ("process-feature://rod/b", .15)]:
        # Fresh role names have swapped following the rotation.
        current = capture["candidates"][ref][2]
        if failure == "ambiguous":
            local_x = .15
        if failure == "missing":
            local_x = -.15
        axis = model_pose[:3, 0] * np.sign(local_x)
        current["tip_world"] = (model_pose[:3, 3] + model_pose[:3, 0] * local_x).tolist()
        current["axis_world"] = axis.tolist()
    if failure == "stale":
        capture["scene_revision"] = "old"
    visual._bind_execution = Mock(return_value={
        "entity://source": {"prim_path": target["entity_prim_path"], "captured_body_pose": model_pose},
        "entity://beaker": {"prim_path": target["destination_prim_path"]},
    })
    kwargs = dict(observation_model=calls[0]["observation_model"], phase_route={"body_from_observed": np.eye(4)})
    if failure:
        expected = "current process-feature Query" if failure == "stale" else "uniquely match"
        with pytest.raises(ValueError, match=expected):
            visual.refresh_process(arguments, target, **kwargs)
    else:
        refreshed = visual.refresh_process(arguments, target, **kwargs)
        assert refreshed["tool_frame"]["tip_offset_m"] == pytest.approx([.15, 0., 0.])
        assert refreshed["tool_frame"]["tip_axis_local"] == pytest.approx([1., 0., 0.])
        assert refreshed["process_frame"]["origin_m"] == [0., 0., .8]


@pytest.mark.parametrize("mismatch", ("capture", "unknown_ref", "role"))
def test_stir_internal_working_end_validation_preserves_lineage_and_roles(tmp_path, mismatch):
    provider, request, grasp_ref, calls = _rod_working_end_execution_fixture(tmp_path)
    binding = {**{key: request[key] for key in ("observation_ref", "scene_revision", "frame_id", "calibration_ref")},
               "entity_ref": "entity://source", "destination_ref": "destination://beaker",
               "candidate_ref": grasp_ref, "grasp_candidate": provider.perception.grasps.captures[request["calibration_ref"]][grasp_ref],
               "process_feature_candidate_set_ref": request["process_feature_candidate_set_ref"],
               "process_feature_refs": ["process-feature://rod/a", "process-feature://beaker/rim"]}
    if mismatch == "capture":
        binding["calibration_ref"] = "artifact://calibration/other"
    elif mismatch == "unknown_ref":
        binding["process_feature_refs"][0] = "process-feature://rod/unknown"
    else:
        provider.perception.process_feature_sets[request["process_feature_candidate_set_ref"]]["candidates"]["process-feature://rod/a"][2]["feature_role"] = "unknown"
    result = provider.perception.qualify_grasp_approach({
        "operation": "stir", "binding": binding, "candidate_ref": grasp_ref,
        **{key: binding[key] for key in ("observation_ref", "scene_revision", "frame_id", "calibration_ref")}})
    assert result["status"] == "unavailable"
    assert result["failure_code"] == "grasp_approach_target_unavailable"
    assert calls == []


def test_simulator_truth_snapshot_passes_public_understanding_endpoint(tmp_path):
    store = LabArtifactStore(tmp_path)
    rgb_ref = 'artifact://labutopia/rgb/truth-endpoint.png'
    store.path(rgb_ref).parent.mkdir(parents=True)
    Image.new('RGB', (16, 16)).save(store.path(rgb_ref))
    depth_ref = store.write('depth', np.ones((16, 16), dtype=np.float32))
    cloud = np.zeros((16, 16, 3), dtype=np.float32)
    cloud[..., 2] = 1.0
    cloud[..., 0] = np.linspace(-.1, .1, 16)[None, :]
    cloud[..., 1] = np.linspace(-.1, .1, 16)[:, None]
    cloud_ref = store.write('point_cloud', cloud)
    state_ref = store.write('state', _truth_state())
    calibration_ref = store.write('calibration', {
        'scene_revision': 'scene', 'frame_id': 'front',
        'intrinsics': [[100., 0., 8.], [0., 100., 8.], [0., 0., 1.]],
        'camera_pose_world': {'position_m': [0, 0, 0], 'orientation_wxyz': [1, 0, 0, 0]},
    })
    request = {
        'observation_ref': 'observation://scene/front', 'scene_revision': 'scene',
        'frame_id': 'front', 'calibration_ref': calibration_ref, 'freshness_ms': 0,
        'max_age_ms': 1000, 'artifacts': [rgb_ref, depth_ref, cloud_ref, state_ref],
    }
    manifest = {'objects': {
        'R01': {'label': 'R01', 'category': 'reagent_bottle', 'prim_path': '/World/R01',
                'origin_world': [-.04, 0., 1.], 'tip_world': [-.04, 0., 1.1],
                'axis_world': [0., 0., 1.], 'size_m': [.1, .1, .2]},
        'BEAKER': {'label': 'BEAKER', 'category': 'mixing_vessel', 'prim_path': '/World/Beaker',
                   'origin_world': [.04, 0., 1.], 'tip_world': [.04, 0., 1.1],
                   'axis_world': [0., 0., 1.], 'size_m': [.2, .2, .2],
        },
    }}
    visual = LabVisualPerception(
        Mock(), LocalFilesystemArtifactResolver({'labutopia': tmp_path}), Mock(),
        segmentation=Mock(), geometry=Mock(), store=store, grasps=Mock(),
        provider_from_tcp=CONVENTION, truth_manifest=manifest,
    )

    response = SceneUnderstandingEndpoint(visual).invoke(request)

    assert response['status'] == 'available', json.dumps(response, ensure_ascii=False)
    assert {entity['label'] for entity in response['entities']} == {'R01', 'BEAKER'}
    assert all(entity['provenance'] == [depth_ref, cloud_ref] for entity in response['entities'])
    assert len(response['spatial_envelopes']) == 2
    assert all(envelope['provenance'] == [state_ref] for envelope in response['spatial_envelopes'])
    point_clouds = [item for item in response['derived_artifacts'] if item['kind'] == 'object_point_cloud']
    assert len(point_clouds) == 2
    for artifact in point_clouds:
        assert set(artifact['descriptor']) == {
            'width_px', 'height_px', 'bbox_xyxy_px', 'foreground_pixels', 'point_count',
            'unit', 'min_xyz_m', 'max_xyz_m', 'confidence',
        }
        assert artifact['provenance'] == [depth_ref, cloud_ref]

    partial_state = _truth_state()
    partial_state['objects'] = [item for item in partial_state['objects'] if item['label'] != 'R01']
    partial_state_ref = store.write('state', partial_state)
    partial_calibration_ref = store.write('calibration', {
        'scene_revision': 'scene', 'frame_id': 'front-partial',
        'intrinsics': [[100., 0., 8.], [0., 100., 8.], [0., 0., 1.]],
        'camera_pose_world': {'position_m': [0, 0, 0], 'orientation_wxyz': [1, 0, 0, 0]},
    })
    partial_request = {**request, 'frame_id': 'front-partial',
                       'observation_ref': 'observation://scene/front-partial',
                       'calibration_ref': partial_calibration_ref,
                       'artifacts': [rgb_ref, depth_ref, cloud_ref, partial_state_ref]}
    partial_response = SceneUnderstandingEndpoint(visual).invoke(partial_request)
    assert partial_response['status'] == 'available', json.dumps(partial_response, ensure_ascii=False)
    assert {entity['label'] for entity in partial_response['entities']} == {'R01', 'BEAKER'}
    assert [envelope['entity_ref'] for envelope in partial_response['spatial_envelopes']] == [
        'entity://simulator-truth-BEAKER'
    ]
    assert partial_response['ambiguities'][0]['code'] == 'simulator_truth_geometry_unavailable'
    assert partial_response['ambiguities'][0]['entity_refs'] == ['entity://simulator-truth-R01']


def _truth_state(*, schema='labutopia-simulator-world-bounds/v1',
                 source='final_composed_usd_world_bounds'):
    return {
        'schema': schema,
        'scene_revision': 'scene', 'unit': 'm',
        'source': source,
        'objects': [
            {'label': 'R01', 'category': 'reagent_bottle', 'prim_path': '/World/R01',
             'min_xyz_world_m': [-.1, -.1, .9], 'max_xyz_world_m': [-.02, .1, 1.1]},
            {'label': 'BEAKER', 'category': 'mixing_vessel', 'prim_path': '/World/Beaker',
             'min_xyz_world_m': [.02, -.1, .9], 'max_xyz_world_m': [.1, .1, 1.1]},
        ],
    }


def test_process_feature_selection_rejects_stale_or_cross_entity_refs_without_qualifying_geometry():
    visual = object.__new__(LabVisualPerception)
    identity = {
        'observation_ref': 'observation://scene/front', 'scene_revision': 'scene',
        'frame_id': 'front', 'calibration_ref': 'artifact://calibration/front',
    }
    visual.observations = {identity['calibration_ref']: {
        'entity://bottle': {**identity, 'category': 'reagent_bottle',
                            'process_feature_candidates': [{'feature_kind': 'rim'}, {'feature_kind': 'rim'}]},
        'entity://beaker': {**identity, 'category': 'mixing_vessel',
                            'process_feature_candidates': [{'feature_kind': 'rim'}]},
    }}
    visual.process_feature_sets = {
        'process-feature-set://current': {
            **identity, 'entity_refs': ('entity://bottle', 'entity://beaker'),
            'candidates': {
                'process-feature://bottle-rim-a': ('entity://bottle', 0, {'feature_kind': 'rim'}),
                'process-feature://bottle-rim-b': ('entity://bottle', 1, {'feature_kind': 'rim'}),
                'process-feature://beaker-rim': ('entity://beaker', 0, {'feature_kind': 'rim'}),
            },
        },
    }
    request = {
        **identity, 'operation': 'pour', 'entity_refs': ['entity://bottle', 'entity://beaker'],
        'candidate_set_ref': 'process-feature-set://current',
        'selected_feature_refs': [
            'process-feature://bottle-rim-a',
            'process-feature://beaker-rim',
        ],
    }
    result = visual.validate_selection(request)
    assert result['status'] == 'available'
    assert result['selected_feature_refs'] == request['selected_feature_refs']

    stale = visual.validate_selection({**request, 'selected_feature_refs': [
        'process-feature://fabricated', request['selected_feature_refs'][1],
    ]})
    assert stale['status'] == 'stale'

    ambiguous = visual.validate_selection({**request, 'selected_feature_refs': [
        'process-feature://bottle-rim-a',
        'process-feature://bottle-rim-b',
    ]})
    assert ambiguous['status'] == 'ambiguous'


def test_resolve_passes_operation_into_process_feature_selection_validation():
    identity = {
        "observation_ref": "observation://scene/front", "scene_revision": "scene",
        "frame_id": "front", "calibration_ref": "artifact://calibration/front",
    }
    source_ref, destination_ref = "entity://bottle", "entity://beaker"
    source_feature = {
        "feature_kind": "rim", "feature_role": "pour_lip",
        "tip_world": [0.02, 0., 1.], "origin_world": [0., 0., .8],
        "axis_world": [0., 0., 1.], "pour_direction_world": [1., 0., 0.],
        "rim_radius_m": .02, "size_m": [.08, .08, .2],
    }
    destination_feature = {
        "feature_kind": "rim", "feature_role": "opening",
        "tip_world": [.3, 0., .8], "origin_world": [.3, 0., .7],
        "axis_world": [0., 0., 1.], "rim_radius_m": .03, "size_m": [.06, .06, .1],
    }
    source_ref_feature, destination_ref_feature = "process-feature://bottle/lip", "process-feature://beaker/rim"
    visual = object.__new__(LabVisualPerception)
    visual.observations = {identity["calibration_ref"]: {
        source_ref: {**identity, "entity_ref": source_ref, "category": "reagent_bottle",
                     "world_from_camera": np.eye(4).tolist(), "features": None,
                     "geometry_qualification": "simulator_ground_truth"},
        destination_ref: {**identity, "entity_ref": destination_ref, "category": "mixing_vessel",
                          "world_from_camera": np.eye(4).tolist(), "features": None,
                          "geometry_qualification": "simulator_ground_truth"},
    }}
    visual.process_feature_sets = {"process-feature-set://scene/current": {
        **identity, "entity_refs": (source_ref, destination_ref),
        "candidates": {
            source_ref_feature: (source_ref, 0, source_feature),
            destination_ref_feature: (destination_ref, 0, destination_feature),
        },
    }}
    visual.grasps = SimpleNamespace(candidate=Mock(return_value={
        "entity_ref": source_ref, "candidate_ref": "candidate://bottle/grasp",
        "grasp_frame": {"frame_id": "front", "position_m": [0., 0., .5],
                        "orientation_xyzw": [0., 0., 0., 1.]},
        "approach_direction": {"frame_id": "front", "vector": [0., 0., 1.]},
        "grasp_geometry": {"width_m": .052, "height_m": .02, "depth_m": .03},
    }))
    visual.provider_from_tcp = np.eye(4)
    visual._bind_execution = Mock(return_value={
        source_ref: {"prim_path": "/World/Bottle"}, destination_ref: {"prim_path": "/World/Beaker"},
    })
    binding = {
        **identity, "entity_ref": source_ref, "destination_ref": "destination://beaker",
        "candidate_ref": "candidate://bottle/grasp",
    }
    request = {
        "process_type": "pour", "process_feature_candidate_set_ref": "process-feature-set://scene/current",
        "process_feature_refs": [source_ref_feature, destination_ref_feature],
    }

    target = visual.resolve(binding, request)

    assert target["process_frame"]["pour_direction"] == source_feature["pour_direction_world"]
    assert target["grasp_geometry"] == {
        "width_m": .052, "height_m": .02, "depth_m": .03,
    }
    visual._bind_execution.assert_called_once()


@pytest.mark.parametrize("source_role", ["opening", "pour_lip"])
def test_held_client_projects_current_circle_but_preserves_acquisition_frame(source_role):
    from isaacsim_lab.paos_client import LabUtopiaCycleProvider

    identity = {"observation_ref": "observation://held", "scene_revision": "scene:held",
                "frame_id": "front", "calibration_ref": "artifact://calibration/held"}
    source_ref, destination_ref = "entity://bottle", "entity://beaker"
    rim = {"feature_kind": "rim", "feature_role": source_role, "tip_world": [0., 0., 1.],
           "axis_world": [0., 0., 1.], "rim_radius_m": .02,
           "origin_world": [0., 0., .8], "size_m": [.1, .1, .4]}
    if source_role == "pour_lip":
        rim["pour_direction_world"] = [1., 0., 0.]
    receiver = {**rim, "feature_role": "opening", "tip_world": [.3, .4, 1.]}
    visual = object.__new__(LabVisualPerception)
    visual.observations = {identity["calibration_ref"]: {
        ref: {**identity, "entity_ref": ref, "category": category,
              "geometry_qualification": "validated_observation", "geometry_ref": f"artifact://geometry/{name}",
              "points_ref": f"artifact://points/{name}", "world_from_camera": np.eye(4).tolist(),
              "process_feature_candidates": [feature]}
        for ref, name, category, feature in (
            (source_ref, "held-bottle", "reagent_bottle", rim),
            (destination_ref, "held-beaker", "mixing_vessel", receiver))}}
    visual.process_feature_sets, visual.identities, visual.capabilities = {}, {}, {}
    visual.captures = {identity["calibration_ref"]: (identity, None)}
    captured_body = np.eye(4)
    captured_body[:3, 3] = [.01, -.02, .8]
    visual.engine = SimpleNamespace(backend=SimpleNamespace(current_scene_revision=lambda: identity["scene_revision"]),
                                    bind_observed_entities=Mock(return_value={
        "status": "available", "capabilities": {}, "records": [
            {"entity_ref": source_ref, "prim_path": "/private/source", "captured_body_pose": captured_body.tolist()},
            {"entity_ref": destination_ref, "prim_path": "/private/beaker"}]}))
    query = visual.propose({**identity, "operation": "pour", "entity_refs": [source_ref, destination_ref]})
    selected = [item["feature_ref"] for item in query["candidates"]]
    binding = {**identity, "entity_ref": source_ref, "destination_ref": "destination://beaker",
               "held_invocation_ref": "invocation://acquired", "operation": "pour",
               "process_feature_candidate_set_ref": query["candidate_set_ref"], "process_feature_refs": selected}
    acquisition = {"points_ref": "artifact://points/acquisition", "geometry_ref": "artifact://geometry/acquisition",
                   "captured_body_pose": np.eye(4).tolist(), "observation_ref": "observation://acquisition",
                   "world_from_camera": np.eye(4).tolist(), "pour_opening": {"stale": True}}
    body_from_observed = np.eye(4)
    body_from_observed[:3, 3] = [.003, .004, .005]
    assignment_ref = "artifact://assignments/acquired"
    document = {"assignment": {"entity_ref": source_ref}, "route_arguments": {
        "process_type": "pour", "observation_model": acquisition,
        "phase_route": {"body_from_observed": body_from_observed.tolist()},
        "manipulation_target": {"entity_prim_path": "/private/source", "destination_prim_path": "/private/beaker",
                                "grasp_frame": {"retained": True}}}}
    before = deepcopy(document)
    seen = []
    engine = SimpleNamespace(prepare_held=lambda request: (seen.append(request) or {
        "status": "unavailable", "error": "test stops at no-motion engine boundary"}))
    provider = LabUtopiaCycleProvider(engine, target_resolver=visual, assignment_store={assignment_ref: document})
    provider.result_resolver = lambda _ref: {"status": "succeeded", "result": {
        "assignment_ref": assignment_ref,
        "capability_outcome_summary": {"outcome_known": True, "possession_state": "holding"}}}
    result = provider.prepare_held(binding)
    assert result["error"] == "test stops at no-motion engine boundary"
    request, = seen
    context = request["observation_model"]
    assert {key: value for key, value in context.items() if key != "pour_opening"} == {
        key: value for key, value in acquisition.items() if key != "pour_opening"}
    assert request["manipulation_target"]["grasp_frame"] == {"retained": True}
    if source_role == "opening":
        opening = context["pour_opening"]
        assert {key: opening[key] for key in identity} == identity
        assert opening["center_world"] == rim["tip_world"]
        assert opening["radius_m"] == .02
        assert opening["selected_feature_ref"] == selected[0]
        assert opening["geometry_ref"] == "artifact://geometry/held-bottle"
        assert opening["captured_body_pose"] == captured_body.tolist()
        local = np.linalg.inv(captured_body @ body_from_observed)
        expected_tip = local @ np.r_[opening["selected_tip_world"], 1.]
        assert request["manipulation_target"]["tool_frame"]["tip_offset_m"] == pytest.approx(expected_tip[:3])
        assert opening["selected_tip_world"] != opening["center_world"]
        visual.process_feature_sets[query["candidate_set_ref"]]["observation_ref"] = "observation://old"
        with pytest.raises(ValueError, match="selection does not match this capture"):
            visual.execution_context(binding)
    else:
        assert "pour_opening" not in context
    assert document == before
    visual.engine.bind_observed_entities.assert_called_once()
