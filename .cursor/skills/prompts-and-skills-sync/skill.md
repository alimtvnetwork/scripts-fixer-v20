---
name: prompts-and-skills-sync
description: >-
  Autonomously synchronize canonical prompts (01-prompts/), Antigravity and
  Cursor skills (.agents/skills/, .cursor/skills/), shared specs (02-spec/01..20),
  and AI scripts (03-ai-scripts/) from gitmap (Root SSOT) across connected
  repositories via gitmap cg sync and 03-ai-scripts/76-sync-shared-from-gitmap.py.
---

# Prompts, Skills & Shared Specs Multi-Repository Synchronizer

> **Invocation:** `@[prompts-and-skills-sync](directory;.agents/skills/prompts-and-skills-sync)`

> **[/goal](slashCommand:goal)** Propagate canonical prompt templates, 1:1 Antigravity/Cursor skills, shared coding-guideline specs, and `.gitkeep` sample screenshot folders from `gitmap` (`karim-california/gitmap-v28`) across connected target repositories.
> **[/learn](slashCommand:learn)** Execute `gitmap cg sync` or `03-ai-scripts/76-sync-shared-from-gitmap.py` safely while preserving local repo memory, `temp-agents/` swarm databases, and target-owned screenshots.

**Version:** 2.0.0
**Updated:** 2026-12-01
**Source of Truth Anchor:** `gitmap` (`karim-california/gitmap-v28`)
**Status:** Active
**AI Confidence:** High
**Ambiguity:** None

---

## 1. When to Use

Activate this skill when:
- Canonical prompts are added or updated in `01-prompts/` inside `gitmap`.
- Antigravity / Cursor skills are authored or updated in `.agents/skills/` and `.cursor/skills/`.
- Shared specs (`02-spec/01-*`..`20-*`), `.ai-memory/avoid/` (`00`–`06`), or `.ai-memory/templates/` are updated.
- Sibling repositories (`coding-guidelines`, `Antigravity-Manager`, or fleet repos) require synchronization from `gitmap`.

---

## 2. Synchronized Scopes & Boundary Rules

- **`01-prompts/`** -> `01-prompts/`
- **`.agents/skills/` & `.cursor/skills/`** -> 1:1 identical skill mirrors (preserving target-only custom skills and `PERMANENT_GITMAP_PROTECTED_SKILL` assets)
- **`02-spec/01-*`..`20-*`** -> shared engineering specs (`02-spec/02-coding-guidelines/`, `02-spec/17-consolidated-guidelines/34-compiled-simple-coding-guidelines.md`, `02-spec/01-spec-authoring-guide/09-memory-folder-guide.md`; `02-spec/21-*`..`25-*` remain strictly excluded!)
- **`.ai-memory/avoid/` & `.ai-memory/templates/`** -> shared constraints and `<!-- gitmap-local -->` headers (`what-to-read.md`, `strictly-avoid.md`)
- **`.ai-memory/coding-guidelines.md`, `.cursorrules` & `.ai-memory/folder-structure.md`** -> canonical guideline mirrors (`34-compiled-simple-coding-guidelines.md`) & folder topology mirrors
- **`03-ai-scripts/`** -> additive-only shared automation scripts (never overwrite repo-modified scripts or `bump*` scripts)
- **`coding-guideline.json`** -> identity-only manifest (`source: "gitmap"`, `repoUrl: "https://github.com/karim-california/gitmap-v28"`, zero `syncManifest` bloat)
- **`.ai-memory/screenshots/.gitkeep` & `assets/screenshots/.gitkeep`** -> sample directory placeholders ONLY (`gitmap`'s `.png`/`.jpg`/`.webp`/`.svg` images are NEVER copied to other repos; target-owned screenshots remain untouched)

---

## 3. Execution Workflow

### Step 1: Pre-Flight Pull
```bash
gitmap pull
```

### Step 2: Dry-Run Preview
Preview planned merges, legacy `.ai-memory/` foldings, and `.gitkeep` sample provisioning without mutating disk:
```bash
gitmap cg sync --all --dry-run
# Or targeted sibling merge from gitmap:
python 03-ai-scripts/76-sync-shared-from-gitmap.py --dry-run
```

### Step 3: Live Synchronization
```bash
gitmap cg sync --all --yes
# Or targeted sibling merge from gitmap:
python 03-ai-scripts/76-sync-shared-from-gitmap.py
```

### Step 4: Validate Skill Frontmatter & Relative Paths
```bash
python 03-ai-scripts/53-skill-frontmatter-validator.py
python linter-scripts/check-relative-paths.py
```

### Step 5: Atomic Commit & Upstream Push
```bash
gitmap cpc "sync - propagate canonical prompts, skills, and shared specs from gitmap"
gitmap push
```

---

## 4. Non-Negotiable Safety Checklist

- [ ] **GitMap is Root SSOT (`karim-california/gitmap-v28`):** Outbound synchronization flows from `gitmap`, never from retired `coding-guidelines-v24` roots.
- [ ] **NEVER Sync `02-spec/21-*`..`25-*`:** Private application specs remain 100% isolated per repository.
- [ ] **NEVER Copy `gitmap` Screenshot Images:** Provision `.ai-memory/screenshots/.gitkeep` and `assets/screenshots/.gitkeep` only when empty; never copy source `.png`/`.jpg` assets or delete target screenshots.
- [ ] **NEVER Delete `.ai-memory/temp-agents/`:** Active Tier-1/Tier-2 SQLite swarm ledgers must never be removed by sync scripts.
- [ ] **Zero `syncManifest` Bloat:** Keep `version.json` (`<= 2 KB`) and `coding-guideline.json` identity-only.
- [ ] **Bump Script Protection:** Never overwrite `bump*` scripts or `version.json` in target repositories.
- [ ] **1:1 Skill Parity & Lowercase `skill.md`:** `.agents/skills/` and `.cursor/skills/` twins match byte-for-byte and pass `53-skill-frontmatter-validator.py`.
