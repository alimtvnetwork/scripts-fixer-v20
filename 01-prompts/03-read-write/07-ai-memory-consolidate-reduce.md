# AI Memory Consolidation, Reduction & Safety Backup — Workflow (must follow)

Trigger Keywords & Aliases: `ai-memory-consolidate-reduce`, `consolidate-plans`, `consolidate completed plans`, `clean completed plans`, `resequence completed plans`, `merge plans`, `archive completed plans`, `memory consolidation`, `gitmap consolidate`, `aimem`, `compact-memory`

> **Prompt Version:** 4.0.0
> **Synchronization:** Main Meta-Repo & Connected Workspaces

```text
N = 200
PHASE_1_STEPS = N / 2   (Steps 1..N/2: Safety Backup, Native Audit/Drift Scan, Protection Locking, Compaction Plan)
PHASE_2_STEPS = N / 2   (Steps N/2+1..N: Two-Surface Folding, Spec Reconciliation, Index Sync, Verify & Commit)
```

[/goal](slashCommand;goal) Autonomously create a safety backup branch via `gitmap space backup-branch`, execute native `gitmap consolidate audit|prompt|apply|verify` (and MCP `gitmap_consolidate`) with strict ownership partitioning, fold completed plans/subtasks (`>= 60%` doc reduction, zero fact loss), compact `.ai-memory/what-to-read.md` (`<= 25 KB`), deduplicate `.ai-memory/{ambiguity,learned,rca}/` and remove prohibited `.ai-memory/release/`, reconcile `02-spec/21-app/01..10.md` and broken cross-links against current `HEAD`, and pass every verification gate.

---

## Native CLI & MCP Workflow (`gitmap consolidate`)

Execute native pure-Go consolidation commands FIRST instead of manual directory crawls or ad-hoc Python helpers:

```bash
gitmap pull
gitmap space backup-branch "ai-memory-spec-consolidation-YYYYMMDD-HHMMSS"
gitmap consolidate audit --json
gitmap consolidate prompt --include-drift
gitmap consolidate apply --dry-run
gitmap consolidate apply --execute
gitmap consolidate verify
```

MCP tool equivalent: `gitmap_consolidate` (`consolidate`) with `action` (`audit|plan|prompt|apply|verify`), `isDryRun`, `isExecute`, `isIncludeDrift`, `maxChangelog`, and `isStrict`.

---

## Phase 0: Antigravity & Cursor Twin Skill Bootstrap

1. Keep `.agents/skills/ai-memory-consolidate-reduce/skill.md` and `.cursor/skills/ai-memory-consolidate-reduce/skill.md` byte-identical with UNIX LF (`\n`).
2. Start both on line 1 with YAML frontmatter (`---`, `name: ai-memory-consolidate-reduce`, `description: >-`, closing `---`) and validate via `python 03-ai-scripts/53-skill-frontmatter-validator.py`.

---

## Mandatory Pre-Deletion Ownership Partitioning

| Partition | Exact Paths / Match Criteria | Policy | Required Action |
|---|---|---|---|
| **Review Plans & Dirs** | `.ai-memory/plans/review/*`, linked `subtasks/<slug>/`, linked `02-spec/21-app/<slug>/` | **PROTECTED** | Untouched unless `--include-approved-review` |
| **Pending Plans** | `.ai-memory/plans/pending/*` and linked `subtasks/` / `02-spec/21-app/` | **PROTECTED** | Keep active pending plans untouched |
| **Vite-Imported Specs** | `02-spec/21-app/{10-github-desktop,11-desktop-sync,100-scan-all,102-scan-gd,104-clone-multi}.md` & `src/` imports | **PROTECTED** | Never delete or break imports |
| **Core Baselines & Code** | `.ai-memory/learned/{default-memory,01..08-*}.md`, `cli/store/`, `src/` | **PROTECTED** | Preserve completely |
| **Go Test & Catalog Refs** | `cli/cmdmcp/mcp_316_tools_test.go`, `cli/cmdmcp/tools_catalog_repo.go`, `cli/cmdspec/spec.go` | **SYNCHRONIZED** | Scan via `gitmap aum search`; update atomically |
| **Prohibited Release Dir** | `.ai-memory/release/*` | **PROHIBITED** | Fold pointers into changelog archive & remove dir |
| **Duplicate Noise** | `ambiguity/new/*-from-old-folder.md`, identical SHA-256 `rca/new/*` copies | **DEDUPE** | Delete duplicate copy after hash verification |
| **Completed Surfaces** | `.ai-memory/plans/completed/*.md` (> `09`), completed `subtasks/`, completed `02-spec/21-app/<NNN>-*/` | **FOLD TARGET** | Fold 5-field gists into `20-generation-...` / Domain Specs `01..10` |

---

## Zero-Loss Two-Surface Compaction Rules

1. **Five Mandatory Fields Per Folded Milestone:**
   - Business & architectural decisions
   - Packages, symbols, Split-DB tables (`consolidatedb`, `jiradb`, etc.), CLI commands, and MCP tools
   - SemVer versions (`v6.xxx.0`) and commit SHAs
   - `RCA-XX` / `BUG-XXX` IDs and `strictly-avoid` invariants
   - Verification proof (test commands, linters, binary swap/runtime checks)
2. **Surface 1 (`.ai-memory/` Hygiene):**
   - Never run `fix-seq-files` on `plans/completed/`. Keep `01..19` baselines intact and assign monotonic generational prefixes (`20-generation-20-...`).
   - Keep `.ai-memory/what-to-read.md <= 25 KB`: archive older changelog entries into `.ai-memory/learned/00-historical-changelog-archive.md` and keep the newest `15` inline (`--max-changelog 15`).
   - Deduplicate `ambiguity/new/` (`*-from-old-folder.md` + closed-plan noise) and fold resolved ambiguities into `ambiguity/resolved/00-consolidated-resolved-ambiguities.md`.
   - Compact `learned/` epoch logs and relocate `release-release-notes-*` + prohibited `.ai-memory/release/` into historical changelog pointers.
3. **Surface 2 (`02-spec/21-app/01..10.md` Code-vs-Spec Reconciliation):**
   - Roll completed `02-spec/21-app/<NNN>-*/` dirs into Domain Master Specs `01..10.md`: `01` CLI Core, `02` Scan/Clone/Sync, `03` Git/Pull, `04` Fleet/SSH, `05` AGY/MCP/Sessions, `06` Database/Split-DB (`cli/store/sql/repos.sql`, `split_db_enum.go`), `07` CI/CD/Testing, `08` Distribution/Release, `09` UI/Design System, `10` Automation/Muse/WebForm.
   - Fix broken relative links in `02-spec/22-app-issues/`, `02-spec/23-app-db/`, and `02-spec/spec-index.md`.

---

## Mandatory Verification Gates & Atomic Commit

```bash
cd cli && CGO_ENABLED=0 go test ./store/consolidatedb/... ./cmdconsolidate/... ./cmdmcp/... ./cmddb/... ./store/enums/...
python linter-scripts/check-spec-cross-links.py
python linter-scripts/check-spec-folder-refs.py
python 03-ai-scripts/53-skill-frontmatter-validator.py
python 03-ai-scripts/52-file-size-check.py --limit 200
gitmap consolidate audit --strict
gitmap consolidate verify
gitmap cpf "CONSOLIDATE - compact memory and reconcile specs"
```

All modified files MUST have UNIX LF (`\n`), strictly relative repo paths (no drive letters or `file://` URIs), and clean upstream push (`Push = Done`).
