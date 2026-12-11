# Backups

`tools/backup.sh` runs nightly. It archives this repo (rules, memory, docs,
`data/`, `.env`) and your Claude Code transcripts into `backups/`, keeps the
last 14, and checks the archive opens.

## A second copy

A backup on the same disk dies with the disk. Set `BACKUP_REMOTE` in `.env`
to an rclone remote (Backblaze B2, S3, Google Drive, another server):

    sudo apt install rclone
    rclone config            # create the remote yourself; it holds the key
    openssl rand -hex 24     # makes a passphrase
    # then in .env:  BACKUP_REMOTE=myremote:my-bucket/box
    #                BACKUP_PASSPHRASE=the passphrase

The archive contains `.env`, which holds your keys. So the second copy is
encrypted (with `gpg`, already on Ubuntu) before it leaves the box, and the
backup fails loudly if a remote is set with no passphrase. Keep the remote
private too.

**Save the passphrase in your password manager.** If it lives only in `.env`
and the server dies, the copy that was meant to save you cannot be opened.

Sent backups to a remote before 2026-12-11? Those copies are not encrypted.
Once a new one is there and you have restored it, delete the old ones.

## Test a restore (do it once, for real)

    mkdir /tmp/restore-test && cd /tmp/restore-test
    tar -xzf ~/box/backups/box-YYYYMMDD-HHMMSS.tar.gz
    ls            # CLAUDE.md, memory/, data/ and projects/ should be there

Then the second copy, which is the one you need if the server is gone. Do it
on another computer, with the passphrase from your password manager:

    rclone copy myremote:my-bucket/box/box-YYYYMMDD-HHMMSS.tar.gz.gpg .
    gpg --decrypt box-YYYYMMDD-HHMMSS.tar.gz.gpg > box.tar.gz
    tar -xzf box.tar.gz

Delete both test folders afterward: they hold your keys.

A backup you have never restored is a hope, not a backup.
