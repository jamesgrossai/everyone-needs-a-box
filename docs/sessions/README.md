# Session logs

One file per session, so two chats never edit the same log.

After real work, add a new file here: `YYYY-MM-DD-short-title.md`.

```markdown
# YYYY-MM-DD: title

What changed, in a line or two.
Still open: what is not finished, or "nothing".
```

## Rules

- At most 10 lines. The system's doc in `docs/` carries the facts; the log
  says when and what is left.
- Never add a log to `CLAUDE.md`, and keep no index of the logs. A list that
  every session edits brings the conflicts right back.
- Never put a password, key or token in a log.
- A log is a snapshot. Before acting on an old "still open" line, check
  whether it is still true.

To catch up, ask: "Read the newest five files in docs/sessions and tell me
what is still open."

## Already have logs at the bottom of CLAUDE.md?

Paste this:

> Move every session log in CLAUDE.md, word for word, into
> docs/sessions/archive.md. First check that any lasting fact in them is
> already in the right doc in docs/. Show me the change before you save it.
