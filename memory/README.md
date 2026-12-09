# Memory

Facts this box should remember across sessions. One fact per file, so a
fact can be fixed or deleted without touching the rest.

## A memory file

```markdown
---
name: short-kebab-case-name
description: one line, used to decide if this is relevant
type: user | feedback | project | reference
---

The fact. For feedback and project memories, add:

**Why:** the reason behind it.
**How to apply:** what to do differently because of it.
```

## The four types

- `user`: who you are, how you work, what you prefer.
- `feedback`: a correction or a confirmed way of doing something, with why.
- `project`: ongoing work, goals and decisions that the code does not show.
  Write real dates (2027-01-15), never "next week".
- `reference`: where something lives (a URL, a dashboard, a ticket id).

## Rules

- After writing a file, add one line to `MEMORY.md`:
  `- [Title](file.md): one line hook`. `MEMORY.md` is only the index.
- Before saving, check for a file that already covers it and update that.
- Delete a memory that turns out to be wrong.
- Never put a password, key or token in memory.
- Do not save what the repo already records (code, docs, git history).
