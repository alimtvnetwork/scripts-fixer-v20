# AI Merge Hunk Packet: `readme.md`

Preserve target-specific lines and incorporate upstream GitMap rules.

## Upstream Lines Absent Locally
```diff
+ 1. **Autofixer-First Execution:** Run deterministic AST autofixers first on target files (`05-guideline-autofixer.py`, `08-naming-autofixer.py`, `07-relative-path-fixer.py`) to automatically resolve 80-90% of mechanical violations. (LF is enforced automatically by Git, `.gitattributes`, `.editorconfig`, IDE `"files.eol": "\n"`, and `gitmap cpf/cbf/cfr/cpc` — do NOT run `04-newline-fixer.py` after routine edits.)
```
