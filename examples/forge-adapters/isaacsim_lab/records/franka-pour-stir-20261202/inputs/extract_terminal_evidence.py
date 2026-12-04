"""Preserve this quality run's actual task, recovery and motion receipts after settlement."""
import json
import sqlite3
from collections import Counter
from datetime import datetime
from pathlib import Path

RUN = Path(__file__).resolve().parent
IDENTITY = ("observation_ref", "scene_revision", "frame_id", "calibration_ref")


def save(name, value):
    (RUN / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def feedback_tail(path):
    with path.open("rb") as handle:
        handle.seek(max(0, path.stat().st_size - 65536))
        tail = handle.read().decode()
    result = json.loads("{" + tail[tail.rfind('"measurements":'):])
    sample_start = tail.rfind('{"timestamp_s":')
    if sample_start >= 0:
        sample, _ = json.JSONDecoder().raw_decode(tail[sample_start:])
        result["final_sample"] = {key: sample.get(key) for key in (
            "timestamp_s", "stage", "feedback_valid", "grasp_valid", "contact_load_valid",
            "finger_positions_m", "finger_target_m", "object_pose", "tcp_pose",
            "attachment_position_error_m", "selected_contact_impulse_ns")}
    return result


def main():
    acceptance = json.loads((RUN / "acceptance.json").read_text())
    task = acceptance["tasks"][0]
    with sqlite3.connect((RUN / ".paos/agent_tasks/tasks.sqlite3").as_uri() + "?mode=ro", uri=True) as db:
        status, raw = db.execute("SELECT status,record_json FROM agent_tasks WHERE task_id=?", (task["task_id"],)).fetchone()
        rows = db.execute("SELECT event_id,event_type,created_at,payload_json FROM agent_task_events WHERE task_id=? ORDER BY event_id", (task["task_id"],)).fetchall()
    assert status == task["status"] and json.loads(raw) == task
    events = [{"event_id": i, "type": typ, "created_at": at, "payload": json.loads(payload)} for i, typ, at, payload in rows]
    save("task-record-raw.json", task)
    save("controller-outcomes-raw.json", acceptance["controller_outcomes"])
    save("task-events-raw.json", events)
    records = [rec for revision in task["revisions"] for rec in revision["execution_records"]]
    records.sort(key=lambda rec: rec["created_at"])
    lineage, actions, receipts, phases = [], [], {}, []
    for record in records:
        args = record["arguments"].get("binding", record["arguments"])
        response = (record.get("response") or {}).get("data") or {}
        lineage.append({**{key: record.get(key) for key in ("record_id", "revision_id", "node_id", "tool_id", "status", "created_at", "updated_at")},
                        "response_status": response.get("status"), "error": response.get("error"),
                        "request_identity": {key: args.get(key) for key in IDENTITY},
                        "response_identity": {key: response.get(key) for key in IDENTITY},
                        "candidate_set_ref": response.get("candidate_set_ref"),
                        "recovery": {key: response.get(key) for key in ("failure_owner", "failure_code", "world_change_started", "outcome_known", "requires_replan", "recommended_action")}})
        if record["tool_id"] != "manipulation.execute_subtask":
            continue
        result = response.get("result", {}).get("subtask_result", {})
        actions.append({**{key: record[key] for key in ("record_id", "revision_id", "node_id", "created_at", "updated_at")},
                        "subtask_result": {key: value for key, value in result.items() if key != "receipts"}})
        receipts[record["record_id"]] = result.get("receipts", [])
        for receipt in result.get("receipts", []):
            response = receipt.get("response", {})
            refs = response.get("evidence_refs", [])
            videos = list(dict.fromkeys(ref for ref in refs if "/phase-video/" in ref))
            feedbacks = [ref for ref in refs if "/phase-feedback/" in ref]
            if not feedbacks:
                continue
            ref = feedbacks[0]
            phase = {"action_record_id": record["record_id"], "entity_ref": response.get("entity_ref"),
                     "phase": receipt.get("phase"), "receipt_status": receipt.get("status"),
                     "assignment_ref": response.get("assignment_ref"), "feedback_ref": ref,
                     "video_refs": videos, "feedback_tail": feedback_tail(RUN / "artifacts" / ref.removeprefix("artifact://")),
                     "identity": {key: response.get(key) for key in IDENTITY},
                     "new_scene_revision": response.get("new_scene_revision"),
                     "possession_state": response.get("possession_state"),
                     "capability_outcome_summary": response.get("capability_outcome_summary")}
            phases.append(phase)
    flags = [revision["counts_toward_replan_budget"] for revision in task["revisions"]]
    revisions = [{key: revision.get(key) for key in ("revision_id", "number", "reason", "created_at", "counts_toward_replan_budget", "preserved_node_ids", "invalidated_node_ids", "fresh_evidence_requirements")}
                 | {"ordered_records": [record["record_id"] for record in revision["execution_records"]], "settlements": revision["node_settlements"]}
                 for revision in task["revisions"]]
    relevant = [event for event in events if any(word in event["type"] for word in ("recovery", "replan", "revision", "task_failed", "task_completed"))]
    fault_path = RUN / "fault-injection.json"
    fault = json.loads(fault_path.read_text()) if fault_path.exists() else None
    launch = json.loads((RUN / "launch-receipt.json").read_text())
    summary = {"recorded_at": datetime.now().astimezone().isoformat(), "task_id": task["task_id"],
               "task_status": task["status"], "task_complete": task["status"] == "succeeded", "terminal_at": task["terminal_at"],
               "git_commit": json.loads((RUN / "metadata.json").read_text())["git_commit"],
               "database_matches_acceptance": True, "controller_outcomes": acceptance["controller_outcomes"],
               "revisions": len(revisions), "counts_toward_replan_budget": flags,
               "budget_counted_revisions_excluding_initial": sum(flags) - 1,
               "configured_replan_budget": json.loads((RUN / "metadata.json").read_text())["max_replans_per_episode"], "historical_evidence_errors": task["evidence_errors"],
               "action_counts": dict(Counter(action["node_id"] for action in actions)), "actions": actions,
               "executed_phase_count": len(phases), "phases": [{key: phase[key] for key in ("entity_ref", "phase", "receipt_status", "feedback_ref", "video_refs", "possession_state")} for phase in phases],
               "fault_trigger_count": fault.get("trigger_count") if fault else 0,
               "final_possession_state": actions[-1]["subtask_result"].get("possession_state") if actions else None,
               "processes_alive_at_check": {str(launch[key]): Path("/proc", str(launch[key])).exists() for key in ("supervisor_pid", "launcher_pid", "host_pid", "worker_pid") if launch.get(key) is not None},
               "measurement_scope": "Actual no-liquid Isaac simulation; no liquid amount measurement or transfer verification."}
    save("subtask-receipts-raw.json", receipts)
    save("phase-evidence.json", phases)
    save("lineage-action-summary.json", {"task_id": task["task_id"], "records": lineage, "actions": actions})
    save("recovery-timeline.json", {"task_id": task["task_id"], "fault": fault, "events": relevant, "revisions": revisions,
                                   "record_argument_boundary": "No fault injection in this quality run; actual endpoint results are retained without modifying source evidence."})
    save("terminal-summary.json", summary)
    print(json.dumps({key: summary[key] for key in ("task_id", "task_status", "revisions", "budget_counted_revisions_excluding_initial", "action_counts", "fault_trigger_count", "executed_phase_count", "final_possession_state")}, ensure_ascii=False))


if __name__ == "__main__":
    main()
