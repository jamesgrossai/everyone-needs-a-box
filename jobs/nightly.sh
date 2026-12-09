#!/usr/bin/env bash
# The night shift: run each job through runjob.py, then send the report.
# Add your own jobs above the report line, and list them in jobs/expected.txt.
# One job failing never stops the rest.
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

python3 tools/runjob.py example -- python3 jobs/example_job.py
python3 tools/runjob.py backup  -- tools/backup.sh

python3 tools/night_report.py
