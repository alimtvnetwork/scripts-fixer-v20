---
name: gitmap-change-user
description: >-
  Safely migrate a GitHub username/namespace across text files, Git remotes,
  SQLite databases, home configs, and GitHub Gists using native `gitmap change-user`
  / `gitmap change user` with email preservation, backup manifests, rollback,
  and audit history in `gitmap-change-user.db`.
---

# GitMap Change-User & Namespace Migration Skill

Use this skill whenever asked to rename or migrate a GitHub username/namespace across repositories, local files, SQLite databases, home configs, or GitHub Gists — or to roll back/inspect past migrations.

## Commands

```bash
# Dry-run preview (default)
gitmap change-user --from <old> --to <new> --roots . --dry-run --json

# Full migration with backups + manifest
gitmap change user <old> <new> --roots . --include-git-remotes --include-sqlite --include-home-configs --include-gists --apply

# Lossless rollback
gitmap change-user --rollback <path/to/manifest.json>

# Inspect history in gitmap-change-user.db
gitmap change-user history --json

# Legacy Git author mode (100% preserved)
gitmap change-user "Full Name" "email@example.com"
```

## Safety Invariants
1. Always run `--dry-run` before `--apply`.
2. Preserve email addresses (e.g. `user@gmail.com`) unless `--include-emails` is explicitly requested.
3. Never commit or log tokens; all error/log fields and manifests are scrubbed through `cli/redactutil`.
4. SQLite updates skip virtual/FTS shadow tables, keep `.bak` copies, and verify `PRAGMA integrity_check == "ok"`.
