# The first workflow

One repeat task that eats time every week. Plan it here before building.

## The plan (fill in, then get the approver's OK)

- **The task, in one sentence:**
- **Who does it by hand today, and how long does it take:**
- **What "done right" looks like:**
- **One silent failure to catch** (a time this went wrong and nobody
  noticed for days):

| Tool it touches | Read or write | Who holds the admin login |
|---|---|---|
| | read | |

- **What it must never do:**
- **Who approves what it produces:**
- **How the result reaches you:** the night report / a draft to approve

## A worked example: call prep overnight

Built end to end with sample data in `examples/call-prep/`.

A sales team spends 10 to 20 minutes before each call gathering the same
things: who the person is, the last conversation, the numbers, what to say.
The workflow does that overnight for tomorrow's calls.

- Reads (read only): tomorrow's calls from the calendar or CRM, the contact
  record, past notes and call transcripts.
- Writes: one prep page per call into `data/call-prep/YYYY-MM-DD/`, and a
  line in the night report ("12 calls prepped, 2 missing a phone number").
- Never: contacts the person, changes the CRM record.
- Silent failure it checks for: a call on the calendar with no matching
  contact (prep page says so in the first line, and the job counts them).
- Approval: none needed while it only reads and writes pages for the team.
  Writing the prep back into the CRM is a later step, after `docs/tests.md`.

## Build log

<!-- Date, what was built, test results. -->
