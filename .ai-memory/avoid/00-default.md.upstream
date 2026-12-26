# Baseline Strictly Avoid Rules (Root Invariants)

> Mandatory non-negotiable core invariants that apply universally across every repository, project, agent, and turn.

---

## Windows CRLF (`\r\n`) Line Endings — TOTAL BAN (STRICT LF ONLY)

🔴 **NEVER USE CRLF NEVER. ALWAYS USE UNIX LF (`\n`) EVERYWHERE ACROSS ALL REPOSITORIES AND FILES.**

- **TOTAL BAN ON CRLF (`\r\n`):** Under no circumstances may any file contain Windows CRLF (`\r\n`).
- **ALWAYS** enforce strict UNIX LF (`\n`) line endings across ALL files (`.go`, `.ts`, `.tsx`, `.py`, `.sh`, `.ps1`, `.json`, `.md`, `.yml`, `.yaml`, `.sql`, `.rs`, `.toml`, configs).
- **MANDATORY INVARIANT:** It must ALWAYS be `\n`, NEVER `\r\n`. Never introduce, convert, or permit `\r\n` in any repository file.
- **Git Config Enforcement:** `core.autocrlf=false` and `core.eol=lf` must remain globally and locally configured. All repos must include `.gitattributes` with `* text=auto eol=lf` and `.editorconfig` with `end_of_line = lf`.
- **Automatic LF Rule (DO NOT Run `04-newline-fixer.py` After Edits):** Git (`core.autocrlf=false`, `core.eol=lf`), `.gitattributes` (`* text=auto eol=lf`), `.editorconfig` (`end_of_line = lf`), IDE `"files.eol": "\n"`, and `gitmap cpf/cbf/cfr/cpc` enforce LF automatically. **DO NOT** run `python 03-ai-scripts/04-newline-fixer.py --fix <file>` after routine edits. Reserve `04-newline-fixer.py` strictly for one-time legacy repository migration or explicit user request.
- **Why:** Windows CRLF line endings break multi-platform builds, corrupt shell script execution (`\r: command not found`), cause noisy phantom git diffs across OS environments, fail CI/CD quality gates, break regex line matchers (`$`), and prevent string replacement tools from matching exact sequences.

---

---

## Anti-Gravity IDE Configuration & Settings Deletion — TOTAL BAN

🔴 **NEVER delete, touch, wipe, reset, or overwrite Anti-Gravity IDE configuration, settings, preferences, project states, or conversation databases during any clean operation (`gitmap os dev clean`, `gitmap os dev-clean`, `gitmap os clean`, `gitmap clean-dev`, `gitmap os ai-clean`, `gitmap agy clean-cache`).**

Allowed cleanup targets (ephemeral caches ONLY):
- ✅ Chromium network & disk cache (`%APPDATA%\Antigravity\Cache`)
- ✅ Compiled JavaScript cache (`%APPDATA%\Antigravity\Code Cache`)
- ✅ GPU shader cache (`%APPDATA%\Antigravity\GPUCache`)
- ✅ Dawn WebGPU cache (`%APPDATA%\Antigravity\Dawn*Cache`)
- ✅ Runtime application logs (`%APPDATA%\Antigravity\logs`)
- ✅ Crash dump logs (`~/.gemini/antigravity/crashes`)
- ✅ Temporary scratch files (`~/.gemini/antigravity/scratch`)
- ✅ Package updater cache (`%LOCALAPPDATA%\antigravity-updater`)

Forbidden:
- ❌ Deleting or modifying `config.json` (`~/.gemini/config/config.json`)
- ❌ Deleting or modifying `Preferences` (`%APPDATA%\Antigravity\Preferences`)
- ❌ Deleting or modifying `Local State` (`%APPDATA%\Antigravity\Local State`)
- ❌ Deleting or modifying `app_storage.json` (`%APPDATA%\Antigravity\app_storage.json`)
- ❌ Deleting or touching `~/.gemini/config/` (`projects/`, `plugins/`, `prompts/`, `sidecars/`, `groups/`, `backup/`)
- ❌ Deleting or touching `~/.gemini/antigravity/` (`conversations/`, `knowledge/`, `builtin/`, `conversation_summaries.db*`, `agyhub_summaries_proto.pb`, `installation_id`, `antigravity_state.pbtxt`)
- ❌ Deleting or touching `%APPDATA%\Antigravity\` (`Local Storage/`, `Session Storage/`, `Network/`, `Shared Dictionary/`, `bin/`)
- ❌ Wiping system `%TEMP%` indiscriminately during cache cleanup.

**Why:** User explicitly mandated: "Also, the Git Map OS dev clean, that is actually clearing all the configuration for the Anti-Gravity IDE. Please don't do that. Do not touch the settings. You can remove cache, that's fine, but you cannot touch settings. Please remember that. Please fix it immediately"

---

---

## Unnecessary Shell Wrapping via gitmap ps / gitmap pwsh — TOTAL BAN

🔴 **NEVER wrap direct tool commands, standard binaries (`git`, `curl`, `npm`, `python`), or file inspections inside `gitmap ps "<cmd>"` or `gitmap pwsh "<cmd>"`. Use native GitMap commands (`gitmap cat`, `gitmap show`, `gitmap log`, `gitmap aum search`, `gitmap find`) or direct tool primitives.**

### 5-Part Forensic Root Cause Analysis (RCA)
*(Ground Truth: `assets/screenshots/gitmap-and-antigravity-manager-agm-package-enhancements-01.png`)*

In Figure 1 (`assets/screenshots/gitmap-and-antigravity-manager-agm-package-enhancements-01.png`), an AI agent executed:
`gitmap ps "git -C <repo-root> show cf78a8f88 -- 01-prompts/27-muse-prompts/01-master-prompt.md"`
to inspect a file diff, incurring heavy child PowerShell process spawn overhead, double-quote escaping friction, and ConHost terminal wrapping bugs. The forensic investigation established five compounding root causes:

1. **Over-Broad Interpretation of Worker Git Ban:** Agents over-generalized the rule "mutating git commands (`add`, `commit`, `push`, `checkout`, `reset`, `rebase`) are banned for subagents in shared workspaces to avoid index.lock collisions" to believe ALL git commands—including harmless read-only inspections (`git show`, `git log`)—were forbidden, prompting them to wrap `git show` inside PowerShell strings to circumvent perceived restrictions.
2. **Search Directive Misclassification in Legacy Prompts:** Legacy prompt templates listed `gitmap ps` in the search command sequence (`gitmap aum search, gitmap find, gitmap cat, gitmap ps, gitmap py`), misleading agents into treating `gitmap ps` as a general-purpose inspection and search utility.
3. **Historical Tooling Gap in GitMap:** GitMap historically offered repository workflow commands (`pull`, `clone`, `status`, `commit`, `push`, `cat`, `find`) but lacked first-class native git inspection primitives (`gitmap show`, `gitmap log`), creating a tooling vacuum where agents had no direct GitMap primitive for viewing commit diffs or log history.
4. **Subshell Reflex in Multi-Agent Environments:** Autonomous agents developed an unnecessary reflex to wrap simple CLI invocations into shell wrappers (`gitmap ps "..."`, `gitmap pwsh "..."`), erroneously presuming PowerShell provides superior escaping, output buffering, or execution isolation.
5. **Lack of Transparent Subcommand Routing:** The root dispatcher previously lacked direct `show` and `log` command dispatch, forcing any agent attempting `gitmap show` to fail or route through clunky subcommands.

### Strict Operational Rules
- ❌ **FORBIDDEN:** Running `gitmap ps "git ..."` or `gitmap pwsh "git ..."` (e.g. `gitmap ps "git -C ... show ..."` or `gitmap ps "git log"`).
- ❌ **FORBIDDEN:** Wrapping standard command-line tools (`git`, `curl`, `npm`, `python`, `node`) or file read tools (`cat`, `dir`, `ls`, `type`) inside `gitmap ps` or `gitmap pwsh`.
- ❌ **FORBIDDEN:** Using `gitmap ps` / `gitmap pwsh` for anything other than multi-line PowerShell scripts that genuinely require `-NoProfile` and Windows PowerShell/pwsh pipeline object semantics.
- ✅ **MANDATORY:** Use native GitMap commands:
  - `gitmap show <rev> [-- <path>]` — Inspects revisions, commit diffs, and file contents natively.
  - `gitmap log [-n <N>] [--stat]` — Inspects commit history with clean, modern output.
  - `gitmap cat <filepath>` — Direct zero-disk stream of file content.
  - `gitmap aum search "<pattern>" [dir] [-e <.ext>]` — Live streaming multi-core symbol search.
  - `gitmap find "<pattern>"` / `gitmap lf [dir]` — Fast file discovery.
  - Direct tool primitives (`run_command` with direct executable, `view_file`).

**Why:** User explicitly mandated: "And also in some cases, the AI tried to run PowerShell command using gitmap, which it could have executed already using the gitmap directly. So why it does that? Can you find the root cause and try to fix it? Can you please start working on this as we have discussed?" Wrapping standard commands inside `gitmap ps` spawns heavy nested shell interpreters, introduces quoting and escaping corruption on Windows, risks terminal freeze, and completely bypasses native GitMap performance optimizations.

---

---

## Bare `gitmap ssh` Public Key Display & Clipboard Copying — TOTAL BAN ON REMOVAL / SUPPRESSION

🔴 **NEVER remove, suppress, hide, or alter the public key display and OS clipboard copy behavior on bare `gitmap ssh`.**

When `gitmap ssh` is executed without arguments:
- ✅ MUST print the full public key string to stdout (`  ssh-...`).
- ✅ MUST copy the public key to the OS clipboard (`[clip] Public key copied to clipboard...`).
- ✅ MUST display the available SSH subcommands list.

Forbidden:
- ❌ Suppressing or truncating the full public key output when running bare `gitmap ssh`.
- ❌ Removing the clipboard copy step or making it require an explicit flag like `--copy`.
- ❌ Replacing bare `gitmap ssh` with only a help screen without the key display.

**Why:** User explicitly mandated: "when I just type gitmap SSH, it should show the full SSH of the key and copy it to the clipboard, which was the previous feature. You removed it. Never do that. Write it to your memory as a strictly avoid."

---

---

## Disabling Linters or CI/CD Checks — TOTAL BAN

🔴 **NEVER modify linter configurations or CI/CD pipelines to bypass or disable failing checks.**

Forbidden:
- ❌ Changing `enable:` to `disable:` in `.golangci.yml` or removing strict rules (`gosec`, `revive`, `misspell`, etc.).
- ❌ Modifying `.eslintrc`, `eslint.config.js`, `.prettierrc`, or `ruff.toml` to turn off failing rules.
- ❌ Adding `//nolint`, `@ts-ignore`, or `eslint-disable` globally or excessively to bypass errors.
- ❌ Modifying GitHub Actions/GitLab CI `.yml` files to skip steps or ignore failures.

Allowed work:
- ✅ Fixing the actual source code that is violating the linter rule.
- ✅ Modifying linter configurations ONLY if the user explicitly commands you to "configure the linter" or "add this rule to golangci".

**Why:** When instructed to "fix CI errors," the AI sometimes takes the lazy route of disabling the linter rather than fixing the code. This defeats the entire purpose of quality gates and is strictly prohibited.

---

## Committing Without Immediate Git Push — TOTAL BAN

🔴 **NEVER leave commits unpushed on local branches. Anytime a commit is created, it MUST be pushed to GitHub immediately.**

Forbidden:
- ❌ Creating git commits and leaving them unpushed across conversational turns.
- ❌ Accumulating local commits without pushing to the remote repository.

Allowed work:
- ✅ Always execute `git push origin <branch>` immediately after creating any commit.
- ✅ Ensure local and remote `main` branch heads remain 100% synchronized at all times.

**Why:** Unpushed commits create discrepancies between local working states and remote CI/CD / GitHub Desktop viewers, risking sync conflicts and lost progress.

---

---

## Ad-Hoc Inline Python Scripting for Directory / Spec Discovery & Codebase Search — TOTAL BAN

🔴 **NEVER execute ad-hoc inline Python scripts (`python -c "import os..."`, `python -c "import subprocess..."`, etc.) or raw shell one-liners to inspect directory structures, find spec sequences, traverse folders, or search code.**

Forbidden:
- ❌ `python -c "import os; dirs = [d for d in os.listdir('02-spec/21-app') ...]; print(...)"`
- ❌ Spawning child Python processes or shell pipelines to discover the latest spec directory or sequence number.
- ❌ Raw `git grep`, `grep -rn`, `ripgrep`, or `Select-String` when `gitmap aum search` is available.
- ❌ Guessing or deriving spec directories by crawling the filesystem with custom inline snippets.

Allowed work:
- ✅ `gitmap spec next` — Atomically generates, reserves, and outputs the next monotonic spec sequence number.
- ✅ `gitmap spec latest` (`--dir`, `--json`, `--area`) — Returns the highest existing spec sequence number and directory name without mutating state.
- ✅ `gitmap spec list` (alias `ls`, `--json`, `--area`) — Exhaustively lists all existing specs and directories in order.
- ✅ `gitmap aum search "<pattern>" [path]` — Native high-speed multi-core code search.
- ✅ `gitmap find "<pattern>"` / `gitmap lf [dir]` — High-speed filesystem traversal and file discovery.
- ✅ Native MCP tool: `gitmap_spec` (actions: `next`, `latest`, `list`).

**Why:** User explicitly mandated: *"Why on earth the AI is searching using the Python code? Why it is not using the `gitmap` commands? Try to investigate the `gitmap` skills and what could be the issue, and also what is the issue with the MCP server, why it is not taking priority."* Ad-hoc inline Python scripts bypass the SQLite database audit trail, violate single-command governance, trigger nested process overhead, and ignore GitMap's specialized sequence algorithms and caching engines.


---

---

## Hardcoding & Persisting Real Email Addresses in Git Repositories — TOTAL BAN (RCA-85)

🔴 **NEVER hardcode, save, or persist real personal, work, or user email addresses directly in tracked repository configuration files, source code defaults, CLI examples, documentation, or git history.**

Forbidden:
- ❌ Saving real user emails (e.g. `*@gmail.com`, corporate emails) into tracked files such as `config.json`, `record_config.json`, or settings templates.
- ❌ Hardcoding real email addresses as default parameters or prompt defaults in Python, PowerShell, or Bash automation scripts.
- ❌ Committing real personal or work emails into git commits, exposing them in GitHub Desktop diffs, git commit trees, or public/remote git history.
- ❌ Using real email addresses in help texts, CLI usage examples, or test fixtures.

Allowed work:
- ✅ Store empty strings (`""`) as default configuration values for email fields in tracked configs (`config.json`), requiring dynamic user input, environment variable extraction (`$env:GIT_USER_EMAIL`), or local non-tracked config overrides.
- ✅ In CLI usage examples, test suites, and documentation, strictly use RFC 2606 reserved documentation domains: `"user@example.com"`, `"admin@example.com"`, or `"test@example.com"`.
- ✅ Configure git author emails locally inside the isolated `.git/config` via `git config user.email "..."` without committing the value into tracked source code.
- ✅ If a real email is accidentally committed, immediately perform a clean history sanitization via `git reset --soft` back to the parent commit, sanitize all tracked files, recommit cleanly, and force-push with lease (`git push --force-with-lease`).

**Why (RCA-85):** Persisting real email addresses in repository files and git commit history leaks personally identifiable information (PII), exposes developers to automated scraping, spam, and credential harvesting, and creates hard-to-remediate compliance violations across distributed team repositories.

---

## Writing or Syncing to the `setup` Repository (`lxdc/setup`) — TOTAL BAN (Read-Only)

🔴 **NEVER write, sync, commit, push, or modify any file inside the `setup` repository (`lxdc/setup`) unless the user explicitly commands you to target `setup` in that specific request.**

Forbidden:
- ❌ Including `setup` in automatic fleet sync targets (`gitmap sync`, `cli/cmdsync/boundary.go`, `03-ai-scripts/76-sync-shared-from-gitmap.py`).
- ❌ Running `gitmap cpf` / `cpc` / `cbf` / `cfr` / `cpr`, `git push`, or file edits inside `setup` during multi-repo sweeps (`commit-and-push-all-repos`, `sync-shared`, `cg sync`).
- ❌ Reading `setup` as a license to mirror prompts, skills, `.ai-memory/`, or deploy configs back into `setup`.

Allowed work:
- ✅ Read-only inspection of `setup` when discovering local workstation bootstrap conventions or scripts.
- ✅ Explicit exclusion of `setup` in `cli/cmdsync/boundary.go` (`IsNonOwnedRepo` / target filters) and `03-ai-scripts/76-sync-shared-from-gitmap.py`.
- ✅ Modifying `setup` ONLY when the user explicitly requests changes to `setup` / `lxdc/setup` by name.

**Why:** `lxdc/setup` is a sensitive external/read-only setup repository; automated fleet syncs and multi-repo commit sweeps must treat it strictly as read-only so shared templates, prompts, and git history are never overwritten or polluted unprompted.

---
