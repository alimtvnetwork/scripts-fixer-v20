# AI Merge Hunk Packet: `gitmap_guidelines.md`

Preserve target-specific lines and incorporate upstream GitMap rules.

## Upstream Lines Absent Locally
```diff
+   - **Universal UNIX LF Line Endings (TOTAL BAN ON CRLF)**: NEVER use CRLF (`\r\n`) under any circumstances. ALWAYS use UNIX LF (`\n`) everywhere across all repositories, files, code, scripts, markdown, and configs. Git must maintain `core.autocrlf=false` and `core.eol=lf`. **Automatic LF Rule:** Git (`core.autocrlf=false`, `core.eol=lf`), `.gitattributes` (`* text=auto eol=lf`), `.editorconfig` (`end_of_line = lf`), IDE `"files.eol": "\n"`, and `gitmap cpf/cbf/cfr/cpc` enforce LF automatically; **DO NOT** run `python 03-ai-scripts/04-newline-fixer.py --fix <file>` after routine edits.
```
