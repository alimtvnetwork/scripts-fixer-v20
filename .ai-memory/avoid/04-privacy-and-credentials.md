# Strictly Avoid: Privacy, Credentials & Service Protocols

> Secret management, external API authentication, UI ergonomics, and provider integrations.

---

## Modifying Chrome Local State Without Running Process Guards & Incomplete Attribute Schemas — TOTAL BAN

🔴 **NEVER modify Chrome's `Local State` without detecting active Chrome processes or write incomplete Chromium profile schemas.**

Forbidden:
- ❌ Mutating `%LOCALAPPDATA%\Google\Chrome\User Data\Local State` without checking `isChromeRunning()`. Active Chrome processes overwrite in-memory cache to disk, destroying external changes.
- ❌ Registering profiles in `profile.info_cache` with partial schemas (only `name` and `user_name`), which causes Chrome's profile picker UI to discard the tile during startup validation.
- ❌ Wiping `account_info` from profile `Preferences` during snapshot imports, destroying user email bindings.

Allowed work:
- ✅ Check `isChromeRunning()` before modifying browser state, issuing clear user notices.
- ✅ Populate all 13 Chromium attributes (`name`, `shortcut_name`, `user_name`, `avatar_icon`, `default_avatar_fill_color`, `default_avatar_stroke_color`, `profile_highlight_color`, `profile_color_seed`, `active_time`, `is_using_default_avatar`, `is_using_default_name`, `is_ephemeral`, `is_consented_primary_account`, `signin.with_credential_provider`).
- ✅ Maintain `profile.profiles_order` synchronicity and provide `gitmap chrome profile reconcile` for automated orphan profile restoration.

---

---

## Unverified VMware Mount Invocations Without Pre-Mount Cleanup or Diagnostics — TOTAL BAN

🔴 **NEVER execute `vmhgfs-fuse` or VMware mount commands without pre-mount stale cleanup, service readiness checks, fallback mounting, and Error -107 diagnostics.**

Forbidden:
- ❌ Running `vmhgfs-fuse` on a mount point without unmounting stale or broken FUSE endpoints first (`fusermount -u` / `umount -l`).
- ❌ Failing silently or returning raw `Error -107 cannot open connection!` without explaining that VMware host Shared Folders is disabled in VM settings.
- ❌ Installing only `open-vm-tools` on Linux guests while omitting `open-vm-tools-desktop`.

Allowed work:
- ✅ Always unmount stale FUSE mount points before mounting.
- ✅ Ensure `open-vm-tools` service is running via `systemctl start open-vm-tools`.
- ✅ Attempt fallback mount `mount -t fuse.vmhgfs-fuse .host:/ <mountPoint> -o allow_other` if primary `vmhgfs-fuse` fails.
- ✅ Check `vmware-hgfsclient` and provide clear, actionable VM Settings -> Options -> Shared Folders remediation instructions when Error -107 occurs.
- ✅ Always install `open-vm-tools` and `open-vm-tools-desktop` together.

---

---

## Unshimmed Interactive Prompts Lacking PWD Awareness & Local File Inspection — TOTAL BAN

🔴 **NEVER force users into blind interactive CLI step prompts without displaying the current working directory (`PWD`) or allowing directory file inspection (`ls`/`dir`).**

Forbidden:
- ❌ Displaying a bare `Step N> ` prompt without showing where in the filesystem the command will run.
- ❌ Registering file inspection commands (`ls`, `dir`) as permanent macro steps when the user is trying to inspect their workspace.

Allowed work:
- ✅ Render a clean `[PWD: ...]` banner above prompt lines, with user toggles (`pwd on`/`pwd off`).
- ✅ Provide in-builder `ls`, `dir`, `find`, `search`, and `replace` commands to assist recipe construction.

---

---

## Strict Network Release Dependencies in Local CI/CD Smoke Tests — TOTAL BAN

🔴 **NEVER force local CI/CD runners to query remote GitHub release downloads for unreleased local tags without local mock server fallback.**

Forbidden:
- ❌ Looping 5 times with 10-second sleeps against GitHub for unpublished tags, stalling local test execution for 176+ seconds before hard failing.
- ❌ Bypassing or disabling installer tests in CI/CD instead of implementing local mock release packaging.

Allowed work:
- ✅ Automatically probe if the release asset exists on GitHub.
- ✅ When absent, spin up an offline Python HTTP server serving local snapshot binaries packaged into the expected `.zip` / `.tar.gz` and `checksums.txt` format via `GITMAP_DOWNLOAD_URL`.

---

---

## Depositing Binaries in Parent Workspaces or Outside Canonical Paths — TOTAL BAN

🔴 **NEVER deposit, build, or write executable binaries into workspace parent directories or anywhere outside canonical `bin/` and user AppData directories.**

Forbidden:
- ❌ Running `go build -o ../gitmap` or `go build -o ../gitmap.exe` resulting in stray binaries in parent workspaces (e.g. `../gitmap.exe`).
- ❌ Leaving unversioned compiled binaries scattered across repository directories or outside `bin/`.

Allowed work:
- ✅ Always direct build output strictly to `bin/gitmap` (or `bin/gitmap.exe`).
- ✅ User deployment targets must strictly be `%LOCALAPPDATA%\gitmap-cli\gitmap.exe` or `/usr/local/bin/gitmap`.
- ✅ Ensure `make clean` purges `bin/gitmap` and `bin/gitmap.exe`.

---

---

## Windows Git Subprocess GCM_CREDENTIAL_STORE=cache — TOTAL BAN

🔴 **NEVER set `GCM_CREDENTIAL_STORE=cache` when spawning Git subprocesses on Windows (`runtime.GOOS == "windows"`).**

Forbidden:
- ❌ Injecting `GCM_CREDENTIAL_STORE=cache` unconditionally into Git subprocess environments without OS gating.
- ❌ Assuming Git for Windows supports UNIX domain sockets for the credential daemon.

Allowed work:
- ✅ Use `gitutil.BuildSafeGitEnv()` which gates `GCM_CREDENTIAL_STORE=cache` to non-Windows platforms.
- ✅ Retain `GCM_NO_PERSIST=1`, `GCM_INTERACTIVE=never`, `GIT_TERMINAL_PROMPT=0` across all operating systems.

**Why:** Git for Windows does not include Unix domain socket support for `git-credential-cache`. Setting `cache` on Windows causes immediate fatal execution failure: `fatal: Can not use the 'cache' credential store on Windows due to lack of UNIX socket support in Git for Windows.`

---

---

## Upfront Interactive Prompts Blocking Batch Pulls — TOTAL BAN

🔴 **NEVER block `gitmap pa`, `gitmap pull-all`, `gitmap pas`, or `gitmap pull-all-ssh` with interactive prompts prior to repository pulling.**

Forbidden:
- ❌ Pausing or prompting for user confirmation (e.g. `.gitignore` fixes or resume task deletions) before pull operations initiate.
- ❌ Breaking unattended batch scripts and CI/CD pipelines with upfront interactive prompts.

Allowed work:
- ✅ Execute repository pulls immediately upon command invocation.
- ✅ Defer `.gitignore` inspection, resume task warnings, and remediation suggestions to post-pull summaries or asynchronous workers.

**Why:** Automated multi-repo and fleet sync operations rely on immediate non-blocking execution. Interactive pre-flight prompts deadlock automated scripts and degrade developer ergonomics.

---

---

## OS-Unaware Path Lowercasing & Filesystem Case Sensitivity — TOTAL BAN

🔴 **NEVER unconditionally lowercase filesystem paths across all operating systems, and NEVER assume Unix filesystems are case-insensitive.**

Forbidden:
- ❌ Running `strings.ToLower()` on Unix paths (Linux, macOS, BSD). On Unix, `/path/to/MyRepo` and `/path/to/myrepo` are distinct files/directories. Lowercasing causes collisions and drops valid repositories.
- ❌ Comparing Windows paths with raw `==` or byte equality without case-folding, which causes false-negative mismatches on drive letters or case variants.
- ❌ Hardcoding `COLLATE NOCASE` on SQLite path indexes without OS gating.

Allowed work:
- ✅ Always delegate path equality to `cli/fsutil.EqualPaths(p1, p2)`.
- ✅ On Windows (`runtime.GOOS == "windows"` or drive letter prefix): compare paths ignoring case using `strings.EqualFold()`.
- ✅ On Unix / Linux / macOS: strictly preserve original path casing and evaluate exact byte equality (`a == b`).
- ✅ Always generate map/deduplication keys via `cli/fsutil.CanonicalPathKey(p)`.

**Why:** User explicitly mandated: "because in Unix, the different paths, different cases actually mean same thing [different things]. So you can only check ignoring the path in Windows. So you need to understand which OS you are in. So I think that is a bug we need to fix."

---

---

## Hover Must Not Move Controls — TOTAL BAN

🔴 **NEVER move a control on hover or active. Hover and active may change color, background, border, and shadow. They must not change transform, position, top, margin, or translate.**

Forbidden:
- ❌ `:hover` or `:active` rules that set `transform`, `translate`, `translateX`, or `translateY`.
- ❌ Shifting a control with `position`, `top`, or `margin` when it is hovered or pressed.

Allowed work:
- ✅ Change `color`, `background`, `border`, `border-color`, and `box-shadow` on hover and active.

**Why:** The settings UI shifted nav buttons, cards, and buttons on hover and press. That motion makes controls feel unstable. Color, background, border, and shadow are enough feedback.


---

---

## Omitting [/goal] or Exceeding 5,500 Character Cap in Letterly Prompt Templates — TOTAL BAN

🔴 **NEVER omit the `[/goal]` command or expand templates beyond 5,500 characters in Letterly prompt formatters (`01-prompts/22-letterly/`, `01-prompts/23-cursor-prompts/`).**

Forbidden:
- ❌ Omitting the one-liner `[/goal]` slash command in Letterly prompt templates under `## Additional Instructions`.
- ❌ Allowing any Letterly or Cursor prompt template file to exceed 5,500 characters.
- ❌ Mutating, altering, or removing the verbatim user input token `${Input Text Verbatim}`.
- ❌ Committing Letterly templates with Windows CRLF (`\r\n`) line endings.

Allowed work:
- ✅ Always include `- [/goal](slashCommand;goal) Follow exactly to the high instruction which is given and the checklist that has been given on top.` as the lead bullet under `## Additional Instructions`.
- ✅ For single-line mobile templates, keep the `[/goal]` directive inline at the start of the prompt.
- ✅ Audit character budgets before committing: verify all prompt files are strictly $\le 5,500$ characters, trimming verbose phrasing if needed.
- ✅ Maintain strict UNIX LF (`\n`) line endings across all prompt files.

**Why:** In Google Antigravity, the `[/goal]` slash command instructs the planner to run autonomously without premature stops until all milestones are reached. Omitting `[/goal]` causes agents to pause or stop prematurely. Exceeding 5,500 characters risks payload truncation and token overflow across voice input and clipboard integrations.

---

---

## Assuming Public Visibility on Newly Created GitLab Repositories Without Fallback Mirror — TOTAL BAN

🔴 **NEVER configure client installers, update fetchers, or one-liner installation scripts (`irm ... | iex`, `curl ... | bash`) to query newly created GitLab repositories without an unauthenticated fallback mirror or visibility verification.**

Forbidden:
- ❌ Directing target users or automated deployment scripts to fetch from newly created GitLab repositories (`rup-gitlab/<repo>`) without checking project visibility.
- ❌ Hardcoding raw GitLab file URLs as the single point of failure in update engines (`cmdupdate`, `cmdinstall`, `install.ps1`, `install.sh`) without fallback to a public mirror (`rup-gitlab/r-files`).
- ❌ Piping unauthenticated `irm` or `curl` responses directly to execution engines (`iex`, `bash`) without verifying HTTP status 200 and validating non-HTML MIME types.

Allowed work:
- ✅ Query the dedicated deployment repository first, and immediately fall back to the public mirror (`rup-gitlab/r-files/-/raw/main/<project>/...`) if HTTP 302/redirect to `users/sign_in` or HTML challenge is returned.
- ✅ Explicitly verify and instruct the repository administrator to toggle **Project visibility** from **Private** to **Public** in GitLab (`Settings -> General -> Visibility, project features, permissions`).
- ✅ For private repository downloads, mandate the `PRIVATE-TOKEN` authentication header (`-Headers @{"PRIVATE-TOKEN"="<token>"}`).

**Why (RCA-80 / RCA-81):** GitLab personal namespaces default new repositories created via SSH push-to-create to **Private**. Unauthenticated raw fetches to private repositories receive an HTTP 302 redirect to `https://gitlab.com/users/sign_in`, which Cloudflare intercepts with bot-challenge HTML markup. Piping this HTML to PowerShell or Bash triggers syntax crashes and blocks client deployments.



---

---

## Plaintext Email Passwords & Single-Slot Credential Storage — TOTAL BAN (RCA-84)

🔴 **NEVER store SMTP, IMAP, or third-party email account passwords in plaintext in configuration files, database columns, JSON manifests, or command-line strings.**

Forbidden:
- ❌ Writing plaintext passwords or App Passwords directly into `.json`, `.yaml`, `.env`, or `.db` storage.
- ❌ Storing reversible email credentials in a single monolithic string field without slot segmentation.
- ❌ Transmitting email authentication payloads over cleartext non-TLS ports (Port 25 or Port 110) without explicit STARTTLS upgrade.

Allowed work:
- ✅ **Tier 1 (Production Standard)**: Encrypt passwords into 3 discrete cipher blocks (`slot_1`, `slot_2`, `slot_3`) using Asymmetric RSA-2048/4096 OAEP with SHA-256, isolating the private key in `EMAIL_RSA_PRIVATE_KEY` or the operating system's native secure keystore.
- ✅ **Tier 2 (Portable Fallback)**: For environments lacking cryptographic RSA tooling, partition the password of length $L$ into 3 balanced splits ($\lceil L/3 \rceil$, $\lceil (L-l_1)/2 \rceil$, remainder) and encode each split with Base64 twice (`Base64(Base64(part))`), persisting in `slot_a`, `slot_b`, `slot_c`.
- ✅ Reassemble and decode passwords strictly in ephemeral volatile memory at the instant of `AUTH PLAIN` or `AUTH LOGIN` socket transmission.

**Why (RCA-84):** Email subsystems require bidirectional recovery of credentials to authenticate against third-party mail providers (Gmail, Office 365, SendGrid). Plaintext storage in config files risks severe credential leakage through accidental git commits, log exports, or file inspections. Segmenting credentials across 3 distinct slots with RSA or dual-pass Base64 prevents trivial discovery while enabling automated, sovereign agent execution.

---

---

## Hardcoded Static Help & Suggestion Print Statements — TOTAL BAN (RCA-86)

🔴 **NEVER hardcode multi-line CLI usage menus, subcommand lists, or suggestion blocks using consecutive `fmt.Println` or `fmt.Printf` statements with inline ANSI color escape sequences.**

Forbidden:
- ❌ Writing chains of 5-15 `fmt.Println` statements for command help, usage syntax, or examples inside Go CLI files.
- ❌ Inlining repetitive ANSI color constants (`constants.ColorCyan`, `constants.ColorReset`) across multiple print lines.
- ❌ Creating monolithic print helper functions that exceed the 15-line function limit just to format static text.

Allowed work:
- ✅ **Template Replacer Engine (`cli/clitemplate`)**: Define command usage and examples as templates registered in `cli/clitemplate/embedded.go` with strongly typed `TemplateKeyType` enums, invoking `clitemplate.GetDefaultEngine().RenderStdout(TemplateKey, data)`.
- ✅ **CLI Suggestions Engine (`cli/clisuggest`)**: Model command recommendations using `clisuggest.NewSuggest()`, organizing them into `CliSuggestions` collections with parameter/flag expansion, search, and styled bullet list rendering (`RenderList()`).
- ✅ Keep leaf command render functions $\le 8$ lines max, returning `error` directly upon execution failure.

**Why (RCA-86):** Hardcoding static print lines causes severe code bloat, inflates function lengths beyond coding guidelines, duplicates ANSI escape sequences, prevents user customization via external template files, and eliminates the ability to search, filter, or validate CLI suggestions programmatically.

---

---

## Assuming Pre-Installed 7-Zip & URL-Encoding Installer One-Liners — TOTAL BAN (RCA-87)

🔴 **NEVER assume 7-Zip is pre-installed on client machines, and NEVER emit PowerShell installation one-liners containing `%2F` percent-encoding.**

Forbidden:
- ❌ Throwing fatal errors or halting script execution in `install.ps1` or `install.sh` when 7-Zip (`7z.exe`, `7za`) is not found on PATH.
- ❌ Emitting PowerShell installation commands with URL-encoded paths like `rup-gitlab%2Fdeploy-gitmap`, where `%` triggers PowerShell alias parsing (`ForEach-Object`) and escaping confusion.
- ❌ Hardcoding distribution candidate endpoints in Go source code without supporting external JSON configuration (`update-config.json`).

Allowed work:
- ✅ **4-Tier 7-Zip Auto-Provisioning**: In `install.ps1`, automatically detect standard directories, then attempt `choco install 7zip -y`, then `winget install --id 7zip.7zip --silent`, and fall back to downloading standalone portable `7za.exe` so extraction succeeds 100% autonomously. In `install.sh`, auto-install `p7zip-full` via the system package manager.
- ✅ **Clean Direct Raw URLs**: Strictly provide clean, percent-free URLs in user documentation: `irm https://gitlab.com/{user}/{repo}/-/raw/main/install.ps1 | iex`.
- ✅ **Dynamic Multi-Repository Updates**: Read candidate endpoints from `data/update-config.json` with user overrides in `~/.gitmap/update-config.json`.

**Why (RCA-87):** Clean developer machines and minimal CI/CD containers lack 7-Zip by default. Throwing an unhandled exception breaks automated one-liner bootstrapping. Furthermore, percent-encoded URLs in terminal commands degrade developer ergonomics and cause shell escaping failures. Dynamic update configs ensure fleet-wide distribution resilience without code recompilation.


---
