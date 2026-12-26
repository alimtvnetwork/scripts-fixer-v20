---
name: zero-friction-lf-and-git-eol
description: >-
  Configure zero-friction universal UNIX LF line endings via git config, .editorconfig,
  marker-safe .gitattributes, IDE files.eol sync, and silent commit guards without
  running 04-newline-fixer.py after routine edits.
---

# Zero-Friction LF & Git EOL Governance

## Mandatory Setup Layers

| ✅ DO | ❌ DO NOT |
| :--- | :--- |
| Set `core.autocrlf=false` and `core.eol=lf` globally & locally | Set `core.autocrlf=true` on Windows |
| Keep root `.editorconfig` with `end_of_line = lf` | Omit `.editorconfig` or rely on editor defaults |
| Use `* text=auto eol=lf` in `.gitattributes` and `.ps1/.psm1/.psd1` as `eol=lf` | Override PowerShell scripts to `eol=crlf` |
| Preserve everything below `# --- repo-local ---` when syncing `.gitattributes` | Overwrite repo-local binary/`sdk/**` exemptions |
| Run `gitmap ide eol-sync --dry-run --json` then `gitmap ide eol-sync` to set `files.eol: "\n"` | Delete or reset IDE settings files |
| Let `gitmap cpf/cbf/cfr/cpc` auto-normalize staged text files silently | Run `python 03-ai-scripts/04-newline-fixer.py --fix` after routine edits |

## Legacy Migration Only

Reserve `04-newline-fixer.py` strictly for one-time legacy repository migration or explicit user request.
