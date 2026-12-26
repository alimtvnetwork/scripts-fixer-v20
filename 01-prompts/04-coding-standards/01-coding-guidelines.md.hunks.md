# AI Merge Hunk Packet: `01-coding-guidelines.md`

Preserve target-specific lines and incorporate upstream GitMap rules.

## Upstream Lines Absent Locally
```diff
+    - **Automatic LF Rule:** Do NOT run `04-newline-fixer.py` after routine edits (enforced automatically by Git, `.gitattributes`, `.editorconfig`, IDE `"files.eol": "\n"`, and `gitmap cpf/cbf/cfr/cpc`; reserve `04-newline-fixer.py` strictly for one-time legacy migration).
```
