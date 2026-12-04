---
name: gitmap-gist
description: >-
  Upload, update, find, link, and track parity between local workspace files and GitHub Gists using native `gitmap gist` backed by Split-DB `gist.db` (`GistRecord`, `GistFileParity`, `GistAuditLog`). Reuses existing Gists automatically via SQLite SHA-256 parity, workspace spec/prompt/script Gist references (`02-spec/`, `01-prompts/`, `03-ai-scripts/`), and remote Gist header/content similarity scoring before creating new Gists. Use whenever asked to publish, update, search, or share GitHub Gist links for prompts or docs.
---

# GitMap Gist Parity & Similarity Sync (`gitmap gist`)

## Core Workflow (Similarity-First & Zero Duplicate Gists)
1. **Repeat Uploads Hit SQLite Parity First (`gist.db`):**
   - `gitmap gist` tracks `(RepoRoot, LocalRelPath) -> (GistId, RemoteFilename, LocalSha256, RemoteSha256, RawUrl, HeaderTitle, ContentSlug, MatchedSpecPath)` inside `gist.db`.
   - When unchanged (`localSha256 == remoteSha256`), reports `[IN-SYNC]` and outputs existing `html_url` & `raw_url` without redundant PATCHes unless `--force` is given.
   - When locally modified, PATCHes the exact tracked `GistId` & `RemoteFilename` in place cleanly.
2. **First-Time Upload Similarity & Spec Discovery:**
   - Before creating a brand-new Gist, `gitmap gist` scans:
     1. Existing `gist.db` records (matching header title, content slug, or filename if file moved).
     2. Workspace docs (`02-spec/`, `01-prompts/`, `03-ai-scripts/`, `.ai-memory/`) for existing `gist.github.com` / `gist.githubusercontent.com` URLs or `GIST_*_ID` references related to the file.
     3. Existing GitHub Gists on the authenticated account, scoring header, filename, description, and body word-token Jaccard similarity.
   - Any candidate at or above `--threshold` (default `0.42`) is **reused and updated in place** rather than creating a duplicate Gist.

## Commands
- `gitmap gist upload <file> [<file2>...] [--public|--secret] [--id <gist-id>] [--dry-run] [--force]`
- `gitmap gist sync <file|dir>... [--dry-run] [--force]`
- `gitmap gist find <file|query> [--threshold <0.42>] [--json]`
- `gitmap gist link <file> <gist-id>`
- `gitmap gist status [--drifted] [--json]`
- `gitmap gist url <file> [--json]`
