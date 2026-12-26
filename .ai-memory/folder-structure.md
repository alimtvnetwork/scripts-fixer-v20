# Repository & .ai-memory Folder Architecture Map

This document establishes the official relationship between the **GitMap Repository Structure** and the **`.ai-memory` 7-Domain AI Operating Architecture**.

---

## 1. High-Level Architecture Overview

GitMap enforces a strict separation of concerns across repository subsystems:
1. **Source Code & CLI Engine (`cli/` or `gitmap/`):** Pure Go implementation adhering to strict 300-line file caps, 8-15 line functions, and monadic error returns (`*apperror.AppError`).
2. **Canonical Specifications (`02-spec/`):** Layered architecture specifications (modules 01 through 21).
3. **Persistent Automation Toolchain (`03-ai-scripts/`):** High-speed, dependency-free cross-platform Python scripts for formatting, verification, and synchronization.
4. **AI Memory Core (`.ai-memory/`):** The 7-domain cognitive workspace governing plans, ambiguities, RCAs, avoid rules, and institutional memory.
5. **GitMap (`karim-california/gitmap-v28`) is the Root-of-All SSOT for shared text.** Prompts (`01-prompts/`), shared specs (`02-spec/01-*`..`20-*`), agent skills (`.agents/skills/` & `.cursor/skills/`), `.ai-memory/avoid/` (`00`–`06`), and `.ai-memory/templates/` (`what-to-read.md` & `strictly-avoid.md` above `<!-- gitmap-local -->`) are authored in `gitmap` and propagated outward. Downstream repositories receive `.gitkeep` sample placeholders in `.ai-memory/screenshots/` and `assets/screenshots/` without inheriting `gitmap`-specific images. `coding-guidelines-v24` is retired as an outbound distribution root.

```text
gitmap/
├── .ai-memory/                 # 🧠 7-Domain AI Cognitive Workspace
│   ├── ambiguity/              #    Ambiguity lifecycle (new/ -> resolved/)
│   ├── rca/                    #    Grounded 4-part Root Cause Analyses (new/ -> resolved/)
│   ├── avoid/                  #    Modular negative constraints & root invariants (00-06)
│   ├── learned/                #    Flat sequential memory (default-memory.md, readme.md, 01-32)
│   ├── plans/                  #    Autonomous task planning
│   │   ├── pending/            #    Queued implementation roadmaps
│   │   ├── active/             #    In-flight execution plans
│   │   ├── completed/          #    Archived milestones
│   │   ├── subtasks/           #    Granular task manifests
│   │   ├── suggestions/        #    Autonomous AI proposals staged for review
│   │   └── review/             #    Roadmaps & dockets staged for human review
│   ├── research/               #    Technical spikes & investigation guidelines
│   ├── screenshots/            #    Ground truth visual telemetry (.gitkeep sample on sync)
│   ├── templates/              #    Shared <!-- gitmap-local --> headers (what-to-read, strictly-avoid)
│   ├── temp/                   #    Gitignored ephemeral lint/diff scratch manifests
│   ├── temp-agents/            #    Gitignored live Tier-1/Tier-2 SQLite swarm ledgers
│   ├── README.md               #    Root Gateway & Directory Router
│   ├── what-to-read.md         #    Mandatory Reading Order, Rules 1-12 & Subsystem Overview
│   ├── strictly-avoid.md       #    Gateway linking to avoid/
│   ├── folder-structure.md     #    Repository & 7-domain architecture map
│   └── coding-guidelines.md    #    Grounded guidelines with AI Compliance Checklist
├── assets/screenshots/         # 🖼️ Spec visual captures (.gitkeep sample on downstream sync)
├── 01-prompts/                 # 📜 Canonical Prompt Catalog & Workflow Prompts
├── 02-spec/                    # 📐 Authoritative Modular Specifications
├── 03-ai-scripts/              # ⚙️ High-Speed Cross-Platform Automation Toolchain
├── .agents/skills/             # 🛠️ Antigravity Agent Customization Skills (1:1 with .cursor/skills/)
├── .cursor/skills/             # 🛠️ Cursor IDE Agent Skills Mirror
├── cli/                        # 💻 Primary Go Application Codebase
└── README.md                   # 🏠 Root Gateway & Project README
```

---

## 2. `.ai-memory/` 7-Domain Taxonomy

| Domain | Directory | Purpose | Retention Policy |
| :--- | :--- | :--- | :--- |
| **1. Ambiguity** | `ambiguity/` | Tracks open questions (`new/`) and resolved design decisions (`resolved/`). | Permanent audit record |
| **2. RCA** | `rca/` | Forensic 4-part Root Cause Analyses for active (`new/`) and remediated (`resolved/`) bugs. | Permanent engineering history |
| **3. Avoid** | `avoid/` | Grounded prohibitions (`00-default.md` baseline plus `01`-`06` topic & UI modules). | Non-negotiable active rules |
| **4. Learned & Memory** | `learned/` | Flat sequential domain models (`01-`..`09-`), lessons (`10-`..`25-`), and session/chat-history records (`26-`..`<NN>-` capturing prompts, discussion, files read/modified per task) anchored by `default-memory.md`. | Permanent institutional knowledge |
| **5. Plans** | `plans/` | 100-step master plans (`pending/`, `active/`, `completed/`, `subtasks/`, `suggestions/`, `review/`). | Active backlog & archive |
| **6. Research** | `research/` | Scratchpad and guidelines for experimental investigations and spikes. | Graduated or pruned |
| **7. Screenshots** | `screenshots/` | Repo-local UI ground truth screenshots; downstream sync provisions `.gitkeep` sample dirs only. | Pruned upon issue closure |
| **Shared Templates** | `templates/` | Canonical `what-to-read.md` and `strictly-avoid.md` headers merged above `<!-- gitmap-local -->`. | Permanent shared contract |

---

## 3. Deprecated Folders & Prohibited Root Files (Permanently Removed)

To prevent clutter, ambiguity, and phantom git diffs, the following directories and files are permanently banned from `.ai-memory/`:
- **Plans Root Cleanliness Invariant:** Only `readme.md` is permitted directly in `.ai-memory/plans/`. All implementation plans, backlogs, and subtasks must strictly reside in their designated subdirectories: `pending/`, `active/`, `completed/`, `subtasks/`, `suggestions/`, or `review/`. Any loose files in `plans/` violate the 7-domain architecture contract.
- **Prohibited Root Files:** `01-index.md` (duplicate of README), `overview.md` (consolidated into `what-to-read.md`), `cicd-index.md` / `cicd-timing.json` (consolidated into `rca/resolved/`), `prompt.md` / `prompts.md` (canonical prompts belong in `01-prompts/`), `plan.md` (plans belong in `plans/`), and `suggestions.md` (relocated to `plans/suggestions/01-legacy-suggestions.md`).
- **Prohibited Directories:**
  - `release/`: Replaced by git tags, changelog, and `02-spec/21-app/`.
  - `scratch/`: Replaced by `<Artifact Directory Path>/scratch/` during agent execution.
  - `spec/`: Duplicate specs eliminated; canonical specs reside exclusively in `02-spec/`.
  - `aspect/`, `error-manage/`, `improvements/`: Consolidated into canonical specifications and modular avoid rules.
  - `temp/`, `temp-agents/`: Ephemeral runtime artifacts ignored via `.gitignore`.
  - `ambiguous-questions/`: Replaced by `ambiguity/new/` and `ambiguity/resolved/`.
  - `archive/`: Folded into `plans/completed/`.
  - `audits/`: Folded into `research/`.
