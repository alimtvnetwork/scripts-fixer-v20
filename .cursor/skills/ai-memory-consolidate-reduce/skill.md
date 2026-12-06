---
name: ai-memory-consolidate-reduce
description: >-
  Autonomously backup, partition, and perform zero-loss two-surface consolidation of completed plans, subtasks, .ai-memory bloat, and 02-spec/21-app/ milestones using native gitmap consolidate and full verification gates.
---

# AI Memory Consolidation, Reduction & Safety Backup

> **Invocation:** `@[ai-memory-consolidate-reduce](directory;.agents/skills/ai-memory-consolidate-reduce)`

Trigger Keywords & Aliases: `ai-memory-consolidate-reduce`, `gitmap consolidate`, `aimem`, `consolidate-plans`, `memory consolidation`, `compact plans`, `compact memory`

## Purpose

Autonomously execute `01-prompts/03-read-write/07-ai-memory-consolidate-reduce.md` (`v4.0.0`) using native Go `gitmap consolidate` (`aimem`, `ai-memory`, `compact-memory`, `mem-compact`) and MCP `gitmap_consolidate` (`consolidate`): create a pushed safety backup branch, enforce ownership partitions, achieve `>= 60%` `.ai-memory/` doc reduction with zero fact loss, trim `.ai-memory/what-to-read.md <= 25 KB`, eliminate prohibited `.ai-memory/release/` and duplicates, reconcile `02-spec/21-app/01..10.md` against live Go code, and pass every gate.

## Step 0: Safety Backup & Native Audit First

```bash
gitmap pull
gitmap space backup-branch "ai-memory-spec-consolidation-YYYYMMDD-HHMMSS"
gitmap consolidate audit --json
gitmap consolidate prompt --include-drift
```

## Ownership Partitioning & Protected Partitions

1. **Protected Review Partition (Never Delete/Rename):** `.ai-memory/plans/review/`, matching `.ai-memory/plans/subtasks/<slug>/`, and matching `02-spec/21-app/<slug>/` unless `--include-approved-review` is explicitly authorized.
2. **Protected Pending & Baseline Partitions:** `.ai-memory/plans/pending/*`, `.ai-memory/learned/default-memory.md`, `01..08-*`, `cli/store/`, `src/`.
3. **Protected Vite-Imported Specs:** `02-spec/21-app/{10-github-desktop,11-desktop-sync,100-scan-all,102-scan-gd,104-clone-multi}.md` and any spec imported in `src/`.
4. **Prohibited Directory & Duplicate Removal:** Archive and remove `.ai-memory/release/*`, exact `ambiguity/new/*-from-old-folder.md` duplicates, and SHA-256 identical `rca/new/` duplicates via `gitmap consolidate apply --dry-run` -> `--execute`.

## Two-Surface Zero-Loss Compaction & Drift Reconciliation

1. **Five Mandatory Fields Per Folded Milestone:** Decisions, Packages/Symbols/Split-DBs/MCP tools, SemVer/Commit SHAs, `RCA-XX`/invariants, and Verification Proof.
2. **Surface 1 (`.ai-memory/`):** Archive pre-window `what-to-read.md` changelog rows into `.ai-memory/learned/00-historical-changelog-archive.md` keeping newest `15`; fold completed plans into monotonic generational prefixes (`20-generation-20-...`); compact `ambiguity/` and `learned/`.
3. **Surface 2 (`02-spec/21-app/01..10.md`):** Fold completed milestone dirs (`555..558`) into Domain Master Specs `01..10.md`, sync live Split-DBs (`cli/store/enums/split_db_enum.go`) and `Repo` SQL (`cli/store/sql/repos.sql`), and repair broken relative markdown links.

## Verification Gates & Atomic Commit

```bash
python linter-scripts/check-spec-cross-links.py
python linter-scripts/check-spec-folder-refs.py
python 03-ai-scripts/53-skill-frontmatter-validator.py
python 03-ai-scripts/52-file-size-check.py --limit 200
gitmap consolidate audit --strict
gitmap consolidate verify
gitmap cpf "CONSOLIDATE - compact memory and reconcile specs"
```

Keep `.agents/skills/ai-memory-consolidate-reduce/skill.md` and `.cursor/skills/ai-memory-consolidate-reduce/skill.md` byte-identical, UNIX LF (`\n`), and free of absolute drive letters or `file://` URIs.
