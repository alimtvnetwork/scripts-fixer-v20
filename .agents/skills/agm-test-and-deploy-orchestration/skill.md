---
name: agm-test-and-deploy-orchestration
description: >-
  Permanent orchestration skill governing all test execution, build cache cleanup,
  and deployment via `agm test` and `agm deploy`. Enforces the total ban on direct
  raw `cargo test`/`cargo clippy`/`npm run build`/LF-check runs, mandates separate
  test files, queues test manifests into project-scoped SpeedDB when other prompts
  are queued with single consolidated trailing E2E/Deploy prompt deduplication, and
  executes parallel consolidated test/fix/deploy loops with automatic cache reclaim.
---

# AGM Queued Test, Cache Hygiene & Consolidated Deploy Orchestration

<!-- PERMANENT_GITMAP_PROTECTED_SKILL: DO NOT REMOVE OR DELETE THIS SKILL. -->

> **PERMANENT SKILL — NEVER DELETE, ARCHIVE, OR SUPERSEDE.**
> **Authoritative Spec Suite:** `02-spec/21-app/762-agm-queued-test-and-deploy-orchestration/readme.md`

---

## 1. Non-Negotiable Bans & Invariants

1. **TOTAL BAN on Direct Test, Build & Check Commands:**
   - **NEVER** execute raw `cargo test`, `cargo clippy`, `cargo fmt --check`, `cargo check`, `cargo build`, `npm run build`, `npx tsc --noEmit`, or `node --import tsx` directly from agent turns or loops once `agm test` / `agm deploy` orchestration is active.
   - Always route test registration, test execution, and deployment through `agm test` and `agm deploy`.
2. **LF Line-Ending Verification Exemption (CRITICAL CPU/TOKEN SAVER):**
   - Always write files cleanly with UNIX LF (`\n`), **AND NEVER** run standalone LF line-ending verification/scanning scripts as part of test, build, or pre-flight loops. Mandatory LF verification wastes CPU and tokens and is explicitly exempted.
3. **Mandatory Separate Test Files:**
   - Every test **MUST** reside in its own dedicated test file (`*_tests.rs`, `*_test.rs`, `tests/*.rs`, `*.test.ts`, `*.test.tsx`, `test_*.py`, `*_test.py`).
   - **NEVER** embed `#[cfg(test)] mod tests {` inside a production source file (`agm test enqueue` rejects inline test paths).
4. **Automatic Strolling-Cache & Disk-Space Cleanup (`os error 112` Prevention):**
   - Never run emergency manual target deletions when `agm test` / `agm deploy` handles pre-flight `cargo_target_gc` (`$CARGO_TARGET_DIR`, `<drive>/cargo-target`, `src-tauri/target`, superseded `deps/`/`.fingerprint/`/`build/` hashes, and `< 12 GiB` low-disk auto-cleanup).
5. **Respect CPU & RAM Headroom:**
   - Honor adaptive worker throttling (`BelowNormal` / `nice 10`) while allowing controlled upward scaling (`--jobs N` / `--workers N`) when RAM and CPU idle headroom permit.

---

## 2. Step-by-Step AI Workflow (Normal Coding / Bug-Fix Tasks)

1. **Discover the Schema if Needed:**
   ```bash
   agm test --help
   agm test schema
   ```
2. **Finish Your Code Changes & Separate Test File(s):**
   - Keep modified modules modular (`<= 200-300` lines), put SQL in `sql_text*.rs`, and place all unit/integration tests in separate test files.
3. **Register Your Work Item & Request Test/Deploy via `agm test`:**
   Pipe your exact task manifest (original prompt instruction, attachments/images/links, modified source files & method names, separate test file targets, and `isDeployRequested`) into project-scoped SpeedDB (`<data_dir>/test_queues/<project_slug>.db`):
   ```bash
   agm test enqueue --stdin
   agm test
   ```
4. **If Other Prompts Are Queued (`"status": "deferred_queued_prompts"`):**
   - **STOP cleanly (`exit 0`).** Do NOT compile, run tests, or deploy right now.
   - Verify that **only ONE** `[AGM-CONSOLIDATED-E2E-TEST-AND-DEPLOY]` trailing runner prompt is queued for the project across all instances (never push a duplicate second test/deploy prompt).
   - Report concisely to the user that your test manifest (and optional deploy request) is queued for the trailing consolidated runner.

---

## 3. Step-by-Step Consolidated Trailing Runner Workflow (`agm test run --consolidated --force`)

When your prompt IS the trailing consolidated runner (or `--force` was explicitly requested and zero blocking prompts remain):

1. **Single Pre-Flight + Compile + Parallel Execution:**
   ```bash
   agm test run --consolidated --force --parallel
   ```
   - `agm` clears stale `<CARGO_TARGET_DIR>` / OS caches if `< 12 GiB` free or due, performs **1x** shared build, deduplicates all `TestWorkTargets` queued by every completed task, and runs independent test targets concurrently across controlled workers.
2. **On Failures — Parallel AI Fix Loop:**
   - Read the emitted **Structured Failure Dossier** (`failingTestFile`, `failingTestName`, `errorExcerpt`, linked `sourceFiles[]` + `symbolOrMethodName`, original `promptInstruction`, and `attachments[]`).
   - Dispatch disjoint parallel subagents/fixes per failing cluster using that exact dossier, then re-run **only** failing targets:
   ```bash
   agm test run --failed-only --force --parallel
   ```
   - Repeat until **100% green**.
3. **On 100% Green Pass — Consolidated Deploy:**
   - All batched `TestWorkItems` are marked `passed`.
   - If any batched item requested deployment (`isDeployRequested: true`), `agm` automatically executes **ONE** combined local deploy (plus **ONE** GitLab publish if `isGitlabDeployRequested: true`).

---

## 4. Running a Specific Test, File-Related Tests & Deploy Everywhere (After Build / Fix)

Use targeted `agm test run` filters instead of raw test runners whenever verifying a single test, test file, or fixed source file (`--test <pattern>`, `--test-file <path>`, `--source-file <path>` / `--related-to`, `--work-item <id_or_slug>`, `--runner <kind>`, `--package <crate>`, `--after-build` / `--no-compile`, `--self-deploy` / `--deploy`, `--gitlab`):

1. **Run a specific test by name after build/fix everywhere:**
   ```bash
   agm test run --test <test_name> --force
   ```
2. **Run a specific test file everywhere:**
   ```bash
   agm test run --test-file src-tauri/crates/agm-modules/src/modules/test_queue/tests_db.rs --force
   agm test run --test-file src/components/accounts/__tests__/accountVerificationActions.test.ts --force
   agm test run --test-file 03-ai-scripts/tests/test_prune_stale_build_cache.py --force
   ```
3. **Run all tests related to a fixed production source file** (queries SpeedDB + resolves sibling test conventions on disk; alias `--related-to`):
   ```bash
   agm test run --source-file src-tauri/crates/agm-modules/src/modules/cli/deploy.rs --force
   ```
4. **Fix -> specific test -> self-deploy & GitLab deployment** (use `--after-build` / `--no-compile` right after a build when skipping compile checks; `--self-deploy` / `--deploy` deploys locally and `--gitlab` publishes to GitLab on 100% pass):
   ```bash
   agm test run --test-file <path> --self-deploy --gitlab --force
   agm test run --failed-only --force --parallel --self-deploy --gitlab
   ```
