---
name: deployment-and-integration-issues
description: >-
  Autonomously diagnose and resolve fleet deployment hangs, implement dual-tool GitMap and AGM distribution with SFTP mode and watchdog timers, manage full-stack accounts-only fleet deployment, and operate the complete 8-stage Telegram lifecycle engine with DevTools CDP cross-port injection and headless-safe async execution.
---

# Deployment and Integration Issues (Fleet Deadlock Elimination, Accounts Staging & Telegram Engine)

> **Invocation:** `@[deployment-and-integration-issues](directory;.agents/skills/deployment-and-integration-issues)`

Operates, audits, and maintains fleet deployment pipelines and the inbound/outbound Telegram automation engine in Antigravity Manager, adhering to RCA-77 and Spec 475.

## Core Directives & Invariants

1. **Dual Tool Fleet Deployment Deadlock Prevention**:
   - Total ban on OpenSSH `-O` (legacy SCP protocol) flags in staging commands; allow OpenSSH to negotiate the SFTP subsystem.
   - All remote process streaming commands (`stream.rs`) MUST consume `stdout` and `stderr` concurrently in dedicated background threads with a 90-second watchdog timeout to eliminate pipe buffer deadlocks.
   - Recognize local machine targets (`127.0.0.1`, `localhost`, local host IP) via `is_node_local_machine` and execute direct local filesystem copy (<600ms) rather than network loops.
   - Decompose GitMap binary deployments via native `gitmap deploy-bin <target> --file <path>`.

2. **Accounts-Only Fleet Deployment**:
   - Provide and wire `"accounts"` / `"config_accounts"` across UI selector pills, action buttons, client services, and backend handlers.
   - Bundle strictly `accounts.json` and `accounts/` (never overwriting node-specific configs, credentials, or databases).
   - Show directional glowing transfer indicators in `DeployProgressModal.tsx`.

3. **Resilient DevTools CDP Prompt Injection**:
   - In `submit.rs`, scan across all active DevTools ports (`collect_all_system_devtools_ports()`) when searching for target workbench windows.
   - Fall back to a single active workbench target on that port if only one exists.
   - Normalize repository paths and query parameters (`?project=<id>`, `/c/<conv_id>`).

4. **8-Stage Telegram Engine Lifecycle**:
   - **Stage 1 (Long-Polling)**: Poll `getUpdates` with durable offset persistence in `telegram_config.json`.
   - **Stage 2 (Allowlist Guidance)**: Unauthorized chat IDs receive an authorization card with numeric Chat ID and CLI commands (`agm telegram set <token> <chat_id>`), governed by a 10-minute cooldown cache.
   - **Stage 3 (Sub-Second Feedback)**: Send `sendChatAction("typing")` and `answerCallbackQuery` immediately.
   - **Stage 4 (Intent Parsing)**: Route callbacks (`ps:`, `pq:`, `pc:`), slash commands, and natural text prompts with 1-tap review cards.
   - **Stage 5 (Target Tokenization)**: Tokenize `--conversation <id>` / `conv:<id>`, `--instance <id>`, `--node <node>`, and recognize `"new"`, `"current"`, and UUID targets without leaking them into prompt body.
   - **Stage 6 (Execution Engine)**: DevTools CDP WebSocket DOM injection first; fallback to FIFO SQLite queue (`repo_prompts.db`).
   - **Stage 7 (Proof Screenshot)**: Spawn asynchronously via `spawn_headless_or_tauri` (safe in both GUI and CLI daemon modes).
   - **Stage 8 (Outbound Receipts & Alerting)**: Send rich HTML receipt cards and broadcast universal prompt added alerts (`dispatch_prompt_added_alert`).

## Verification Protocols

- Trailing consolidated E2E & test orchestration: `agm test enqueue --stdin && agm test` (`agm test run --consolidated --force --parallel`)
- Focus activation verification: `node 02-spec/21-app/343-extract-focus-activation/verify.mjs`
- Skill frontmatter validation: `python 03-ai-scripts/53-skill-frontmatter-validator.py`
