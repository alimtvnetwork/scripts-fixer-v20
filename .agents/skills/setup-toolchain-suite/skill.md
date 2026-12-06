---
name: setup-toolchain-suite
description: >-
  Pure-Go setup toolchain parity commands and MCP tools for SSL CA repair, multi-format ReportDocument rendering, Jira OAuth/ADF, Gradle/POM conversion, Nexus v3, static Sonar scanning, AST test discovery, nosleep, mic diagnostics, and WebForm recorder export/replay.
---

# Setup Toolchain Suite Skill

> **Invocation:** `@[setup-toolchain-suite](directory;.agents/skills/setup-toolchain-suite)`

## 1. Pure-Go CLI Commands (`CGO_ENABLED=0`)

| Command / Aliases | Package | MCP Tool / Alias | Primary Capabilities |
| :--- | :--- | :--- | :--- |
| `gitmap sslfix` (`ssl-fix`) | `cli/cmdsslfix` | `gitmap_sslfix` (`sslfix`) | Export Windows/enterprise CAs, convert `.pfx`/`.pem`, inject `.npmrc`, clean ports, verify `crypto/tls` |
| `gitmap report` | `cli/cmdreport` | `gitmap_report` (`report`) | Render `ReportDocument` to Terminal, Markdown, JSON, JSONL, YAML, HTML; `report error-chain` |
| `gitmap jira` | `cli/cmdjira` | `gitmap_jira` (`jira`) | Multi-strategy auth (`oauth`, `api-token`/`basic`, `pat`, `cookie`, `--from-mcp`) with auto-failover + `lastStrategy`, git-config email auto-discovery, batch comma/URL parsing, `--only-parent`, `--md`/`--yaml`/`--html`, and `--file` / `--out` export |
| `gitmap gradle` | `cli/cmdgradle` | `gitmap_gradle` (`gradle`) | Diagnose/fix wrapper & deprecated configs, convert Maven `pom.xml` to Groovy/Kotlin DSL |
| `gitmap nexus` | `cli/cmdnexus` | `gitmap_nexus` (`nexus`) | Nexus v3 REST client, `--offline` `nexus` Split-DB cache, secret masking, `.npmrc`/`pip.ini` generation |
| `gitmap sonar` | `cli/cmdsonar` | `gitmap_sonar` (`sonar`) | Pure-Go static rules (`S1186`/`S1192`/`S106`), Quality Gate, `sonar-project.properties`, Cobertura XML |
| `gitmap testast` (`test-ast`, `vtest`) | `cli/cmdtest` | `gitmap_testast` (`testast`) | AST test discovery (Go `Test*`, JS/TS `describe`/`it`/`test`), VTest runner, Playwright/Vitest codegen |
| `gitmap nosleep` (`os nosleep`) | `cli/cmdos` | `gitmap_cloudstrike` (`nosleep`) | Cross-platform sleep/display inhibition (`SetThreadExecutionState`, `systemd-inhibit`, `caffeinate`) |
| `gitmap mic` (`os mic`) | `cli/cmdos` | `gitmap_cloudstrike` (`mic`) | 5-layer Antigravity microphone diagnostics, repair, RDP profile generator, and manifest rollback |
| `gitmap webform <export-py\|replay\|recording-report\|list\|sequences>` | `cli/cmdwebform` | `gitmap_webform` (`webform`) | Synthesize Playwright Python scripts, replay recorded blueprints over CDP, list blueprints/sequences, render HTML recording reports |
| `gitmap inbox <gmail\|outlook>` | `cli/cmdwebauto` | `gitmap_inbox` (`gitmap_webauto`) | Staged `DRAFT -> APPROVED -> APPLIED` plans, `profiles`, SemVer `seed-config`, `150`-day WAL purge, `--incognito` unsubscribe, Outlook IMAP toggle, Shadow DOM docks |
| `gitmap create-branch-from-master` (`cbm`) & `pull deploy` | `cli/cmdbranch`, `cli/cmdpull` | — | Create branch from fast-forward `master`/`main` preserving `.ai-memory`; pull & run local deploy + skill sync |
| `gitmap read-ai` & `<devin\|agy\|copilot\|opencode>` | `cli/cmdchatsession` | `gitmap_chat_session` | Discover `.ai-memory` trees + `devin-read.md` prompt seeding, `rename`, `files`, `export`/`import` (`.json`/`.jsonl`/`.zip`) |
| `gitmap templates py` / `gitmap py init` | `cli/templates` | — | Scaffold sequential `XX-<slug>/` Python Split-DB + Playwright starter with AST `tests/test_smoke.py` |

## 2. Split-DB Aliases & Error/Bug Telemetry

- **Split-DB Aliases (`gitmap db ... --db <alias>`):** `webauto` (`.gitmap/data/webauto/sql.db`), `jira` (`.gitmap/data/jira/sql.db`), `nexus` (`.gitmap/data/nexus/sql.db`).
- **Error Chain & Scoring:** `gitmap errors chain [id] [--json]` and `gitmap bug score [--severity ...] [--blast ...] [--json]`.
- **CloudStrike Request & Command Recovery:** `gitmap cloudstrike scan --requests --commands --gamebar-logs <dir>`.
