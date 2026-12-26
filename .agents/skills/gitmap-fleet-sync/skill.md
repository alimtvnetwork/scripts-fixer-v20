---
name: gitmap-fleet-sync
description: >-
  Autonomously synchronize canonical prompts, shared specs, skills, and
  identity-only coding-guideline.json from gitmap (Root SSOT) across all fleet
  repositories using native GitMap commands without external Python scripts.
---

# Native GitMap Fleet Synchronization Skill

> **Invocation:** `@[gitmap-fleet-sync](directory;.agents/skills/gitmap-fleet-sync)`

Execute comprehensive multi-repository synchronization across the fleet from **`gitmap` (`karim-california/gitmap-v28`) as Root-of-All SSOT** using native `gitmap` CLI commands (`gitmap pull`, `gitmap cg sync --all`, `gitmap cg status --all`, `gitmap cg conflicts`, `gitmap cg resolve`, `gitmap cpc`, `gitmap cpr`, `gitmap push`).

---

## 1. Core Operating Principles

1. **GitMap Root-of-All SSOT (`karim-california/gitmap-v28`)**: Canonical prompts (`01-prompts/`), shared engineering specs (`02-spec/01-*`..`20-*`), `.ai-memory/avoid/` (`00`–`06`), `.ai-memory/templates/` (`<!-- gitmap-local -->` shared headers), and 1:1 mirrored skills (`.agents/skills/` + `.cursor/skills/`) originate from `gitmap` and propagate outward.
2. **Native GitMap Commands First**: Fleet operations MUST use `gitmap` CLI binaries.
3. **SSOT Dual-File Separation (Zero `syncManifest` Bloat)**:
   - `version.json`: Compact repository release metadata (`version`, `name`, `releaseDate`, `description`), strictly `<= 2 KB`.
   - `coding-guideline.json`: Identity-only manifest (`name`, `source: "gitmap"`, `repoUrl: "https://github.com/karim-california/gitmap-v28"`, `status`, `version`, `installedAt`). File-level sync state lives in Split-DB (`CgSyncSplitDB`) — NEVER bloat `coding-guideline.json` or `version.json` with `syncManifest` hash dictionaries.
4. **Screenshot `.gitkeep` Sample Isolation**: `gitmap`'s repository-specific screenshot images (`.png`, `.jpg`, `.jpeg`, `.gif`, `.webp`, `.bmp`, `.svg`, `.mp4` under `.ai-memory/screenshots/` or `assets/screenshots/`) are strictly excluded from outbound sync (`IsScreenshotImageFile`). Target repositories receive empty tracked sample directories (`.ai-memory/screenshots/.gitkeep` and `assets/screenshots/.gitkeep` via `EnsureSampleScreenshotDirs`) while preserving any target-owned images untouched.
5. **Protected Target State**: Never touch `02-spec/21-*`..`25-*`, `.ai-memory/plans/`, `.ai-memory/learned/`, `.ai-memory/rca/`, `.ai-memory/ambiguity/`, or live `.ai-memory/temp-agents/` swarm ledgers.
6. **Mandatory Pre-Flight Pull & Three-Way Merge Parity**: Always execute `gitmap pull` before syncing; GitMap native three-way evaluation protects local edits and preserves `<!-- gitmap-local -->` tails.

---

## 2. Standard Native GitMap Execution Workflow

### Step 1: Pre-Flight Fleet Pull
Pull all repository tracking branches to ensure clean working trees:
```bash
gitmap pa
```
*(or target specific repos with `gitmap pull <path>`)*

### Step 2: Fleet Status Inspection
Inspect installed coding guideline versions across all discovered repositories:
```bash
gitmap cg status --all
```

### Step 3: Dry-Run Preview
Simulate planned file synchronizations without modifying disk:
```bash
gitmap cg sync --all --dry-run
```

### Step 4: Live Three-Way Synchronization
Apply live synchronization across all fleet repositories:
```bash
gitmap cg sync --all --yes
```
*To sync specific domains:*
- Prompts only: `gitmap cg prompt sync --all --yes`
- Skills only: `gitmap cg skill sync --all --yes`

### Step 5: Conflict Inspection & Resolution (If Any)
If sync conflicts arise:
```bash
gitmap cg conflicts
gitmap cg resolve --strategy merged
gitmap cg resolve --auto-clean
```

### Step 6: Atomic Commit & Upstream Push
Commit sync updates using GitMap semantic commit verbs:
```bash
gitmap cpc "sync - propagate canonical prompts, skills, and coding-guideline.json"
gitmap push
```

### Step 7: Post-Sync Verification
Confirm fleet-wide active status and version consistency:
```bash
gitmap cg status --all
```
