import datetime
import json
import os
from pathlib import Path
import subprocess
import tempfile
import time

run = Path(__file__).resolve().parent
settings = Path.home() / ".PhyAgentOS/config.json"
metadata_path = run / "metadata.json"
metadata = json.loads(metadata_path.read_text())
command = json.loads((run / "command.json").read_text())
env = {**os.environ, "PYTHONPATH": metadata["pythonpath"], "OMNI_KIT_ACCEPT_EULA": "YES"}
data = json.loads(settings.read_text())
verification = data.setdefault("agents", {}).setdefault("verification", {})
verification.pop("max_replans_per_episode", None)
verification["maxReplansPerEpisode"] = metadata["max_replans_per_episode"]
for camel, snake in [("maxAgentProviderRetries", "max_agent_provider_retries"),
                     ("agentProviderRetryDelayS", "agent_provider_retry_delay_s")]:
    verification.pop(snake, None)
    verification[camel] = metadata[snake]
fd, temporary_name = tempfile.mkstemp(prefix=".isaac-replay-", suffix=".json", dir=settings.parent)
temporary = Path(temporary_name)
try:
    with os.fdopen(fd, "w") as handle:
        json.dump(data, handle)
    command[4:4] = ["--config", str(temporary)]
    command[2:4] = [str(run / "host_with_replay_timeout.py")]
    report = run / "acceptance.json"
    for attempt in range(1, 7):
        with (run / "host.log").open("a") as log:
            host = subprocess.Popen(command, env=env, stdin=subprocess.DEVNULL, stdout=log, stderr=subprocess.STDOUT)
        metadata.update(host_pid=host.pid, creation_attempt=attempt,
                        started_at=datetime.datetime.now().astimezone().isoformat())
        metadata_path.write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + "\n")
        status = host.wait()
        if not report.exists():
            break
        result = json.loads(report.read_text())
        message = str(result.get("agent_response", "")).lower()
        if result.get("tasks") or "service is temporarily unavailable" not in message or attempt == 6:
            break
        report.replace(run / f"acceptance-creation-{attempt}.json")
        time.sleep(20)
finally:
    temporary.unlink(missing_ok=True)
raise SystemExit(status)
