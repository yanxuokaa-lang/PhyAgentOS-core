"""Analyze closed stir feedback without connecting to Isaac or changing evidence.

Run after phase-evidence.json has been extracted from settled receipts. The
production evaluator receives every original sample in order, including final
bookkeeping duplicates; duration/range summaries separately use increasing time.
"""
import argparse
import json
import math
from pathlib import Path
import sqlite3
import sys

from measure_phase_motion import sample_stream

FIELDS = (
    "timestamp_s", "stage", "joints", "feedback_valid", "grasp_valid",
    "contact_load_valid", "contact_manifold_valid", "tool_tip_x_m",
    "tool_tip_y_m", "tool_tip_depth_m", "attachment_position_error_m",
    "attachment_rotation_error_rad", "selected_contact_impulse_ns",
)


def read_json(path):
    return json.loads(path.read_text())


def artifact(source, reference):
    return source / "artifacts" / reference.removeprefix("artifact://")


def header_and_tail(path):
    # Read metadata only before deciding whether this is a stir process.
    with path.open("rb") as handle:
        head = handle.read(65536).decode()
        header = json.loads(head.split('"samples": [', 1)[0].rstrip(" \r\n,") + "}")
        handle.seek(max(0, path.stat().st_size - 65536))
        tail = handle.read().decode()
    marker = '"measurements":'
    if marker not in tail:
        raise ValueError("Closed artifact has no measurements in its final64KiB")
    return header, json.loads("{" + tail[tail.rfind(marker):])


def scalar_range(values):
    finite = [float(v) for v in values if isinstance(v, (int, float))
              and not isinstance(v, bool) and math.isfinite(v)]
    return {"count": len(finite), "min": min(finite) if finite else None,
            "max": max(finite) if finite else None}


def stage_summary(samples):
    result = {}
    for stage in dict.fromkeys(sample.get("stage") for sample in samples):
        subset = [s for s in samples if s.get("stage") == stage]
        item = {"sample_count": len(subset),
                "first_timestamp_s": subset[0]["timestamp_s"],
                "last_timestamp_s": subset[-1]["timestamp_s"]}
        for key in ("feedback_valid", "contact_load_valid", "grasp_valid"):
            item[key] = {"true": sum(s.get(key) is True for s in subset),
                         "false": sum(s.get(key) is False for s in subset),
                         "missing": sum(s.get(key) is not True and s.get(key) is not False for s in subset)}
        radii = [math.hypot(s["tool_tip_x_m"], s["tool_tip_y_m"]) for s in subset
                 if isinstance(s.get("tool_tip_x_m"), (int, float))
                 and isinstance(s.get("tool_tip_y_m"), (int, float))]
        item["radius_m"] = scalar_range(radii)
        item["depth_m"] = scalar_range(s.get("tool_tip_depth_m") for s in subset)
        result[str(stage)] = item
    return result


def analyze_phase(source, phase, index, evaluation_profile, evaluator):
    path = artifact(source, phase["feedback_ref"])
    header, tail = header_and_tail(path)
    if header.get("operation") != "stir":
        return None
    with sqlite3.connect((source / "assignment-artifacts.sqlite3").as_uri() + "?mode=ro", uri=True) as db:
        row = db.execute("SELECT document_json FROM assignment_artifacts WHERE assignment_ref=?",
                         (phase["assignment_ref"],)).fetchone()
    if row is None:
        raise ValueError("Closed stir phase assignment is missing")
    document = json.loads(row[0])
    arguments = document["route_arguments"]
    parameters = arguments["parameters"]
    compact = [{key: sample[key] for key in FIELDS if key in sample}
               for sample in sample_stream(path)]
    compact_name = f"stir-compact-{index:02d}-{path.stem}.json"
    (source / compact_name).write_text(json.dumps({"feedback_ref": phase["feedback_ref"],
        "sample_policy": "Original evaluator input order; contact blobs omitted, duplicate timestamps retained.",
        "samples": compact}, ensure_ascii=False, indent=2) + "\n")
    recomputed = evaluator(compact, parameters, evaluation_profile)
    measured = tail["measurements"]
    comparison = {}
    for key, value in recomputed.items():
        other = measured.get(key)
        match = key in measured and type(value) is type(other) and value == other
        if isinstance(value, (int, float)) and not isinstance(value, bool) and isinstance(other, (int, float)) and not isinstance(other, bool):
            match = math.isclose(value, other, rel_tol=1e-12, abs_tol=1e-12)
        comparison[key] = {"recomputed": value, "artifact": other, "matches": match}
    unique, previous = [], None
    for sample in compact:
        time = sample["timestamp_s"]
        if previous is None or time > previous:
            unique.append(sample)
            previous = time
    identity_issues = [key for key, value in (phase.get("identity") or {}).items()
                       if arguments.get(key) != value]
    return {**{key: phase.get(key) for key in ("action_record_id", "entity_ref", "phase", "receipt_status", "feedback_ref", "assignment_ref")},
            "artifact_status": tail.get("status"), "artifact_failure_code": tail.get("failure_code"),
            "requested_parameters": parameters, "evaluation_profile": evaluation_profile,
            "compact_feedback": compact_name, "raw_samples": len(compact),
            "increasing_timestamp_samples": len(unique), "bookkeeping_samples_excluded_from_ranges": len(compact) - len(unique),
            "stage_ranges_and_validity": stage_summary(unique), "recomputed": recomputed,
            "artifact_measurements": measured, "comparison": comparison,
            "all_evaluator_fields_match": all(v["matches"] for v in comparison.values()),
            "identity_mismatch_fields": identity_issues}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, default=Path(__file__).resolve().parent)
    args = parser.parse_args()
    source = args.source.resolve()
    report = {"source_run": str(source), "scope": "Closed native stir feedback; no simulation or motion. No mixing-quality measurement.",
              "status": "pending", "phases": [], "issues": []}
    evidence = source / "phase-evidence.json"
    if not evidence.exists():
        report["issues"].append("phase-evidence.json not yet available; no feedback files were opened")
    else:
        metadata = read_json(source / "metadata.json")
        sys.path[:0] = metadata["pythonpath"].split(":")
        # Both modules are pure configuration/evaluation code, with no SDK/session.
        from isaacsim_lab.profile import LabUtopiaProfile
        from pick_place_workflow.cycle_protocol import evaluate_stir_feedback
        profile = LabUtopiaProfile.from_mapping(read_json(source / "profile.json"), base_dir=source)
        evaluation = profile.evaluation_profile()
        for index, phase in enumerate(read_json(evidence)):
            if phase.get("phase") != "process":
                continue
            try:
                result = analyze_phase(source, phase, index, evaluation, evaluate_stir_feedback)
                if result is not None:
                    report["phases"].append(result)
            except (OSError, ValueError, KeyError, TypeError, sqlite3.Error) as exc:
                report["issues"].append({"feedback_ref": phase.get("feedback_ref"), "error": f"{type(exc).__name__}: {exc}"})
        if report["phases"]:
            report["status"] = "analyzed" if not report["issues"] else "incomplete"
        else:
            report["issues"].append("No closed stir process phase was available")
    (source / "stir-analysis.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    lines = ["# Closed stir feedback analysis", "", report["scope"], "", f"Status: {report['status']}", "",
             "Production evaluation uses all original samples; per-stage ranges use the first increasing timestamp. Longest turns and longest duration need not describe the same interval; process_completed is the production joint criterion.", ""]
    for phase in report["phases"]:
        lines += [f"## {phase['entity_ref']} / {phase['feedback_ref']}", "", f"Receipt/artifact: {phase['receipt_status']} / {phase['artifact_status']}; evaluator fields match: {phase['all_evaluator_fields_match']}.", "", "| Stage | Samples | Contact true | Grasp true | Radius min–max (m) | Depth min–max (m) |", "|---|---:|---:|---:|---|---|"]
        for stage, item in phase["stage_ranges_and_validity"].items():
            lines.append(f"| {stage} | {item['sample_count']} | {item['contact_load_valid']['true']} | {item['grasp_valid']['true']} | {item['radius_m']['min']} – {item['radius_m']['max']} | {item['depth_m']['min']} – {item['depth_m']['max']} |")
        lines += ["", "Requested parameters: `" + json.dumps(phase["requested_parameters"]) + "`", "", "Recomputed: `" + json.dumps(phase["recomputed"]) + "`", ""]
    if report["issues"]:
        lines += ["Issues: `" + json.dumps(report["issues"], ensure_ascii=False) + "`", ""]
    (source / "stir-analysis.md").write_text("\n".join(lines))
    print(json.dumps({"status": report["status"], "stir_phases": len(report["phases"]), "issues": report["issues"]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
