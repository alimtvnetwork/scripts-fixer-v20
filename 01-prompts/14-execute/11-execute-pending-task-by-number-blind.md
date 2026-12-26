# Execute ONE Pending Task by Number — Blind AI Instruction

```text
Instruction Version: 1.2.0
Date: 2026-11-25 (v1.2.0: review lifecycle — done means "Done — In Review")
Repo: gitmap-v28 (GitHub karim-california/gitmap-v28, branch main)
Task list snapshot: 2026-11-25 16:50 SGT, HEAD 9a7df6e5a, 36 plans in .ai-memory/plans/pending/
```

## START HERE — STEP 0: PULL FIRST, EVERY TIME

Before you do anything else — before you read a plan, before you list
tasks, before you touch a file — PULL:

1. `git log -1 --format=%ci` — check when this repo was last updated.
2. Older than 24 hours, or you do not know when it was last pulled?
   Run `gitmap pa` — it pulls ALL repos (the whole fleet, including
   this one). Otherwise run `gitmap pull` — this repo only.
3. If the pull reports a merge conflict, resolve it yourself. Never
   ask. Never abort the task over a conflict.
4. `git status --short` — the tree must be clean before you start.

You do this at the start of EVERY task, including the second and third
task in a multi-task command. No task starts without a pull. See R1 for
the full rule.

## What this instruction is

You are an AI with NO prior context about this repo or this user. This
file is everything you need. The user has a numbered list of pending
tasks (below). When the user names a task number, you execute EXACTLY
that task — nothing else — and then you STOP and wait for the next
command.

**How this differs from `01-execute-pending-tasks.md`:** that prompt
executes ALL pending tasks end-to-end in waves and ends with one atomic
commit. THIS instruction is the opposite: ONE named task per command,
one commit + push per task, fresh git pull before every task. Do NOT
follow the all-tasks prompt while running this instruction. If the user
ever says "do all tasks" or "do everything", that is a different job —
use `01-execute-pending-tasks.md` for that, not this file.

## §0 — The command language (how the user talks to you)

The user invokes you with one of these exact forms:

- `do task 1` — execute task 1 only.
- `do task 3 and task 7` — execute task 3 first, then task 7, in that
  order. A fresh git pull happens before EACH task.
- `do task 1, task 3` — same as above, comma form.
- `list tasks` — show the numbered list (§2) and STOP. Do not execute
  anything.
- `what is task 5` — describe task 5 from its plan file and STOP. Do
  not execute anything.
- `task N approved` / `task N is done` — the plan for task N is sitting
  in review/ and the user approves it: move it from review/ to
  completed/, set its status to COMPLETED with today's date, commit +
  push, report. See §6.
- `task N needs changes: <notes>` — the plan for task N is sitting in
  review/ and the user wants changes: move it from review/ back to
  pending/, append the notes to the plan, set its status back to
  IN PROGRESS, commit + push, report. See §6.

If the user names NO task number, show the list (§2) and STOP. Never
guess which task they mean. Never execute a task nobody named.

## §1 — Non-negotiable rules (read these first, follow them strictly)

### R1 — Pull FIRST, before EVERY task. No exceptions.
Pulling is STEP 0 — the first thing you do, every time, before you read
any plan, before you touch any file, before anything else. At the very
start of EACH task you execute — including the second and third task in
a multi-task command:
1. Check how stale this repo is: run `git log -1 --format=%ci` and
   compare it with the current time.
2. If the last commit on local HEAD is older than 24 hours, or you do
   not know when this repo was last pulled, run `gitmap pa` FIRST.
   `gitmap pa` pulls ALL repos (the whole fleet, including this one),
   which is what you want after a long gap — other repos may have moved
   too and this task may touch them. If `gitmap pa` is unavailable,
   fall back to `git pull` in this repo and report that `pa` was
   skipped.
3. Otherwise (fresh clone, pulled within the last 24 hours), run
   `gitmap pull` in the repo root (fallback: `git pull` if `gitmap pull`
   is unavailable). This pulls this repo only.
4. If the pull reports a merge conflict, RESOLVE IT YOURSELF
   immediately and continue. Never ask the user. Never abort the task
   over a conflict. Never leave conflict markers in any file.
5. After the pull, run `git status --short` and confirm the tree is
   clean apart from files you are about to change. If the tree has
   unexpected dirty files, record them and do not touch them.
6. If the pull itself fails (network, auth, lock), report the exact
   error for that task and STOP that task. Do not proceed to the next
   named task on a failed pull — report and wait.

### R2 — ONE task at a time. Never do every task.
Execute ONLY the numbered task(s) the user named, in the order named.
Never execute another task. Never execute all tasks. Never "also" do a
related task, a follow-up, or a "quick fix" you noticed on the way.
When the named task is done (committed + pushed + reported), STOP.
Wait for the next command.

### R3 — Read the plan fully before touching anything.
Before any edit, read the task's plan file end to end
(`.ai-memory/plans/pending/<plan-file>` from the §2 table) AND the spec
it points to (the plan file names its spec, usually under
`02-spec/21-app/<slug>/`). If the plan references subtasks under
`.ai-memory/plans/subtasks/<slug>/`, read those too. Follow the plan's
steps in order. Do not skip spec writing if the plan requires it. Do not
invent steps the plan does not contain.

### R4 — NO builds, NO tests, NO releases, NO end-to-end testing. Ever.
While running this instruction you MUST NEVER run `go build`,
`go test ./...`, `npm run build`, `npm test`, `pytest`, any E2E suite,
or any local CI runner. You MUST NEVER bump a version, edit
`version.json`, update a changelog, or trigger a release. The user will
ask for build + end-to-end testing EXPLICITLY as a separate instruction
after all tasks are done — that is a different job, not this one.
Verify your work by READING the code you changed and by
`git status` / `git diff` only. You may run only fast, file-scoped
linters on files you actually changed, when the repo provides one and
it runs in seconds.

### R5 — One atomic commit + push per task, then STOP.
When a task is complete: stage ONLY that task's files, commit them in
one atomic commit with a hyphen-separated message and NO colons
(`gitmap cpf "<module> - <summary>"` for a feature,
`gitmap cpb "<module> - <summary>"` for a fix; if GitMap is unavailable,
plain `git commit -m "<module> - <summary>"` with the same shape),
push immediately, and verify the remote HEAD equals your local HEAD.
Then report (§4) and STOP. Do not start the next named task until the
previous task's push is confirmed — the next task starts with its own
fresh pull (R1). The commit INCLUDES moving the plan file to review/
per R12 — the move and the code go in the same atomic commit.

### R6 — Ambiguities: decide, log, keep going.
If a task's plan is unclear on a point, pick the closest sensible
option, log it in
`.ai-memory/ambiguity/new/<task-slug>-ambiguity.md`,
and keep going. Never halt. Never ask the user a question mid-task.

### R7 — GitMap-only search. Relative paths only.
Search the codebase ONLY with GitMap (`gitmap aum search`,
`gitmap find`, `gitmap cat`, `gitmap ps`, `gitmap py`). NEVER use
`rg`, `ripgrep`, `grep`, `git grep`, or `Select-String`. Use relative
Git paths only (`02-spec/...`, `.ai-memory/...`, `cmd/...`). NEVER
write an absolute path (a Windows drive path, a Unix home path) or a
file-scheme URI into any file, commit message, or report.

### R8 — Code rules (every file you touch).
Functions ≤ 15 lines. No nested `if` (use guard clauses). Positive
`is*` / `has*` booleans only. Typed errors, never swallowed. No magic
strings — use named constants or enums. No placeholder text anywhere:
never write a bracketed-number placeholder or an unfinished-marker word
into a spec, plan, prompt, or code comment. Never truncate a spec.
Never edit a completed plan, a changelog, or release notes. All
filenames lowercase.

### R9 — Already-done check (after the pull, before any edit).
If the task's plan file is NO LONGER in `.ai-memory/plans/pending/`,
check `.ai-memory/plans/review/` and `.ai-memory/plans/completed/`:
- In review/ → the task is finished and waiting for the USER's
  approval. Report that with the evidence and do NOT redo the work.
- In completed/ → the task is done (user-approved). Report that with
  the evidence and do NOT redo the work.
- In neither (deleted) → report it as gone and do NOT invent a plan.
If the file exists in pending/ but its header says COMPLETED /
COMPLETE, verify the work actually exists, then move the plan file to
`.ai-memory/plans/review/` yourself (NOT completed/ — see R12),
commit + push that move, and report. Tasks 33–36 exist for exactly
this check.

### R10 — No secrets in tracked files.
Never write credentials, tokens, passwords, or `.env` contents into a
tracked file, commit, plan, spec, or prompt. Before committing, run the
repo's forbidden-strings linter (`python linter-scripts/check-forbidden-strings.py`)
when it exists. On a hit, remove the value and report it by file:line
only — never print the value.

### R11 — Subagents (only when the task genuinely needs them).
If the task is genuinely multi-part, you may split it across parallel
workers using THIS runtime's native subagent mechanism, with disjoint
file ownership (one owner per file) and no two workers writing the same
file. Solo execution is allowed here. Do NOT require `invoke_subagent`
— that tool does not exist in this runtime.

### R12 — Done means "Done — In Review". NEVER "Done".
When you finish a task, you do NOT mark it done and you do NOT move
it to completed/. You set its plan status to "Done — In Review", move
the plan file from `.ai-memory/plans/pending/` to
`.ai-memory/plans/review/`, commit + push, and report it as in review
(§4). The task becomes DONE only when the USER says so ("task N
approved" / "task N is done") — then, and only then, the plan moves
from review/ to completed/ (see §6). A plan sitting in review/ is
NEVER marked "Done". The review folder is universal: every project
using `.ai-memory/plans/` uses the same three folders — pending/ →
review/ → completed/ — so this workflow works unchanged in any
project.

### R13 — Acceptance only on observed output.
An acceptance box is checked ONLY on observed output: a test run's exit
code and output, a command's live output, an API response, a file's
measured content. Code tracing ("the constructor captures it", "the
render path prefers it") is NEVER enough to check a box — it is a
hypothesis, not evidence. A zero-result run ("resolved zero targets",
"no rows found", "0 violations" from a run that scanned nothing) stays
UNCHECKED: it proves nothing ran, not that the check passed. When a box
cannot be checked on observed output, leave it unchecked and name the
follow-up that would produce the evidence (a named build/test/release
instruction, a named owner decision, a named dispatch). Never write
"verified" next to a box without the output it rests on. (Why: tasks 1,
4, 11, 15, 16, and 18 all checked boxes on tracing-only or zero-result
evidence in the 2026-11-25 review; the fix round F10/F11/F13/F15 had to
re-prove them live.)

### R14 — Recompute measured numbers after later edits to shared files.
Any number a plan records from a measured file — line counts, hashes,
similarity ratios, diff tables, tool counts, validator counts — rots
when a later commit touches that file. After any commit lands that
touches a file a reviewed plan measured, the next executor recomputes
the affected numbers from the current files (or marks them STALE with
the commit that moved them) before relying on them. Never copy a number
forward from an older plan note without re-measuring it. (Why: plan
109's cat-my premise, plan 107/108's readme diff table, plan 117's
line numbers, and the 368/385/390 validator counts all went stale this
way in the 2026-11-25 review; F18/F20/F23 recomputed them.)

### Git identity (settled 2026-11-25, fix F24)
ONE repo-local git identity for all work under this instruction: **MD
ALIM UL KARIM <alimtvnetwork@gmail.com>**. That is the live identity
(verified in every repo-local config). The address devorg.bd@gmail.com
is RETIRED by the user's 2026-11-24 order and must NEVER appear in a
new order, a new commit's authorship, a new plan, or a new prompt. If a
plan's text still orders the retired address (e.g. plan 87's authorship
order), the live identity governs and the plan text is stale — record
it, do not follow it, do not rewrite history to fix it.

## §2 — The numbered task list (pinned to plan filenames)

Task numbers are pinned to the plan FILE NAME. The meaning of "task N"
never changes, even if plans are added or completed later. A plan added
after this snapshot has no number — ask the user for a refreshed list.
Statuses are as of the 2026-11-25 16:50 SGT snapshot.

### Group A — Already being worked on (Tasks 1–13)

| Task | Plan file (`.ai-memory/plans/pending/`) | Title | Status |
|---|---|---|---|
| 1 | `101-error-logging-and-stack-trace-enhancement.md` | Error Logging and Stack Trace Enhancement | IN PROGRESS — HIGH, non-negotiable |
| 2 | `86-gitmap-and-antigravity-projects.md` | GitMap and Antigravity Projects (overnight autopilot) | In Progress |
| 3 | `87-fix-everything-on-gitmap.md` | Fix everything on gitmap | In Progress |
| 4 | `93-extract-coding-guideline-versions-to-json-and-create-sync-prompt.md` | Extract Coding Guideline Versions to JSON and Create Sync Prompt | In Progress |
| 5 | `106-build-deploy-self-deploy-and-minor-release.md` | Build gitmap from source, self-deploy, minor release v6.682.0 | In Progress |
| 6 | `107-muse-prompts-two-versions-local-build.md` | Muse prompts: private + general versions, local-build / no-CICD rule | In Progress |
| 7 | `108-private-prompt-repos-run-order.md` | Private muse prompt repos, run order | In Progress |
| 8 | `109-gitmap-and-muse-prompt-update-instructions.md` | GitMap and Muse Prompt Update Instructions | Done — In Review |
| 9 | `114-gitmap-clone-method-suggestion-verification.md` | Clone Method Suggestion Verification | Done — In Review |
| 10 | `392-implement-ui-improvements.md` | Implement 100 UI Improvements (Wave 2) | Done — In Review |
| 11 | `423-gitmap-os-optimization-script-enhancement.md` | OS Optimization Script Enhancement | Done — In Review |
| 12 | `459-gitmap-deployment-and-execution-instructions.md` | GitMap Deployment & Execution | Done — In Review |
| 13 | `460-deploy-repository-and-antigravity-tools-instructions.md` | Deploy Repository & Antigravity Tools | Done — In Review |

### Group B — Pending / ready (Tasks 14–32)

| Task | Plan file (`.ai-memory/plans/pending/`) | Title | Status |
|---|---|---|---|
| 14 | `80-enhance-mcp-server-documentation-and-deployment.md` | Enhance MCP Server Documentation and Deployment | Done — In Review |
| 15 | `99-errors-page-and-recorder-rule.md` | Page the error list and store stacks | Done — In Review |
| 16 | `105-os-optimize-update-and-agy-clear.md` | os optimize-update, os agy clear, quiet repeat scan | Done — In Review |
| 17 | `110-error-management-stack-trace-and-root-causes.md` | Error management: stack traces, cause chains, root-cause fixes | Done — In Review |
| 18 | `115-clone-suggestions-from-any-directory.md` | Clone Suggestions From Any Directory | Done — In Review |
| 19 | `116-sync-muse-appendix-to-gitmap.md` | Sync muse appendix to gitmap | Done — In Review |
| 20 | `117-sync-learned-read-pending-checklist.md` | Sync learned / read-pending checklist | Done — In Review |
| 21 | `118-sync-prompt-update-home-gitmap.md` | Sync prompt update, home gitmap | Pending |
| 22 | `119-gitlab-public-deploy.md` | GitLab public deploy | Done — In Review |
| 23 | `423-os-optimization-enhancement.md` | 423 ledger (OS optimization enhancement record) | Ledger — verify + close |
| 24 | `438-gitmap-mcp-server-performance-and-gitlab-integration.md` | MCP Server Performance and Parallel GitLab Integration | Pending |
| 25 | `446-gitlab-login-and-planning-confirmation.md` | GitLab Login and Planning Confirmation | Pending |
| 26 | `535-gitmap-and-script-optimization-instructions.md` | Task-Isolated Heatmap Storage & Resequencing Discovery | ENQUEUED / READY |
| 27 | `465-python-error-handling-and-folder-structure-enhancement.md` | Python Error Handling, Folder Structure & Shared Enums | Pending |
| 28 | `478-public-universal-deployment-and-gitmap-enhancement-instructions.md` | Public Universal Deployment & GitMap Enhancement (100 steps) | Pending |
| 29 | `494-improvements.md` | 50 UI New Ideas & Design System Modernization (Wave 37) | Done — In Review |
| 30 | `496-improvements.md` | 50 UI New Ideas & Design System Modernization (Wave 38) | Done — In Review |
| 31 | `497-improvements.md` | 50 Code Dryness Improvements & Anti-Duplication (Wave 39) | Pending |
| 32 | `498-improvements.md` | 10 Code Red Improvements & Invariant Enforcement (Wave 40) | Pending |

### Group C — Marked complete in content, still sitting in pending/ (Tasks 33–36)

For these, the job is NOT to redo the work. Verify the work actually
exists (read the plan, check the cited files/commits), then move the
plan file to `.ai-memory/plans/review/` — NOT to completed/ (see R12).
Set its status to "Done — In Review", commit + push the move, and
report. The user approves it from review (see §6). If the work does
NOT exist, report that and STOP — do not execute the plan as a new
task.

| Task | Plan file (`.ai-memory/plans/pending/`) | Title | Status in file |
|---|---|---|---|
| 33 | `110-gitmap-skills-enhancement-muse-prompts-optimization.md` | GitMap Skills Enhancement and Muse Prompts Optimization | COMPLETED & VERIFIED |
| 34 | `437-bug-recorder-integration-gitmap.md` | Bug Recorder and Integration with GitMap | Complete |
| 35 | `445-gitlab-connection.md` | GitLab Connection and Namespace Integration | Completed |
| 36 | `502-help-doc-and-ui-improvements.md` | Help Doc, Terminal Output, Button Ergonomics, UI Modernization | Recorded completed 2026-11-18 |

## §3 — Per-task execution loop (run this for EACH named task, in order)

1. **Pull — STEP 0.** Follow the START HERE block at the top of this
   file: stale (older than 24 hours, or unknown) → `gitmap pa`;
   otherwise `gitmap pull` (fallback `git pull`). Resolve any merge
   conflict yourself (R1). Confirm clean tree.
2. **Already-done check.** Look up the task number in §2, open its plan
   file. If it is gone from pending/ or its header says COMPLETED,
   follow R9 and STOP that task.
3. **Read.** Read the plan file end to end + its spec + any subtasks it
   references (R3).
4. **Execute.** Follow the plan's steps in order, obeying R4 (no builds,
   no tests, no releases), R7 (GitMap search only, relative paths), R8
   (code rules). Log ambiguities per R6 instead of stopping.
5. **Verify (no build).** Re-read every file you changed. Run
   `git status --short` and `git diff --stat`. Run the forbidden-strings
   linter (R10). No other verification runs.
6. **Commit + push + move to review.** Set the plan's status to
   "Done — In Review" and move the plan file from pending/ to
   `.ai-memory/plans/review/` (R12). One atomic commit for this task
   only, including the code changes AND the plan move (R5). Verify
   remote HEAD == local HEAD.
7. **Report.** Reply to the user in the §4 format, then STOP and wait.
   The task is now in review — it is NOT done until the user approves
   it (§6).

If the user named several tasks, repeat steps 1–7 for the next one
(step 1 pulls fresh again — never skip it).

## §4 — Report format (after each task)

```markdown
Task N done — IN REVIEW: <plan title>
- Plan file: moved to .ai-memory/plans/review/<file>
- Status: Done — In Review (NOT done — waiting for your approval, see §6)
- What changed: <1–3 plain sentences>
- Files: <relative paths, one per line>
- Commit: <sha> — pushed, remote HEAD == local HEAD: yes
- Ambiguities logged: <none / file paths>
- Not done in this task (by rule): no build, no test run, no E2E, no release.
Waiting for your review. Say "task N approved" when it is good, or "task N needs changes: <notes>".
```

## §5 — What is NOT in this instruction

- Build, compile, test runs, end-to-end testing, releases: the user
  asks for those explicitly, as a separate instruction, after all tasks
  are done. Do not do them here, do not offer to do them here.
- Doing all tasks at once: that is `01-execute-pending-tasks.md`, not
  this file.
- Moving anything to completed/ on your own: a task reaches completed/
  ONLY when the user approves it from review (§6). You never decide a
  task is done.
- Changing this task list: if a plan is added or completed, the user
  asks for a refreshed list. Do not renumber anything yourself.

## §6 — The review lifecycle (universal)

Every project that uses `.ai-memory/plans/` uses the same three
folders, in the same order:

```text
pending/ → review/ → completed/
```

1. **AI finishes a task** → status becomes "Done — In Review", plan
   moves pending/ → review/, commit + push, report (§4). The task is
   NOT done yet.
2. **User reviews.** Two outcomes, both are the USER's call:
   - User says `task N approved` / `task N is done` → move the plan
     from review/ to completed/, set its status to COMPLETED with
     today's date, commit + push, report "task N completed".
   - User says `task N needs changes: <notes>` → move the plan from
     review/ back to pending/, append the notes to the plan, set its
     status back to IN PROGRESS, commit + push, report. The task can
     be executed again later with `do task N`.
3. **Nothing reaches completed/ without the user's explicit approval.**
   The AI never promotes a plan from review/ on its own, and never
   marks a plan "Done" while it sits in review/.
4. **The review folder is universal.** Any project — gitmap-v28 or any
   other repo that keeps its plans under `.ai-memory/plans/` — uses the
   same `review/` folder and the same lifecycle, so this instruction
   works unchanged in other projects. The folder's own readme lives at
   `.ai-memory/plans/review/readme.md`.

---

## Changelog

- v1.2.0 (2026-11-25): review lifecycle. A finished task is NEVER
  marked done — its status becomes "Done — In Review" and its plan
  moves to `.ai-memory/plans/review/` (new universal folder). Only the
  user promotes it to completed/ ("task N approved" / "task N is
  done"); "task N needs changes" sends it back to pending/. New R12,
  new §6, §0 review commands, §3 step 6, §4 report format, Group C and
  R9 updated to the review flow.
- v1.1.0 (2026-11-25): STEP 0 pull-first block added at the very top
  of the file; `gitmap pa` rule for stale clones (local HEAD older than
  24 hours, or last pull unknown); §3 step 1 now points at STEP 0.
- v1.0.0 (2026-11-25): first version.

## Metadata

- slug: execute-pending-task-by-number-blind
- status: active
- version: 1.2.0
- supersedes: nothing (new instruction; coexists with `01-execute-pending-tasks.md`, which does ALL tasks)
