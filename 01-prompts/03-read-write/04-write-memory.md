# Memory Persistence, Session Chat History & Issue Logging — Workflow (must follow)

> **Prompt Version:** 2.3.0
> **Synchronization:** Main Meta-Repo & Connected Workspaces

[/goal](slashCommand;goal) Persist what happened this session so the next AI knows everything without guessing: **all chat histories** (user prompts given, short discussion & key AI responses, exact files read per task, exact files modified/created/deleted per task), decisions, plan transitions, ambiguities, RCAs, and skill/guideline updates MUST be written into `.ai-memory/` before this turn ends.

[/learn](slashCommand;learn) Persist all user corrections, resolved setups, directives, learned architectural decisions, mistakes avoided, and chronological session chat histories into `.ai-memory/learned/<NN>-<slug>.md` (registered in `.ai-memory/learned/readme.md`) and `.ai-memory/strictly-avoid.md` so Antigravity/Cursor agents learn permanently and never repeat past errors.

Memory in chat is lost the moment the turn finishes. Memory in `.ai-memory/` is permanent. If you did not write it down with file-level task provenance, it did not happen.

## Hard Rules (Non-Negotiable, Auto-Reject on Violation)

1. Canonical institutional & chat-history folder is `.ai-memory/learned/`, NEVER `.ai-memory/memory/`, `learn-memory/`, or `memories/`. A single file written to `memories/` or `.ai-memory/memory/` is an immediate failure.
2. Every new or updated file under `.ai-memory/learned/` MUST stay flat (`<NN>-<slug>.md`, zero nested subfolders inside `learned/`), carry `Updated: YYYY-MM-DD`, and be registered in `.ai-memory/learned/readme.md` in the same operation.
3. Mandatory Session Chat History Persistence: Every write-memory run MUST persist a complete session chat-history ledger inside `.ai-memory/learned/<NN>-chat-history-<YYYY-MM-DD>-<slug>.md` (or inside a dedicated `## Session Chat History, File Audit & Task Mapping` section of `.ai-memory/learned/<NN>-session-summary-<YYYY-MM-DD>-<slug>.md`) capturing:
   - Chronological **user prompts given** (exact requests, constraints, approvals, follow-ups; recover compacted earlier prompts via `gitmap intel` or transcript logs when needed — never invent quotes).
   - **Short discussion & concise AI responses** (factual recap of clarifications, trade-offs, answers, and confirmations per turn — zero chain-of-thought fluff).
   - **Files read per task** (every inspected file/spec/reference grouped under the specific task/subtask it informed).
   - **Files modified, created, moved, or deleted per task** (grouped under the owning task/subtask with concise *what*, *why*, commit hash if committed, and verified test/command outcomes).
4. Every plan added, moved (`pending/` -> `completed/` via `mv`), or updated MUST update `.ai-memory/plans/readme.md` (and keep `plans/` root free of loose files besides `readme.md`) in the same operation.
5. Ambiguity files are NEVER duplicated. Open questions go to `.ai-memory/ambiguity/new/<NN>-<slug>.md`. When answered, the file is MOVED (`mv`) to `.ai-memory/ambiguity/resolved/<NN>-<slug>.md` with `## Resolution` appended and `Status: resolved` flipped. Never leave a resolved question in `ambiguity/new/`.
6. Never overwrite `.ai-memory/strictly-avoid.md` or `.ai-memory/avoid/*.md`. Append only; link modular bans cleanly without duplicating existing rules.
7. When updating existing files (indexes, `what-to-read.md`, `strictly-avoid.md`, `plans/suggestions/01-legacy-suggestions.md`), preserve all unrelated content. No silent truncation.
8. Output the completion block with real, audited numbers. Placeholders like `[X]` or `[N]` in the final response are auto-reject.
9. Root `readme.md` and `.ai-memory/what-to-read.md` stay in sync (same canonical read-list order; UTC ISO-8601 changelog entry prepended to `.ai-memory/what-to-read.md`).
10. Root `readme.md` lowercase enforcement: Ensure the root readme is strictly lowercase `readme.md`. If an uppercase `README.md` exists, convert it to `readme.md`, remove uppercase `README.md`, and stage/commit/push the casing fix cleanly.
11. Scope discipline on standalone write-memory turns: Execute memory/index persistence inside `.ai-memory/`, lowercase `readme.md` hygiene, skill/coding-guideline index updates when instructed, and git `mv` transitions. Do not inject unrequested application feature/refactor code edits during a pure memory write.
12. Coding guideline & skill sync parity: Verify `.ai-memory/coding-guidelines.md`, `.cursorrules`, and `02-spec/17-consolidated-guidelines/34-compiled-simple-coding-guidelines.md` match, ensure all touched files use strictly UNIX LF (`\n`), strictly relative git paths (no `C:\`, `D:\`, or `file:///`), and strictly lowercase filenames, and validate skills with `python -B 03-ai-scripts/53-skill-frontmatter-validator.py`.
13. Consolidation policy:
    - Ephemeral/minor routine notes may be consolidated into session summaries inside `.ai-memory/learned/`.
    - **CRITICAL:** Detailed architectural specifications, non-negotiable rules, and domain specs (`02-spec/21-app/`, `02-spec/02-coding-guidelines/`, `02-spec/03-error-manage/`) MUST NEVER be consolidated, shrunk, or paraphrased into vague prose.
14. Fast Exploration Primacy: Use `gitmap find`, `gitmap aum search`, `gitmap cat`, `gitmap log -n 30 --stat`, and `gitmap intel` (fallback `python -B 03-ai-scripts/17-fast-file-reader.py`). Never run raw `rg`, `ripgrep`, `Select-String`, `git grep`, or inline Python directory loops.
15. Mandatory 30-Commit Git History Audit & Recent 20-Task Register: Before authoring memory, run `git log -n 30 --oneline` (and `--stat` where needed) AND inspect `.ai-memory/plans/readme.md`'s Recent Completed Tasks Register (last 20 tasks) plus `plans/pending/` and `plans/completed/`.
16. Zero Secrets in Repositories (`repo-secrets`) & Temporary Script Isolation (`repo-cache`): Never write API keys, PAT tokens, passwords, or private emails (`RCA-85`) into `.ai-memory/`. Archive secrets in `repo-secrets` (`gitmap rs put`) and scratch scripts in `repo-cache` (`gitmap rc put`).

## Working Stance

Past runs failed because agents dumped shallow chat recaps, forgot which user prompts were given, omitted which files were read vs modified per task, skipped `.ai-memory/learned/readme.md` / `plans/readme.md` / `what-to-read.md`, overwrote `strictly-avoid.md`, created invalid `memories/` / `mem://` paths, or left checkboxes half-verified.

Writing durable, task-traceable memory IS the job. Audit git history, session prompts, short discussion/responses, per-task read files, per-task changed files, plans, ambiguities, RCAs, coding-guideline mirrors, and indexes thoroughly.

## Pre-Flight: Read & Discover Before Writing

Run `git log -n 30 --oneline --stat` and inspect `.ai-memory/`, specs, prompts, and skills cleanly:

1. `.ai-memory/what-to-read.md` — authoritative read order and latest UTC changelog entries.
2. `.ai-memory/folder-structure.md` — canonical 7-domain `.ai-memory/` layout.
3. `.ai-memory/coding-guidelines.md`, `.cursorrules`, and `02-spec/17-consolidated-guidelines/34-compiled-simple-coding-guidelines.md` — coding guideline SSOT & mirrors.
4. `.ai-memory/learned/readme.md` — master sequential index of `.ai-memory/learned/`.
5. `.ai-memory/plans/readme.md`, `.ai-memory/plans/pending/`, `.ai-memory/plans/active/`, `.ai-memory/plans/completed/`, `.ai-memory/plans/subtasks/`, and `.ai-memory/plans/suggestions/` (`01-legacy-suggestions.md` & `README.md`).
6. `.ai-memory/strictly-avoid.md` and `.ai-memory/avoid/` (`00`–`06` & `README.md`).
7. `.ai-memory/rca/README.md`, `.ai-memory/rca/new/`, and `.ai-memory/rca/resolved/` — active & resolved 4-part RCAs (including CI/CD RCAs).
8. `.ai-memory/ambiguity/new/` and `.ai-memory/ambiguity/resolved/` (+ `ambiguity/README.md`).
9. `01-prompts/readme.md` & affected categories (`01-prompts/03-read-write/`, `01-prompts/35-universal-single-file-prompts/`).
10. `02-spec/` (`02-spec/01-spec-authoring-guide/09-memory-folder-guide.md`, `02-spec/02-coding-guidelines/`, `02-spec/03-error-manage/`, `02-spec/04-database-conventions/`, `02-spec/21-app/`).
11. `03-ai-scripts/readme.md` — registered script catalog.
12. `.agents/skills/` (`<slug>/skill.md`), `.cursor/skills/`, and `.agents/rules/`.
13. Root `readme.md` — confirm strictly lowercase `readme.md` and read-list parity.
14. Session transcript / compact context (`gitmap intel` or `.system_generated/logs/transcript.jsonl` when recovering earlier turns).

## Phase 1: Audit Session Chat History, Tasks & File Provenance

Compile the complete factual session record before editing memory files:

- **Git History Audit (Last 30 Commits):** `git log -n 30 --oneline --stat` — architectural trajectory, recent bug fixes, and active directives.
- **User Prompts Given (Chronological):** List every user prompt/request given across the session with key constraints, questions, and approvals.
- **Discussion & Key AI Responses (Short):** Summarize key clarifications, design trade-offs, options chosen, and AI answers per turn.
- **Files Read by Task:** Map every file inspected (code, specs, prompts, skills, reference repos) to the specific task/subtask it informed.
- **Files Modified / Created / Deleted by Task:** Map every file changed to its owning task/subtask, summarizing what changed, why, commit hash (if committed), and verified check results.
- **Pending / Blocked / Suggested Items:** Capture unfinished work, open ambiguities, suggestions (`plans/suggestions/`), newly learned rules (`learned/`), 4-part RCAs (`rca/`), and new CLI verbs/aliases.

## Phase 1B: Persist Session Chat History Ledger (`.ai-memory/learned/`)

Pick the next unused two-digit prefix `<NN>` from `.ai-memory/learned/readme.md` (and check `.ai-memory/learned/` files) and write `.ai-memory/learned/<NN>-chat-history-<YYYY-MM-DD>-<slug>.md` (or update the current session's `session-summary` file) using this exact structure:

```markdown
# Session Chat History & Task Audit — <Title>

- DateUtc: YYYY-MM-DDTHH:MM:SSZ
- Updated: YYYY-MM-DD
- Branch: <branch>
- CommitsAudited: <latest-hashes-or-uncommitted>

## 1. User Prompts Given (Chronological)

1. **Prompt 1 (<topic>):** > <concise or verbatim user instruction & key constraints>
2. **Prompt 2 (<topic>):** > <concise or verbatim user instruction & key constraints>

## 2. Discussion & Key AI Responses (Short)

- **Turn 1:** <clarification / architectural choice / confirmation / outcome>
- **Turn 2:** <findings shared / root cause explained / user feedback applied>

## 3. Task-to-File Matrix (Files Read vs Modified by Task)

### Task A: <Task Title / ID>
- **Status:** <completed | in-progress | blocked>
- **Files Read:**
  - `<relative/path/one>` — <reason / what was learned>
- **Files Created / Modified / Deleted:**
  - `[modified]` `<relative/path/two>` — <what changed & why>
  - `[created]` `<relative/path/three>` — <purpose>
- **Verification:** `<exact commands run & observed counts/status>`

## 4. Decisions, Learnings, Ambiguities & Open Threads

- **Decisions / Learned:** <links to learned/ or 02-spec/ files>
- **RCAs / Avoid Rules:** <links to rca/resolved/ or strictly-avoid.md>
- **Pending / Follow-Up:** <links to plans/pending/ or ambiguity/new/>
```

Immediately register the new file in `.ai-memory/learned/readme.md` (keeping sequence count accurate).

## Phase 2: Move Completed Plans

For every plan finished this turn:

```sh
mv .ai-memory/plans/pending/<NN>-<slug>.md .ai-memory/plans/completed/<NN>-<slug>.md
```

Update `Status: pending` -> `Status: completed` (plus `Updated: YYYY-MM-DD`), and update `.ai-memory/plans/readme.md` including its Recent Completed Tasks Register (last 20 tasks).

## Phase 3: Move Resolved Ambiguities

For every ambiguity answered by the user:

```sh
mv .ai-memory/ambiguity/new/<NN>-<slug>.md .ai-memory/ambiguity/resolved/<NN>-<slug>.md
```

Append `## Resolution` (`Answered on`, `Decision`, `Applied solution`), flip `Status: open` -> `Status: resolved`, and update `.ai-memory/ambiguity/README.md`.

## Phase 4: Capture Knowledge, Skills & Coding-Guideline Parity

1. New patterns/conventions/sessions -> `.ai-memory/learned/<NN>-<slug>.md` + `.ai-memory/learned/readme.md`.
2. New bans/anti-patterns -> append to `.ai-memory/strictly-avoid.md` and `.ai-memory/avoid/`.
3. Bug post-mortems -> `.ai-memory/rca/resolved/<NN>-<slug>.md` using 4-part RCA (Root Cause 1 sentence, Trace, Corrective Patch, Regression Guard).
4. New/updated automation scripts -> register in `03-ai-scripts/readme.md`.
5. New/updated prompts or guidelines -> update twin skills in `.agents/skills/<slug>/skill.md` and `.cursor/skills/<slug>/skill.md`, mirror coding guideline files (`34-compiled-simple-coding-guidelines.md`, `.ai-memory/coding-guidelines.md`, `.cursorrules`), and validate via `python -B 03-ai-scripts/53-skill-frontmatter-validator.py`.

## Phase 5: Update `what-to-read.md` & Root `readme.md`

1. Prepend a UTC ISO-8601 changelog entry to `.ai-memory/what-to-read.md` referencing newly written chat-history / learned files, completed plans, and verified checks.
2. Verify root `readme.md` is lowercase and matches `.ai-memory/what-to-read.md`.
3. Preserve all detailed specifications verbatim without shrinkage or lossy summarization.

---

## Completion Confirmation

Reply with this exact markdown block, real audited numbers only:

```markdown
# Memory Update Complete

- Chat history files written/updated: [N]
- User prompts captured: [N]
- Tasks with read/modified file matrices logged: [N]
- Plans completed this turn: [N]
- Plans created this turn: [N]
- Ambiguities resolved this turn: [N]
- Ambiguities opened this turn: [N]
- Issues / RCAs logged this turn: [N]
- CI/CD issues logged this turn: [N]
- Learned memory files written: [N]
- Skills updated & synced: [S]
- Coding guideline & rules updated: [U]
- Suggestions logged: [N]
- Root readme lowercase & LF verified: [Yes/No]

## Current State Summary

- Total pending plans: [N]  (from .ai-memory/plans/readme.md)
- Total open ambiguities: [N]  (from .ai-memory/ambiguity/new/)
- Total open RCA issues: [N]  (from .ai-memory/rca/new/)
- Total learned & chat-history memory files: [N]  (from .ai-memory/learned/readme.md)

Next turn will read this state cleanly.
```

---

## Checklist Before Replying (Every Box)

### Chat History & Task Traceability Checklist
1. [ ] Inspected last 30 git commits (`git log -n 30 --oneline --stat`) and recent commit diffs.
2. [ ] Recorded chronological **user prompts given** in `.ai-memory/learned/` (recovered compacted turns cleanly via `gitmap intel` / transcript logs where needed; zero invented quotes).
3. [ ] Recorded **short discussion & key AI responses** summary per turn (factual only; zero chain-of-thought dumps).
4. [ ] Logged **files read per task** (every inspected codebase, spec, prompt, and reference file mapped to its task using relative paths).
5. [ ] Logged **files modified, created, moved, or deleted per task** (with *what*, *why*, commit ref, and verification results).
6. [ ] Registered the new/updated `<NN>-chat-history-...` / `session-summary` file in `.ai-memory/learned/readme.md` with `Updated: YYYY-MM-DD`.

### 7-Domain Memory & Index Synchronization Checklist
7. [ ] Walked `.ai-memory/` recursively (`ambiguity/`, `rca/`, `avoid/`, `learned/`, `plans/`, `research/`, `screenshots/`); noted/resolved gaps.
8. [ ] Audited `.ai-memory/plans/readme.md` and verified the Recent Completed Tasks Register (last 20 tasks) matches `plans/completed/` and `plans/pending/`.
9. [ ] Moved finished plans via `mv` from `plans/pending/` -> `plans/completed/`, flipped `Status: completed`, and ensured zero stray files sit directly in `plans/`.
10. [ ] Moved resolved ambiguities via `mv` from `ambiguity/new/` -> `ambiguity/resolved/` with `## Resolution` block and `Status: resolved`.
11. [ ] Logged bugs/regressions/CI issues in `.ai-memory/rca/` with full 4-part RCA contract (no duplicate files).
12. [ ] Appended new negative constraints to `.ai-memory/strictly-avoid.md` and `.ai-memory/avoid/` without overwriting existing lines.
13. [ ] Logged deferred/unapproved proposals in `.ai-memory/plans/suggestions/01-legacy-suggestions.md` & `README.md`.
14. [ ] Registered any new/updated automation scripts in `03-ai-scripts/readme.md`.
15. [ ] Prepended UTC ISO-8601 entry to `.ai-memory/what-to-read.md` and verified root lowercase `readme.md` sync.
16. [ ] Confirmed detailed specs (`02-spec/21-app/`, `02-spec/02-coding-guidelines/`, `02-spec/03-error-manage/`) were NEVER truncated or shrunk.

### Coding Guideline, Skill Parity & Hygiene Checklist
17. [ ] Verified coding guideline mirrors match byte-for-byte (`02-spec/17-consolidated-guidelines/34-compiled-simple-coding-guidelines.md`, `.ai-memory/coding-guidelines.md`, `.cursorrules`).
18. [ ] Verified twin skills in `.agents/skills/` and `.cursor/skills/` match (`77-mirror-skills-from-prompts.py`), YAML frontmatter passes (`python -B 03-ai-scripts/53-skill-frontmatter-validator.py`), and Gist parity checked (`gitmap gist status`) when prompts changed.
19. [ ] Verified 100% UNIX LF (`\n`, 0 CRLF), strictly lowercase new filenames, strictly relative git paths (`0` drive letters/`file:///`), and zero secrets (`repo-secrets` / `repo-cache` separation).
20. [ ] Emitted the Completion Confirmation block with real audited numbers (zero `[N]`/`[X]` placeholders).

---

## Actionable Items & Delivery Checklist

1. [ ] Ensure git repository cleanliness, `.gitignore` exclusions (`.tmp`, logs, build artifacts, binaries), and work on the current branch.
2. [ ] Fix uppercase `README.md` -> lowercase `readme.md` immediately if found.
3. [ ] Group approved changes into semantic GitMap commits (`gitmap cpc` / `cpf` / `cbf` / `cfr`) and push upstream when committing is part of the turn (`No Push = Not Done`).
4. [ ] **Detailed Task-to-File Change Summary:** Provide a clear summary in chat listing which files were read, created/modified/deleted per task, why each changed, and exact check results.

## STRICT AVOIDANCE: Never Disable CI/CD

> [!CAUTION]
> **NEVER disable any CI/CD checks, GitHub Actions, or validation workflows.**
> Strictly avoid commenting out, bypassing, or deleting CI/CD steps to force a pipeline to pass. Fix underlying issues legitimately. Disabling CI/CD is an auto-reject failure.

---

## Metadata

- slug: write-memory
- status: active
