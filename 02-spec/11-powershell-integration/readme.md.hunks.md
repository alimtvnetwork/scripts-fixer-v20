# AI Merge Hunk Packet: `readme.md`

Preserve target-specific lines and incorporate upstream GitMap rules.

## Upstream Lines Absent Locally
```diff
+ > **Location:** `02-spec/11-powershell-integration/` (legacy path alias: `02-spec/powershell-integration/`)
+ | [Multi-Site Deployment (Canonical)](./09-multi-site-deployment.md) | Multi-site WordPress plugin upload schema (`wpPlugins.sites`) |
+ | [Multi-Site Deployment (Legacy Alias)](./25-multi-site-deployment.md) | Preserved alias matching `09-multi-site-deployment.md` for backward link safety |
+ | [Cross-Platform pwsh & Native Command Safety](./26-cross-platform-pwsh-and-native-command-safety.md) | PS 5.1 / `pwsh` 7+ wrappers, `WindowsApps` stub filter, temp-`.ps1` timeout runner (`124`), AGM & GitMap helpers |
+ | [Polyglot `run.config.json` & Runners](./27-run-config-json-and-polyglot-runners.md) | `run.config.json` schema for Rust/Tauri, Go, Node, Python (`{fePort}`/`{bePort}`), `env.ini`, `<16GB` Linux RAM throttling, full `run.ps1` & `run.sh` |
+ | [GitMap Delegation & JSONL `errors.db` Bridge](./28-gitmap-delegate-and-structured-jsonl-errors.md) | Optional `gitmap aum` / `gitmap deploy-bin` delegation with native fallback, JSONL error telemetry, and legacy `09-`/`25-` note |
+ | [Coding Guidelines: PowerShell Integration](../02-coding-guidelines/09-powershell-integration/readme.md) | Normative rules for strict mode, TLS 1.2, native error safety, and CI non-interactive bans |
+ ## Extended Polyglot & Cross-Platform Specifications (`26-` through `28-`)
+ In addition to the `powershell.json` Go + React PnP template above, modern repositories adopt the additive cross-platform runner architecture documented in:
+ 1. [`26-cross-platform-pwsh-and-native-command-safety.md`](./26-cross-platform-pwsh-and-native-command-safety.md) — Production wrappers distilled from `scripts/deploy.ps1`, `scripts/deploy-gitlab.ps1`, `run.ps1`, and `03-ai-scripts/58-pwsh-runner-with-timeout.py`.
+ 2. [`27-run-config-json-and-polyglot-runners.md`](./27-run-config-json-and-polyglot-runners.md) — Stack-agnostic `run.config.json` (`{fePort}` / `{bePort}`), `config/env.ini`, Linux `<16GB` RAM throttling, and complete `run.ps1` + `run.sh` implementations.
+ 3. [`28-gitmap-delegate-and-structured-jsonl-errors.md`](./28-gitmap-delegate-and-structured-jsonl-errors.md) — Optional `gitmap aum` / `gitmap deploy-bin` acceleration with native PowerShell fallback, `GITMAP_REPORT_ERRORS=json` -> `errors.db` ingestion, and preservation note for `09-` / `25-` multi-site docs.
```
