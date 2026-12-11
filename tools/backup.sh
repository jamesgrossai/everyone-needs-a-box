#!/usr/bin/env bash
# Back up what cannot be rebuilt: this repo (rules, memory, docs, data, .env)
# and your Claude Code session transcripts. Keeps the last 14 archives in
# backups/. When BACKUP_REMOTE (an rclone remote) is set, the new archive is
# encrypted with BACKUP_PASSPHRASE and that locked copy is sent there. The
# archive holds .env, so it never leaves this box unencrypted.
#
#   tools/backup.sh
#
# A backup on the same disk is only half a backup. Set BACKUP_REMOTE, or copy
# backups/ somewhere else, and try a restore once (docs/backups.md).
set -euo pipefail

ROOT="${BOX_ROOT:-$(cd "$(dirname "$0")/.." && pwd)}"
cd "$ROOT"
if [ -f .env ]; then set -a; . ./.env; set +a; fi

mkdir -p backups
chmod 700 backups
STAMP="$(date -u +%Y%m%d-%H%M%S)"
OUT="backups/box-$STAMP.tar.gz"
SESSIONS="${CLAUDE_PROJECTS_DIR:-$HOME/.claude/projects}"

ARGS=(--exclude=./backups --exclude=./.venv --exclude=./data/session_search --exclude=__pycache__ .)
if [ -d "$SESSIONS" ]; then
  tar -czf "$OUT" "${ARGS[@]}" -C "$(dirname "$SESSIONS")" "$(basename "$SESSIONS")"
else
  tar -czf "$OUT" "${ARGS[@]}"
fi
chmod 600 "$OUT"

# Prove the archive opens before calling it a backup.
COUNT="$(tar -tzf "$OUT" | wc -l)"
if [ "$COUNT" -lt 5 ]; then
  echo "backup looks empty ($COUNT files): $OUT" >&2
  exit 1
fi

ls -1t backups/box-*.tar.gz | tail -n +15 | xargs -r rm -f

SIZE="$(du -h "$OUT" | cut -f1)"
echo "REPORT: backup saved, $COUNT files, $SIZE."
if [ -n "${BACKUP_REMOTE:-}" ]; then
  if [ -z "${BACKUP_PASSPHRASE:-}" ]; then
    echo "second copy NOT sent: set BACKUP_PASSPHRASE in .env (docs/backups.md)" >&2
    exit 1
  fi
  command -v gpg >/dev/null || { echo "second copy NOT sent: gpg is not installed" >&2; exit 1; }
  LOCKED="$OUT.gpg"
  trap 'rm -f "$LOCKED"' EXIT
  GPG=(gpg --batch --yes --quiet --no-symkey-cache --pinentry-mode loopback --passphrase-fd 3)
  "${GPG[@]}" --symmetric --cipher-algo AES256 -o "$LOCKED" "$OUT" 3<<<"$BACKUP_PASSPHRASE"
  # Prove the locked copy opens with this passphrase before sending it.
  LOCKED_COUNT="$("${GPG[@]}" --decrypt "$LOCKED" 3<<<"$BACKUP_PASSPHRASE" | tar -tzf - | wc -l)"
  if [ "$LOCKED_COUNT" -ne "$COUNT" ]; then
    echo "second copy NOT sent: the encrypted copy does not match the backup" >&2
    exit 1
  fi
  rclone copy "$LOCKED" "$BACKUP_REMOTE"
  echo "REPORT: second copy encrypted and sent to the backup remote."
else
  echo "REPORT: no second copy (BACKUP_REMOTE is not set): this backup is on the same disk."
fi
