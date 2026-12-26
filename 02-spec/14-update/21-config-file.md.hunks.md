# AI Merge Hunk Packet: `21-config-file.md`

Preserve target-specific lines and incorporate upstream GitMap rules.

## Upstream Lines Absent Locally
```diff
+   "deployPath": "<install-dir>/bin-run",
+ The config file provides **Tier 3** of the [Deploy Path Resolution](./03-deploy-path-resolution.md) strategy:
+ - [Deploy Path Resolution](./03-deploy-path-resolution.md) — Tier 3 uses config file defaults
+ - [Self-Update Overview](./02-self-update-overview.md) — Source repo path from config
+ - [Updater Binary](./20-updater-binary.md) — Reads repo and deploy path from config
+ - [Install Scripts](./19-install-scripts.md) — May create initial config on install
```
