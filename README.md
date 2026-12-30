# Everyone Needs a Box

**The employee handbook and the night shift schedule for your AI.**

Claude Code is the worker. This repo is what you hand it on the first day:

- **The handbook:** your rules, who approves what, what it never does, and
  what it should remember.
- **The night shift schedule:** the jobs it runs while you sleep, and the
  report waiting for you in the morning.

It all lives on a small server of your own, and it starts with one job that
works every night.

This is a template. Copy it into your own GitHub account ("Use this
template"), keep it private, and make it yours. Nobody else can see or
change your copy.

## Built for one owner

This is set up for one person who approves everything. Have a team? Start
with one box for one person who owns one process. Let everyone else read
what it makes and send in notes, but keep one person approving changes.
Keep pay, the books and HR off it.

## Already have an AI setup? Start here

You may have half of this already: a rules file, a memory, chat search, a
few jobs. Do not build a second system next to the first. Paste this into
the AI you already use:

> Read https://github.com/jamesgrossai/everyone-needs-a-box and do only
> step 0 of SETUP.md. Compare it with what I already have. Do not install
> or change anything. Show me what I have, what I have part of, and what is
> missing.

Then add only what is missing. Starting from nothing? Skip to "Start here"
below.

## What is in it

| File | What it is for |
|---|---|
| `STACK.md` | What I run, what each tool costs, and what you need on day one. Start here if you are new to this. |
| `CLAUDE.md` | Your rules file. Claude Code reads it every session: who approves what, what it never does, what to do when something goes wrong, where things are. |
| `memory/` | Facts your box remembers across sessions, one per file. |
| `docs/` | One doc per system, so nothing lives only in someone's head. |
| `docs/glossary.md` | What your business's own words mean, so the AI stops guessing. |
| `docs/more-than-one-ai.md` | Running several AIs on one business? How they share one memory and one set of rules. |
| `docs/handoff.md` | Handing a half finished job from one AI, or one chat, to the next. |
| `docs/earning-it.md` | How one job moves from drafts you read to sending on its own, and what stops it. |
| `tools/session_search.py` | Search every past Claude Code session: what you asked, what was answered, what was run. |
| `jobs/nightly.sh` | The night shift: runs your jobs, then emails you a report. |
| `tools/health_check.py` | Says which jobs ran, failed or quietly stopped. |
| `tools/backup.sh` | Backs up the repo, your data and your session history, and encrypts the copy that leaves the box. |
| `workflows/first-workflow/` | Where your first real workflow is planned, tested and built. |

Everything is plain Python and shell from the standard library. Nothing to
install beyond Python 3.9+, git and Claude Code.

## Start here

New to this? Read `STACK.md` first: what a harness is and the four things
you need. Then follow `SETUP.md` from top to bottom. It takes about a day,
spread over the first two weeks.

## Want a second pair of eyes?

https://jamesgross.ai/recipe/ has a free checkup prompt: your own AI
compares this repo with how you work and writes you a short report. The
report is yours and stays in your AI. If you want my take, you can paste
it on that page and I'll tell you what I'd build first. I read every one
myself.

Nothing in this repo sends anything to me. The only things that leave
your server are the night report, emailed to the address you set, and the
locked backup, copied to the place you choose.

## The rules this box is built on

1. You own it: the server, the keys, the files. Rent the model, own the box.
2. Nothing goes out without your approval. A job can earn more, one at a
   time (`docs/earning-it.md`).
3. Read only first. Write access is earned, one tool at a time.
4. If it is not written down, it does not exist.
5. A job that fails quietly is worse than one that fails loudly.

## Getting updates

This template gets better over time. Your copy does not change on its own,
so nothing you built is ever overwritten. To see what is new, read
`CHANGELOG.md` here, then ask Claude Code on your box:

> Add https://github.com/jamesgrossai/everyone-needs-a-box as a remote called
> `upstream`, show me what changed since my copy, and bring in only the
> parts I pick. Never touch my CLAUDE.md, glossary, memory or .env.

## License

MIT. Use it, change it, sell what you build with it. Keep the copyright
notice in `LICENSE`.
