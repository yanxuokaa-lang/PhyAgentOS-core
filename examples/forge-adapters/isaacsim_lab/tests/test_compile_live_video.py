import importlib.util
import os
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/compile_live_video.py"
spec = importlib.util.spec_from_file_location("compile_live_video", SCRIPT)
video = importlib.util.module_from_spec(spec)
spec.loader.exec_module(video)


def test_failed_unreturned_and_retried_clips_are_kept_in_order(tmp_path):
    directory = tmp_path / "artifacts/labutopia/phase-video"
    directory.mkdir(parents=True)
    for index, name in enumerate(["failed", "unreturned", "retry"], start=1):
        path = directory / (name + ".mp4")
        path.touch()
        os.utime(path, ns=(index, index))
    failed, retry, missing = [video.PREFIX + name + ".mp4" for name in ("failed", "retry", "missing")]

    def action(number, ref, status):
        receipt = {"tool_id": "object.acquire", "status": status, "response": {"evidence_refs": [ref, ref]}}
        return {"record_id": str(number), "created_at": str(number), "node_id": "pour_r03",
                "tool_id": "manipulation.execute_subtask",
                "response": {"data": {"result": {"subtask_result": {"receipts": [receipt]}}}}}

    revisions = [{"execution_records": [action(1, failed, "failed")]},
                 {"execution_records": [action(2, retry, "succeeded"), action(3, missing, "failed")]}]
    clips, absent = video.collect_clips(tmp_path, [{"task_id": "task1", "revisions": revisions}])
    assert [Path(clip["path"]).stem for clip in clips] == ["failed", "unreturned", "retry"]
    assert [clip["receipt_status"] for clip in clips] == ["failed", None, "succeeded"]
    assert absent == [missing]
