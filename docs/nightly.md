# Nightly jobs, the night report and health

## How it works

`jobs/nightly.sh` runs from cron once a night. Each job runs through
`tools/runjob.py`, which records how it went in `data/health/NAME.json` and
keeps the output in `data/logs/NAME.log`. Then `tools/night_report.py`
writes the report to `data/night/YYYY-MM-DD.txt` and emails it to you.

## Adding a job

1. Write it in `jobs/`. Follow `jobs/example_job.py`: read, print
   `REPORT: ...` lines for the morning email, exit 0 only when it worked.
2. Add a line to `jobs/nightly.sh`:
   `python3 tools/runjob.py NAME -- python3 jobs/your_job.py`
3. Add `NAME 26` to `jobs/expected.txt` (26 = hours before it counts as
   stale for a nightly job).

## Loud and silent failures

A loud failure throws an error: the job exits non zero and the report says
FAILED. A silent failure throws nothing: the job stopped running (STALE,
NEVER), or it ran and its answer is wrong. The health check catches the
first kind of silence. For the second, give each job one sanity check on
its own output ("had 40 yesterday, 0 today" is a failure, not a quiet day)
and exit non zero when it trips.

## Commands

    jobs/nightly.sh                         # run the whole night by hand
    python3 tools/health_check.py           # which jobs are ok, failed, stale
    python3 tools/night_report.py --no-send # build the report without email

## Gotchas

<!-- Add what you learn here. -->
