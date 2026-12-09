"""Run one job and record how it went, so the night report and the health
check can tell what ran, what failed and what never started.

    python3 tools/runjob.py NAME -- COMMAND [ARGS...]

Writes data/health/NAME.json: started, finished, ok, exit code and the last
lines of output. The job's full output goes to data/logs/NAME.log (last run
only). Exits with the job's own exit code, so cron mail still works.

A job that wants to say something in the night report prints lines starting
with "REPORT: ". Everything else stays in the log.
"""

from __future__ import annotations

import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import boxenv  # noqa: E402


def main(argv: list[str]) -> int:
    if len(argv) < 3 or argv[1] != "--":
        print(__doc__, file=sys.stderr)
        return 2
    name, cmd = argv[0], argv[2:]
    boxenv.load_env()
    health = boxenv.DATA / "health"
    logs = boxenv.DATA / "logs"
    health.mkdir(parents=True, exist_ok=True)
    logs.mkdir(parents=True, exist_ok=True)
    started = datetime.now(timezone.utc)
    try:
        proc = subprocess.run(
            cmd, cwd=boxenv.ROOT, capture_output=True, text=True, errors="replace"
        )
        code, out = proc.returncode, (proc.stdout or "") + (proc.stderr or "")
    except OSError as e:
        code, out = 127, f"could not start: {e}\n"
    finished = datetime.now(timezone.utc)
    (logs / f"{name}.log").write_text(out, encoding="utf-8")
    lines = [ln for ln in out.splitlines() if ln.strip()]
    record = {
        "name": name,
        "command": " ".join(cmd),
        "started": started.isoformat(timespec="seconds"),
        "finished": finished.isoformat(timespec="seconds"),
        "seconds": round((finished - started).total_seconds(), 1),
        "ok": code == 0,
        "exit": code,
        "report": [ln[8:].strip() for ln in lines if ln.startswith("REPORT: ")],
        "tail": lines[-5:],
    }
    (health / f"{name}.json").write_text(json.dumps(record, indent=2), encoding="utf-8")
    return code


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
