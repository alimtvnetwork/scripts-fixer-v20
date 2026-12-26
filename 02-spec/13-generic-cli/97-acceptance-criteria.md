# Generic CLI — Acceptance Criteria Registry

> **/goal** Provide a traceable, testable acceptance criteria registry (`AC-CLI-*`) covering all Generic CLI architectural specifications in `02-spec/13-generic-cli/`.
> **/learn** Verify every specification section maps 1:1 to deterministic verification commands, clean `--help` / `--json` / `--no-color` behavior, secret-safe table rendering, embedded assets, hybrid console attachment, and caller IDE exit code `2`.

## Actionable CI/CD & Agent Checklist

- [ ] `/goal` Ensure every `AC-CLI-*` criterion references an existing file under `02-spec/13-generic-cli/`.
- [ ] `/learn` Execute spec hygiene linters (`check-markdown-headings.py`, `check-forbidden-spec-paths.py`) and confirm exit code `0`.
- [ ] `/goal` Verify targeted Go (`cli/termout`, `cli/helpdisplay`, `cli/helpdoc`, `cli/redactutil`) and Python (`51-helptext-generator.py --check`) gates pass cleanly.
- [ ] `/learn` Maintain 100% repository-relative paths and UNIX LF line endings across all spec and test files.

> **Version:** 1.0.0
> **Updated:** 2026-11-29
> **Status:** Active

---

## 1. Generic CLI Criteria Inventory (`AC-CLI-`)

| ID | Title | Authoritative Specification | Verification Command |
|:---|:---|:---|:---|
| `AC-CLI-001` | Generic CLI Index & Cross-Reference Integrity | [`readme.md`](./readme.md), [`11-build-deploy.md`](./11-build-deploy.md) | `python linter-scripts/check-markdown-headings.py --root 02-spec/13-generic-cli && python linter-scripts/check-forbidden-spec-paths.py` |
| `AC-CLI-002` | `ColorPolicy` Precedence (`--json`, `--no-color`, `--color`, `NO_COLOR`, `CLICOLOR=0`, `TERM=dumb`) | [`24-theme-tokens-color-policy-and-table-engine.md`](./24-theme-tokens-color-policy-and-table-engine.md) | `cd cli && go test ./termout/... ./termgeneric/...` |
| `AC-CLI-003` | Semantic `RoleType`/`BadgeTone` Tokens & Multi-Palette SGR Filter | [`24-theme-tokens-color-policy-and-table-engine.md`](./24-theme-tokens-color-policy-and-table-engine.md) | `cd cli && go test ./termout -run TestTheme` |
| `AC-CLI-004` | Secret Scrubbing (`redactutil.ScrubString`) Before Column Width Sizing | [`24-theme-tokens-color-policy-and-table-engine.md`](./24-theme-tokens-color-policy-and-table-engine.md) | `cd cli && go test ./termout -run TestRenderTable ./redactutil/...` |
| `AC-CLI-005` | `VisualStringWidth`, CSI+OSC Stripping & `termpad` Boundary Deduplication | [`24-theme-tokens-color-policy-and-table-engine.md`](./24-theme-tokens-color-policy-and-table-engine.md) | `cd cli && go test ./termout -run "TestTermpad\|TestVisual"` |
| `AC-CLI-006` | Typed Help Models (`HelpScreenSpec` / `HelpMenu`) & Hierarchical `helpdisplay.Theme` | [`25-typed-help-screens-and-markdown-codegen.md`](./25-typed-help-screens-and-markdown-codegen.md) | `cd cli && go test ./helpdisplay/... ./cmd -run TestHelp` |
| `AC-CLI-007` | Markdown <-> Struct Bidirectional Sync & `helptextemitter --check` Zero Drift | [`25-typed-help-screens-and-markdown-codegen.md`](./25-typed-help-screens-and-markdown-codegen.md) | `python 03-ai-scripts/51-helptext-generator.py --check` |
| `AC-CLI-008` | Compiled Asset Embedding (`//go:embed`, `include_str!/OnceLock` Disk Override) & `bin_zip` Packaging | [`26-embedded-assets-polyglot-helpers-and-hybrid-binaries.md`](./26-embedded-assets-polyglot-helpers-and-hybrid-binaries.md) | `cd cli && go test ./helpdoc/...` |
| `AC-CLI-009` | Python Task Standards Engine (`AppError`, `Result[T]`, `ParsableCliEnum`) & `WindowsApps` Exclusion | [`26-embedded-assets-polyglot-helpers-and-hybrid-binaries.md`](./26-embedded-assets-polyglot-helpers-and-hybrid-binaries.md) | `python 03-ai-scripts/70-python-task-standards-engine.py` |
| `AC-CLI-010` | Windows Hybrid GUI+CLI `attach_parent_console()` & `CALLER_PROTECTION_EXIT_CODE = 2` | [`26-embedded-assets-polyglot-helpers-and-hybrid-binaries.md`](./26-embedded-assets-polyglot-helpers-and-hybrid-binaries.md) | `python linter-scripts/check-markdown-headings.py --root 02-spec/13-generic-cli` |
| `AC-CLI-011` | Self-Update Two-Phase Foreground Handoff & Rename-First Deploy | [`22-self-update-gold-standard.md`](./22-self-update-gold-standard.md) | `cd cli && go test ./cmdupdate/...` |
| `AC-CLI-012` | GitMap Pipeline-AI Dynamic Waiting & Decoupled Release Asset Gate | [`23-gitmap-cli-and-pipeline-ai.md`](./23-gitmap-cli-and-pipeline-ai.md) | `cd cli && go test ./cmdpipeline/...` |

---

## 2. Detailed Acceptance Criteria Specifications

### AC-CLI-001: Generic CLI Index & Cross-Reference Integrity

**Given** The `02-spec/13-generic-cli/` directory and its `readme.md` index.
**When** Spec heading and path linters run against `02-spec/13-generic-cli/`.
**Then** All `.md` filenames are lowercase, `11-build-deploy.md` and `readme.md` resolve all relative targets (`02-` through `26-` and `97-`), zero `[MD-H001]` spacing errors occur, and zero absolute OS paths or CRLF endings exist.

**Verification command:**

```bash
python linter-scripts/check-markdown-headings.py --root 02-spec/13-generic-cli && python linter-scripts/check-forbidden-spec-paths.py
```

**Expected:** exit 0. Zero violations.

---

### AC-CLI-002: `ColorPolicy` Precedence (`--json`, `--no-color`, `--color`, Env, TTY)

**Given** A CLI command invoked with any combination of `--json`, `--no-color`, `--color=always|never|auto`, `NO_COLOR`, `CLICOLOR=0`, `TERM=dumb`, and piped vs TTY stdout.
**When** `TermContext` / `termout` resolves color enablement.
**Then** `--json` and `--no-color` unconditionally disable ANSI codes, `--color=never` disables colors even on a TTY, `--color=always` enables colors on non-JSON TTY/piped runs, and `NO_COLOR`/`CLICOLOR=0`/`TERM=dumb` disable colors in `Auto` mode.

**Verification command:**

```bash
cd cli && go test ./termout/... ./termgeneric/...
```

**Expected:** exit 0. All color policy and SGR filter tests pass.

---

### AC-CLI-003: Semantic `RoleType`/`BadgeTone` Tokens & Multi-Palette SGR Filter

**Given** A CLI rendered under `navy-purple`, `tokyo-night`, `vscode-dark-plus`, `monokai-pro`, or `monochrome` themes.
**When** Help sections, pills, and headers resolve SGR or plain tokens.
**Then** Every styled token comes from `RoleType` / `BadgeTone`, `TokyoFGMuted` (`#787C99`) clears WCAG AA contrast on `TokyoBase` (`#1A1B26`), and `monochrome` / non-TTY mode degrades pills to plain `[LABEL]` without raw escape bytes.

**Verification command:**

```bash
cd cli && go test ./termout -run TestTheme
```

**Expected:** exit 0. All theme registry and contrast tests pass.

---

### AC-CLI-004: Secret Scrubbing Before Table Column Sizing (`SEC-IMP-020`)

**Given** A `TableConfig` whose cells contain GitHub PATs (`ghp_...`, `github_pat_...`), `Bearer` tokens, PEM headers, or embedded URL credentials (`https://user:secret@host/repo`).
**When** `RenderTable` executes `sanitizeTableConfig` -> `calculateColumnWidths`.
**Then** All secrets are scrubbed via `redactutil.ScrubString` **prior** to column width calculation so column widths match redacted strings and zero raw secrets reach stdout.

**Verification command:**

```bash
cd cli && go test ./termout/... ./redactutil/...
```

**Expected:** exit 0. All redaction and table sizing tests pass.

---

### AC-CLI-005: `VisualStringWidth`, CSI+OSC Stripping & `termpad` Boundary Deduplication

**Given** Terminal strings containing CSI SGR escapes, OSC 8 hyperlinks, CJK/emoji double-width characters, and adjacent separator lines (`───`, `---`).
**When** `VisualStringWidth`, `StripAnsi`, and `termpad.FormatPadded` / `PrintSeparator` process the strings.
**Then** Escape sequences contribute 0 width, wide runes contribute 2 columns, consecutive boundary rules collapse into a single divider, and 2-space margins are applied uniformly.

**Verification command:**

```bash
cd cli && go test ./termout/... ./termpad/...
```

**Expected:** exit 0. Zero alignment or duplicate-divider failures.

---

### AC-CLI-006: Typed Help Models (`HelpScreenSpec` / `HelpMenu`) & Hierarchical `helpdisplay.Theme`

**Given** Typed help definitions (`HelpScreenSpec` / `HelpMenu` / `HelpDisplay`) with nested `Theme` inheritance and `{{variable}}` suggestions.
**When** Help screens render through `rich_help_dispatcher` or `HelpDisplay.Render(ctx)`.
**Then** Explicit child theme roles override parent themes, unresolved `{{placeholder}}` keys stay non-fatal, and partitioned topic dispatch routes every registered command cleanly.

**Verification command:**

```bash
cd cli && go test ./helpdisplay/...
```

**Expected:** exit 0. All theme inheritance and suggestion interpolation tests pass.

---

### AC-CLI-007: Markdown <-> Struct Bidirectional Sync & `helptextemitter --check`

**Given** Registered `HelpDisplay` structs in `cli/helpdoc/emitter.go` and generated Markdown files in `cli/helpdoc/*.md`.
**When** `51-helptext-generator.py --check` runs in CI.
**Then** Generated output matches committed `.md` files byte-for-byte (with zero ANSI escape sequences), exiting `0` on match and `1` on any drift.

**Verification command:**

```bash
python 03-ai-scripts/51-helptext-generator.py --check
```

**Expected:** exit 0. Message confirms helptext topics are up to date.

---

### AC-CLI-008: Compiled Asset Embedding & Companion Zip Packaging

**Given** Embedded Markdown help files (`//go:embed`) and Rust template assets (`include_str!` + `OnceLock` with disk-override candidate ladder).
**When** Templates are resolved with or without local overrides, or packaged via `bin_zip`.
**Then** Valid non-empty disk overrides load first, unreadable/empty files warn and fall back to embedded defaults, and release archives bundle companion `install.ps1` / `install.sh` cleanly.

**Verification command:**

```bash
cd cli && go test ./helpdoc/...
```

**Expected:** exit 0. Embedded help lookup and alias resolution tests pass.

---

### AC-CLI-009: Python Task Standards Engine & `WindowsApps` Exclusion

**Given** Python CLI automation scripts and Go/Rust/PowerShell Python launchers.
**When** `70-python-task-standards-engine.py` self-check runs and launchers resolve Python executables.
**Then** `AppError`, `Result[T]`, `ExitCodeType`, and `ParsableCliEnum` (`all_values`, `is_valid`, `try_parse`, `parse`) behave deterministically and `*\WindowsApps\*` Store stubs are skipped.

**Verification command:**

```bash
python 03-ai-scripts/70-python-task-standards-engine.py
```

**Expected:** exit 0. Task standards engine self-test passes.

---

### AC-CLI-010: Hybrid GUI+CLI `attach_parent_console()` & `CALLER_PROTECTION_EXIT_CODE = 2`

**Given** A Windows hybrid GUI+CLI binary invoked with `args.len() > 1`, and an instance lifecycle command (`stop`, `rm`, `switch`, `restart`) targeting the active caller IDE without `--force`.
**When** CLI argument routing and caller protection evaluation execute.
**Then** Windows attaches the parent console exclusively in CLI mode (leaving GUI launches console-free) and caller-targeting commands abort immediately with exit code `2` and `--force` remediation guidance.

**Verification command:**

```bash
python linter-scripts/check-markdown-headings.py --root 02-spec/13-generic-cli && python linter-scripts/check-forbidden-spec-paths.py
```

**Expected:** exit 0. Specification contract verified.
