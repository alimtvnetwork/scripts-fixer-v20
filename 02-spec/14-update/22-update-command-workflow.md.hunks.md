# AI Merge Hunk Packet: `22-update-command-workflow.md`

Preserve target-specific lines and incorporate upstream GitMap rules.

## Upstream Lines Absent Locally
```diff
+      Running:  <tools-dir>/<binary>/<binary>.exe
+      Worker:   <tools-dir>/<binary>/<binary>-update-12345.exe
+ - [Self-Update Overview](./02-self-update-overview.md) — High-level architecture and strategy selection
+ - [Deploy Path Resolution](./03-deploy-path-resolution.md) — How the deploy target directory is determined
+ - [Rename-First Deploy](./04-rename-first-deploy.md) — File replacement strategy used during deploy
+ - [Build Scripts](./05-build-scripts.md) — `run.ps1` / `run.sh` invoked by the worker
+ - [Handoff Mechanism](./06-handoff-mechanism.md) — Deep-dive on the copy-and-handoff pattern
+ - [Cleanup](./07-cleanup.md) — Post-update artifact removal lifecycle
+ - [Updater Binary](./20-updater-binary.md) — Standalone updater for binary-based updates
+ - [Network Requirements](./21-network-requirements.md) — HTTP client and connectivity checks
```
