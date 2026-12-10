"""Call prep overnight: a worked example of a real nightly job.

For every call on tomorrow's list it writes one prep page with who the
person is, the last conversations, the numbers and what is missing, into
data/call-prep/YYYY-MM-DD/. It reads only and contacts nobody.

    python3 examples/call-prep/call_prep.py [--source DIR] [--date YYYY-MM-DD]

--source is a folder with calls.json, contacts.json and notes.json (the
sample folder by default). In your box, swap load() for reads from your
calendar and CRM, read only. Everything else stays the same.

The silent failure it catches: a call on the calendar with no matching
contact. That page says so in its first line, the night report counts it,
and the job exits 1 so the health check shows it.
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import boxenv  # noqa: E402


def load(source: Path) -> tuple[list, dict, dict]:
    def read(name):
        return json.loads((source / name).read_text(encoding="utf-8"))
    return read("calls.json"), read("contacts.json"), read("notes.json")


def money(value) -> str:
    return "unknown" if value is None else f"${value:,.0f}"


def page(call: dict, contact: dict | None, notes: list) -> tuple[str, list[str]]:
    """Return the page text and the list of gaps found."""
    if contact is None:
        gap = f"no contact matches {call['contact_id']}"
        return f"# MISSING CONTACT: {gap}\n\n{call['time']}  {call['topic']}\n", [gap]
    gaps = []
    if not contact.get("phone"):
        gaps.append("no phone number")
    nums = contact.get("numbers", {})
    asking, owed = nums.get("asking"), nums.get("owed")
    if asking is None or owed is None:
        gaps.append("numbers incomplete")
    lines = [f"# {call['time']}  {contact['name']}", "",
             f"Topic: {call['topic']}",
             f"Property: {contact.get('property') or 'unknown'}",
             f"Phone: {contact.get('phone') or 'MISSING'}", "",
             "## Numbers",
             f"Asking {money(asking)}, owed {money(owed)}"]
    if asking is not None and owed is not None:
        lines.append(f"Room {money(asking - owed)}")
    lines += ["", "## Last conversations"]
    recent = sorted(notes, key=lambda n: n["date"], reverse=True)[:3]
    lines += [f"- {n['date']}: {n['text']}" for n in recent] or ["- none: this is a first call"]
    if gaps:
        lines += ["", "## Missing", *[f"- {g}" for g in gaps]]
    return "\n".join(lines) + "\n", gaps


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", type=Path, default=HERE / "sample")
    ap.add_argument("--date", help="the day to prep (default: tomorrow)")
    args = ap.parse_args(argv)
    day = args.date or (datetime.now(boxenv.tz()).date() + timedelta(days=1)).isoformat()
    date.fromisoformat(day)
    try:
        calls, contacts, notes = load(args.source)
    except (OSError, ValueError) as e:
        print(f"could not read the call list: {e}", file=sys.stderr)
        return 1
    todays = sorted((c for c in calls if c["date"] == day), key=lambda c: c["time"])
    out = boxenv.DATA / "call-prep" / day
    out.mkdir(parents=True, exist_ok=True)
    missing_contact = gaps_total = 0
    for call in todays:
        contact = contacts.get(call["contact_id"])
        text, gaps = page(call, contact, notes.get(call["contact_id"], []))
        missing_contact += contact is None
        gaps_total += len(gaps)
        name = f"{call['time'].replace(':', '')}-{call['contact_id']}.md"
        (out / name).write_text(text, encoding="utf-8")
    print(f"REPORT: {len(todays)} call(s) prepped for {day}, {gaps_total} gap(s) to fill.")
    if missing_contact:
        print(f"REPORT: {missing_contact} call(s) have no matching contact. Check the calendar.")
    return 1 if missing_contact else 0


if __name__ == "__main__":
    raise SystemExit(main())
