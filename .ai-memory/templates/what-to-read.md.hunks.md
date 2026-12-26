# AI Merge Hunk Packet: `what-to-read.md`

Preserve target-specific lines and incorporate upstream GitMap rules.

## Upstream Lines Absent Locally
```diff
+ 3. **UNIX LF Line Endings (Automatic)**: Always use `\n` line endings; `\r\n` (CRLF) is banned. Git (`core.autocrlf=false`, `core.eol=lf`), `.gitattributes`, `.editorconfig`, IDE `"files.eol": "\n"`, and `gitmap cpf/cbf/cfr/cpc` enforce LF automatically — **DO NOT** run `04-newline-fixer.py` after routine edits.
```
