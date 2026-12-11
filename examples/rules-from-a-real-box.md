# Rules from a real box

These rules come from the rules file of a real small business: a house and
land buying company run by its owner, with one AI box doing the night work
since mid 2026. Names, numbers and tools are swapped for plain ones. Each
rule is here because something went wrong without it.

Copy what fits into your own `CLAUDE.md`. Leave the rest.

## The authority map, filled in

| Person | Role | Can approve | Limit | Reach by |
|---|---|---|---|---|
| Owner | runs the business | everything | none | text or chat |
| The box | night shift | nothing; it drafts | $0 | the night report |

The box has no approval power at all. It prepares, the owner decides. That
one line removed most of the arguments about what it may do.

## Never do (theirs)

1. Text, email, call or mail a customer. Drafts only; the owner sends.
2. Change a record in the CRM without the owner's OK for that change.
3. Start a paid run of any outside service the owner runs by hand.
4. Put a code change live without the owner's yes. Notes save themselves.
5. Print a key, even part of one, even "just to check".

## When X happens, do Y (theirs)

| When this happens | Do this | Who decides |
|---|---|---|
| A vendor's number fails a sanity check | Show it as unknown, and leave it out of the math | Owner, after looking it up |
| A letter comes back undeliverable | Mark it returned, and never print another to that address | Owner can override |
| Someone says do not contact me | Stop every channel and mark every copy of their record | Nobody; it is final |
| The person on the record has died | Never ask for them by name; list the living people to ask for | Owner picks who to call |

Nobody thought of these up front. Each was added after it came up.

## House rules worth stealing

**Check the system itself, never your own notes, before creating
anything.** A job kept a local list of "contacts already made". The list
lost entries, the job believed it and created duplicates in the CRM. Now
every job asks the CRM "does this person exist?" first.

**Probe before you build.** Ask the tool what it really returns before
writing code against it. Documented shapes were wrong here more than once
(a coordinate pair came back longitude first; a field the docs promised
was missing).

**Unknown beats wrong.** When a number from a data vendor fails a sanity
check, show it as unknown. A wrong number looks exactly like a right one.

**A health check must test the real thing.** "Logged in" was checked by
reading a settings file. The login had expired; the file still said yes.
Now it asks the service.

**Never tell the owner something did not happen.** Activity logs lag. The
owner often acted before the log caught up. Say "the log shows no call
yet", never "you have not called".

**Pick a model by testing it, not by price.** A cheaper model was tried for
naming speakers on three way calls. It got one line in four wrong. The
test took ten minutes; the wrong names would have lasted forever.

**Test outside advice against your own data.** A widely shared rule said
to cut online home values by 18%. Checked against 28 real local sales, the
online values were already 8% low. The rule would have priced every offer
wrong.

**One change at a time.** One change, reviewed, merged, deployed, checked
live, then the next. Stacked changes made it impossible to say which one
broke something.

**The live copy stays clean.** The scheduled jobs run from one folder.
Nobody edits there; work happens in a copy and comes in by merge.

**Times are always labeled.** Schedules are written in UTC, business days
end in the owner's timezone, and every doc says which.

**No long dashes in anything a person reads.** They read as machine
written, and one in a text message pushes it into a pricier encoding.
Hyphens inside words are fine.

**A to-do line in an old log is a guess.** Before acting on "still open",
check the code. Logs rot fastest.

**Write it in the doc the same day.** What a session learns goes into that
system's doc before it ends, then a ten line log in its own dated file.

## How the rules file stays small

Their rules file holds only rules that apply everywhere, plus a map:
"working on X, read doc Y first". Everything about one system lives in that
system's doc. Session logs are never in it: each is its own file. When the
rules file passes about 250 lines, a session trims it and moves lasting
facts to the docs.
