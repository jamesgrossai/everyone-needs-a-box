"""Smoke tests: run with  python3 -m unittest discover tests"""

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]


def run(args, root, **env):
    full = {**os.environ, "BOX_ROOT": str(root), **env}
    return subprocess.run([sys.executable, *args], cwd=REPO, env=full, capture_output=True, text=True)


class BoxTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "jobs").mkdir()

    def tearDown(self):
        self.tmp.cleanup()

    def test_session_search_finds_what_was_said(self):
        proj = self.root / "projects" / "demo"
        proj.mkdir(parents=True)
        rows = [
            {"type": "custom-title", "customTitle": "Pricing talk"},
            {"type": "user", "timestamp": "2027-01-05T15:00:00Z",
             "message": {"content": "<system-reminder>ignore</system-reminder>What is our refund rule?"}},
            {"type": "assistant", "timestamp": "2027-01-05T15:00:05Z",
             "message": {"content": [
                 {"type": "thinking", "thinking": "secret zebra"},
                 {"type": "text", "text": "Refunds within 30 days, approved by the owner."},
                 {"type": "tool_use", "name": "Bash", "input": {"command": "grep refund docs/*.md"}},
             ]}},
        ]
        (proj / "abc12345-0000.jsonl").write_text("\n".join(json.dumps(r) for r in rows))
        env = {"CLAUDE_PROJECTS_DIR": str(self.root / "projects")}
        out = run(["tools/session_search.py", "search", "refund", "owner"], self.root, **env)
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertIn("Pricing talk", out.stdout)
        self.assertIn("claude:", out.stdout)
        cmd = run(["tools/session_search.py", "search", "--role", "cmd", "grep"], self.root, **env)
        self.assertIn("cmd:", cmd.stdout)
        hidden = run(["tools/session_search.py", "search", "--any", "zebra", "ignore"], self.root, **env)
        self.assertIn("No matches", hidden.stdout)

    def test_runjob_and_health(self):
        (self.root / "jobs" / "expected.txt").write_text("good 26\nbad 26\nold 26\nmissing 26\n")
        ok = run(["tools/runjob.py", "good", "--", sys.executable, "-c", "print('REPORT: 3 done')"], self.root)
        self.assertEqual(ok.returncode, 0)
        bad = run(["tools/runjob.py", "bad", "--", sys.executable, "-c", "import sys; print('boom'); sys.exit(3)"], self.root)
        self.assertEqual(bad.returncode, 3)
        stale = datetime.now(timezone.utc) - timedelta(hours=50)
        (self.root / "data" / "health" / "old.json").write_text(
            json.dumps({"ok": True, "finished": stale.isoformat(), "exit": 0})
        )
        res = run(["tools/health_check.py", "--json"], self.root)
        self.assertEqual(res.returncode, 1)
        states = {r["name"]: r["state"] for r in json.loads(res.stdout)}
        self.assertEqual(states, {"good": "ok", "bad": "FAILED", "old": "STALE", "missing": "NEVER"})

        rep = run(["tools/night_report.py", "--no-send"], self.root, SMTP_HOST="")
        self.assertEqual(rep.returncode, 0, rep.stderr)
        self.assertIn("NEEDS YOU", rep.stdout)
        self.assertIn("3 done", rep.stdout)
        self.assertIn("FAILED: bad", rep.stdout)

    def test_all_green_report(self):
        (self.root / "jobs" / "expected.txt").write_text("good 26\n")
        run(["tools/runjob.py", "good", "--", sys.executable, "-c", "print('hi')"], self.root)
        rep = run(["tools/night_report.py", "--no-send"], self.root, SMTP_HOST="")
        self.assertIn("Nothing needs you", rep.stdout)
        self.assertEqual(run(["tools/health_check.py"], self.root).returncode, 0)

    def test_report_says_whether_it_was_emailed(self):
        (self.root / "jobs" / "expected.txt").write_text("")
        rep = run(["tools/night_report.py"], self.root, SMTP_HOST="", REPORT_TO="", REPORT_FROM="")
        self.assertEqual(rep.returncode, 0, rep.stderr)
        self.assertIn("saved on the box, not emailed", rep.stdout)
        # Set up, but the mail server is unreachable: no real email goes out.
        mail = {"SMTP_HOST": "127.0.0.1", "SMTP_PORT": "1", "REPORT_FROM": "box@example.com"}
        rep = run(["tools/night_report.py"], self.root, REPORT_TO="me@example.com", **mail)
        self.assertEqual(rep.returncode, 1)
        self.assertIn("emailed only to me@example.com", rep.stdout)
        self.assertIn("EMAIL FAILED", rep.stderr)

    def backup(self, passphrase):
        """Run tools/backup.sh with a stand-in rclone that copies to a folder."""
        remote = self.root.parent / f"{self.root.name}-remote"
        remote.mkdir(exist_ok=True)
        self.addCleanup(shutil.rmtree, remote, True)
        fake = self.root / "bin"
        fake.mkdir(exist_ok=True)
        (fake / "rclone").write_text('#!/bin/sh\ncp "$2" "$3"\n')
        (fake / "rclone").chmod(0o755)
        (self.root / ".env").write_text("SMTP_PASSWORD=not-a-real-key\n")
        for i in range(5):
            (self.root / f"note{i}.md").write_text("hello")
        gnupg = self.root / "gnupg"
        gnupg.mkdir(mode=0o700, exist_ok=True)
        env = {**os.environ, "BOX_ROOT": str(self.root), "BACKUP_REMOTE": str(remote),
               "BACKUP_PASSPHRASE": passphrase, "GNUPGHOME": str(gnupg),
               "CLAUDE_PROJECTS_DIR": str(self.root / "none"),
               "PATH": f"{fake}:{os.environ['PATH']}"}
        res = subprocess.run(["bash", str(REPO / "tools" / "backup.sh")], env=env,
                             capture_output=True, text=True)
        return res, remote, env

    def test_backup_never_leaves_unencrypted(self):
        res, remote, _ = self.backup("")
        self.assertNotEqual(res.returncode, 0)
        self.assertIn("BACKUP_PASSPHRASE", res.stderr)
        self.assertEqual(list(remote.iterdir()), [])
        self.assertEqual(len(list((self.root / "backups").glob("*.tar.gz"))), 1)

    @unittest.skipUnless(shutil.which("gpg"), "gpg is not installed")
    def test_second_copy_is_encrypted_and_restores(self):
        res, remote, env = self.backup("correct horse")
        self.assertEqual(res.returncode, 0, res.stderr)
        sent = list(remote.iterdir())
        self.assertEqual([p.suffix for p in sent], [".gpg"])
        self.assertNotEqual(subprocess.run(["tar", "-tzf", str(sent[0])], capture_output=True).returncode, 0)
        gpg = ["gpg", "--batch", "--quiet", "--no-symkey-cache", "--pinentry-mode", "loopback"]
        wrong = subprocess.run([*gpg, "--passphrase", "wrong", "-d", str(sent[0])], env=env, capture_output=True)
        self.assertNotEqual(wrong.returncode, 0)
        tar = subprocess.run([*gpg, "--passphrase", "correct horse", "-d", str(sent[0])], env=env, capture_output=True)
        back = self.root / "restored"
        back.mkdir()
        subprocess.run(["tar", "-xzf", "-", "-C", str(back)], input=tar.stdout, check=True)
        self.assertEqual((back / ".env").read_text(), "SMTP_PASSWORD=not-a-real-key\n")
        self.assertEqual(list((self.root / "backups").glob("*.gpg")), [])

    def test_call_prep_example_catches_missing_contact(self):
        r = run(["examples/call-prep/call_prep.py", "--date", "2027-01-12"], self.root)
        self.assertEqual(r.returncode, 1, r.stderr)
        self.assertIn("3 call(s) prepped", r.stdout)
        self.assertIn("1 call(s) have no matching contact", r.stdout)
        pages = sorted((self.root / "data" / "call-prep" / "2027-01-12").glob("*.md"))
        self.assertEqual(len(pages), 3)
        self.assertIn("Room $65,000", pages[0].read_text())
        self.assertTrue(pages[2].read_text().startswith("# MISSING CONTACT"))


if __name__ == "__main__":
    unittest.main()
