"""Write the night report and email it, if email is set up.

    python3 tools/night_report.py            # write and send
    python3 tools/night_report.py --no-send  # write only

The report is plain text: what needs you first (failed, stale, never run),
then what each job said, then what ran. It is saved to
data/night/YYYY-MM-DD.txt either way. Email needs SMTP_HOST, REPORT_TO and
REPORT_FROM in .env; without them the file is the report.

It only ever emails REPORT_TO. It is a report to you, never a message to a
customer.
"""

from __future__ import annotations

import json
import os
import smtplib
import sys
from datetime import datetime
from email.message import EmailMessage
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import boxenv  # noqa: E402
import health_check  # noqa: E402


def mail_settings() -> tuple[str, str, str]:
    host, to, sender = (os.environ.get(k, "") for k in ("SMTP_HOST", "REPORT_TO", "REPORT_FROM"))
    return host, to, sender


def build(now: datetime | None = None, emailing: bool = False) -> tuple[str, str]:
    tz = boxenv.tz()
    now = now or datetime.now(tz)
    rows = health_check.check()
    red = [r for r in rows if r["state"] != "ok"]
    lines = [f"Night report, {now.strftime('%A %Y-%m-%d %H:%M')} ({tz.key})", ""]
    if red:
        lines.append("NEEDS YOU")
        for r in red:
            lines.append(f"  {r['state']}: {r['name']}, {r['detail']}")
    else:
        lines.append("Every job ran. Nothing needs you.")
    lines.append("")
    said = False
    for r in rows:
        path = boxenv.DATA / "health" / f"{r['name']}.json"
        if not path.is_file():
            continue
        try:
            rec = json.loads(path.read_text(encoding="utf-8"))
        except ValueError:
            continue
        if rec.get("report"):
            if not said:
                lines.append("WHAT THE BOX DID")
                said = True
            lines.append(f"  {r['name']}:")
            lines.extend(f"    {ln}" for ln in rec["report"])
    if said:
        lines.append("")
    lines.append("JOBS")
    for r in rows:
        lines.append(f"  {r['state']:<7} {r['name']:<20} {r['detail']}")
    if emailing:
        where = f"This report is emailed only to {os.environ.get('REPORT_TO', '')}."
    else:
        where = "This report was saved on the box, not emailed."
    lines += ["", f"Written by your box. {where}"]
    subject = f"Night report {now.strftime('%Y-%m-%d')}: " + (
        f"{len(red)} need you" if red else "all good"
    )
    return subject, "\n".join(lines) + "\n"


def send(subject: str, body: str) -> str:
    host, to, sender = mail_settings()
    if not (host and to and sender):
        return "not sent (email is not set up in .env)"
    msg = EmailMessage()
    msg["Subject"], msg["From"], msg["To"] = subject, sender, to
    msg.set_content(body)
    with smtplib.SMTP(host, int(os.environ.get("SMTP_PORT") or 587), timeout=30) as smtp:
        smtp.starttls()
        if os.environ.get("SMTP_USER"):
            smtp.login(os.environ["SMTP_USER"], os.environ.get("SMTP_PASSWORD", ""))
        smtp.send_message(msg)
    return f"sent to {to}"


def main(argv: list[str]) -> int:
    boxenv.load_env()
    subject, body = build(emailing="--no-send" not in argv and all(mail_settings()))
    out = boxenv.DATA / "night"
    out.mkdir(parents=True, exist_ok=True)
    path = out / f"{datetime.now(boxenv.tz()).strftime('%Y-%m-%d')}.txt"
    path.write_text(f"{subject}\n\n{body}", encoding="utf-8")
    print(body)
    if "--no-send" in argv:
        print(f"Saved to {path}; not sent (--no-send).")
        return 0
    try:
        print(f"Saved to {path}; {send(subject, body)}.")
    except (OSError, smtplib.SMTPException) as e:
        print(f"Saved to {path}; EMAIL FAILED: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
