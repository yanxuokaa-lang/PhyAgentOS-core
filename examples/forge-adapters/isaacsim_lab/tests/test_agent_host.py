import asyncio
import json
from dataclasses import replace
from types import SimpleNamespace
from unittest.mock import AsyncMock, Mock

import pytest

from isaacsim_lab.agent_host import (
    LabPlanningContext,
    LabSemanticPlanBuilder,
    ObservedQueryPort,
    compose_host,
    environment_guidance,
)
from isaacsim_lab.profile import LabUtopiaProfile


def test_semantic_query_port_retains_only_observed_runtime_receipts():
    async def run():
        class Client:
            async def invoke_query_tool(self, tool_id, arguments):
                return {'data': {'status': arguments['status'], 'observation_ref': 'observation://real'}}
        port = ObservedQueryPort(Client())
        result = await port('scene.observe', {'status': 'unavailable'})
        assert result['status'] == 'unavailable'
        assert not port.observations
        await port('scene.observe', {'status': 'available'})
        assert set(port.observations) == {'observation://real'}
    asyncio.run(run())


def test_planning_context_cannot_admit_agent_invented_observation():
    nodes = [SimpleNamespace(input_bindings={'binding': {'observation_ref': ref}})
             for ref in ('observation://real', 'observation://invented')]
    task = SimpleNamespace(execution_records=(), tool_bindings=(), primary_skill_binding=None,
                           active_revision=SimpleNamespace(plan_graph=SimpleNamespace(nodes=nodes)))
    coordinator = SimpleNamespace(get_task=lambda _: task, effective_node_settlements=lambda _: ())
    engine = SimpleNamespace(backend=SimpleNamespace(current_scene_revision=lambda: 'scene-current'))
    query = SimpleNamespace(observations={'observation://real': {}})
    result = LabPlanningContext(coordinator, engine, query)('task')
    assert result.scene_revision == 'scene-current'
    assert result.evidence_refs == {'observation://real'}


def test_host_guidance_defaults_to_no_motion():
    assert 'motion is disabled' in environment_guidance('sensor://front', False)
    assert 'Simulated motion is authorized' in environment_guidance('sensor://front', True)


def test_host_guidance_distinguishes_query_qualification_from_action_handoff():
    readonly = environment_guidance('sensor://front', False)
    executable = environment_guidance('sensor://front', True)
    assert 'Only select and execute read-only Query nodes' in readonly
    assert 'report that execution is disabled' in readonly
    assert 'then invoke the existing Action wrapper' not in readonly
    assert 'background controller can advance the persisted plan' in executable
    assert 'When assigned a ready node' in executable
    assert 'direct-predecessor qualified opaque references' in executable
    assert 'persisted selection' in executable
    assert 'complete route before any controller motion' in executable
    assert 'video artifact references, including a failed phase' in executable
    for guidance in (readonly, executable):
        assert 'preserve completed obligations' in guidance
        assert 'fresh understanding, grasp, and capability evidence bound to that observation' in guidance
        assert 'Never substitute raw or excluded grasps' in guidance


@pytest.mark.parametrize('execute', [False, True])
def test_host_cli_explicitly_forwards_execution_mode_and_instruction(tmp_path, monkeypatch, execute):
    from isaacsim_lab import agent_host

    received = {}

    async def run(**kwargs):
        received.update(kwargs)
        return {'session_key': 'test', 'tasks': [{'task_id': 'test', 'status': 'succeeded'}]}

    monkeypatch.setattr(agent_host, 'run_instruction', run)
    monkeypatch.setattr(agent_host.LabUtopiaProfile, 'from_json', lambda path: 'test-profile')
    instruction = 'Use selected reagent labels and caller-supplied operation parameters.'
    argv = ['--profile', 'profile.json', '--workspace', str(tmp_path)]
    if execute:
        argv.append('--execute')
    assert agent_host.main([*argv, instruction]) == 0
    assert received['execute'] is execute
    assert received['instruction'] == instruction
    assert received['profile'] == 'test-profile'


@pytest.mark.parametrize(('statuses', 'exit_code'), [
    (['succeeded', 'succeeded'], 0),
    (['failed'], 1),
    (['succeeded', 'failed'], 1),
    ([], 1),
])
def test_host_cli_exits_with_task_outcome(tmp_path, monkeypatch, statuses, exit_code):
    from isaacsim_lab import agent_host

    tasks = [{'task_id': str(index), 'status': status} for index, status in enumerate(statuses)]
    report = {'session_key': 'test', 'tasks': tasks}
    monkeypatch.setattr(agent_host, 'run_instruction', AsyncMock(return_value=report))
    monkeypatch.setattr(agent_host.LabUtopiaProfile, 'from_json', lambda path: 'test-profile')

    assert agent_host.main(['--profile', 'profile.json', '--workspace', str(tmp_path), 'stir']) == exit_code


def test_host_guidance_uses_user_task_parameters_for_generic_process_actions():
    guidance = environment_guidance('sensor://front', False)
    assert 'operation="pour" or operation="stir"' in guidance
    assert 'object.pour and tool.stir' in guidance
    assert 'tilt_rad and hold_s' in guidance
    assert 'radius_m, depth_m, turns, duration_s and direction' in guidance
    assert 'Do not hard-code a bottle count, operation sequence, or numeric process values' in guidance
    assert 'Ask the user for missing required values before creating a manipulation task' in guidance
    assert 'do not use the legacy pour_cycle or stir_cycle names' in guidance
    assert 'Default pour parameters' not in guidance
    assert 'Default stir parameters' not in guidance


@pytest.mark.parametrize('has_receipt', [True, False])
@pytest.mark.parametrize('terminal', [True, False])
def test_pending_first_action_uses_real_query_context_for_reconciliation(has_receipt, terminal):
    from PhyAgentOS.agent.planning_context import PlanningContextUnavailableError

    node = SimpleNamespace(input_bindings={'binding': {'observation_ref': 'observation://real'}})
    task = SimpleNamespace(execution_records=(SimpleNamespace(terminal=terminal),), tool_bindings=(),
                           primary_skill_binding=None, active_revision=SimpleNamespace(
                               plan_graph=SimpleNamespace(nodes=[node])))
    coordinator = SimpleNamespace(get_task=lambda _: task, effective_node_settlements=lambda _: ())
    engine = SimpleNamespace(backend=SimpleNamespace(current_scene_revision=lambda: 'scene-after-lift'))
    queries = SimpleNamespace(observations={'observation://real': {}} if has_receipt else {})
    context = LabPlanningContext(coordinator, engine, queries)
    if has_receipt and not terminal:
        assert context('task').scene_revision == 'scene-after-lift'
        assert context('task').evidence_refs == {'observation://real'}
    else:
        with pytest.raises(PlanningContextUnavailableError):
            context('task')


def test_host_enrolls_real_subtask_contract_and_rejects_other_actions(tmp_path, monkeypatch):
    monkeypatch.setattr("isaacsim_lab.agent_host.build_visual_providers", lambda *args: (Mock(), Mock()))

    async def run(tmp_path):
        from PhyAgentOS.agent.recovery_decisions import AgentRecoveryDecisions
        from PhyAgentOS.forge.task import AgentTaskError
        from PhyAgentOS.planning.contracts import PlanNode, plan_graph_digest

        for name in ("camera.yaml", "scene.usd", "robot.usd"):
            (tmp_path / name).write_text("test fixture; never loaded by a simulator")
        profile = LabUtopiaProfile.from_mapping({
            "lab_root": str(tmp_path), "config_path": "camera.yaml", "scene_usd_path": "scene.usd", "robot_usd_path": "robot.usd",
            "source_path": "/World/source", "destination_path": "/World/destination"}, base_dir=tmp_path)
        loop, coordinator, bundle, assignments = compose_host(
            profile=profile, workspace=tmp_path, provider=Mock(generation=SimpleNamespace(max_tokens=2048)), inference=Mock(),
            model="test-model", sensor_ref="sensor://front", max_agent_provider_retries=5,
            agent_provider_retry_delay_s=3.5)
        try:
            assert coordinator.config.execution_timeout_s == 1800
            assert coordinator.max_replans == 2
            assert coordinator.max_agent_provider_retries == 5
            assert coordinator.agent_provider_retry_delay_s == 3.5
            adapter = loop.long_horizon_controller.adapter
            assert callable(adapter.recovery_policy)
            assert callable(adapter.replan_proposer)
            assert isinstance(loop._planner_plugin, AgentRecoveryDecisions)
            executor = adapter.node_executor
            assert executor.max_action_polls * executor.action_poll_interval_s == 1800
            # Stub perception and graph construction only. The production
            # semantic task tool enrolls against the live local ToolSpec API.
            graph = {
                "task_id": "semantic-task", "revision_id": "semantic-revision",
                "planner_decision_digest": "a" * 64, "policy_snapshot_digest": "b" * 64,
                "nodes": [PlanNode(node_id="pour", obligation_id="pour", capability="manipulation.execute_subtask")
                          .model_dump(mode="json")],
            }
            graph["graph_digest"] = plan_graph_digest(graph)

            async def build(_self, _description, _subtasks):
                return graph

            monkeypatch.setattr(LabSemanticPlanBuilder, "build", build)
            result = json.loads(await loop.tools.execute("forge_task_create", {
                "task_description": "pour reagent", "verification": {"mode": "off"},
                "semantic_subtasks": [{
                    "subtask_id": "pour", "operation": "pour", "source_category": "reagent_bottle",
                    "destination_category": "mixing_vessel", "sensor_refs": ["sensor://front"],
                    "max_age_ms": 1000, "parameters": {"tilt_rad": 1.0, "hold_s": 2.0},
                }],
            }))
            assert result["ok"] is True, result
            task = coordinator.get_task(result["data"]["task_id"])
            assert task.runtime_binding is not None
            bindings = {binding.tool_id: binding for binding in task.tool_bindings}
            contract = bindings["manipulation.execute_subtask"]
            assert contract.planning_policy is not None
            assert "manipulation.execute_subtask" in contract.planning_policy.capabilities
            with pytest.raises(AgentTaskError, match="not authorized"):
                await coordinator.enroll_tool_contract(task.task_id, "object.acquire", "action")
            for tool_id in ("scene.observe", "scene.understand", "grasp.propose", "manipulation.capabilities"):
                query_binding = bindings[tool_id]
                assert query_binding.semantics == "query"
                assert query_binding.planning_policy is not None
                assert tool_id in query_binding.planning_policy.capabilities
            resolver = coordinator.binding_resolver
            resolver.runtime_registry.replace(replace(resolver.runtime_registry.current(), runtime_instance_id="replacement"))
            with pytest.raises(AgentTaskError, match="binding"):
                await coordinator.enroll_tool_contract(task.task_id, "manipulation.execute_subtask", "action")
        finally:
            await loop.close_mcp()
            await coordinator.client.close()
            bundle.client.close()
            assignments.close()
    asyncio.run(run(tmp_path))


@pytest.mark.parametrize('budget', [None, 4, 0], ids=['default', 'four', 'disabled'])
def test_run_instruction_applies_loaded_replan_budget(tmp_path, monkeypatch, budget):
    from isaacsim_lab import agent_host

    verification = {} if budget is None else {'maxReplansPerEpisode': budget}
    config = tmp_path / 'config.json'
    config.write_text(json.dumps({
        'agents': {'defaults': {'model': 'openai/test-model'}, 'verification': verification},
        'providers': {'openai': {'apiKey': 'test-only-key'}},
    }))
    for name in ('camera.yaml', 'scene.usd', 'robot.usd'):
        (tmp_path / name).write_text('test fixture; never loaded by a simulator')
    profile = LabUtopiaProfile.from_mapping({
        'lab_root': str(tmp_path), 'config_path': 'camera.yaml',
        'scene_usd_path': 'scene.usd', 'robot_usd_path': 'robot.usd',
        'source_path': '/World/source', 'destination_path': '/World/destination',
    }, base_dir=tmp_path)
    provider = Mock(generation=SimpleNamespace(max_tokens=2048), _client=None)
    monkeypatch.setattr('PhyAgentOS.cli.commands._make_provider', lambda *a, **k: provider)
    monkeypatch.setattr('openai.OpenAI', lambda **kwargs: Mock(close=kwargs['http_client'].close))
    monkeypatch.setattr(agent_host, 'build_visual_providers', lambda *args: (Mock(), Mock()))
    monkeypatch.setattr(agent_host.AgentLoop, 'process_direct', AsyncMock(return_value='no motion'))
    monkeypatch.setattr(agent_host.AgentLoop, 'wait_for_long_horizon_tasks', AsyncMock(return_value=[]))
    composed = []

    def capture_host(**kwargs):
        result = compose_host(**kwargs)
        composed.append(result[1])
        return result

    monkeypatch.setattr(agent_host, 'compose_host', capture_host)
    report = asyncio.run(agent_host.run_instruction(
        profile=profile, workspace=tmp_path, config_path=config,
        instruction='Read-only configuration check', sensor_ref='sensor://front',
    ))
    assert composed[0].max_replans == (2 if budget is None else budget)
    assert report['simulated_motion_enabled'] is False
    assert report['tasks'] == []
