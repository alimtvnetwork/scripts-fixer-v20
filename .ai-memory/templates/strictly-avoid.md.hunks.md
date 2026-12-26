# AI Merge Hunk Packet: `strictly-avoid.md`

Preserve target-specific lines and incorporate upstream GitMap rules.

## Upstream Lines Absent Locally
```diff
+ 1. **Windows CRLF (`\r\n`) Line Endings — TOTAL BAN:** Always use UNIX LF (`\n`) everywhere. Never introduce `\r\n`. LF is enforced automatically via Git/`core.eol=lf`, `.gitattributes`, `.editorconfig`, IDE `"files.eol": "\n"`, and `gitmap cpf/cbf/cfr/cpc` — **DO NOT** run `04-newline-fixer.py` after routine edits.
```
