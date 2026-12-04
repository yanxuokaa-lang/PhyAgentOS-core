"""Export this run's native camera clips with the adapter's acceptance utility."""
import json
from pathlib import Path
import subprocess
import sys

run = Path(__file__).resolve().parent
metadata = json.loads((run / "metadata.json").read_text())
subprocess.run([sys.executable, str(Path(__file__).resolve().parents[3] /
                "examples/forge-adapters/isaacsim_lab/scripts/compile_live_video.py"),
                str(run), "--output", metadata["planned_video"]], check=True)
