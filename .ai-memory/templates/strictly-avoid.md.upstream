# Strictly Avoid Guidelines

> Master gateway to all project-wide non-negotiable rules, operational bans, and architectural invariants.

## Core Non-Negotiable Invariants (`00-default.md`)

1. **Windows CRLF (`\r\n`) Line Endings — TOTAL BAN:** Always use UNIX LF (`\n`) everywhere. Never introduce `\r\n`. LF is enforced automatically via Git/`core.eol=lf`, `.gitattributes`, `.editorconfig`, IDE `"files.eol": "\n"`, and `gitmap cpf/cbf/cfr/cpc` — **DO NOT** run `04-newline-fixer.py` after routine edits.
2. **Anti-Gravity IDE Settings Deletion — TOTAL BAN:** Never touch, reset, or delete IDE configuration files or settings.
3. **Generic Email Privacy Invariant (RCA-85):** Never hardcode or log real personal or corporate email addresses in code, memory, or ban notices.
4. **No Push = Not Done:** Every commit must be pushed immediately to upstream remotes before marking work complete.
5. **Native GitMap Search & Tools First:** Never wrap direct tools in `gitmap ps`/`gitmap pwsh` or run ad-hoc inline Python search scripts.
6. **Disabling Linters / CI/CD Checks — TOTAL BAN:** Fix violations surgically; never comment out or disable quality gates.
7. **UI Contrast & Motion Bans:** Dark-on-dark, light-on-light, button lift/scale on hover, `.shine-sweep`, and wide light-surface glow are banned.
