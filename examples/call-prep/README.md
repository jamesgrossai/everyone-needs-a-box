# Worked example: call prep overnight

A sales team spends 10 to 20 minutes before each call pulling the same
things together. This job does it overnight. It is the first workflow
`workflows/first-workflow/README.md` describes, built end to end, with
made up sample data so you can run it today.

## Try it

```bash
python3 examples/call-prep/call_prep.py --date 2027-01-12
ls data/call-prep/2027-01-12/
```

Three calls are on that day. One has no phone number, one has no notes and
no numbers yet, one has no contact at all. The job writes three pages,
prints two `REPORT:` lines and exits 1, because a call with no contact is
the silent failure this job exists to catch.

## Put it on the night shift

Add it to `jobs/nightly.sh` above the report line:

```bash
python3 tools/runjob.py call-prep -- python3 examples/call-prep/call_prep.py
```

and a line `call-prep 26` to `jobs/expected.txt`, so the health check says
when it stops running.

## Make it yours

1. Ask Claude Code to replace `load()` with reads from your calendar and
   CRM. **Read only.** Probe each one first and write what it returns into
   `docs/`.
2. Keep the rest: one page per call, gaps listed, a count in the night
   report, a loud exit when something is missing.
3. Only after the three tests in `docs/tests.md` pass, consider letting it
   write the prep back into the CRM. Until then the pages are the product.

## The plan, filled in

- **Task:** a prep page for every call tomorrow.
- **By hand today:** 10 to 20 minutes a call.
- **Done right:** every call has a page by 7am, gaps named.
- **Silent failure:** a call with no matching contact, found by nobody
  until the call starts.
- **Touches:** calendar (read), CRM (read), `data/call-prep/` (write).
- **Never:** contacts the person, changes a record.
- **Approves:** nothing needed while it only writes pages for the team.
