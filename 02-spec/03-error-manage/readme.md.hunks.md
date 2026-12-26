# AI Merge Hunk Packet: `readme.md`

Preserve target-specific lines and incorporate upstream GitMap rules.

## Upstream Lines Absent Locally
```diff
+ **Version:** 3.3.0
+ **Updated:** 2026-11-29
+ | 04 | [Bug Recording](./04-bug-recording/readme.md) | Canonical schema (`001`–`008` + `error-codes.json`), 10-step capture pipeline, presentation mode, 400-step roadmap, CLI/UI parity, `18250`–`18260` | 10 |
+ | 05 | [Notifications](./05-notifications/readme.md) | Stacked dark-glass toast deck (`001`–`007`), `--ui-*` contrast tokens, 8-category Split-DB tree, `ErrorModal` escalation, `NOTIF-18300`–`18310` | 8 |
+ All errors use the three-tier architecture documented in [02-error-architecture/02-error-handling-reference.md](./02-error-architecture/02-error-handling-reference.md):
+ | Rust Error Handling | [../02-coding-guidelines/05-rust/03-error-handling.md](../02-coding-guidelines/05-rust/03-error-handling.md) |
```
