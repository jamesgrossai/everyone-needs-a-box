# Dashboard day

Build your own dashboard in an afternoon, once the night shift has run for
a week and there is something real to show.

## The prompt

Open Claude Code in this repo and say, in your own words:

> Build me a one page dashboard on this server. It shows [your panels]. It
> reads from the files in `data/` [and these tools, read only]. Put it
> behind a login. Plan it first and show me the plan.

## Panels to pick from (start with two)

- **Last night:** the newest file in `data/night/`.
- **Waiting on me:** drafts to approve, replies to send.
- **My numbers:** the few you check every day.
- **Health:** `python3 tools/health_check.py --json`.

## Three rules it must meet

1. **Behind a login, never public.** No page loads without signing in.
2. **It reads.** Anything that sends or changes a record goes through an
   approval step, never a bare button.
3. **No keys in the page.** Keys stay in `.env` on the server; the browser
   never sees one.

Ask Claude Code to prove each rule to you before you call it done (open
the page in a private window; view the page source and search for a key).
