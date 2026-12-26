# Strictly Avoid: Git, Commits & Release Management

> Repository governance, commit protocols, namespace security, and release ceremony invariants.

---

## Absolute File System Paths

🔴 **NEVER use absolute `file:` URI (`file:` + `///`) paths in markdown files, artifacts, or code.**

Everything must be standalone relative to the repo root (`/`). See: `.ai-memory/learned/avoid/03-absolute-file-system-paths.md`

---

---

## Committing Generated Artifacts and Test Reports — TOTAL BAN

🔴 **NEVER commit test results, test reports, temporary test data, or compiled binaries.**

This includes — but is not limited to:
- ❌ `.test-report.*`, HTML coverage reports, or JSON test outputs
- ❌ `.exe`, `.dll`, `.so`, `.class`, `.out`, or any compiled binary
- ❌ Committing the `build/`, `bin/`, `obj/`, or `dist/` folder unless explicitly permitted by a deploy spec.

**If you generate these files during a run or compilation, verify they are ignored by `.gitignore`. If not, update `.gitignore` or delete them before running `git add`.**

---

## Release on Every Commit — TOTAL BAN

🔴 **NEVER trigger a release (version bump, release tagging, `scripts/release.mjs`) on every commit or every chat turn.**

Forbidden:
- ❌ Running `scripts/release.mjs` or `npm run release` for standard tasks, documentation updates, bug fixes, or minor features.
- ❌ Creating `release: vX.Y.Z` commits and `git tag vX.Y.Z` on every single conversation turn.
- ❌ Treating the end of an AI turn as the "End of Tunnel Release" unless the user EXPLICITLY commands a version release.

Allowed work:
- ✅ Standard semantic commits (`feat: ...`, `fix: ...`, `docs: ...`, `chore: ...`) for all work.
- ✅ Pushing standard commits to the branch (`git push`).
- ✅ Executing a release **ONLY** when the user explicitly says "release", "bump version", or something explicitly confirming a version bump is needed for distribution.

**Why:** Releasing on every commit completely pollutes the git history and version tags.

---

---

## Modifying Version Information — TOTAL BAN

🔴 **NEVER manually edit `version.json`, `package.json` version strings, or changelog dates.**

Forbidden:
- ❌ Modifying `version.json` manually to bump a version or change an `updated` date.
- ❌ Updating the `version` field in `package.json` by hand.

Allowed work:
- ✅ Allowing the `scripts/release.mjs` (or similar node scripts) to manage versions and dates.
- ✅ Inspecting the `.git/config` or running `git remote -v` if you need to verify repository information.

**Why:** Version information is strictly managed by its own synchronization scripts and source-of-truth repositories. Manual AI edits cause synchronization drift and pipeline failures.

### Strict Relative Git Paths (Zero Tolerance)

Absolute filesystem paths (e.g., `/absolute/path/to/...`, `/Users/.../`, `/home/...`) and absolute file URI schemes (`file-uri:///absolute/path/...`) are **strictly forbidden** inside committed repository files, specifications, markdown plans, subtask files, code comments, and citations. All paths must be relative to the git repository root.

### No `02-spec/` Inside `.ai-memory/` (Total Ban on `.ai-memory/spec/`)

🔴 **NEVER create or store specifications inside `.ai-memory/spec/`.**
- All canonical specifications must live under the root `02-spec/` directory.
- All repo-specific / application-specific specifications must reside under `02-spec/21-app/`.
- The `.ai-memory/` directory is reserved exclusively for AI metadata (`memory/`, `plans/`, `prompts/`, `ai-fix-scripts/`, `assets/`, `procedures/`, `suggestions/`, `ambiguity/`).

---

---

## Committing Isolated 1-2 Plan/Doc Files Piecemeal — TOTAL BAN

🔴 **NEVER make piecemeal commits containing only 1-2 isolated markdown plan or doc files without code changes, and NEVER make repetitive single-file micro-commits.**

Forbidden:
- ❌ Committing a single completed plan markdown file by itself without the underlying work.
- ❌ Creating dozens of tiny 2-file commits for individual guideline prompts.
- ❌ Polluting git history with fragmented documentation-only commits.

Allowed work:
- ✅ Commit all modified files and plans together in a single, well-scoped atomic commit.
- ✅ Stage related source code, test files, and plans as a single unit of work.

**Why:** Piecemeal 1-2 file commits pollute git commit logs, make git history difficult to navigate, and separate documentation updates from their related functional work.

---

---

## SSH Public Key Masking & Clipboard Omission — TOTAL BAN

🔴 **NEVER mask, redact, truncate, or censor SSH public keys, and NEVER omit automatic clipboard copying when `gitmap ssh` (or related SSH key inspection commands) is invoked.**

Forbidden:
- ❌ Masking public key blobs with `...[redacted, pass --raw to view]...` or similar redaction strings.
- ❌ Hiding or truncating public keys in `gitmap ssh`, `gitmap ssh cat`, or `gitmap ssh copy`.
- ❌ Requiring `--raw` or `-r` flags just to view the real public key.
- ❌ Omitting automatic copying of the full public key to the OS clipboard (`clip`, `pbcopy`, `xclip`, `wl-copy`) on `gitmap ssh`.

Allowed work:
- ✅ Always display the full, unredacted public key directly on stdout when `gitmap ssh` is executed.
- ✅ Always automatically copy the full public key to the system clipboard and announce it to the user.

**Why:** Public keys are designed to be shared openly (e.g. pasted into GitHub, GitLab, or remote authorized_keys). Masking them breaks automated scripts, confuses developers, and forces unnecessary manual steps.

---

---

## Local Node SSH Wrapping (GitMap PAS Formula Violation) — TOTAL BAN

🔴 **NEVER route current local machine operations (`127.0.0.1` / localhost) through SSH connections or asynchronous fleet worker pools.**

Forbidden:
- ❌ Wrapping the local machine in SSH commands during fleet operations like `gitmap pas` or `gitmap fias`.
- ❌ Enqueuing local tasks in remote async worker pools.

Allowed work:
- ✅ Follow the GitMap PAS Formula: execute local machine operations directly in-process with real-time UI/streaming output.
- ✅ Dispatch bounded asynchronous tasks (`A=2`, `H=2`) strictly to external remote fleet nodes over SSH.

**Why:** Local in-process execution guarantees zero SSH overhead, eliminates credential/key requirements for localhost, preserves interactive color/progress display, and adheres to the canonical GitMap PAS standard.

---

---

## Redundant Release Module Prefixes in CPR (`RELEASE - ` or `VERSION - `) — TOTAL BAN

🔴 **NEVER pass `RELEASE - ` or `VERSION - ` inside `gitmap cpr` commit message arguments (e.g. `gitmap cpr "RELEASE - v6.615.0 ..."` or `gitmap cpr "VERSION - v6.615.0 ..."`). ALWAYS pass the version directly: `gitmap cpr "v<version> <summary>"` (e.g. `gitmap cpr "v6.615.0 file context menu powershell cleaner"`).**

Forbidden:
- ❌ `gitmap cpr "RELEASE - v6.615.0 <scope>"` (results in redundant `Release: RELEASE - ...` or dropped module scope).
- ❌ `gitmap cpr "VERSION - v6.615.0 <scope>"` (results in inconsistent `Release: VERSION - ...`).
- ❌ `gitmap cpf` for releases or version bumps (it stamps the commit with `Feature:`).
- ❌ Raw `git commit -m "fix: auto-resolve merge conflicts"` (bypasses GitMap semantic commit verbs).

Allowed work:
- ✅ `gitmap cpr "v<version> <summary>"` for all release ceremony commits.
- ✅ `gitmap cbf "GIT - auto-resolve merge conflicts"` for mechanical conflict merges.
- ✅ `gitmap cpf "MODULE - summary"`, `gitmap cbf "MODULE - summary"`, `gitmap cfr "MODULE - summary"`, and `gitmap cpc "MODULE - summary"` for all other atomic commits.

**Why:** User explicitly mandated clean, consistent Git history across all AI agents and tools. Redundant prefixes in `cpr` caused inconsistent commit headers in Git history (`Release: RELEASE - ...` vs `Release: VERSION - ...` vs `Release: vX.Y.Z ...`). GitMap already prefixes `Release: `, so passing `v<version> <summary>` directly produces the clean sovereign commit header `Release: v<version> <summary>`.

- Do not store a personal access token inside a git remote URL. Use SSH.
- Do not commit Go coverage profiles or SQLite `-shm` and `-wal` sidecars.

---

---

## Leading / Trailing Whitespace in Git Config url.insteadOf — TOTAL BAN

🔴 **NEVER author or permit leading or trailing whitespace inside Git configuration `[url "..."]` or `insteadOf = "..."` directives.**

Forbidden:
- ❌ `[url " git@github.com:"]` (leading space in section string)
- ❌ `insteadOf = "https://github.com/ "` (trailing space in pattern string)
- ❌ Any whitespace surrounding URLs inside `.gitconfig` or repository config files.

Allowed work:
- ✅ Strict exact prefix matching:
  ```ini
  [url "git@github.com:"]
      insteadOf = https://github.com/
      insteadOf = git://github.com/
      insteadOf = ssh://git@github.com/
  ```

**Why:** Git evaluates `url.<base>.insteadOf` via exact byte prefix matching. Any accidental leading or trailing space prevents Git from recognizing the prefix match, silently failing to rewrite HTTPS URLs to SSH and causing commands to fall back to HTTPS credential helpers (`git-credential-desktop`) that display blocking browser login prompts.

---

---

## Pushing to Non-Owned Namespaces without Collaborator Check & Fork Verification — STRICT PROTOCOL

🔴 **NEVER attempt to push code or update remotes to third-party, organizational, or legacy personal namespaces (`aukgit`, `garrytan`, `Evatix`) without verifying write collaborator access.**

Forbidden:
- ❌ Pushing directly to `git@github.com:aukgit/<repo>.git` or `https://github.com/aukgit/<repo>` when authenticated as `karim-california`.
- ❌ Retaining `aukgit` or non-owned organizations as the `origin` remote on developer machines when the global SSH key belongs to `karim-california`.

Allowed work:
- ✅ Verify identity and collaborator rights before configuring `origin`.
- ✅ Fork third-party or legacy repositories into the active `karim-california` namespace:
  `gh repo fork <upstream>/<repo> --clone=false`
- ✅ Configure `origin` to `git@github.com:karim-california/<repo>.git`.
- ✅ Retain the original source repository as `upstream` (`git remote add upstream <upstream-url>`) if synchronization is needed.

**Why:** The fleet SSH identity across all machines is permanently bound to `karim-california`. Pushing to non-owned or legacy namespaces causes permission errors (`ERROR: Permission to <owner>/<repo>.git denied to karim-california`), blocking automated CI/CD runners, GitHub Desktop sync, and task completion.


---

---

## Rewriting Token-Authenticated HTTPS Remotes to SSH & Overriding Local Git Identity — TOTAL BAN (RCA-88)

🔴 **NEVER rewrite HTTPS remotes that contain personal access tokens to SSH, and NEVER override repository-local `.git/config` author identity.**

Forbidden:
- ❌ Blindly rewriting HTTPS clone URLs containing valid Personal Access Tokens (`ghp_*`, `glpat-*`, OAuth) to SSH URLs (`git@...`) upon transient pull or push failures (`rewriteRemoteToSSHIfNeeded`).
- ❌ Overriding repository-local `.git/config` `user.name` and `user.email` with global `~/.gitconfig`, SSH key binding metadata, or generic bot environment variables during `gitmap commit` or `push` operations.
- ❌ Printing unmasked access token secrets in CLI output, error messages, or SQLite audit logs.

Allowed work:
- ✅ **Token Retention Guard (`CanConvertToSSH`)**: Check whether the remote origin URL contains an embedded access token (`repo_token_detect.go`) before attempting any URL conversion. If a token is detected, preserve the HTTPS remote and retry with appropriate token headers.
- ✅ **Absolute Highest Priority for Local Git Identity**: Query local repository configuration directly via `QueryLocalGitIdentity` (`.git/config`). If local `user.name` and `user.email` are defined, they MUST take unconditional precedence over any global or binding default identity.
- ✅ **Safe Token Masking**: Mask all tokens for terminal rendering (`ghp_****LIjd`, `glpa....6fdf`) while preserving full credentials in volatile execution scope.

**Why (RCA-88):** Multi-account developers use separate Personal Access Tokens for distinct GitHub and GitLab client accounts alongside default machine SSH keys. Converting token-authenticated HTTPS repositories to SSH strips the access token and triggers public key permission denied errors (`git@...: Permission denied (publickey)`). Overriding local repo identity with global or bot configurations causes commits to be misattributed to the wrong author, violating enterprise compliance and repository audit standards.

---

---

## Committing Ephemeral Prompt Queues & Task Ledgers — TOTAL BAN (RCA-89)

🔴 **NEVER commit ephemeral prompt queues, task state ledgers, or volatile queue files (`agy-prompt-queue.json`, `active-agy-pipeline-fix-prompt.txt`, `antigravity_resume_task*.json`) into Git.**

Forbidden:
- ❌ Staging or committing `agy-prompt-queue.json` or `*agy-prompt-queue*.json` anywhere in the repository tree.
- ❌ Committing runtime prompt queue state or temporary pipeline fix files (`active-agy-pipeline-fix-prompt.txt`).
- ❌ Placing runtime prompt queue files at the repository root instead of the gitignored `.ai-memory/temp/` directory.

Allowed work:
- ✅ **Keep Prompt Queues in `.ai-memory/temp/`**: Always write runtime queue state to `.ai-memory/temp/agy-prompt-queue.json` which is permanently ignored by `.gitignore`.
- ✅ **Strict `.gitignore` Enforcement**: Maintain `agy-prompt-queue.json`, `*agy-prompt-queue*.json`, and `active-agy-pipeline-fix-prompt.txt` in `.gitignore`.

**Why (RCA-89):** Staging ephemeral queue files in Git causes local deletions and auto-commits (`wip: auto-commit before pull`) to diverge branches from `origin/main` and trigger unnecessary merge conflicts on `git pull`. Prompt queues are volatile execution state, not persistent repository source code.
