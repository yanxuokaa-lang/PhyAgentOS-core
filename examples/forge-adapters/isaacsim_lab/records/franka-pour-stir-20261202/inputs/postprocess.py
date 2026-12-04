"""Extract actual phase evidence, measure recorded motion and compile the camera clips."""
from datetime import datetime
from pathlib import Path
import argparse
import json
import subprocess
import sys
from zoneinfo import ZoneInfo


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run", type=Path, nargs="?", default=Path(__file__).resolve().parent)
    args = parser.parse_args()
    run = args.run.resolve()
    stamp = datetime.now(ZoneInfo("Asia/Shanghai")).strftime("%Y%m%d-%H%M%S-%f")
    receipt = run / ("postprocessing-receipts.json" if not (run / "postprocessing-receipts.json").exists()
                     else f"postprocessing-receipts-{stamp}.json")
    records = []
    steps = [
        ("extract_terminal_evidence", []),
        ("measure_phase_motion", ["--source", str(run), "--output", str(run / "phase-motion-measurements.json")]),
        ("analyze_stir_feedback", []),
        ("compile_live_video", []),
        ("measure_video_cadence", [str(run), str(run / "video-cadence.json")]),
    ]
    for name, arguments in steps:
        command = [sys.executable, str(run / (name + ".py")), *arguments]
        stdout = run / f"{name}-{stamp}.stdout.log"
        stderr = run / f"{name}-{stamp}.stderr.log"
        started = datetime.now(ZoneInfo("Asia/Shanghai"))
        with stdout.open("x") as output, stderr.open("x") as errors:
            result = subprocess.run(command, stdout=output, stderr=errors)
        ended = datetime.now(ZoneInfo("Asia/Shanghai"))
        records.append(dict(argv=command, started_at=started.isoformat(), ended_at=ended.isoformat(),
                            returncode=result.returncode, stdout=str(stdout), stderr=str(stderr)))
        receipt.write_text(json.dumps(records, indent=2, ensure_ascii=False) + "\n")
        print(f"{name}: {result.returncode}", flush=True)
    return next((record["returncode"] for record in records if record["returncode"]), 0)


if __name__ == "__main__":
    raise SystemExit(main())
