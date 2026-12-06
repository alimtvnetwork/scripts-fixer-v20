---
name: webauto-automation
description: >-
  Pure-Go CDP browser automation for Gmail, Outlook, and Facebook plus stdio MCP probing and _npx cache repair/prewarm backed by Split-DB webautodb.
---

# WebAuto Browser & MCP Probe Skill

> **Invocation:** `@[webauto-automation](directory;.agents/skills/webauto-automation)`

## 1. CLI Commands & Aliases

- `gitmap webauto --provider <gmail|outlook|facebook> --action <status|scan|group|filter|unsubscribe|sweep|social> [flags]`
- `gitmap gmail-web [status|scan|group|filter|unsubscribe] [flags]`
- `gitmap outlook-web [status|scan|group|filter|sweep] [flags]`
- `gitmap fb-auto [status|scan|social] [flags]`
- `gitmap mcp probe [--timeout 12s] [--cmd BIN] [--config PATH] [--json]`
- `gitmap mcp repair [--prewarm] [--dry-run] [--json]`
- `gitmap mcp prewarm [--timeout 45s] [--dry-run] [--json]`

## 2. Safety & Privacy Invariants

1. **Dry-Run Default:** Mutating actions (`filter`, `unsubscribe`, `sweep`, `social`, `repair`, `prewarm`) default to `--dry-run` unless `--execute` (`--apply`) is explicitly passed.
2. **Non-OAuth CDP Only:** Never persist OAuth tokens or IMAP passwords; attach via Chrome DevTools Protocol (`--port` / `--cdp-url`) and `--profile` isolation.
3. **`[ID-ONLY]` & `#spam` Guard:** Never store full email bodies in `.gitmap/data/webauto/sql.db` (`webauto` Split-DB alias) and block automatic `#spam`/`in:spam` navigation.
4. **`TrustedHTML`-Safe Docks:** `--dock` injects `#gm-auto-dock`, `#ol-auto-dock`, and `#fb-auto-dock` using `createElement` + `textContent` inside Shadow DOM (zero `.innerHTML` sinks).
5. **Healthy `_npx` Protection:** `gitmap mcp repair` deletes only verified corrupt `_npx/<hash>` directories while keeping healthy MCP caches intact.

## 3. MCP Surface (`gitmap_webauto` / `webauto`)

```json
{"provider": "gmail", "action": "status", "isDryRun": true}
{"provider": "outlook", "action": "sweep", "target": "news.example.com", "isDryRun": true}
{"provider": "facebook", "action": "social", "isDryRun": true}
{"action": "probe-mcp"}
{"action": "prewarm-npx", "isDryRun": true}
```
