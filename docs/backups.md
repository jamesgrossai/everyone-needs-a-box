# Backups

`tools/backup.sh` runs nightly. It archives this repo (rules, memory, docs,
`data/`, `.env`) and your Claude Code transcripts into `backups/`, keeps the
last 14, and checks the archive opens.

## A second copy

A backup on the same disk dies with the disk. Set `BACKUP_REMOTE` in `.env`
to an rclone remote (Backblaze B2, S3, Google Drive, another server):

    sudo apt install rclone
    rclone config            # create the remote yourself; it holds the key
    # then in .env:  BACKUP_REMOTE=myremote:my-bucket/box

The archive contains `.env`, so the remote must be private.

## Test a restore (do it once, for real)

    mkdir /tmp/restore-test && cd /tmp/restore-test
    tar -xzf ~/box/backups/box-YYYYMMDD-HHMMSS.tar.gz
    ls            # CLAUDE.md, memory/, data/ and projects/ should be there

A backup you have never restored is a hope, not a backup.
