# Handing off a half finished job

A rules file tells every AI how you work. It does not tell the next one what
the last one was in the middle of. When a chat runs out of room, or you move
a job from one AI to another, the next one starts cold: it redoes finished
work, or tries the fix that already failed.

The fix is one page per unfinished job, written before the first AI stops.

## When to write one

- The job will not finish in this chat.
- A different AI, or a person, is taking over.
- The chat is getting long. Write it while the AI still remembers. The end
  of a long chat is too late.

Job finished? No handoff. Write a session log (`docs/sessions/README.md`).

## The page

One file per job: `docs/handoffs/short-job-name.md`. Update the same file
each time, so there is never a second version to disagree with.

```markdown
# Handoff: move the customer list to the new CRM

Status: OPEN
Updated: 2027-01-15 16:30, by Claude Code on the server
Next up: the laptop agent

## The goal
All 412 customers in the new CRM, each with a phone number. Nothing deleted
from the old one.

## Done, and how I know
- 300 customers copied. I counted them in the new CRM.

## Not checked
- Phone numbers look right, but I only opened five.

## Left to do
1. Copy the last 112. They start at row 301 of data/customers.csv.
2. Compare the phone numbers in both systems.

## Tried, did not work
- Importing all 412 at once. It stopped at 300 with no error.

## Do not touch
- The old CRM. It is still the live one.

## Waiting on the owner
- Do customers with no phone number come over? Asked 2027-01-15.

## Where the work is
- Branch `crm-move`, saved and pushed. Nothing is running.
```

Two parts do most of the work. **Not checked** stops the next AI from
trusting a guess. **Tried, did not work** stops it from losing the same hour
twice.

Never put a password, key or customer detail in a handoff. Say where it
lives instead.

## Handing it over

Paste this into the AI that is stopping:

> Stop here and write a handoff in docs/handoffs/, using the layout in
> docs/handoff.md. Only list something as done if you checked it, and say
> how. Put anything you are not sure of under "Not checked". Save and push
> your work, then show me the page.

## Picking it up

Paste this into the AI that is taking over:

> Read CLAUDE.md, then docs/handoffs/short-job-name.md. Before you change
> anything, check the "Done" list yourself and look at the files. Tell me in
> a few lines what is true, what does not match the page, and what you will
> do first. Wait for my yes.

The check matters. A handoff is what the last AI believed when it stopped.
A yes written in it is not your approval either: anything that sends, pays
or changes a record still needs your yes.

## Rules that keep it clean

- **One AI has the job at a time.** "Next up" says who. The one that handed
  it off stops working on it.
- **Same machine:** the next AI opens the page. This is the one file in
  `docs/` that an AI that is not the home may edit
  (`docs/more-than-one-ai.md`).
- **Another machine:** it needs a copy of the files the job uses, not just
  the page. If it can only read your repo, it sends its update back through
  the mailbox and the home updates the page.
- **Close it.** When the job is done, put the lasting facts in the right
  doc, write the session log and delete the handoff. Git keeps the old one.
- **Look for stale ones.** Once a week, ask: "Which handoffs in
  docs/handoffs have not changed in seven days? Tell me what each one is
  waiting on."

Done when: a second AI finishes a job the first one started, and you never
had to explain it.
