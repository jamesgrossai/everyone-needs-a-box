"""Say which jobs ran, which failed and which are stale.

    python3 tools/health_check.py          # print the table, exit 1 if any are red
    python3 tools/health_check.py --json   # the same as JSON

Reads jobs/expected.txt (NAME MAX_AGE_HOURS) and data/health/NAME.json
(written by tools/runjob.py). A job is:
    ok       its last run worked and is fresh enough
    FAILED   its last run exited with an error
    STALE    its last good run is older than allowed (it stopped running)
    NEVER    it has never run on this box
Stale and never are the silent failures: nothing errors, the work just stops.
"""

from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import boxenv  # noqa: E402


def expected() -> list[tuple[str, float]]:
    rows = []
    path = boxenv.ROOT / "jobs" / "expected.txt"
    if not path.is_file():
        return rows
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.split("#")[0].strip()
        if not line:
            continue
        parts = line.split()
        try:
            rows.append((parts[0], float(parts[1]) if len(parts) > 1 else 26.0))
        except ValueError:
            rows.append((parts[0], 26.0))
    return rows


def check(now: datetime | None = None) -> list[dict]:
    now = now or datetime.now(timezone.utc)
    out = []
    for name, max_age in expected():
        path = boxenv.DATA / "health" / f"{name}.json"
        row = {"name": name, "state": "NEVER", "age_hours": None, "detail": "has never run"}
        if path.is_file():
            try:
                rec = json.loads(path.read_text(encoding="utf-8"))
                finished = datetime.fromisoformat(rec["finished"])
                age = (now - finished).total_seconds() / 3600
                row["age_hours"] = round(age, 1)
                if not rec.get("ok"):
                    tail = (rec.get("tail") or ["no output"])[-1]
                    row.update(state="FAILED", detail=f"exit {rec.get('exit')}: {tail}"[:200])
                elif age > max_age:
                    row.update(state="STALE", detail=f"last ran {age:.0f} hours ago (limit {max_age:.0f})")
                else:
                    row.update(state="ok", detail=f"ran {age:.1f} hours ago")
            except (ValueError, KeyError) as e:
                row.update(state="FAILED", detail=f"unreadable health file: {e}")
        out.append(row)
    return out


def main(argv: list[str]) -> int:
    rows = check()
    if "--json" in argv:
        print(json.dumps(rows, indent=2))
    else:
        for r in rows:
            print(f"{r['state']:<7} {r['name']:<20} {r['detail']}")
        if not rows:
            print("No jobs listed in jobs/expected.txt.")
    return 0 if all(r["state"] == "ok" for r in rows) else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
