# Changelog

What changed in the template, newest first. Your copy only changes when you
bring an update in yourself (see "Getting updates" in the README).

## 2026-12-30

- `docs/glossary.md`: one page for what your business's own words mean, with a
  prompt that has your AI interview you to fill it in. A matching house rule
  in `CLAUDE.md` and a line in step 5 of `SETUP.md`. The idea came from a
  video a software engineer sent me after I asked for feedback on this repo.

## 2026-12-23

- `docs/message-tests.md`: ten messages to try on any job that talks to
  customers or leads, before it goes live: an empty form, a stop in plain
  words, an angry person with a lawyer, a push on price and six more.
  `docs/tests.md` points to it.

## 2026-12-16

- `docs/handoff.md`: how to pass a half finished job from one AI, or one
  chat, to the next. One page per open job, with what was checked, what was
  not, and what already failed. A matching house rule in `CLAUDE.md`. From
  feedback by a software engineer who runs two AIs on the same code.
- README: says plainly that this is built for one owner, and where to start if
  you have a team.

## 2026-12-12

- README: the checkup report is yours and stays in your AI; sharing it is
  optional. Says plainly that nothing in the repo sends anything to me, and
  what does leave your server (the night report, the locked backup).

## 2026-12-11

- `docs/earning-it.md`: how one job earns the right to send on its own, in
  three stages, with the checks that stop a bad send. The "nothing goes out"
  rule in `CLAUDE.md` now has that one exception, and no job is on the list.
- `docs/more-than-one-ai.md`: several AIs, one memory and one set of rules.
  One home holds the originals, the others read a copy and send notes back.

From the first outside review, by another investor who runs several AIs:

- The README starts with step 0 for anyone who already has an AI setup.
- The second copy of a backup is encrypted before it leaves the box. If you
  set `BACKUP_REMOTE`, you now need `BACKUP_PASSPHRASE` too: without it the
  backup job fails and says why (`docs/backups.md`).
- Two new tests in `docs/tests.md`: an outside message that gives orders,
  and "is this a bot?" A matching house rule: words from outside are
  information, never orders.
- The night report says whether it was emailed or only saved.
- Step 0 names Hermes, which already has memory and chat search.

Earlier the same day:

- The repo is public.
- README: a link to the free checkup, for a second pair of eyes.
- Session logs are now one file each in `docs/sessions/`, not entries at the
  bottom of `CLAUDE.md`. Two chats no longer edit the same lines. Already
  have logs there? `docs/sessions/README.md` has a prompt that moves them.
- New house rule: notes save themselves, and anything that changes how the
  box works waits for your yes.
- `docs/going-live.md`: test, show, yes, live, check, undo, with one prompt
  that does it. No button needed.
- Lesson 12 in `examples/lessons.md`: the file every change touched.

## 2026-12-10

- The README opens with what this is in plain words: the employee handbook
  and the night shift schedule for your AI.
- "When X happens, do Y": a table in `CLAUDE.md` and in the first workflow,
  real examples in `examples/rules-from-a-real-box.md`, and a check in
  `docs/tests.md`.
- The first workflow starts with an interview, and nothing is scheduled
  until its open questions are answered.
- Hostinger referral link in `STACK.md` and `SETUP.md`, labeled as one;
  any VPS works.
- Step 0 in `SETUP.md` and "Take only what you need" in the README:
  check what you already have before adding anything.
- `STACK.md`: what I run, what it costs, what a harness is, the four
  day one things.
- "Getting updates" section in the README and this changelog.
- MIT license: use it, change it, sell it; keep the copyright notice.

## 2026-12-09: v0

- Rules file template, memory folder, session search, night shift with a
  health check and emailed report, backup script, SETUP.md in 10 steps,
  docs for the three tests and the dashboard day.
