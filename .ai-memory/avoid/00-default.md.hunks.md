# AI Merge Hunk Packet: `00-default.md`

Preserve target-specific lines and incorporate upstream GitMap rules.

## Upstream Lines Absent Locally
```diff
+ - **Git Config Enforcement:** `core.autocrlf=false` and `core.eol=lf` must remain globally and locally configured. All repos must include `.gitattributes` with `* text=auto eol=lf` and `.editorconfig` with `end_of_line = lf`.
+ - **Automatic LF Rule (DO NOT Run `04-newline-fixer.py` After Edits):** Git (`core.autocrlf=false`, `core.eol=lf`), `.gitattributes` (`* text=auto eol=lf`), `.editorconfig` (`end_of_line = lf`), IDE `"files.eol": "\n"`, and `gitmap cpf/cbf/cfr/cpc` enforce LF automatically. **DO NOT** run `python 03-ai-scripts/04-newline-fixer.py --fix <file>` after routine edits. Reserve `04-newline-fixer.py` strictly for one-time legacy repository migration or explicit user request.
```
