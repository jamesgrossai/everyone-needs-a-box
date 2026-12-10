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

### When X happens, do Y

What goes wrong in this task, and what does the person doing it today do
about it? One row each. "Ask me" is a fine answer.

| When this happens | Do this | Who decides |
|---|---|---|
| | | |

### The interview

Paste this into Claude Code before it builds anything:

> Interview me about this one task, one question at a time. Walk through the
> last three times it was done: what came in, what was checked, what was
> decided and why. For each step ask what goes wrong there and what we do
> when it does. Fill in this file as we go. Keep a list called "Open
> questions" of everything I could not answer. Do not build yet.

### Open questions

Nothing goes on a schedule while this list has anything on it.

- [ ]

## How each run works

1. Read where the last run stopped.
2. Check the rules: `CLAUDE.md`, then the table above.
3. Take the next step it is allowed to take.
4. Log what it did, and what comes next.

Rules are how you work. The log is what happened last. A job needs both, or
it repeats itself.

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
- When X happens, do Y:

  | When this happens | Do this | Who decides |
  |---|---|---|
  | A call has no matching contact | Say so in the first line of the page, count it, end the job as failed | Whoever owns the call |
  | The contact has no phone number | Write the page anyway, list the gap | Whoever owns the call |
  | A dollar figure is missing | Write "unknown" and do no math with it | Whoever owns the call |

- Approval: none needed while it only reads and writes pages for the team.
  Writing the prep back into the CRM is a later step, after `docs/tests.md`.

## Build log

<!-- Date, what was built, test results. -->
