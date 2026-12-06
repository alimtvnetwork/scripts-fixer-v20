---
name: jira-connect
description: >-
  Multi-strategy Jira Cloud & Data Center connector using native `gitmap jira` (PKCE OAuth 2.0, API Token with git-email auto-discovery, Session Cookie, PAT, and MCP import with automatic failover). Activate when connecting to Jira, inspecting issues/trees/subtasks, running JQL searches, or exporting ticket bundles.
---

# Jira Connect Skill

Use native pure-Go **`gitmap jira`** (and MCP tool **`gitmap_jira`**) for all Jira Cloud (`*.atlassian.net`) and Jira Data Center integrations with encrypted SQLite Split-DB persistence (`~/.gitmap/data/jira/sql.db` or repo-local `.gitmap/data/jira/sql.db`).

## Authentication Strategies (Automatic Failover)

1. **API Token (Basic Auth — recommended where 3LO OAuth is restricted):**
   ```bash
   gitmap jira login -s https://<org>.atlassian.net --email <EMAIL> --token <API_TOKEN>
   gitmap jira login -s https://<org>.atlassian.net --api-token
   ```
   Omitting `--email` auto-discovers `git config user.email`; omitting `<API_TOKEN>` prompts cleanly without echoing.

2. **Browser OAuth 2.0 PKCE (`127.0.0.1:28491` loopback):**
   ```bash
   gitmap jira login -s https://<org>.atlassian.net [--client-id <ID>] [--type cloud|datacenter]
   ```

3. **Active Session Cookie & MCP OAuth Import:**
   ```bash
   gitmap jira login -s https://<org>.atlassian.net --cookie "cloud.session.token=..."
   gitmap jira login -s https://<org>.atlassian.net --from-mcp
   ```

Automatic runtime failover tries `lastStrategy -> api-token -> oauth -> cookie` (override with `--strategy <mode>`) and remembers whichever strategy succeeds.

## Reading, Batch URL Export & AI Workflows

```bash
gitmap jira status [--json]
gitmap jira sites
gitmap jira use <alias>
gitmap jira PROJ-101,PROJ-102 --md --file
gitmap jira "https://<org>.atlassian.net/browse/PROJ-101,https://<org>.atlassian.net/browse/PROJ-102" --yaml --only-parent --file ./tasks.yaml
gitmap jira tree <KEY|URL> [--save] [--depth 0..2]
gitmap jira search '<JQL>' [--limit 20] [--json]
gitmap jira explain <KEY> | plan <KEY> | ask <KEY> "<question>"
```

## Security (Non-Negotiable)

- Never commit Jira URLs, cookies, API tokens, or OAuth tokens to repository files.
- All credentials are sealed via Windows DPAPI or 0600 local HMAC stream keys inside `.gitmap/data/jira/sql.db` (git-ignored).
- Never inspect or read `.env*` files for Jira credentials.
