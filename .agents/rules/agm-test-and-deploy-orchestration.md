# AGM Queued Test, E2E Deferral & Consolidated Deploy Rule

When operating inside any Antigravity Manager / Antigravity Tools governed project queue (`agm test` / `agm deploy`):

1. **No Tests or E2E Mid-Queue:** Never run raw `cargo test`, `cargo clippy`, `cargo fmt --check`, `cargo check`, `cargo build`, `npm run build`, `npx tsc --noEmit`, or `node --import tsx` directly between queued prompts.
2. **Enqueued Trailing Runner (`[AGM-CONSOLIDATED-E2E-TEST-AND-DEPLOY]`):**
   - Put every new or updated test inside its own dedicated separate test file (`*_tests.rs`, `*_test.rs`, `tests/*.rs`, `*.test.ts`, `*.test.tsx`, `*_test.go`, `test_*.py`). Never inline `mod tests {` inside production files.
   - Pipe your work manifest into SpeedDB (`agm test enqueue --stdin` -> `agm test`), defer cleanly if other prompts remain queued (`exit 0`), and keep at most ONE consolidated trailing runner prompt queued across instances.
3. **Run Once at the End:** The trailing runner executes `agm test run --consolidated --force --parallel` (1x cache GC, 1x shared build, parallel tests, dossier-guided `agm test run --failed-only --force --parallel` fix loop, and 1x consolidated local/GitLab deploy when 100% green).
4. **Skip Redundant LF Check Loops:** Write every file cleanly with UNIX LF (`\n`), and never waste CPU/tokens running standalone LF-scanning verification loops in test/build steps.

Reference: `.agents/skills/agm-test-and-deploy-orchestration/skill.md`
