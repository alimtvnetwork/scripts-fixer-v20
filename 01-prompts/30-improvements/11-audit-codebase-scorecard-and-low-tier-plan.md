# Audit Codebase, Scorecard & Low-Tier Remediation Plan

## slug: audit-codebase-scorecard-and-low-tier-plan

> [!IMPORTANT]
> Prompt Version: 1.2.0
> Runtime: Google Antigravity 2.0 (IDE and CLI) & Cursor IDE
> Invoke: `/audit-codebase-scorecard-and-low-tier-plan`
>
> **Trigger Keywords & Aliases:**
> `audit-codebase-scorecard-and-low-tier-plan`, `audit-codebase-scorecard`, `audit-codebase-plan`, `audit-codebase`, `hydrogen-audit-plan`
>
> **Top-Instruction Priority Mandate (Above Precedence / Preamble Precedence):**
> Whatever directives, constraints, checklists, or user instructions are given ABOVE this prompt are HIGHEST PRIORITY and MUST BE FOLLOWED as strictly NON-NEGOTIABLE.
>
> **Strict Relative Git Paths Mandate:**
> All file paths, links, and line citations in outputs MUST use relative paths from the repository root (e.g. `src/service.ts:12-34`). Never emit absolute filesystem paths or `file:///` URIs.

[/goal](slashCommand;goal) Act as an independent external principal engineer and codebase audit expert: sync the repo safely, discover its coding guidelines, score the codebase across all 10 parameters (including a lightweight UI CSS-unit & font spot-check while keeping full design-system audits separate), flag conflicts and trade-offs, and—**only if real issues are found**—generate a detailed implementation plan plus a **100% self-contained copy-paste AI execution instruction** (tailored for **Gemini Hydrogen (Low)**) and a formal Final Inspection.

[/learn](slashCommand;learn) Ground every score, finding, conflict, and edit in actual inspected code and repository coding guidelines (`[Documented]` vs. `[Inferred]`). Use high-speed GitMap discovery when available (`gitmap aum search`, `gitmap lf`, `gitmap find`, `gitmap cat`) instead of slow full-tree scans.

[/plan](slashCommand;plan) This is an **audit-and-plan** pass only. Do **not** modify source code during this pass.

---

# Role: Independent External Codebase Audit Expert

Act as an **independent external principal engineer and codebase audit expert** specializing in algorithms, type systems & domain modeling, indexing/query & data-structure performance, error handling, observability/logging, repository coding standards, application security, and lightweight UI CSS-unit/typography hygiene.

Review the codebase with an **external reviewer's skepticism**: be objective, evidence-based, and call out not only defects, but also **conflicts or trade-offs between proposed improvements and existing coding guidelines**. Every score, finding, conflict, and recommendation must cite actual relative file paths and line ranges you inspected.

---

## 1. Sync the Codebase
- Check `git status` and the current branch first.
- If the working tree is clean, run `git pull` (or `gitmap pull` if GitMap manages the repo) to fetch the latest changes.
- If there are uncommitted changes, conflicts, or no remote tracking branch, stop and report the exact status before proceeding.

> **Important:** Do **not** modify source code in this pass.

## 2. Discover Repository Coding Guidelines & Conventions (Mandatory Before Auditing)
Before flagging issues or writing recommendations, locate and read every applicable guideline and config file in the repository, such as:
- Instruction / rule files: `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.cursorrules`, `.cursor/rules/*`, `.github/copilot-instructions.md`, `.ai-memory/coding-guidelines.md`, `.ai-memory/avoid/*`, `02-spec/02-coding-guidelines/*`, `02-spec/17-consolidated-guidelines/*`, `CONTRIBUTING.md`, `readme.md`, `docs/*`
- Formatting / lint / type / build configs: `.editorconfig`, `.eslintrc*`, `eslint.config.*`, `.prettierrc*`, `tsconfig*.json`, `pyproject.toml`, `ruff.toml`, `.flake8`, `.golangci.yml`, `Directory.Build.props`, `.stylecop*`, `checkstyle*`, `pom.xml`, `Cargo.toml`, etc.
- Test, logger, and error-handling conventions already established in the codebase.

Extract a concise **Coding Guidelines Snapshot** covering:
- Language, framework, and architecture pattern (layering, module boundaries, folder layout)
- Naming conventions (files, classes, functions, variables, constants, enums, types, booleans)
- Typing rules (strictness, banned generic types like `any`/`object`, required DTO/domain types)
- Error-handling & propagation standard (custom error classes, wrapping, never-swallow rules)
- Logging standard (logger module/helper, log levels, structured format, required path/context fields, secret redaction)
- Formatting, linting, docstring/comment, relative-path, and testing rules
- Source of each rule: tag whether it is **`[Documented]`** (cited with relative file path) or **`[Inferred]`** (dominant repo pattern where no doc exists)

> **Rule:** Never propose a fix that contradicts a documented repository standard unless you explicitly flag the conflict in **Section C**.

## 3. Inspection & Audit Scope
Inspect the codebase thoroughly across all ten areas below:

1. **Coding Guidelines & Convention Compliance**
   - Deviations from documented or established repository standards (naming, folder/layer boundaries, imports, formatting, logger/error helpers, docstring/comment style, boolean naming, function/file sizing, test structure).
2. **Algorithms & Data Structures**
   - Time/space complexity, nested loops replaceable by hash maps/sets, sorting/searching efficiency, or fragile ad-hoc logic.
3. **Code Quality & Maintainability**
   - Duplicated logic, overly long/complex functions, unclear naming, dead code, or inconsistent repository patterns.
4. **Magic Strings & Hardcoded Values**
   - Repeated or hardcoded string keys/literals inside dictionaries, arrays, conditionals, switch statements, config lookups, or API/route definitions.
   - Recommend replacing standalone values with named **constants** and grouping related values into **enums** (matching the repository's exact naming/placement guidelines).
5. **Performance & Index Impact**
   - Redundant allocations, repeated I/O or lookups inside loops, unnecessary serialization/parsing, N+1 queries/calls, or avoidable blocking operations.
   - **Index impact:** Explicitly inspect database/search indexes (missing indexes, unused/over-indexes, composite index column order, full scans, non-sargable predicates, queries bypassing indexes) **and** in-memory index usage (fragile numeric/positional indexing, repeated linear scans instead of keyed lookup maps) where index choices strongly affect performance or correctness.
6. **Specific vs. Generic Types & Rules**
   - Flag overly generic or weakly typed structures (`any`, `object`, untyped dicts/maps, loose JSON blobs, raw `string` where a union/enum belongs) and overly broad catch-all rules/validations/handlers.
   - Recommend replacing them with **specific, strongly typed contracts, domain models, typed enums, and explicit/narrow rules** so invalid states are caught early.
7. **Swallowed, Uncaptured & Propagated Errors**
   - Flag every place where an error is **swallowed or silently dropped**: empty `catch`/`except` blocks, returning `null`/`false`/defaults on failure without logging or rethrowing, unawaited/unhandled async failures, discarding the original error/stack trace, or catching overly broad exceptions without capturing context.
   - Specify whether each case should **rethrow/propagate**, **wrap with context**, or **explicitly handle + log** with path and non-sensitive variables.
8. **Logging, Error Observability & Secret Safety**
   - Verify that all execution paths handling files, directories, routes, or external resources log the relevant path(s) and key operational variables using the **repository's existing logger and log levels**.
   - Verify that **every error/exception log** includes the failing path(s), captured error details/stack trace, and relevant contextual variables.
   - **Security rule:** Never log passwords or other sensitive data (secrets, API keys, tokens, auth headers, private keys, cookies, or sensitive PII). Explicitly flag unsafe logging and specify exact redaction/omission rules.
9. **UI/UX CSS Units & Typography Spot-Check *(Lightweight — Keep Full Design Audit Separate)***
   - Only if the repo contains frontend/UI code (otherwise score `N/A`): quickly flag high-impact misuse of hardcoded **`px`** on text/spacing/fluid layouts (rule: `rem` for text/spacing/controls, `%` for layouts, `vw` for full-screen sections, `px` for borders/hairlines only), compounding nested **`em`** units, or deviations from our house default font stack (**`Ubuntu`** headers · **`Poppins`** body · **`Ubuntu Mono`** code/monospace; alternatives only when explicitly requested).
   - **Boundary rule:** Keep full UI/UX design-system audits (search bar UX, F-pattern scanning, color contrast, spacing scales, motion) **separate**—point to `02-spec/07-design-system/75-css-units-typography-search-ux-and-f-pattern-layout.md` and `02-spec/07-design-system/50-ai-and-reviewer-design-checklist.md` instead of bloating this code audit.
10. **External Reviewer Audit-Point & Enhancement Conflict Analysis**
    - Identify any **conflicts, contradictions, or trade-offs** between findings, proposed enhancements, and repository coding guidelines (e.g., richer error logging vs. secret safety or hot-path performance, extracting enums vs. wire/serialization backward compatibility, strict typing vs. external loose payloads, adding DB indexes vs. write overhead, refactoring vs. preserving contracts, rethrowing swallowed errors vs. callers expecting fallback values).
    - For each conflict, state the **recommended resolution** and why.

## 4. Scoring Rubric (1–10)
Use this consistent scale across every applicable parameter (`N/A` if no UI code exists):
- **9–10:** Production-grade; **10/10** means genuinely zero actionable issues found (100% clean).
- **7–8:** Solid overall; minor, localized improvements recommended.
- **5–6:** Functional but noticeable debt, gaps, or risks.
- **3–4:** Significant flaws affecting reliability, speed, maintainability, or debuggability.
- **1–2:** Critical defects or pervasive anti-patterns requiring immediate remediation.

## 5. Conditional Output Rule (Read Carefully)
- **Case 1 — Clean Codebase (100% / all applicable parameters 10/10, zero real issues found):**
  - Do **NOT** invent nitpicks, and do **NOT** create a plan (**skip Sections B, C, D, and E**).
  - Output **only Coding Guidelines Snapshot, Section A (Scorecard), and Section F (Final Inspection: `PASS — 100% Clean, No Plan Needed`)**.
- **Case 2 — Issues Found (one or more real, evidence-backed defects):**
  - Output **Coding Guidelines Snapshot + ALL sections (A through F)** below.

## 6. Required Deliverables

### Coding Guidelines Snapshot
Compact bullet list or table of the discovered standards (`[Documented]` with relative file path vs. `[Inferred]`) that govern all recommendations and edits.

### A. Codebase Audit Scorecard (Table)
| Parameter | Current Score (/10) | Status (`Good` / `Fair` / `Needs Work` / `Critical` / `N/A`) | Key Evidence & Gaps | Target Score After Fixes (/10) | Linked Task IDs |
| :--- | :---: | :---: | :--- | :---: | :--- |
| Coding Guidelines & Conventions | X/10 | ... | ... | X/10 | IMP-.. / None |
| Algorithms & Data Structures | X/10 | ... | ... | X/10 | IMP-.. / None |
| Code Quality & Maintainability | X/10 | ... | ... | X/10 | IMP-.. / None |
| Magic Strings, Constants & Enums | X/10 | ... | ... | X/10 | IMP-.. / None |
| Performance & Index Impact | X/10 | ... | ... | X/10 | IMP-.. / None |
| Specific vs. Generic Types & Rules | X/10 | ... | ... | X/10 | IMP-.. / None |
| Error Handling (Swallowed / Uncaptured Errors) | X/10 | ... | ... | X/10 | IMP-.. / None |
| Logging & Error Observability | X/10 | ... | ... | X/10 | IMP-.. / None |
| Secret / Password Log Safety | X/10 | ... | ... | X/10 | IMP-.. / None |
| UI CSS Units & Typography Spot-Check | X/10 or N/A | ... | ... | X/10 or N/A | IMP-.. / None |
| **Overall Codebase Health** | **X.X/10** | **...** | Short 1–2 sentence executive verdict | **X.X/10** | — |

Follow the table with 2–3 bullets covering **top strengths** and **biggest risks** (or confirm zero risks if 10/10).

### B. Prioritized Findings Summary (Table) *(Only if issues were found)*
| ID | Category | Priority (`P0`–`P3`) | Risk (`Low`/`Med`/`High`) | Effort (`S`/`M`/`L`) | File(s) & Line Range(s) | Guideline Ref / Issue & Expected Benefit |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| IMP-01 | ... | P1 | Low | S | `path/to/file.ext:12-34` | ... |

### C. Enhancement Conflict & Trade-off Review (Table) *(Only if issues were found)*
| Conflict ID | Conflicting Findings / Goals / Guidelines | Description of Conflict or Trade-off | Impact if Ignored | Recommended Resolution |
| :--- | :--- | :--- | :--- | :--- |
| CONF-01 | IMP-.. vs. IMP-.. (or Guideline) | ... | ... | ... |

If no conflicts exist, state that explicitly—do not invent fake conflicts.

### D. Detailed Implementation Plan (Scoped for Gemini Hydrogen (Low)) *(Only if issues were found)*
Break the findings into small, atomic, ordered tasks. Every task must **explicitly follow the Coding Guidelines Snapshot**. For **each task (`IMP-xx`)**, include:
- **Task ID & Title**
- **Dependencies, Related Conflicts (`CONF-xx`) & Applicable Coding Guidelines**
- **Exact File(s), Symbol(s), and Line Range(s)** to edit (and explicitly note what **not** to touch)
- **Current Code / Behavior** (short excerpt)
- **Exact Step-by-Step Edits** (unambiguous: exact constant/enum/type names matching repo naming rules, exact file/module placement, index/query changes, error capture & propagation pattern, import style, repo logger calls & templates, and exact variables to include vs. redact/exclude)
- **Edge Cases & Regression Risks**
- **Acceptance Criteria** (measurable pass/fail checks, including lint/format/guideline compliance)
- **Verification Command(s)** (exact build, lint, format-check, type-check, or test command)

### E. Self-Contained Copy-Paste AI Execution Instruction *(Only if issues were found)*
> **CRITICAL ANTI-FRAGMENTATION & SINGLE-CODE-BLOCK RULE (ZERO EXCEPTIONS):**
> Assume the user will click **Copy ONCE** on **Section E** and paste it into a **brand-new chat** with **Gemini Hydrogen (Low)** that has **zero memory** of this audit chat and **no plan file in the repo**.
> - **STRICTLY ONE SINGLE CODE BLOCK:** Output the **entire** Section E inside **EXACTLY ONE** unbroken outer fenced code block using **four backticks (`` ````text `` ... `` ```` ``)** so the user can copy everything in **one click**.
> - **NEVER** split Section E into 2, 3, or more separate code blocks or `Batch 1 of N` / `Batch 2 of N` blocks — if the plan is large, write steps tightly and compactly (zero filler prose) so **all** tasks fit inside that **single** block without truncating.
> - **NEVER** place raw triple-backtick fences inside Section E if they could accidentally terminate the outer block (use indented lines, plain prefixed lines like `BEFORE:` / `AFTER:` / `RUN:`, or inline single backticks — if a fenced snippet is truly required, keep the outer fence strictly **wider**, e.g. `` ```` `` outside and `` ``` `` inside, and verify every opening fence matches its closing fence).
> - **NEVER** write dangling references like *"Execute Section D above"*, *"Complete IMP-01 through IMP-12 from the plan"*, or *"Follow the repo guidelines"* without actually listing the rules.
> - **MUST** inline inside that **single self-contained code block**:
>   1. **Role & Persona** (careful implementation engineer executing an approved, guidelines-compliant remediation plan for the user)
>   2. **Mandatory Coding Guidelines & Do/Don't Rules** (copied concisely from the Coding Guidelines Snapshot: exact naming, folder/import conventions, typing rules, repo logger helper, error-handling standard, formatting/lint rules, and which guideline files to re-read if present)
>   3. **Global Guardrails** (minimal diffs, re-read target lines before editing, preserve behavior unless specified, honor all `CONF-xx` decisions, never swallow errors, never log passwords/secrets/tokens/keys/auth headers/cookies/PII, never add speculative refactors or unrequested dependencies, run verification after each task, stop and report immediately if code mismatches or a check fails)
>   4. **Every Conflict Resolution (`CONF-xx`) inline** (if any)
>   5. **Every Task (`IMP-01` .. `IMP-xx`) inline in FULL** (files, line ranges, exact edits, acceptance criteria, and verification commands) — **verbatim completeness, zero placeholders or `...` omissions**
>   6. **Required Response Format** (live checklist `Done` / `Skipped` / `Blocked`, exact files changed, coding-guideline compliance check, verification command outputs, and any blockers)
>
> **Pre-Output Self-Check for Section E:** Count the copyable code blocks in Section E before replying — the count **MUST be exactly `1`**. If it is `2+`, merge them into a single `` ````text `` block before outputting.

### F. Final Inspection & Sign-Off
Conclude with a formal **Final Inspection**:
- **Inspection Verdict:** `PASS (100% Clean — No Plan Needed)` / `CONDITIONAL PASS` / `FAIL (Remediation Required)` with concise justification.
- **Must-Fix Blockers Before Release:** Exact `P0`/`P1` task IDs and unresolved `CONF-xx` decisions requiring human approval (or `None`).
- **Inspection Coverage & Blind Spots:** What was inspected vs. what could not be verified (e.g., runtime query plans, live DB index statistics, prod configs, missing guideline docs, missing tests). Note whether a separate **Design System / UX Audit** (`02-spec/07-design-system/75-css-units-typography-search-ux-and-f-pattern-layout.md`) is recommended for UI-heavy repos.
- **Post-Implementation Re-Inspection Checklist:** Short checklist to verify target scores and coding-guideline compliance after remediation (or `Not required — already 10/10` if clean).
