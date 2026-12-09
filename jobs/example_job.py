"""An example nightly job. Replace it with your first workflow.

It shows the pattern every job follows:
  1. Read something (here: what changed in this repo in the last day).
  2. Print "REPORT: ..." lines for anything you want in the morning email.
  3. Exit 0 when it worked, anything else when it did not. Never exit 0 on a
     failure: a job that fails quietly is worse than one that fails loudly.

It reads only. A job that sends, pays or changes a record needs an approval
step first (see CLAUDE.md).
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    try:
        out = subprocess.run(
            ["git", "log", "--since=24 hours ago", "--pretty=%s"],
            cwd=ROOT, capture_output=True, text=True, check=True,
        ).stdout
    except (OSError, subprocess.CalledProcessError) as e:
        print(f"git log failed: {e}", file=sys.stderr)
        return 1
    changes = [ln for ln in out.splitlines() if ln.strip()]
    print(f"REPORT: {len(changes)} change(s) saved to this box in the last day.")
    for subject in changes[:5]:
        print(f"REPORT:   {subject}")
    memories = len(list((ROOT / "memory").glob("*.md"))) - 2  # minus README and the index
    print(f"REPORT: {max(memories, 0)} fact(s) in memory.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
