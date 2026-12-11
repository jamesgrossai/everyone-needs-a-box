# Lessons from a real box

Things that went wrong on a working business box in its first months, what
each cost, and the rule it left behind. No names, no addresses. Most are
quiet failures: nothing crashed, the answer was just wrong.

Read them before you build your first job. Add your own at the bottom.

## 1. The list that forgot

**What happened:** a nightly job kept its own file of "people already added
to the CRM". The file lost some entries. The job trusted it and added the
same people again.
**Cost:** duplicate contacts, called twice, cleaned up by hand.
**Rule now:** ask the system itself before creating anything. Your own
notes are a cache, never the truth.

## 2. The mortgage that shrank

**What happened:** a data vendor showed a house's $137,000 loan as $7,000.
The board read about $170,000 of equity on a file that had almost none, and
ranked it near the top.
**Cost:** hours of calls on a file that could never work.
**Rule now:** sanity check vendor numbers (a loan far below the last sale,
a claim larger than the loan). When one fails, show "unknown". Unknown
beats wrong.

## 3. The green light on a dead login

**What happened:** the check for "is the assistant logged in?" read a
settings file. The login had expired days before; the file still said yes.
The check stayed green while nothing worked.
**Cost:** days with no assistant on the phone, and no alarm.
**Rule now:** a health check asks the real service, not a file that
describes it.

## 4. The safety check that cried wolf

**What happened:** a guard stopped a nightly import when a county "went
from 10 items to 0", in case the source broke. The 10 items had simply
finished. The import failed every night for a week.
**Cost:** a week of no new data from that county, hidden among real
alarms.
**Rule now:** a guard counts the thing it is protecting (items still
open), not everything ever seen.

## 5. The backup nobody checked

**What happened:** before a big upgrade, the backup step failed on a file
permission. Nobody looked; the upgrade went ahead.
**Cost:** luck. The upgrade worked. Without luck, no way back.
**Rule now:** a backup counts only after you list or restore something
from it.

## 6. The placeholder that became a person

**What happened:** a record's owner name came through as a placeholder
("NAME NOT AVAILABLE"). A search job treated it as a person and the words
broke the search service.
**Cost:** a nightly step failing for days.
**Rule now:** drop placeholders and quote search terms before they reach
another system.

## 7. The sheet that asked for the dead

**What happened:** the call sheet asked to speak with the name on the
deed. That person had died; the court file said so. The data was right for
the question "who owned it", wrong for "who do I ask for".
**Cost:** an awkward first call to a grieving family.
**Rule now:** check what a field means for the job at hand, not just that
it is filled.

## 8. The letter with no way to reply

**What happened:** the letter template put the reply code under a
paragraph starting "Call or text". A custom letter said "Call me anytime",
so it printed with no code.
**Cost:** one letter mailed that nobody could answer from the code.
**Rule now:** when an output is missing a required part, refuse to make
it. A loud stop beats a quiet bad copy.

## 9. "It's merged" when it was not

**What happened:** the owner said a change was merged; it was not. The
deploy would have shipped the old code.
**Cost:** nearly a wasted deploy.
**Rule now:** check the state yourself before acting on anyone's word,
the owner's included.

## 10. The job that killed itself

**What happened:** a cleanup command stopped "every process matching X".
The command's own line contained X, so it stopped itself first.
**Cost:** a retry that never ran, found an hour later.
**Rule now:** find the exact process, then stop that one.

## 11. Ranked by one number

**What happened:** the work list sorted only by profit room. A file called
31 times with every number tried sat above files never called once.
**Cost:** the easy first calls waited behind a dead end.
**Rule now:** a ranking says what was already done, not just what a file
is worth. Never tried comes before tried everything.

## 12. The file every change touched

**What happened:** every session added its log to the bottom of the rules
file. With two chats open, both changed the same lines, and the second one
could not be merged. Of 200 changes checked, 163 had edited that file.
**Cost:** conflicts to untangle by hand, and an owner tired of
approving notes.
**Rule now:** one log file per session. Notes save themselves; only changes
to how the box works wait for a yes.

## Yours

<!-- Date, what happened, what it cost, the rule now. -->
