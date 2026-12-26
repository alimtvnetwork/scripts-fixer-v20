# AI Merge Hunk Packet: `07-implement-next-10-improvements.md`

Preserve target-specific lines and incorporate upstream GitMap rules.

## Upstream Lines Absent Locally
```diff
+ 2. **Static Linters:** `python .agents/scripts/07-relative-path-fixer.py --check-only` (LF is enforced automatically by Git, `.gitattributes`, `.editorconfig`, IDE `"files.eol": "\n"`, and `gitmap cpf/cbf/cfr/cpc` — do NOT run `04-newline-fixer.py` after routine edits).
```
