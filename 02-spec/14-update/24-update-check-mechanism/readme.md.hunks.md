# AI Merge Hunk Packet: `readme.md`

Preserve target-specific lines and incorporate upstream GitMap rules.

## Upstream Lines Absent Locally
```diff
+ | 02 | [03-status-script-json.md](./03-status-script-json.md) | `Status.ps1` / `Status.sh` output JSON schema (PascalCase) |
+ | 03 | [04-combined-json.md](./04-combined-json.md) | Combined JSON after parallel discovery — fed to consumers |
+ | 04 | [05-database-schema.md](./05-database-schema.md) | `UpdateChecker` table, `UpdateStatus` enum + lookup |
+ | 05 | [06-cli-commands.md](./06-cli-commands.md) | Canonical `update-check` / `do-update` command contract (`07-cli-commands.md` mirror) |
+ | 06 | [06-update-checker-service.md](./06-update-checker-service.md) | Reusable `UpdateCheckerService` class contract |
+ | 07 | [07-cli-commands.md](./07-cli-commands.md) | `update-check` (flags) and `do-update` commands |
+ | 08 | [08-pre-command-hook.md](./08-pre-command-hook.md) | Pre-command hook, interval gate, trailing warning line |
+ | 09 | [09-error-handling.md](./09-error-handling.md) | Try/catch policy, file-system log, `ErrorMessage` column |
+ | 10 | [10-json-fallback-store.md](./10-json-fallback-store.md) | JSON-file storage when no SQLite database exists |
+ | 97b | [97-changelog.md](./97-changelog.md) | Changelog (canonical `98-changelog.md` sibling) |
+ | 98 | [98-changelog.md](./98-changelog.md) | Changelog (renumbered sibling) |
+ | 99 | [99-consistency-report.md](./99-consistency-report.md) | Consistency report |
+ ### Prefix Collision Disambiguation (00–10, 97–98)
+ Earlier sequential normalization preserved pre-shift filenames alongside bumped siblings so backward references stay valid. Treat them non-destructively via this mapping:
+ | Canonical File | Legacy / Sibling File | Note |
+ | [readme.md](./readme.md) | [00-overview.md](./00-overview.md), [01-index.md](./01-index.md) | Entrypoint aliases |
+ | [02-fundamentals.md](./02-fundamentals.md) | [01-fundamentals.md](./01-fundamentals.md) | Core discovery & probe algorithm |
+ | [03-status-script-json.md](./03-status-script-json.md) | [02-status-script-json.md](./02-status-script-json.md) | `Status.{ps1,sh}` JSON contract |
+ | [04-combined-json.md](./04-combined-json.md) | [03-combined-json.md](./03-combined-json.md) | Combined discovery payload |
+ | [05-database-schema.md](./05-database-schema.md) | [04-database-schema.md](./04-database-schema.md) | `UpdateChecker` & `UpdateStatus` schema |
+ | [06-update-checker-service.md](./06-update-checker-service.md) | [05-update-checker-service.md](./05-update-checker-service.md) | Service contract |
+ | [07-cli-commands.md](./07-cli-commands.md) | [06-cli-commands.md](./06-cli-commands.md) | CLI command flags & `do-update` |
+ | [08-pre-command-hook.md](./08-pre-command-hook.md) | [07-pre-command-hook.md](./07-pre-command-hook.md) | Interval-gated hook |
+ | [09-error-handling.md](./09-error-handling.md) | [08-error-handling.md](./08-error-handling.md) | Diagnostics & `ErrorMessage` |
+ | [10-json-fallback-store.md](./10-json-fallback-store.md) | [09-json-fallback-store.md](./09-json-fallback-store.md) | `UpdateChecker.json` fallback |
+ | [98-changelog.md](./98-changelog.md) | [97-changelog.md](./97-changelog.md) | Release/audit changelog |
```
