---
name: write-memory
description: >-
  Persist session chat histories (user prompts given, short discussion and AI responses,
  files read per task, files modified/created/deleted per task), decisions, plans, RCAs,
  resolved ambiguities, strictly-avoid rules, and coding-guideline/skill parity into .ai-memory/.
---

# Memory Persistence, Chat History & Issue Logging

> **Invocation:** `@[write-memory](directory;.agents/skills/write-memory)`
> **Canonical Prompt:** `01-prompts/03-read-write/04-write-memory.md` (`v2.3.0`)

Persist everything that happened this session so the next AI knows the complete history without guessing: chronological user prompts, short discussion/responses, files read per task, files modified/created/deleted per task, decisions, plans, ambiguities, RCAs, and skill/guideline updates.

## Hard Rules (Non-Negotiable)

1. Folder is `.ai-memory/learned/`, NEVER `.ai-memory/memory/`, `learn-memory/`, or `memories/`. Keep files flat inside `.ai-memory/learned/` (`<NN>-<slug>.md` with `Updated: YYYY-MM-DD`) and register every addition/update in `.ai-memory/learned/readme.md`.
2. **Session Chat History Ledger (Mandatory):** Every memory write MUST persist a structured chat-history record in `.ai-memory/learned/<NN>-chat-history-<YYYY-MM-DD>-<slug>.md` (or dedicated `## Session Chat History & Task Audit` section in the active session summary) containing:
   - Chronological **User Prompts Given** (exact directives/requests; recover earlier turns via `gitmap intel` or transcript logs if compacted — never invent quotes).
   - **Short Discussion & Key AI Responses** (concise factual recap per turn, zero internal monologue).
   - **Files Read by Task** (relative git paths mapped to each task/subtask they informed).
   - **Files Modified / Created / Deleted by Task** (relative git paths mapped to owning task/subtask + what changed, why, commit ref, and verified checks).
3. Move completed plans via `mv` from `.ai-memory/plans/pending/` -> `.ai-memory/plans/completed/` (`Status: completed`), keep `plans/` root clean (`readme.md` only), and update `.ai-memory/plans/readme.md` + Recent 20 Completed Tasks Register.
4. Move answered ambiguities via `mv` from `.ai-memory/ambiguity/new/` -> `.ai-memory/ambiguity/resolved/` with `## Resolution` and `Status: resolved`; update `.ai-memory/ambiguity/README.md`.
5. Never overwrite `.ai-memory/strictly-avoid.md` or `.ai-memory/avoid/*.md`; append only without duplication. Record 4-part RCAs in `.ai-memory/rca/` and deferred ideas in `.ai-memory/plans/suggestions/`.
6. Maintain `.ai-memory/what-to-read.md` (prepend UTC ISO-8601 entry) in sync with lowercase root `readme.md`; enforce strictly relative git paths (no `C:\`, `D:\`, `file:///`), strictly lowercase filenames, and 100% UNIX LF (`\n`).
7. Verify coding-guideline parity (`02-spec/17-consolidated-guidelines/34-compiled-simple-coding-guidelines.md` == `.ai-memory/coding-guidelines.md` == `.cursorrules`), twin skill parity (`.agents/skills/` == `.cursor/skills/` + `53-skill-frontmatter-validator.py`), and `03-ai-scripts/readme.md` registrations.
8. Audit last 30 git commits (`git log -n 30 --oneline --stat`) and recent 20 tasks before writing; keep detailed specs verbatim (never shrink); never store secrets (`repo-secrets`) or temporary scripts (`repo-cache`) in `.ai-memory/`.

## Quick Routing & Checklist

```text
Session turn ended
├─ Prompts + short discussion/responses + files read/modified by task
│  -> .ai-memory/learned/<NN>-chat-history-<YYYY-MM-DD>-<slug>.md + learned/readme.md
├─ Plan completed -> mv pending/ -> completed/ + update plans/readme.md
├─ Ambiguity answered -> mv new/ -> resolved/ + ## Resolution + ambiguity/README.md
├─ Bug / CI failure -> .ai-memory/rca/resolved/<NN>-<slug>.md (4-part RCA)
├─ New ban / anti-pattern -> append .ai-memory/strictly-avoid.md & avoid/
├─ Idea / unapproved proposal -> .ai-memory/plans/suggestions/01-legacy-suggestions.md
└─ Coding guidelines / skills updated -> sync 34/.ai-memory/.cursorrules + .agents/.cursor twins + validator
```

Before finishing, verify every box in `01-prompts/03-read-write/04-write-memory.md` and reply with audited real numbers (zero `[N]`/`[X]` placeholders):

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
