---
name: webform-automation
description: >-
  Automate external multi-step web forms and school/application portals using isolated Chromium sessions, JSON XPath rules, 3-pass wizard audits, interactive CDP HUD recording, shorthand answer application, and shareable A4 HTML/PDF reporting via 'gitmap webform', 'gitmap portal', and 'gitmap_webform'.
---

# Isolated Web-Form & Portal Automation (`gitmap webform` / `gitmap portal`)

This skill documents GitMap's native web-form automation subsystem (`cli/store/webformdb`, `cli/cmdwebform`, `cli/cmdcdp`, `gitmap webform` / `portal` / `form` / `wf`, and `gitmap_webform`), implementing `repo-cache/21-web-form-automation` in pure Go with zero Chrome extensions and strict PII/profile isolation.

## 1. Security & Profile Isolation Invariants

- **External `--profile-dir` Isolation:** All site configs (`config/wizard-field-rules.json`, `config/xpath-flows.json`, `config/application-data.json`, `.env.ini`), staged Drive files (`assets/`), screenshots (`screenshots/`), and audit reports (`logs/`, `audit-summary/`) MUST reside in an external profile directory outside any Git repository (`--profile-dir <path>`).
- **Zero-Secret `profileRef`-Only Rule (Plan 571):** AI agents and MCP callers (`gitmap_webform`, `gitmap_cpanel`) MUST pass `profileRef` ONLY — plaintext `password`, `email`, `user`, `cpsess`, and `token` arguments are strictly banned and rejected with `E_SECRET_ARG_FORBIDDEN`. Enroll credentials human-side via masked TTY (`gitmap cred set <profileRef>`) or the loopback CSRF-protected Web UI (`System Vault Profiles`).
- **Isolated Browser & Pure-Go CDP:** Launches Chromium/Edge with an ephemeral temp `--user-data-dir`, free loopback debugging port, `cmdcdp` WebSocket client, 60-second network/animation settle, and pure-Go `Page.printToPDF` A4 rendering.

## 2. Subcommands & Artifacts

```bash
# Inspect profile configuration, rules count, and unresolved question count
gitmap portal status --profile-dir <external-dir> [--dry-run] [--json]

# Download Drive assets (embeddedfolderview + magic-byte extension detection)
gitmap webform download-assets --profile-dir <external-dir> [--force] [--json]

# Audit all wizard steps (3-pass fill + DOM validation + per-step screenshots + logs/)
gitmap webform audit-wizard --profile-dir <external-dir> [--headed] [--json]

# Record interactive clicks/inputs via injected browser HUD + auto-stop rules
gitmap webform record --profile-dir <external-dir> --url <target-url> [--json]

# Reconcile shorthand user answers (1.a, 2.b, 3=custom) into application-data.json
gitmap portal apply-answers --profile-dir <external-dir> --answers "1.a, 2.b" [--json]

# Refresh completion reports and generate shareable A4 HTML + CDP PDF (pending|full|both)
gitmap portal report --profile-dir <external-dir> [--json]
gitmap portal export-pdf --profile-dir <external-dir> --pdf-mode both [--json]
```

- **Generated Reports:** `logs/wizard-audit.{json,md}`, `logs/completion-report.{json,md}`, `logs/discovered-fields.json`, `logs/requested-fields.md`, `logs/taskSummary.json`, `logs/task.log`, `audit-summary/quick-reply-template.txt`, and `audit-summary/*.{html,pdf}` (preferring `wizard-step-XX-ready.png`).
- **MCP Tool:** `gitmap_webform` (aliases: `webform`, `gitmap_portal`, `portal`).
