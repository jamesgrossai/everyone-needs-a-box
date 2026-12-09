#!/usr/bin/env bash
# Back up what cannot be rebuilt: this repo (rules, memory, docs, data, .env)
# and your Claude Code session transcripts. Keeps the last 14 archives in
# backups/, and copies them to BACKUP_REMOTE (an rclone remote) when set.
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
  rclone copy backups "$BACKUP_REMOTE" --include "box-*.tar.gz"
  echo "REPORT: second copy sent to the backup remote."
else
  echo "REPORT: no second copy (BACKUP_REMOTE is not set): this backup is on the same disk."
fi
