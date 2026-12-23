# Going live: test, show, yes, live, check, undo

How a change to this box goes from an idea to running, with one yes from
you. It works in any chat. There is no button to build.

## What needs your yes

| The change | Your yes? |
|---|---|
| A new session log, a handoff page, a fact you told it to remember, a fact in a system's doc | No. It saves these and tells you |
| `CLAUDE.md`, `docs/tests.md`, `docs/message-tests.md`, `docs/access.md`, `docs/earning-it.md` | Yes. These are the rules |
| Anything that runs: `jobs/`, `tools/`, the schedule, settings, a new connection | Yes |
| Anything that leaves the box: an email, a text, a post, a payment, a record change | Yes, every time, for that item, unless the job earned it (`docs/earning-it.md`) |

If one change has both notes and something that runs, the whole change waits
for your yes. If it is not clear which row fits, it waits.

## The prompt

> Take this change live. Work in a separate copy, not the live folder. Test
> it. Then tell me in two plain sentences what changes for me, what you
> tested, and how you would undo it. Wait for my yes. After my yes, put it
> live and check that the real thing works. If the check fails, undo it and
> tell me what happened.

## The six steps

1. **Test.** In a separate copy (a git branch or worktree), because the
   nightly jobs run from the live folder. Run
   `python3 -m unittest discover tests`, then run the changed job by hand.
   If that job can send or change anything, turn that part off first.
2. **Show.** What changes for you, in plain words. Not a list of files.
3. **Yes.** Your yes covers the version you were shown. If it changes after
   that, it asks again.
4. **Live.** Bring the change into the live folder. One change at a time.
5. **Check.** Look at the real thing: run the job, read its output, open
   the page. "The save worked" is not a check.
6. **Undo.** If the check fails, put the last working version back
   (`git revert`), then check again. Fix it afterward, not while it is
   broken.

## What undo cannot do

Git brings back files. It does not bring back a sent email, a payment or a
record changed in another tool. Those need a yes before, because there is
no after. If a change touches your data, run `tools/backup.sh` first.

## Do I need pull requests?

Working alone with one chat at a time: no. The prompt above is enough.

Use them when two people, or two chats, change the box at the same time. A
pull request keeps each change separate until you say yes. Finish one
before starting the next, and never build one on top of another.
