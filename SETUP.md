# Setup

Do these in order. Each step says how you know it is done. Tick them off as
you go. Steps 1 to 5 are week one, 6 to 8 week two, 9 week three, 10 week
four.

## 0. Check what you already have

Already using Claude Code, Codex, Hermes or another AI tool? Do this first, so you
add only what is missing instead of building a second system next to the
first.

Open your AI where you already work and paste:

> Read this repo (link or folder). Then look at what I already have on
> this machine: rules files (CLAUDE.md, AGENTS.md, any global one), memory
> folders, saved notes, scheduled jobs, chat search. For each piece of the
> repo, tell me: already have it, have part of it, or missing. Do not
> install or change anything. Show me the list, and tell me where my
> memory and rules are split across folders or apps.

Then follow only the steps for what is missing. Two things people find
here:

- **Memory split across folders.** Claude Code keeps memory per project
  folder, so a chat in one folder cannot see what another learned. Point
  them all at one rules file and one memory folder.
- **Two of the same thing.** If your tool already keeps memory or searches
  old chats, keep yours and take only the rules that are new. **Hermes**
  does both already, so skip step 6 for it. `tools/session_search.py` only
  reads Claude Code sessions anyway.
- **Several AIs, each with its own notes.** Pick one home for the rules and
  the memory. `docs/more-than-one-ai.md` shows how.

Done when: you have the list, and you know which steps below you can skip.

## 1. A server in your name

- [ ] Buy a small VPS on your own card (2 CPU, 8 GB RAM is plenty; about $15
      a month). Ubuntu 24.04. Any host works; I use Hostinger KVM 2
      ([referral link](https://www.hostinger.com?REFERRALCODE=VUKJAMESIL1F): a discount for you, a
      cut for me, see `STACK.md`).
- [ ] You hold the account and the root password. Nobody else does.

Done when: you can log in over SSH.

## 2. Lock it down

Ask Claude Code to do each of these with you, one at a time, and to show you
the check afterward:

- [ ] A normal user for daily work (not root).
- [ ] SSH keys only; password logins turned off.
- [ ] Firewall on, only SSH open (`ufw`).
- [ ] Automatic security updates (`unattended-upgrades`).

Done when: a password login is refused and `sudo ufw status` shows active.

## 3. Claude Code

- [ ] Buy a Claude plan in your own name.
- [ ] Install Claude Code on the server and log in yourself.

Done when: `claude` opens and answers a question.

## 4. Your copy of this repo

- [ ] On GitHub: "Use this template", name it, keep it **private**.
- [ ] Clone it on the server (for example to `~/box`).
- [ ] `cp .env.example .env` and set `BOX_TZ` to your timezone.

Done when: `python3 -m unittest discover tests` passes.

## 5. Your rules file

Open Claude Code in the repo and say: "Interview me to fill in CLAUDE.md.
Ask one question at a time." It should ask about:

- [ ] The business in 3 to 5 lines.
- [ ] Who approves what, their limits, how to reach them.
- [ ] 3 to 5 things the box must never do.
- [ ] 3 to 5 things that go wrong, and what you do when they do ("When X
      happens, do Y"). Start with the last time something surprised you.

Then do the same for your words. The prompt is in `docs/glossary.md`:

- [ ] About ten words your business uses that an outsider would get wrong.

Done when: `CLAUDE.md` has no empty tables or placeholders, the glossary has
your words in place of the examples, and you would hand both to a new hire.

## 6. Memory and session search

- [ ] Tell Claude Code two or three things about how you like to work. Check
      each landed as a file in `memory/` with a line in `memory/MEMORY.md`.
- [ ] Run `python3 tools/session_search.py search` with a word from an
      earlier session.

Done when: a search finds something you said last week.

## 7. The night shift

- [ ] Run `jobs/nightly.sh` by hand. Read the report it prints.
- [ ] Fill in the email settings in `.env` (your mail provider's SMTP
      details; create the app password yourself and paste it into `.env`,
      never into a chat). Run it again.
- [ ] Add the line from `crontab.example` with `crontab -e`.

Done when: the report arrives in your inbox the next morning without you
doing anything.

## 8. Backups

- [ ] Set `BACKUP_REMOTE` and `BACKUP_PASSPHRASE` in `.env` (see
      `docs/backups.md`).
- [ ] Save the passphrase in your password manager too. Without it the
      second copy cannot be opened.
- [ ] Do one test restore of the second copy into an empty folder.

Done when: you have opened a backup and found your `CLAUDE.md` inside it.

## 9. Your first workflow

- [ ] Fill in `workflows/first-workflow/README.md`: the one repeat task,
      the tools it touches, read or write for each.
- [ ] Have Claude Code interview you about that one task before it builds
      (the prompt is in the same file). Give it an hour. This is the long
      interview; step 5 was the short one.
- [ ] Connect each tool **read only**. You create each key and paste it
      into `.env` yourself.
- [ ] Build it with Claude Code as a job in `jobs/` and run it by hand.
- [ ] Answer every open question on its list. Only then add it to
      `jobs/nightly.sh` and `jobs/expected.txt`.
- [ ] Run the tests in `docs/tests.md` before it gets any write access.

Done when: the night report shows your workflow's results three mornings in
a row.

## 10. Your dashboard and the handoff

- [ ] Build your own dashboard in an afternoon (`docs/dashboard-day.md`).
- [ ] Open Claude Code from your phone.
- [ ] Write down, in `docs/access.md`, everyone who can log in to the
      server and how to remove them.

Done when: you can check on your box from your phone, and you know how to
lock anyone out, including whoever helped you set it up.
