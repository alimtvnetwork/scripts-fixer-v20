# AI Merge Hunk Packet: `05-release-pipeline.md`

Preserve target-specific lines and incorporate upstream GitMap rules.

## Upstream Lines Absent Locally
```diff
+ > ⚠️ **Repo-specific override:** This generic spec shows `npm ci` as the install step. **In this repo, `npm ci` is forbidden in CI** — see [RCA Issue #1](./17-release-pipeline-issues-rca.md#issue-1-npm-ci-fails-lockfile-out-of-sync). The lockfile is not maintained in sync with `package.json`, so docs-site bundling (if ever enabled here) must use `npm install --no-audit --no-fund` or be performed outside CI and committed as a pre-built artifact.
```
