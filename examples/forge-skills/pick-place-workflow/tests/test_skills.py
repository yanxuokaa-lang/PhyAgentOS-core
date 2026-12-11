"""Semantic skill composition through the existing no-motion Query fixtures."""

from __future__ import annotations

import json
import math
from copy import deepcopy
from dataclasses import replace
from types import SimpleNamespace

import pytest
from PhyAgentOS.agent.planning_dispatch import AgentComposedDispatch
from PhyAgentOS.forge.capability_runtime.manipulation_prepare import preparation_ref_for_request
from PhyAgentOS.forge.manipulation import ArmAssignment, arm_assignment_digest
from PhyAgentOS.planning import AdmissionContext, PlanGraph, project_tool_spec
from test_manipulation_prepare import candidate
from test_prepare_assignment import request_and_result
from test_semantic_task_creation import _mixture_query, _provider

from pick_place_workflow import pour, relocate, stir
from pick_place_workflow.manipulation_prepare import ManipulationPreparationEndpoint
from pick_place_workflow.operation_parameters import validate_process_parameters
from pick_place_workflow.persistent_runtime import (
    SQLiteAssignmentArtifactStore,
    StoredAssignmentResolver,
)
from pick_place_workflow.semantic_task_creation import (
    QuerySemanticPlanBuilder,
    SemanticSubtaskRequest,
    SemanticTaskCreationError,
)
from pick_place_workflow.subtask_executor import (
    SUBTASK_TOOL_SPEC,
    RuntimeSubtaskDriver,
    SubtaskExecutionContext,
    SubtaskExecutor,
    SubtaskSpec,
)


@pytest.fixture
def semantic_inputs():
    return {
        "source_category": "reagent_bottle",
        "destination_category": "mixing_vessel",
        "sensor_refs": ("sensor://overhead", "sensor://wrist"),
        "max_age_ms": 750,
        "subtask_id": "operation-1",
        "arm": "left",
    }


SKILL_CASES = [
    (relocate, {"source": "R05", "destination": "SHELF"}, "relocate", {}),
    (pour, {"source": "R05", "receiver": "BEAKER", "tilt_rad": 1.0, "hold_s": 2.0},
     "pour", {"tilt_rad": 1.0, "hold_s": 2.0}),
    (stir, {"tool": "GLASS_ROD", "receiver": "BEAKER", "radius_m": 0.009,
            "depth_m": 0.04, "turns": 2.0, "duration_s": 4.0, "direction": "ccw"},
     "stir", {"radius_m": 0.009, "depth_m": 0.04, "turns": 2.0,
              "duration_s": 4.0, "direction": "ccw"}),
]


def _complete_query_result(result):
    """Supply coherent observation identity and the existing full grasp fixture."""
    scene = result["scene_revision"]
    frame = result.get("frame", {"frame_id": "camera-front"})["frame_id"]
    result["observation_ref"] = f"observation://{scene}/{frame}"
    if "candidates" in result:
        result["candidate_set_ref"] = f"candidate-set://{scene}/{frame}"
        result["candidates"] = [
            candidate(**item, grasp_frame={"frame_id": frame},
                      approach_direction={"frame_id": frame})
            for item in result["candidates"]
        ]
    return result


def _query_for_request(request, calls, *, scene="scene-1", x_offset=0.0):
    """Reuse the Query fixture with the caller's observed labels and categories."""
    source = request.source_selector["label"]
    query = _provider(prefix=source, scene=scene)

    def invoke(tool_id, arguments):
        calls.append((tool_id, arguments))
        result = query(tool_id, arguments)
        if tool_id == "scene.understand":
            result["entities"][0].update(category=request.source_category)
            result["entities"][1].update(
                category=request.destination_category,
                label=request.destination_selector["label"],
            )
            for envelope in result["spatial_envelopes"]:
                for key in ("min_xyz_m", "max_xyz_m"):
                    envelope[key][0] += x_offset
        result = _complete_query_result(result)
        if tool_id == "grasp.propose":
            for item in result["candidates"]:
                item["grasp_frame"]["position_m"][0] += x_offset
        return result

    return invoke


def _prepare_assignment(graph, node, arm):
    """Run real intent/preparation validation using no-motion contract evidence."""
    policy = project_tool_spec(SUBTASK_TOOL_SPEC)
    dispatch = AgentComposedDispatch(
        graph, (policy,), AdmissionContext(scene_revision=node.input_bindings["binding"]["scene_revision"]),
    )
    arguments = dispatch._build_trusted_arguments(policy=policy, node=node, arguments={})
    spec_arguments = deepcopy(node.input_bindings)
    if spec_arguments["operation"] in {"pour", "stir"}:
        # These stand for predecessor Query results, just as the existing
        # subtask fixtures do. They establish no physical route qualification.
        spec_arguments.update(
            process_feature_refs=("process-feature://fixture/source",
                                  "process-feature://fixture/destination"),
            process_feature_candidate_set_ref="process-feature-set://fixture",
            grasp_task_affordance_candidate_set_ref="grasp-affordance-set://fixture",
            grasp_task_affordance_ref="grasp-affordance://fixture/0",
            selected_grasp_candidate_ref=spec_arguments["binding"]["candidate_ref"],
            qualified_grasp_candidate_refs=(spec_arguments["binding"]["candidate_ref"],),
        )
    spec = SubtaskSpec.model_validate(spec_arguments)
    context = SubtaskExecutionContext(
        scene_revision=spec.binding.scene_revision, trusted_intent=arguments["intent"],
    )
    request = SubtaskExecutor._runtime_arguments(spec, spec.calls()[0], context)
    _, fixture = request_and_result()
    assignment = fixture["assignments"][0]
    for key in ("task_id", "revision_id", "node_id", "node_digest", "entity_ref",
                "observation_ref", "scene_revision", "calibration_ref", "candidate_set_ref",
                "coordination_mode"):
        assignment[key] = request["intent"][key]
    assignment.update(
        assignment_ref=f"artifact://assignments/{graph.task_id}/{node.node_id}",
        selected_arm_ids=[arm], candidate_ref=spec.binding.candidate_ref,
        capability_snapshot_ref=spec.binding.capability_snapshot_ref,
    )
    assignment["assignment_digest"] = arm_assignment_digest(assignment)
    fixture["prepared_candidates"][0].update(
        candidate_ref=spec.binding.candidate_ref, entity_ref=spec.binding.entity_ref,
    )
    fixture["destination_ref"] = spec.binding.destination_ref
    fixture["route_arguments"] = {
        **spec.binding.model_dump(mode="json"),
        "preparation_ref": preparation_ref_for_request(request),
        "parameters": spec.parameters,
        "return_destination_ref": spec.return_destination_ref,
    }
    provider = SimpleNamespace(prepare=lambda _request: fixture)
    output = ManipulationPreparationEndpoint(provider).invoke(request)
    return spec, context, output


@pytest.mark.parametrize("arm", ["left", "right", "franka"])
@pytest.mark.parametrize("skill, inputs, operation, parameters", SKILL_CASES)
def test_skill_serialization_binds_through_query_builder(
    semantic_inputs, arm, skill, inputs, operation, parameters,
):
    semantic_inputs["arm"] = arm
    if operation == "stir":
        semantic_inputs["source_category"] = "stir_tool"
    request = skill(**semantic_inputs, **inputs, process_frame="frame://workcell")
    assert isinstance(request, SemanticSubtaskRequest)
    assert request.operation == operation
    assert request.parameters == parameters
    assert request.semantic_intent["allowed_arms"] == [arm]
    assert request.semantic_intent["coordination_mode"] == "single_arm"
    source = inputs.get("source", inputs.get("tool"))
    destination = inputs.get("destination", inputs.get("receiver"))
    assert request.source_selector == {"label": source}
    assert request.destination_selector == {"label": destination}
    assert source in request.semantic_intent["goal"]
    assert destination in request.semantic_intent["goal"]
    assert request.semantic_intent["success_criteria"] == [
        "acquire/place completed" if operation == "relocate" else "acquire/process/place completed",
        "final empty hand",
    ]

    calls = []
    serialized = json.loads(request.model_dump_json())
    plan = QuerySemanticPlanBuilder(_query_for_request(request, calls)).build(
        f"{operation} the selected object", [serialized],
    )
    actions = [node for node in plan["nodes"]
               if node["capability"] == "manipulation.execute_subtask"]
    assert len(actions) == 1
    binding = actions[0]["input_bindings"]
    assert binding["operation"] == operation
    assert binding["parameters"] == parameters
    assert binding["semantic_intent"] == serialized["semantic_intent"]
    assert binding["binding"]["semantic_label"] == source
    assert binding["binding"]["destination_semantic_label"] == destination
    assert binding["binding"]["max_age_ms"] == semantic_inputs["max_age_ms"]
    assert binding["binding"]["process_frame"] == "frame://workcell"
    assert binding["binding"]["scene_revision"] == "scene-1"
    assert calls[0] == ("scene.observe", {
        "sensor_refs": list(semantic_inputs["sensor_refs"]),
        "max_age_ms": semantic_inputs["max_age_ms"],
    })
    assert [tool_id for tool_id, _ in calls] == [
        "scene.observe", "scene.understand", "grasp.propose", "manipulation.capabilities",
    ]
    assert request.return_destination_ref is None
    assert "return_destination_ref" not in binding


@pytest.mark.parametrize("skill, inputs, operation, parameters", SKILL_CASES)
def test_labels_and_categories_can_change(semantic_inputs, skill, inputs, operation, parameters):
    semantic_inputs.update(source_category="sample_container", destination_category="reaction_vessel")
    inputs = dict(inputs)
    source_key = "tool" if operation == "stir" else "source"
    destination_key = "destination" if operation == "relocate" else "receiver"
    inputs.update({source_key: "sample-42", destination_key: "vessel-9"})
    request = skill(**semantic_inputs, **inputs)
    plan = QuerySemanticPlanBuilder(_query_for_request(request, [])).build(
        f"{operation} sample-42", [request.model_dump(mode="json")],
    )
    action = next(node for node in plan["nodes"]
                  if node["capability"] == "manipulation.execute_subtask")
    binding = action["input_bindings"]["binding"]
    assert binding["category"] == "sample_container"
    assert binding["destination_category"] == "reaction_vessel"
    assert binding["semantic_label"] == "sample-42"
    assert binding["destination_semantic_label"] == "vessel-9"
    assert action["input_bindings"]["parameters"] == parameters


@pytest.mark.parametrize("arms", [("left", "right", "right"), ("right", "left", "left")])
def test_full_two_pours_then_stir_recipe_preserves_arm_dependencies_and_returns(semantic_inputs, arms):
    shared = {key: value for key, value in semantic_inputs.items() if key not in {"subtask_id", "arm"}}
    requests = [
        pour(**shared, source="R05", receiver="BEAKER", subtask_id="pour-r05",
             arm=arms[0], tilt_rad=1.0, hold_s=2.0,
             return_destination_ref="destination://r05-slot"),
        pour(**shared, source="R03", receiver="BEAKER", subtask_id="pour-r03",
             arm=arms[1], tilt_rad=0.9, hold_s=3.0, depends_on=("pour-r05",)),
        stir(**{**shared, "source_category": "stir_tool"},
             tool="GLASS_ROD", receiver="BEAKER", subtask_id="stir-rod", arm=arms[2],
             radius_m=0.009, depth_m=0.04, turns=2.0, duration_s=4.0, direction="cw",
             depends_on=("pour-r05", "pour-r03"),
             return_destination_ref="container://rod-rack"),
    ]
    labels = {"reagent-a": "R05", "reagent-b": "R03",
              "glass-rod": "GLASS_ROD", "mixing-vessel": "BEAKER"}

    def query(tool_id, arguments):
        result = _mixture_query(tool_id, arguments)
        if tool_id == "scene.understand":
            for entity in result["entities"]:
                entity["label"] = labels.get(entity["label"], entity["label"])
        return _complete_query_result(result)

    serialized = json.loads(json.dumps([request.model_dump(mode="json") for request in requests]))
    plan = QuerySemanticPlanBuilder(query).build(
        "Pour R05 and R03 into BEAKER, then stir with GLASS_ROD", serialized,
    )
    actions = [node for node in plan["nodes"]
               if node["capability"] == "manipulation.execute_subtask"]
    assert [node["node_id"] for node in actions] == ["pour-r05", "pour-r03", "stir-rod"]
    assert [node["input_bindings"]["binding"]["entity_ref"] for node in actions] == [
        "entity://reagent-a", "entity://reagent-b", "entity://glass-rod",
    ]
    assert {node["input_bindings"]["binding"]["destination_ref"] for node in actions} == {
        "destination://mixing-vessel",
    }
    for node, request in zip(actions, requests, strict=True):
        binding = node["input_bindings"]
        assert binding["semantic_intent"] == request.semantic_intent
        assert binding["parameters"] == request.parameters
        assert binding["depends_on"] == list(request.depends_on)
        assert binding.get("return_destination_ref") == request.return_destination_ref
    feature_nodes = [node for node in plan["nodes"]
                     if node["capability"] == "manipulation.process_features"]
    assert [node["dependencies"] for node in feature_nodes] == [
        [], ["pour-r05"], ["pour-r05", "pour-r03"],
    ]
    assert plan["nodes"][-1]["capability"] == "task.verify"
    assert plan["nodes"][-1]["dependencies"] == ["pour-r05", "pour-r03", "stir-rod"]
    graph = PlanGraph.model_validate(plan)
    action_nodes = [node for node in graph.nodes
                    if node.capability == "manipulation.execute_subtask"]
    for node, request in zip(action_nodes, requests, strict=True):
        arm = request.semantic_intent["allowed_arms"][0]
        spec, context, prepared = _prepare_assignment(graph, node, arm)
        assert prepared["status"] == "available", prepared
        acquire_arguments = RuntimeSubtaskDriver._prepared_arguments(spec, prepared, context)
        acquire_request = SubtaskExecutor._runtime_arguments(
            spec, spec.calls()[1], replace(context, prepared_arguments=acquire_arguments),
        )
        with SQLiteAssignmentArtifactStore(":memory:") as store:
            store.put(acquire_arguments["assignment_ref"], {
                "assignment": prepared["assignments"][0],
                "preparation_ref": prepared["preparation_ref"],
                "route_arguments": prepared["route_arguments"],
            })
            resolved = StoredAssignmentResolver(store).resolve_for_task(
                "acquire", acquire_request, task_id=graph.task_id,
            )
        assignment = ArmAssignment.model_validate(resolved["assignment"])
        assert assignment.selected_arm_ids == tuple(request.semantic_intent["allowed_arms"])
        assert assignment.node_id == request.subtask_id
        assert assignment.motion_authorized is False
        assert prepared["motion_authorized"] is False
        assert resolved["parameters"] == request.parameters
        assert resolved["return_destination_ref"] == request.return_destination_ref


@pytest.mark.parametrize("arm, wrong_arm", [("left", "right"), ("right", "left")])
@pytest.mark.parametrize("skill, inputs, operation, parameters", SKILL_CASES)
def test_preparation_rejects_other_arm_assignment(
    semantic_inputs, arm, wrong_arm, skill, inputs, operation, parameters,
):
    request = skill(**{**semantic_inputs, "arm": arm}, **inputs)
    graph = PlanGraph.model_validate(QuerySemanticPlanBuilder(
        _query_for_request(request, []),
    ).build("operate selected object", [json.loads(request.model_dump_json())]))
    node = next(node for node in graph.nodes
                if node.capability == "manipulation.execute_subtask")
    _, context, output = _prepare_assignment(graph, node, wrong_arm)
    assert context.trusted_intent["allowed_arms"] == [arm]
    assert output["status"] == "invalid"
    assert output["error"]["code"] == "invalid_assignment_binding"


@pytest.mark.parametrize("skill, inputs, operation, parameters", SKILL_CASES)
def test_rebuilding_uses_replaced_labels_parameters_and_current_observation(
    semantic_inputs, skill, inputs, operation, parameters,
):
    original = skill(**semantic_inputs, **inputs)
    changed_inputs = dict(inputs)
    changed_inputs["tool" if operation == "stir" else "source"] = "sample-42"
    changed_inputs["destination" if operation == "relocate" else "receiver"] = "vessel-9"
    changed_parameters = {"relocate": {}, "pour": {"tilt_rad": 0.8, "hold_s": 5.0},
                          "stir": {"radius_m": 0.012, "depth_m": 0.02, "turns": 3.0,
                                   "duration_s": 6.0, "direction": "cw"}}[operation]
    changed_inputs.update(changed_parameters)
    replacement = skill(**{**semantic_inputs, "source_category": "sample_container",
                            "destination_category": "reaction_vessel"}, **changed_inputs)
    calls = []
    current_query = _query_for_request(original, calls)
    builder = QuerySemanticPlanBuilder(lambda tool, arguments: current_query(tool, arguments))
    first = builder.build("operate object", [json.loads(original.model_dump_json())])
    previous_plan = deepcopy(first)
    current_query = _query_for_request(replacement, calls, scene="scene-2", x_offset=0.25)
    second = builder.build("operate replacement", [json.loads(replacement.model_dump_json())])
    old = next(node["input_bindings"] for node in first["nodes"]
               if node["capability"] == "manipulation.execute_subtask")
    new = next(node["input_bindings"] for node in second["nodes"]
               if node["capability"] == "manipulation.execute_subtask")
    assert first == previous_plan
    assert new["parameters"] == changed_parameters
    assert new["binding"]["semantic_label"] == "sample-42"
    assert new["binding"]["destination_semantic_label"] == "vessel-9"
    assert new["binding"]["entity_ref"] != old["binding"]["entity_ref"]
    for key in ("observation_ref", "candidate_ref", "candidate_set_ref", "capability_snapshot_ref"):
        assert "scene-2" in new["binding"][key]
        assert new["binding"][key] != old["binding"][key]
    assert new["binding"]["measured_pose"]["position_m"][0] == pytest.approx(
        old["binding"]["measured_pose"]["position_m"][0] + 0.25,
    )
    assert new["binding"]["destination_pose"]["position_m"][0] == pytest.approx(
        old["binding"]["destination_pose"]["position_m"][0] + 0.25,
    )
    assert sum(tool == "scene.observe" for tool, _ in calls) == 2


@pytest.mark.parametrize("skill, inputs, operation, parameters", SKILL_CASES[1:])
@pytest.mark.parametrize("return_ref", ["destination://original-slot", "container://rack"])
def test_explicit_return_references_pass_through_builder(
    semantic_inputs, skill, inputs, operation, parameters, return_ref,
):
    request = skill(**semantic_inputs, **inputs, return_destination_ref=return_ref)
    plan = QuerySemanticPlanBuilder(_query_for_request(request, [])).build(
        f"{operation} the selected object", [request.model_dump(mode="json")],
    )
    action = next(node for node in plan["nodes"]
                  if node["capability"] == "manipulation.execute_subtask")
    assert action["input_bindings"]["return_destination_ref"] == return_ref
    assert action["input_bindings"]["parameters"] == parameters


@pytest.mark.parametrize("skill, inputs, operation, parameters", SKILL_CASES[1:])
def test_invalid_return_reference_uses_existing_builder_validation(
    semantic_inputs, skill, inputs, operation, parameters,
):
    request = skill(**semantic_inputs, **inputs, return_destination_ref="origin")
    assert request.return_destination_ref == "origin"
    with pytest.raises(SemanticTaskCreationError, match="return_destination_ref"):
        QuerySemanticPlanBuilder(_query_for_request(request, [])).build(
            f"{operation} the selected object", [request.model_dump(mode="json")],
        )


@pytest.mark.parametrize("field, value", [
    ("tilt_rad", 0), ("tilt_rad", -0.1), ("tilt_rad", math.pi + 0.01),
    ("tilt_rad", float("nan")), ("tilt_rad", True),
    ("hold_s", 0), ("hold_s", -1), ("hold_s", float("inf")),
])
def test_pour_rejects_invalid_parameters_with_existing_validator(semantic_inputs, field, value):
    parameters = {"tilt_rad": 1.0, "hold_s": 2.0, field: value}
    with pytest.raises(ValueError):
        validate_process_parameters("pour", parameters)
    with pytest.raises(ValueError):
        pour(**semantic_inputs, source="R05", receiver="BEAKER", **parameters)


@pytest.mark.parametrize("field, value", [
    ("radius_m", 0), ("radius_m", float("nan")), ("depth_m", -0.01),
    ("turns", 0), ("turns", False), ("duration_s", -1),
    ("duration_s", float("inf")), ("direction", "clockwise"),
])
def test_stir_rejects_invalid_parameters_with_existing_validator(semantic_inputs, field, value):
    parameters = {"radius_m": 0.009, "depth_m": 0.04, "turns": 2.0,
                  "duration_s": 4.0, "direction": "ccw", field: value}
    with pytest.raises(ValueError):
        validate_process_parameters("stir", parameters)
    with pytest.raises(ValueError):
        stir(**semantic_inputs, tool="GLASS_ROD", receiver="BEAKER", **parameters)


@pytest.mark.parametrize("changes", [
    {"sensor_refs": ()}, {"sensor_refs": ("sensor://overhead", "sensor://overhead")},
    {"max_age_ms": 0}, {"source_category": ""}, {"destination_category": ""},
    {"subtask_id": ""}, {"depends_on": ("same", "same")},
])
def test_semantic_request_validation_is_preserved(semantic_inputs, changes):
    with pytest.raises(ValueError):
        relocate(**{**semantic_inputs, **changes}, source="R05", destination="SHELF")
