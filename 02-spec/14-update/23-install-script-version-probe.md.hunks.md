# AI Merge Hunk Packet: `23-install-script-version-probe.md`

Preserve target-specific lines and incorporate upstream GitMap rules.

## Upstream Lines Absent Locally
```diff
+ - [19 — Install Scripts](./19-install-scripts.md) — Local install pipeline that runs after the probe falls through.
+ - [06 — Handoff Mechanism](./06-handoff-mechanism.md) — Related but distinct: in-process binary self-replacement, not installer-to-installer.
+ - [21 — Network Requirements](./21-network-requirements.md) — Timeout, retry, and TLS conventions referenced above.
+ - [23 — Update Command Workflow](./23-update-command-workflow.md) — `<binary> update` uses similar probe semantics for binary-based updates.
```
