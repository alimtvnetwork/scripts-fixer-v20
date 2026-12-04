---
name: muse-onboarding-and-prompt-inject
description: >-
  Orchestrate Muse account onboarding, SPA modal permission approvals, approved-websites catalog harvesting and GitMap sync, 2FA/TOTP automation, SSH fleet onboarding checks, and sequenced DOM/CDP prompt injection via 'gitmap muse' and 'gitmap_muse'.
---

# Muse Onboarding, Permissions & Prompt Injection (`gitmap muse`)

This skill governs GitMap's native Muse automation engine (`cli/cmdmuse` and `cli/store/musedb`), unifying `repo-cache/17-muse-automation-connect` and `repo-cache/18-muse-prompt-inject` with occlusion-aware XPath verification and SPA-safe navigation.

## 1. Architectural Rules, 28 Approved Domains & SPA Flows

- **Root SPA Modal Flows:** Navigate to `"https://muse.ai/"` and invoke root modal triggers (`permissionsFlow`, `quotaCheck`) instead of dead `/settings/permissions` or `/settings/usage` sub-URLs.
- **8 Direct Network Protocols (`buttons.json`):** Enable `protocol_ssh`, `protocol_email`, `protocol_mailbox`, `protocol_database`, `protocol_file_transfer`, `protocol_dns`, `protocol_network`, `protocol_socket`.
- **28 Approved Domains (`approved_websites.json`):** `api.github.com`, `archive.ubuntu.com`, `crates.io`, `deb.nodesource.com`, `files.pythonhosted.org`, `gist.githubusercontent.com`, `github.com`, `gitlab.com`, `index.crates.io`, `meta.ai`, `metaaivm.com`, `myv2.alimkarim.com`, `nodesource.com`, `npmmirror.com`, `objects.githubusercontent.com`, `proxy.golang.org`, `pypi.org`, `qamify.net`, `raw.githubusercontent.com`, `registry.npmjs.org`, `rustup.rs`, `security.ubuntu.com`, `static.crates.io`, `static.rust-lang.org`, `storage.googleapis.com`, `sum.golang.org`, `tmail.pk`, `www.googleapis.com`.
- **5 Approved Interactive Button Labels:** `Always allow`, `Approve in browser`, `Allow`, `Authorize`, `Authorize GitHub`.
- **Occlusion-Safe Clicks & Fail-Closed Verification:** `xpath.EnsureUnoccluded` scrolls and verifies element visibility and returns `OVERLAY_BLOCKED` if still obstructed after retry budget; `verifier` checks occlusion errors fail-closed.
- **2FA / TOTP Defaults:** `FetchTOTPFrom2FACN` defaults to `"https://2fa.cn/codes"` when no custom endpoint is configured.
- **Non-Destructive Onboarding State:** `musedb.UpsertOnboardingState` preserves existing progress and writes audit records into `AccountOnboardingState`, `AccountPermissionAudit`, `ApprovedWebsiteCatalog`, and `PermissionActionLog`.

## 2. Verified CLI & MCP Commands (`gitmap muse`)

```bash
# Inspect onboarding status, fleet accounts, and quotas
gitmap muse status [-m <seq> | --all] [--dry-run] [--json]
gitmap muse ls [--unread] [--json]
gitmap muse quota [-m <seq> | --all] [--csv-sync] [--json]

# Execute account onboarding, permission sync (8 protocols + 28 domains), harvest, and approvals
gitmap muse onboard [-m <seq> | --all] [--email <email>] [--mode full|permissions|ssh] [--dry-run]
gitmap muse sync-permissions [-m <seq> | --all] [--sync-websites] [--probe] [--dry-run] [--json]
gitmap muse harvest-websites [-m <seq> | --all] [--dry-run] [--json]
gitmap muse approve [-m <seq> | --all] [--choice allow|always_allow|approve_github_flow] [--watch-duration 5s] [--dry-run] [--json]

# SSH fleet onboarding, prompt injection, shortcuts, and diagnostics
gitmap muse send-ssh [-m <seq> | --all] [--provider github|gitlab] [--dry-run]
gitmap muse inject -m <seq> -pt "<text>" [--main] [--new-chat] [--dry-run]
gitmap muse doctor [--fix] [--dry-run] [--json]
```

- **MCP Tool:** `gitmap_muse`.
