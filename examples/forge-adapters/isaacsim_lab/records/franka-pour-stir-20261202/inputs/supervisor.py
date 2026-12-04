import datetime
import json
import os
from pathlib import Path
import subprocess
import traceback
from zoneinfo import ZoneInfo

RUN = Path(__file__).resolve().parent
REPOSITORY = Path("/home/yanxu/PhyAgentOS-forge")
ARGV = [str(REPOSITORY / ".venv/bin/python"), "-u", str(RUN / "launch.py")]
RECEIPT = RUN / "launch-receipt.json"


def timestamp():
    return datetime.datetime.now(ZoneInfo("Asia/Shanghai")).isoformat()


def main():
    receipt = {
        "argv": ARGV,
        "cwd": str(REPOSITORY),
        "supervisor_pid": os.getpid(),
        "supervisor_started_at": timestamp(),
        "launcher_pid": None,
        "started_at": None,
        "ended_at": None,
        "exit_code": None,
        "status": "starting",
    }

    def save():
        RECEIPT.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    child = None
    with (RUN / "supervisor.log").open("a", encoding="utf-8", buffering=1) as log:
        try:
            save()
            child = subprocess.Popen(ARGV, cwd=REPOSITORY, stdin=subprocess.DEVNULL,
                                     stdout=log, stderr=subprocess.STDOUT)
            receipt.update(launcher_pid=child.pid, started_at=timestamp(), status="running")
            save()
            print(f"{receipt['started_at']} launcher pid={child.pid}", file=log)
            code = child.wait()
            receipt.update(ended_at=timestamp(), exit_code=code, status="exited")
            save()
            print(f"{receipt['ended_at']} launcher returncode={code}", file=log)
            return code
        except Exception as exc:
            receipt.update(status="supervisor_error", supervisor_error=repr(exc),
                           supervisor_ended_at=timestamp())
            if child is not None:
                code = child.poll()
                if code is not None:
                    receipt.update(ended_at=timestamp(), exit_code=code)
            save()
            traceback.print_exc(file=log)
            raise


if __name__ == "__main__":
    raise SystemExit(main())
