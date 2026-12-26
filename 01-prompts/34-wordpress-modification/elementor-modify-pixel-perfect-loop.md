# Universal Elementor Fine-Tune & Pixel-Perfect Screen Comparison Engine — Master Standalone Execution Prompt

Official Authoritative References & Technical Documentation:

• Universal Common Foundation Master Prompt Gist:
  https://gist.githubusercontent.com/karim-california/9fe8c6fb25ab0e409a22e9c2624915da/raw/00-universal-common-foundation-prompt.md
• Python Any Task Prerequisite Gist:
  https://gist.githubusercontent.com/karim-california/fd0953a5f2bfbbc91ae6e3666c5f7c37/raw/b573e3d2cd164d74350bee9c77ccc3b608250333/python-any-task-prompt.md
• WordPress Modernizing Master Prompt Gist:
  https://gist.githubusercontent.com/karim-california/11900295ef222d921bd646923fbcff3d/raw/957bb2b806d2bb6dae45f5d8f17c5fdefbe5aa55/universal-wp-modernizing-master-prompt.md
• Elementor Developer Documentation: https://developers.elementor.com/docs/
• Elementor Flexbox Containers Developer Reference: https://developers.elementor.com/docs/containers/
• WordPress REST API Handbook: https://developer.wordpress.org/rest-api/
• Pillow (PIL Fork) Headless Image Verification: https://pillow.readthedocs.io/
• Playwright Python Documentation: https://playwright.dev/python/docs/intro
• Companion Python Reference Scripts Gist (gist-only reference — the repo directory does not exist, so do not create it):
  https://gist.githubusercontent.com/karim-california/6a055a4516da1232a2b1ba1e92845cb9/raw/elementor-loop-python-scripts.md

Prompt Version: 1.3.0 (Master Autonomous Standalone Edition — 100% Sovereign Portability) Target Audience: Autonomous AI Agents (Antigravity, Cursor, Claude, ChatGPT, Muse), Full-Stack WordPress Engineers, QA Automation Leads
Task Slug: run-iterations-and-compare-screens / universal-elementor-finetune-pixel-perfect-loop
Portability Contract: Anyone can copy-paste this prompt in full into an isolated AI environment, remote IDE, GitHub Gist, or GitLab Snippet, and the agent will execute the hundreds-of-iterations-until-100% pixel-perfect fine-tuning loop blindly and safely without requiring any prior codebase files.

v1.1.0 Changelog (2026-11-25): side-by-side comparison on ALL screens every iteration; PUBLIC invariant for every modified/created page; pre-flight backup is now a PUBLIC "-old" clone (slug + "-old", title "<Title> - Old Backup") with the ORIGINAL modified in place and its slug never changed; CSV tracking in 05-elementor-fix/elementor-comparison.csv; per-page-per-screen checking folder 05-elementor-fix/<page-slug>/<screen>/; HTML summary viewer comparison-viewer.html with per-row issue field, status selector, and copy button; homepage-first default with iteration until 100% (diff 0%). The v1.0.0 draft-backup rule ("<Title> - Backup [Timestamp]", status draft) is SUPERSEDED — do not create draft backups.

v1.1.1 Changelog (2026-11-25): base-truth investigation before any fix — read the base element's computed styles, resolve the winning rule, identify the actual font and technique, and replicate it; four-layer deep diff (pixels, live CSS, HTML, JavaScript behaviour) as the loop requirement with the one-command Python automation as canonical tooling; screenshot-capture gate before the loop starts. Additions only — no v1.1.0 section rewritten, reordered, or deleted.

v1.2.0 Changelog (2026-11-26): unifies the repo v1.1.1 engine with the gist v3.2.0 guide (Universal Elementor Fine-Tune & Pixel-Perfect Screen Comparison Guide). Four guide rules are SUPERSEDED by the decided rules and MUST NOT be used: draft `<slug>-old` clones (the `-old` clone is PUBLIC, `status` `publish`); zero `!important` (use `!important` as little as possible, preferring body-class scoping); Application Passwords (authentication is session login with the RSA vault); and `data/config.db` (the credential store is `credentials.db`, RSA-encrypted). The engine's own 2-times-Base64 vault is likewise SUPERSEDED by the RSA `credentials.db` vault with session login (see §1 Directive 1, §4.2, §4.6, §5, and §6; the §3 verbatim block keeps its original wording and is superseded by the v1.2.0 addendum in §3). New in v1.2.0: §1B Master Pre-Flight Checklist, §1A.11 Elementor-modifiable architecture, §1A.12 menu-first diagnostic, §1A.13 CSS source allocation and color token grouping, §1A.14 per-visit discrepancy plan, §1A.15 conversation ledger, §3A end-to-end workflow narrative, §4.15 DOM section inspector, §4.16 Elementor AST modifier with `validate_elementor_ast()`, and a rebalanced §5 rubric (still 100 points). Screen ids are kebab-case in all four files (Ambiguity 17 resolved); §4.1, §4.6, and §4.7 use the flat forms in all four files. The guide's enterprise pipeline standard (`ITransformStep`, `@register_transform`, `pipeline.json`, `EnumStrBase`, `Result[T]`/`AppError`, `ScopedCssBuilder`, `elementor_schema.py`) is NOT adopted in v1.2.0, and the multi-site profile registry is deferred.

v1.3.0 Changelog (2026-12-04): Mandates **Playwright (`sync_playwright`, NEVER Selenium/WebDriver)** across all capture, computed-style, pseudo-element (`::before`/`::after`), timed animation (`>=10s @ 250ms` opacity + overlay layer sampling), cursor hover (`--mx`/`--my`), and scroll-hydration probes. Adds §4.12A (`playwright_inspector.py`), upgrades §4.14 (`capture_gate.py` with Playwright stealth + `.e-lazyloaded` scroll wait), and codifies **§4.17 Field-Tested Awansoft RCAs, Decision Rules & Winning Examples** distilled from 51+ live verified pages (99%–99.4%+ parity): Two-Phase In-Browser Class Prototyping, `.e-con::before` 1px border trap, `RCA-17` H2 inner-span blind spot (`<em>` beating global `span !important`), `RCA-18` lazy-load kill-switch (`nth-of-type(n+3):not(.e-lazyloaded)`), `RCA-19` `css_classes` vs `_css_classes`, `RCA-20` `:has(> em)` wrapper overhang, `RCA-1` timed opacity layers vs static `backgroundColor`, Code Snippets v3 REST write (`POST /wp-json/code-snippets/v1/snippets/<id>`) + Atomic Dual-Purge, and `RCA-69-01/02` inner-edge / base-stale guardrails.

> **Ownership & Authorization Scope:** All workflows in this prompt apply strictly to **our own websites** (our reference/base WordPress site and our Elementor target site, owned and administered directly by our team for our own/client project). Confirm first-party ownership before the first edit on each page. The base website is read-only; only the target website is ever modified.

```text
================================================================================
           AUTONOMOUS EXECUTION BUDGET & SWARM TOPOLOGY (V6/V7 RULES)
================================================================================
N = 400 (Total self-loop steps budget — default: 400)
A = 3   (MANDATORY number of spawned autonomous subagents running concurrently, default: 3)
H = 2   (Operational hands per agent: dual-task batch capacity & parallel tool dispatch, default: 2)
C = 30  (Tool calls per worker before it must report, default: 30)

PHASE_1_BUDGET = 100     (Steps 1 .. 100: Learn Prerequisites, Viewports, RSA Credential Vault (credentials.db), & FS Snapshots — Phase 1: Dual-Site Setup, Verified API Access, screens.json & Backups)
PHASE_2_BUDGET = 150     (Steps 101 .. 250: Multi-Screen Capture, Headless Visual Diffing, CSS Persistence & AST Tuning — Phase 2: Header Navigation Menu & Desktop Home Parity, CSS Allocation & AST Fixes)
PHASE_3_BUDGET = 150     (Steps 251 .. 400: Iterative Hundreds-Until-100% Loop, Screenshot Auto-Pruning, Git Hygiene, & Revert Verification — Phase 3: Multi-Viewport Comparison (100–300 Iterations), HTML Report & Memory RCA)
================================================================================
```

---

## 🎯 1. Mission Objectives & Non-Negotiable Directives

When an autonomous AI agent is given this prompt to fine-tune, audit, and achieve pixel-perfect parity for **ANY** Elementor page:

0. **Mandatory Dual-Prerequisite Invariant (NON-NEGOTIABLE GATE):**
   - The AI **MUST CONFIRM** that it has learned and internalized:
     1. Python Prompt (50 Steps):
        https://gist.githubusercontent.com/karim-california/fd0953a5f2bfbbc91ae6e3666c5f7c37/raw/b573e3d2cd164d74350bee9c77ccc3b608250333/python-any-task-prompt.md
     2. WordPress Actions Prompt (50 Steps):
        https://gist.githubusercontent.com/karim-california/11900295ef222d921bd646923fbcff3d/raw/957bb2b806d2bb6dae45f5d8f17c5fdefbe5aa55/universal-wp-modernizing-master-prompt.md
   - If not already loaded, the agent must spend the first 50 steps studying these prompts and creating internal memory before modifying code.

1. **Target URLs & RSA Credential Vault in SQLite (`credentials.db`):**
   - The AI **MUST ASK** the operator for dual-site parameters using the exact two-tier format before touching code (see §6 for the full contract):
     ```text
     Format for asking to the user

     (base website, readonly)
     url:

     user:

     password:


     (elementor website, target and modify)
     url:

     user:

     password:
     ```
   - **Base Website (Read-Only):** The benchmark reference for visual truth and DOM asset extraction. Zero write/mutation operations permitted. The base client is read-only guarded (`ReadOnlySiteClient(is_read_only=True)`): only `GET` calls and Playwright screenshots run against it, never `POST`, `PUT`, or `DELETE`.
   - **Elementor Website (Target & Modify):** The target WordPress/Elementor site undergoing fine-tuning. Mandatory PUBLIC "-old" clone backup before mutations (see Directive 6 and §1A.3): the clone is public, the ORIGINAL is modified in place, and its slug NEVER changes.
   - **Session Login (NOT Application Passwords):** Authentication is session login with the operator's WordPress user password: log in via `/wp-login.php`, keep the cookie session, and call REST with the `X-WP-Nonce`. Application Passwords are NOT used: an Application Password cannot log in via the interactive `/wp-login.php` web form, and a user password gets `401 rest_not_logged_in` on REST HTTP Basic Auth — session login is the verified working method. Never circumvent a WAF or anti-bot gate: if a firewall or verification challenge blocks scripted access, pause cleanly and ask the site owner to configure session access or an IP allowlist entry.
   - **RSA-Encrypted Credential Vault (`credentials.db`):**
     - Passwords provided by the user **MUST BE SAVED** into a local SQLite database at `credentials.db` under the table `Credentials`.
     - Each password **MUST BE ENCRYPTED** with 2048-bit RSA-OAEP (SHA-256) using the vault in §4.2; the RSA keypair lives outside the repo and the ciphertext is stored as a BLOB. Plaintext passwords and Base64 "encoding" are NEVER a credential store.
     - Before creating the vault, the AI MUST run `assert_gitignore_protects_secrets()` (§4.2): the vault is created ONLY when `.gitignore` already ignores the vault file and key material.
     - **Automatic Reuse Across Loops & Future Tasks:** Once the first connection or iteration is successful, credentials are persisted into `credentials.db`. On subsequent loops, rerun iterations, or future pages on the same sites, the AI loads credentials directly from `credentials.db` without repeatedly prompting the user.

2. **Local Filesystem CSS Persistence (`css/` directory):**
   - The AI **MUST PERSIST ALL CSS** directly to the local filesystem in the `css/` directory:
     - `css/base-site.css`: Complete captured/extracted CSS from the benchmark base website.
     - `css/target-current.css`: Current active CSS stylesheets and inline styles from the target Elementor site.
     - `css/target-modified.css`: Generated / tuned CSS containing Flexbox rules, typography, gap, and padding overrides.
     - `css/elementor-custom.css`: Injected custom CSS targeted to `selector` or container classes.
   - Filesystem CSS enables instant offline diffing, auditing, and inspection without querying remote endpoints repeatedly.

3. **Local Filesystem Page Snapshots (`before/` and `after/` folder hierarchy):**
   - Before modifying any WordPress post or single page, the AI **MUST CREATE** a complete filesystem snapshot under:
     ```text
     backups/<site_slug>/<page_slug>-<page_id>/
     ├── before/
     │   ├── post.json          # Complete REST API post payload (title, content, slug, status, template)
     │   ├── elementor_data.json# Raw parsed _elementor_data AST structure
     │   ├── postmeta.json      # Complete postmeta key-value map
     │   ├── raw_rendered.html  # Live DOM HTML snapshot before modification
     │   └── style.css          # Extracted page stylesheet before modification
     └── after/
         ├── post.json          # Updated REST payload after modification
         ├── elementor_data.json# Mutated _elementor_data AST structure
         ├── postmeta.json      # Mutated postmeta
         ├── raw_rendered.html  # Post-render DOM HTML snapshot
         └── style.css          # Injected/tuned page stylesheet
     ```
   - **Instant Filesystem Revert:** If any modification breaks or visual discrepancy exceeds tolerance, the AI uses `scripts/revert_page.py` to restore `before/post.json`, `before/elementor_data.json`, and `before/postmeta.json` back to WordPress via REST API in seconds.
   - The filesystem snapshots are a SECONDARY safety net only; the PUBLIC "-old" clone (Directive 6, §1A.3) is the AUTHORITATIVE backup.

4. **Screen Sizes JSON Specification (`screens.json`):**
   - The very first technical step is identifying all required viewport dimensions and saving them into `screens.json`.
   - Must cover exactly the 9 viewports in §4.1, with kebab-case ids:
     - Desktop 4K (`desktop-4k`, `3840x2160`)
     - Desktop Full HD (`desktop-fhd`, `1920x1080`)
     - Desktop Laptop (`desktop-laptop`, `1440x900`)
     - Tablet Landscape (`tablet-landscape`, `1024x768`)
     - Tablet Portrait (`tablet-portrait`, `768x1024`)
     - Mobile Landscape (`mobile-landscape`, `844x390`)
     - Mobile Landing Tab (`mobile-landing-tab`, `428x926`)
     - Mobile Landing Standard (`mobile-landing-standard`, `390x844`)
     - Mobile Small (`mobile-small`, `320x568`)

5. **Hundreds of Iterations Until 100% Continuous Feedback Loop:**
   - Run HUNDREDS of granular iterations per page (100–300 minimum; continue past 300 as needed) until the visual gap reaches 0% (diff 0%, pixel-perfect accuracy) on EVERY screen. NEVER stop below 100% and NEVER declare a page done without a passing side-by-side comparison on ALL screens. If the iteration cap is reached below 100%, restart the loop — the cap is a safety limit, never a finish line.
   - In each iteration:
     1. Capture screenshots of the original site across all configured screen viewports.
     2. Capture screenshots of the current site across all configured screen viewports.
     3. Compare screenshots pixel-by-pixel, compute mismatch percentage, and generate visual difference heatmaps.
     4. Diagnose discrepancies to identify exact CSS properties, padding, margin, flex direction, container alignment, typography measure, or Elementor widget settings.
     5. Explain root cause of the visual gap to internal reasoning.
     6. Apply targeted code/AST fix via Python REST scripts.
     7. Save updated CSS to `css/`, update the CSV row and the checking-folder after-screenshot for that page and screen (see §1A.4–§1A.5), and verify in browser, repeating until 100% accurate.

6. **Pre-Flight PUBLIC "-Old" Clone Backup Invariant (SUPERSEDES the v1.0.0 draft backup):**
   - BEFORE modifying any page/post, the AI **MUST CLONE** it via the REST API as the authoritative backup — NEVER a draft backup. The v1.0.0 rule (draft copy `<Title> - Backup [Timestamp]` recorded in `backups.json`) is SUPERSEDED and MUST NOT be used.
   - Clone rules (full contract in §1A.3): slug = original slug + `-old`; title = `<Title> - Old Backup`; `status` = `publish` (the clone is PUBLIC and Elementor-visible, exactly like the original); the clone copies the original content and `_elementor_data` verbatim. Record the clone ID, URL, and slug in `elementor-comparison.csv` (`backup_slug` column) and in `backups.json`.
   - If a `<slug>-old` clone already exists, keep it untouched — it already holds the pre-modification original — and reuse/record its ID. NEVER create a second clone and NEVER overwrite the existing `-old` clone.
   - Then modify the ORIGINAL in place via the REST API: its slug NEVER changes. Keep the original PUBLIC (`status` = `publish`) at all times.
   - The filesystem `before/` / `after/` snapshots (Directive 3) remain as a SECONDARY safety net only; the `-old` clone is the authoritative backup.

7. **Screenshot Rotation & Zero Git Bloat (MANDATORY GITIGNORE):**
   - Screenshots **MUST NEVER** be committed to Git.
   - All captured image assets live in `screenshots/` which MUST be added to `.gitignore`.
   - `credentials.db` MUST ALSO be added to `.gitignore`.
   - When proceeding to iteration $K+1$, the script **MUST PURGE** previous TRANSIENT screenshots from iteration $K$ in `screenshots/` only, to prevent local disk exhaustion. It MUST NEVER purge `05-elementor-fix/` — the checking-folder images (`base.png`, `elementor-before.png`, `elementor-after.png`) are the permanent per-page-per-screen record (see §1A.5). The existing `*.png` `.gitignore` rule already covers checking-folder PNGs.

8. **AI Memory & Struggle Point Reflection Protocol:**
   - At the conclusion of the task, the AI must record a structured retrospective in `.ai-memory/rca/resolved/` or `.ai-memory/learned/`:
     - Where the AI struggled most (e.g. stubborn padding inheritance, sticky header offset, flex wrap bugs).
     - Exact root causes identified across the iterations.
     - Concrete remediation steps taken to achieve 100% pixel-perfect fidelity.

9. **Final Atomic Commit & Push Standard:**
   - Once 100% accuracy is achieved, commit all scripts, configurations, and conversation logs using structured semantic commit messages (`git commit -m "Feature: ELEMENTOR - pixel perfect fine tuning loop completion"`).
   - Upstream push is mandatory: No Push = Not Done.

10. **Base-Truth Investigation Before Any Fix (NON-NEGOTIABLE):**
   - For EVERY visual difference, BEFORE choosing a fix, the AI MUST read the base element's COMPUTED styles — the font the browser actually renders, font-weight, font-size, line-height, display, background-clip, and color — NOT the declared font stack, NOT the Elementor widget setting, and NOT a screenshot guess.
   - The AI MUST resolve which CSS rule actually wins on the base site (specificity + `!important`), including global style blocks that override widget settings, and MUST identify the actual font file that loads (`@font-face`).
   - The AI MUST replicate the base site's EXACT technique. If base renders gradient text with `display: inline` so descenders do not clip, use `display: inline` — never `display: inline-block` with a `line-height` that clips. If base beats a widget setting with a global `!important` rule, the fix MUST beat it the same way — same or stronger specificity — never a weaker widget setting.
   - A fix counts ONLY when the Elementor element's computed styles MATCH the base element's computed styles. A screenshot that merely looks close does NOT count.
   - EVERY fix carries ONE RCA line: the winning rule on base vs the losing rule on Elementor (see §1A.8).
   - **`!important` as little as possible:** Prefer body-class scoping to beat Elementor widget/kit defaults — `body.page-id-<ID> .selector`, `body.home .selector`, `body.page-template-elementor_header_footer .selector`, `body.page-<slug> .selector`. Emit `!important` ONLY where the base site's own winning rule forces it (see §1A.13); never as a first resort.

## 🎯 1A. v1.1.0 Non-Negotiable Enhancements — Side-by-Side, Public, -Old Clone, CSV, Checking Folder, Viewer, Homepage Default

The directives in this section are NON-NEGOTIABLE and apply on top of §1. Where they conflict with v1.0.0 text elsewhere in this prompt (notably the draft backup), THIS section wins.

### 1A.0 Elementor Fix Folder Parameter

- The per-project working folder is `<elementor-fix-folder>`, a parameter that DEFAULTS to `05-elementor-fix` at the project root. The Awansoft instance of this folder is `05-elementor-fix` at the Awansoft repo root.
- All tracking and checking artifacts in this section live under `<elementor-fix-folder>` unless a path says otherwise. NEVER use any other folder name.
- The CSV lives at `<elementor-fix-folder>/elementor-comparison.csv`; the viewer lives at `<elementor-fix-folder>/comparison-viewer.html`; checking folders live at `<elementor-fix-folder>/<page-slug>/<screen>/`.

### 1A.1 Side-by-Side Comparison for ALL Screens (NON-NEGOTIABLE)

- EVERY iteration compares the base website and the Elementor version SIDE BY SIDE for ALL screens in `screens.json` — Desktop (4K, Full HD, Laptop), Tablet Landscape, Tablet Portrait / Vertical, Mobile Landscape, Mobile Landing / Tab (Large / Phablet, Standard), and Mobile Small.
- Comparison is PER SCREEN, PER PAGE, EVERY ITERATION. A single-screen check, a single-page check, or a desktop-only check is NEVER sufficient and MUST NEVER be reported as a pass.
- For each page and each screen, capture the base screenshot and the Elementor screenshot at the same viewport, compute the pixel diff, and record the result in the CSV (see §1A.4) before moving on.
- A page is done ONLY when diff is 0% on EVERY screen. A passing desktop result never excuses a failing mobile or tablet result.
- A diff of 0.5% (or 98% desktop parity) is a NON-TERMINAL intermediate milestone only. Quick Match advance-at-99.5% does NOT exist in this prompt: a page advances only at diff 0% on every screen.

### 1A.2 PUBLIC Invariant (NON-NEGOTIABLE)

- EVERY page/post this prompt modifies or creates MUST be PUBLIC in Elementor: `status` = `publish` and visible in Elementor (rendered, not hidden by template, visibility, or condition).
- NEVER leave a draft, hidden, pending, or private result. After EVERY create or update, GET the page/post and VERIFY `status` is `publish`; if it is not, fix it immediately and re-verify.
- This applies to the ORIGINAL page/post AND to every `-old` clone (see §1A.3).

### 1A.3 PUBLIC "-Old" Clone Backup — Modify the ORIGINAL In Place (NON-NEGOTIABLE)

- BEFORE modifying any page/post, clone it via the REST API as the authoritative backup. The v1.0.0 draft backup (`<Title> - Backup [Timestamp]`, `status` `draft`, recorded in `backups.json`) is SUPERSEDED — NEVER create a draft backup.
- Clone rules:
  - `slug` = original slug + `-old` (for example, original `about-us` → clone `about-us-old`).
  - `title` = `<Title> - Old Backup` (for example, `About Us - Old Backup`).
  - `status` = `publish` — the clone is PUBLIC and Elementor-visible.
  - `content` and `meta` (including `_elementor_data`) are copied verbatim from the original.
  - Works for pages (`/wp-json/wp/v2/pages`) and posts (`/wp-json/wp/v2/posts`); use the matching collection.
- Record the clone ID, URL, and slug in `elementor-comparison.csv` (`backup_slug` column) and in `backups.json` (see `scripts/backup_old_clone.py`).
- If a `<slug>-old` clone ALREADY EXISTS, keep it untouched — it already holds the pre-modification original — reuse it and record its ID. NEVER create a second clone and NEVER overwrite the existing `-old` clone.
- THEN modify the ORIGINAL in place via the REST API (PUT/PATCH the original ID only). The original slug NEVER changes. Keep the original PUBLIC at all times (see §1A.2).
- The filesystem `before/` / `after/` snapshots (Directive 3) remain as a SECONDARY safety net only. The `-old` clone is the AUTHORITATIVE backup: to revert, restore the original from the `-old` clone.
- Before posting `_elementor_data` to the REST API, run `validate_elementor_ast()` (§4.16) on the mutated AST. A failed AST check stops the run before any write.
- Revert order on error: (1) restore the original from the PUBLIC `-old` clone, then (2) restore `before/` filesystem snapshots via `scripts/revert_page.py`. There is no draft-backup tier to revert from — NEVER create one.

### 1A.4 CSV Tracking (NON-NEGOTIABLE)

- File: `<elementor-fix-folder>/elementor-comparison.csv` (default `05-elementor-fix/elementor-comparison.csv`).
- Exact header columns, in this order:
  ```text
  base_slug,elementor_slug,backup_slug,page_title,page_type,screen,base_url,elementor_url,base_screenshot,elementor_screenshot,after_screenshot,diff_score_pct,status,issue,notes
  ```
- Rule: ONE ROW PER PAGE PER SCREEN. Each row covers the base page, the before state, the after state, and the `-old` backup for that page on that screen:
  - `base_slug` / `elementor_slug`: the matching slugs on the base and Elementor sites (usually identical).
  - `backup_slug`: the `-old` clone slug (`<elementor_slug>-old`).
  - `page_title`, `page_type` (`page` or `post`).
  - `screen`: the `screens.json` viewport id for that row.
  - `base_url` / `elementor_url`: the full URLs compared on that screen.
  - `base_screenshot`: path to `base.png`; `elementor_screenshot`: path to `elementor-before.png`; `after_screenshot`: path to `elementor-after.png` (all relative to the checking folder, see §1A.5).
  - `diff_score_pct`: the pixel-diff percentage for that page on that screen (0 means pixel-perfect).
  - `status`: `pending`, `in-progress`, `pass`, `fail`, or `blocked` (`pass` ONLY at diff 0%).
  - `issue`: the current discrepancy in plain words (empty when passing).
  - `notes`: iteration number, root cause, and fix applied.
- Update the CSV EVERY iteration — never batch updates at the end, never leave a compared screen unrecorded. See `scripts/elementor_comparison_csv.py`.

### 1A.5 Page-by-Page Checking Folder (NON-NEGOTIABLE)

- Structure, under the elementor-fix folder (default `05-elementor-fix` at the project root):
  ```text
  05-elementor-fix/
  ├── elementor-comparison.csv
  ├── comparison-viewer.html
  └── <page-slug>/
      └── <screen>/
          ├── base.png              # Base site screenshot on this screen
          ├── elementor-before.png  # Elementor screenshot BEFORE modification
          └── elementor-after.png   # Elementor screenshot AFTER modification
  ```
- One `<screen>` folder per `screens.json` viewport id, for EVERY page. The three PNGs are the permanent record for that page on that screen — the screenshot-pruning rule (Directive 7) applies ONLY to transient `screenshots/` and MUST NEVER delete anything under `05-elementor-fix/`.
- After every modification, refresh `elementor-after.png` and the CSV row for that page and screen, then compare again.

### 1A.6 HTML Summary Viewer + Copy Button (NON-NEGOTIABLE)

- Copy the template at `01-prompts/34-wordpress-modification/03-elementor-comparison-viewer.html` into the project's elementor-fix folder as `comparison-viewer.html` (default `05-elementor-fix/comparison-viewer.html`) and fill it with the run's data from `elementor-comparison.csv`. Regenerate / refresh it whenever the CSV changes, so it always reflects the latest comparison.
- The operator opens it locally with `file://` and sees EVERY page's comparison (base vs Elementor, per screen, with diff scores and screenshots).
- Per row, the viewer provides: an issue text field (operator types the issue in plain words), a status selector, and a COPY BUTTON that copies exactly:
  ```text
  Base slug: <base_slug> | Elementor slug: <elementor_slug> | Screen: <screen> | Issue: <operator text>
  ```
- The viewer also provides a copy-all-reported-issues button that copies one such line per row with a non-empty issue, so the operator can paste a precise report back to the agent.
- The agent MUST read pasted reports by their slugs, screen, and issue text and act on them in the next iteration — never ask the operator to re-describe an issue the viewer already captured.

### 1A.7 Homepage Default + Iterate to 100% (NON-NEGOTIABLE)

- If NO specific slug is given for the base and Elementor sites, start with the HOMEPAGE first: compare it side by side on ALL screens, iterate it to 100% (diff 0% on every screen), and only then proceed page by page through the remaining pages (sitemap / navigation order).
- Run HUNDREDS of iterations per page until 100% accuracy (diff 0% on EVERY screen). The 100–300 range is a MINIMUM per page, not a finish line: continue past 300 as needed.
- ALWAYS compare after EVERY modification — modify via the Python script, then immediately re-capture and re-compare on ALL screens. If a comparison FAILS, modify via the Python script and compare again. NEVER stop at less than 100% and NEVER declare done without a passing comparison on every page and every screen.
- **Desktop & Menu First:** Unless the operator explicitly asks for another viewport first, fix the Desktop screens (`1920x1080` desktop-fhd and `1440x900` desktop-laptop) for the homepage and the header navigation menu before tablet/mobile screens or secondary pages. Desktop parity of 98% is a NON-TERMINAL intermediate milestone only — the final bar is still diff 0% on EVERY screen (see §1A.1).
- **In-Run Progress Telemetry (output only, never a scheduled job):** During an active run, print a brief 3-line status update (✅ Done, ⏳ In Progress, 🛑 Blocker / Ambiguity) every 5 minutes or every 5 iterations. This is in-run console output only — it is NEVER a cron job or any other scheduled job (the 5-minute progress cron was removed 2026-11-25).

### 1A.8 Base-Truth Investigation (NON-NEGOTIABLE)

- Before fixing any difference, read the base element's computed styles (font actually rendered, weight, size, line-height, display, background-clip, color) and resolve the winning rule on base, including global `!important` blocks and the actual `@font-face` file that loads.
- Replicate base's exact technique. Never fix from a screenshot guess or from the Elementor widget setting alone.
- A fix counts ONLY when the Elementor element's computed styles match base's. Record the RCA line for every fix — winning rule on base vs losing rule on Elementor — in the CSV `notes` column (see §1A.4) and in `.ai-memory/`.

### 1A.9 Four-Layer Deep Diff (NON-NEGOTIABLE)

- The loop's diff is FOUR layers, not just pixels, on every page on every screen, every iteration:
  - (a) Browser pixel measurements (screenshot diff, `diff_score_pct`).
  - (b) Live CSS with winning-rule resolution and dead selectors flagged (which rule wins on base, which rule wins on Elementor, which selectors match nothing).
  - (c) HTML structure (element, class, and attribute differences between the base and Elementor renders).
  - (d) JavaScript behaviour — compare base's JS against Elementor's JS for the SAME interaction (menu hover, wash animation, panel open/close): same triggers, same timing, same visual result.
- The ONE-COMMAND Python automation (screenshots any page at any width + real GIF comparison + deep CSS/HTML/JS diff) is the canonical tooling for this diff. It REPLACES manual browser checks. Build it once, reuse it for every page.
- Diff rows from ALL FOUR layers go into the CSV `issue` / `notes` columns with their root cause, so every layer's finding is checkable together (see §1A.4).

### 1A.10 Screenshot-Capture Gate (NON-NEGOTIABLE)

- BEFORE the loop starts, the agent MUST prove screenshot capture works with a REAL screenshot from the target site — never a placeholder, never a stale image, never an assumed capture.
- If the local browser cannot reach the internet (proxy / tunnel failure — the known Playwright/Chrome `ERR_TUNNEL_CONNECTION_FAILED` case), the agent MUST fix the capture path FIRST: pass the proxy through to the browser, or use the cloud browser, or serve a local copy over HTTP and screenshot that. NEVER iterate blind on missing or stale screenshots.
- This gate sits alongside the credential gate (Directive 0 / §1 Directive 1): no capture proof, no loop.

### 1A.11 Elementor-Modifiable Architecture (NON-NEGOTIABLE)

- Every visual fix MUST remain 100% editable inside Elementor's visual editor:
  - Layout/Spacing -> Elementor Flexbox Container controls (`flex_direction`, `flex_justify_content`, `flex_align_items`, `flex_gap`, `padding`, `margin`, `width`, `custom_width`, `_tablet` / `_mobile` responsive variants).
  - Typography/Colors -> Elementor widget style settings (`typography_typography`, `typography_font_size`, `typography_line_height`, `typography_text_transform`, `title_color`).
  - Scoped Styling -> Elementor container/widget `custom_css` or body-class stylesheet in `css/`.
- Apply every change through local Python REST/AST scripts (`_elementor_data` containers, widget controls, scoped CSS) so the team can edit everything inside the Elementor visual UI — zero manual editor clicks and zero media transfers.

### 1A.12 Menu-First & Mega-Menu Diagnostic (NON-NEGOTIABLE)

- Verify and fix the header navigation menu to parity BEFORE body sections:
  1. Panel geometry: full-bleed / `1150px` panel centering relative to viewport vs boxed header container offset; zero horizontal scrollbar.
  2. Navigation typography & line wrapping: menu item `font-size` and column padding prevent unintended 2–3 line text wraps inside mega-menu panels; chevrons align cleanly; active/hover states match base.
  3. Mobile drawer trigger, accordion spacing, close button hit-target (`>= 44x44px`), and sticky header scroll offsets across all viewports in `screens.json`.
  4. Trace origin across WordPress Core Menus (`wp_nav_menu`), Elementor Theme Builder Header (`elementor_library`), and widget settings.
- Menu-first verification is the first technical step: audit and fix the navigation menu (header width, centering, link wrapping, hover bars, mega-menu panels, chevrons, mobile drawer, sticky offset) across viewports before editing page body content.

### 1A.13 CSS Source Allocation & Color Token Grouping (NON-NEGOTIABLE)

- Before writing overrides for missing borders, underlines, dividers, or global uppercase button rules, trace where the style originates:
  1. Theme Builder (`elementor_library`) Header/Footer/Single templates,
  2. Global Kit (`elementor_active_kit`) site-wide tokens (`--e-global-color-*`) and default button rules, or
  3. Section Containers / Widgets inside `_elementor_data`.
- Group custom rules by semantic color tokens (`/* === Color Token Group: brand-primary === */`) rather than scattering isolated one-off overrides.
- Prefer body-class scoping (§1 Directive 10) over `!important`; `!important` is used as little as possible and only where base's winning rule forces it.

### 1A.14 Per-Visit Discrepancy & Remediation Plan (NON-NEGOTIABLE)

- Each time a page is inspected and compared against base, write all visual gaps and the exact planned Python AST/CSS fixes into `<elementor-fix-folder>/<page-slug>/discrepancies.md` BEFORE mutating:
  1. Viewport dimensions and pixel delta summary (Desktop `1920x1080`, Laptop `1440x900`, Tablet `768x1024`, Mobile `390x844`).
  2. Header/menu alignment vs container anchoring, text wrapping, typography scale, border/line colors, and button text-transform rules.
  3. Exact Python target file/patch (`apply_ast_patch_safely` key updates or `page_css_manager` body-class rule) so subsequent passes apply fixes rapidly.
- Record the same findings in the CSV `issue` / `notes` columns for that page and screen (§1A.4).

### 1A.15 Conversation Ledger (NON-NEGOTIABLE)

- Save work logs and conversation traces in the task folder's `conversations/` directory, naming files sequentially with descriptive names (for example `01-home-desktop.md`, `02-header-menu.md`). Do NOT use the `XX-<slug>-<window>.md` naming scheme.
- Maintain `conversations/README.md` with a pre-edit knowledge checklist and a cumulative ledger table recording every file read, with columns `File Path`, `Type`, `Lines Read`, `Timestamp UTC`, `Architectural Insight`.
- At the end of a run, record solved root causes in `.ai-memory/rca/resolved/` (see §1 Directive 8) and commit scripts, `css/`, the CSV, the viewer, and `conversations/` (see §1 Directive 9).

---

## 🎯 1B. Master Pre-Flight Checklist

Review every item below before the first edit on each page, and re-verify before advancing to the next page. First-party ownership is confirmed once in the preamble above and is not repeated here.

- [ ] **Read-only Base lock enabled:** Verify `ReadOnlySiteClient(is_read_only=True)` guards the base reference website so only `GET` calls and Playwright screenshots run against it (zero write verbs allowed).
- [ ] **Desktop screens fixed first:** Unless the operator explicitly asks for another viewport first, fix the Desktop screens (`1920x1080` desktop-fhd and `1440x900` desktop-laptop) for the homepage and the header navigation menu first, before tablet/mobile screens or secondary pages (§1A.7).
- [ ] **Menu-first verification:** Audit and fix the navigation menu (header width, centering, link wrapping, hover bars, mega-menu panels, chevrons, mobile drawer, sticky offset) across viewports before editing page body content (§1A.12).
- [ ] **Conversation `README.md` ledger:** Maintain `conversations/README.md` with a pre-edit knowledge checklist and a cumulative table of every file read (`File Path`, `Type`, `Lines Read`, `Timestamp UTC`, `Architectural Insight`). Conversation files use sequential descriptive names (§1A.15).
- [ ] **5-minute emoji telemetry (in-run output only):** Output concise 3-line progress bullets with emojis (`✅ Done`, `⏳ In Progress`, `🛑 Blocker / Ambiguity`) every 5 minutes or every 5 iterations during active runs. This is in-run console output only — never a cron job or scheduled job (§1A.7).
- [ ] **Overnight morning-review protocol:** When running an overnight or unattended run, continue through the comparison queue without repetitive mid-loop pauses unless an auth or firewall error stops execution; record non-blocking visual choices in `.ai-memory/ambiguity/new/`, apply Option 1 (the safest Elementor/CSS default), and summarize morning review options (§3A step 5).
- [ ] **Clone before modifying (`<slug>-old`, PUBLIC):** Clone the target page/post to `<slug>-old` (title `<Title> - Old Backup`, `status` `publish`) BEFORE mutating; if `<slug>-old` already exists, keep it untouched and reuse/record its ID. Record the clone ID and slug in `elementor-comparison.csv` and `backups.json` (§1A.3).
- [ ] **Modify canonical page in place:** Edit the original canonical page ID with its original slug unchanged; keep the PUBLIC `-old` clone untouched (§1A.3).
- [ ] **Working page stays public:** Assert `status == "publish"` via a fresh `GET` after every mutation on the working page (repairing via `POST` if needed); create any new public pages directly with `status: "publish"` (§1A.2).
- [ ] **Two-tier backups & AST check:** Save local filesystem `before/` and `after/` snapshots (`backups/<site>/<slug>-<id>/`) and run `validate_elementor_ast()` before posting `_elementor_data` (§4.16). NEVER create a timestamped draft backup — there is no draft-backup tier.
- [ ] **Side-by-side comparison across all screens:** Generate and compare base vs Elementor screenshots side by side for every viewport in `screens.json` across 100–300 iterations until visual diff is 0% on every screen. 0.5% is a non-terminal intermediate milestone only; Quick Match advance-at-99.5% does not exist (§1A.1).
- [ ] **Per-visit discrepancy plan:** Document visual differences and the exact planned Python AST/CSS fixes in `<elementor-fix-folder>/<page-slug>/discrepancies.md` BEFORE applying edits (§1A.14).
- [ ] **CSS source allocation & color token grouping:** Trace missing lines, borders, button case rules, or accents to Theme Builder templates (`elementor_library`), Global Kit (`elementor_active_kit`), or section containers; group CSS rules by color tokens cleanly (§1A.13).
- [ ] **Minimal `!important` & body-class specificity:** Use `!important` as little as possible; elevate specificity cleanly with WordPress body classes (`body.page-id-<ID>`, `body.home`, `body.page-template-elementor_header_footer`, `body.page-<slug>`) (§1 Directive 10).
- [ ] **Elementor-editable Python-only edits:** Apply every change strictly through local Python REST/AST scripts (`_elementor_data` containers, widget controls, scoped CSS) so the team can edit everything inside the Elementor visual UI — zero manual editor clicks and zero media transfers (§1A.11).
- [ ] **Single-page default:** Focus on ONE page (homepage first when no slug is given) and report back unless the operator requests `loop all` (for example "yes please loop") (§1A.7, §3A step 5).
- [ ] **Tracking CSV, checking folder & HTML report:** Append every clone and (page, viewport, iteration) row to `<elementor-fix-folder>/elementor-comparison.csv` (exactly 15 columns); keep `base.png`, `elementor-before.png`, and `elementor-after.png` in `<elementor-fix-folder>/<page-slug>/<screen>/`; regenerate `comparison-viewer.html` after each pass, with a working Copy Issue Report button (§1A.4–§1A.6).
- [ ] **Encrypted local credentials & `.gitignore` check:** Verify `.gitignore` ignores `credentials.db`, `.keys/`, `data/`, `.env`, `*.pem`, `*.key`, and `screenshots/` (via `assert_gitignore_protects_secrets()`) before saving any local encrypted profile in `credentials.db` (§4.2).
- [ ] **Memory RCA & Git completion:** Document struggle points and solved root causes in `.ai-memory/rca/resolved/`, then commit scripts, `css/`, the CSV, the viewer, and `conversations/` cleanly (§1 Directives 8–9).


---

## 📋 2. Turn 1 Understood Showcase Protocol

Before executing any network requests or modifying code, the AI must output the Turn 1 Showcase table:

| Dimension | Standard Specification | Target Verification |
| :--- | :--- | :--- |
| **Prerequisite Gate** | Python Prompt + WP Actions Prompt | Confirmed studied & internalized (50 steps memory creation) |
| **Ownership & Authorization** | First-party / our own websites | Both websites owned/administered directly by our team; base read-only, target modified only with direct admin authorization |
| **Direct References** | Unwrapped Authoritative Gist URLs | Bare URLs confirmed without markdown wrapping |
| **Original URL** | Reference Website Page URL (Read-Only) | Ingested from operator prompt / input; strictly GET only |
| **Target URL** | Current Elementor Page URL / Slug | Ingested from operator prompt / input; target for mutations |
| **Credential Vault** | RSA-encrypted `credentials.db` (SQLite) | Stored RSA-OAEP SHA-256 encrypted in `Credentials` table; reused across loops once 1st is successful |
| **Filesystem CSS** | Local `css/` Persistence | `base-site.css`, `target-current.css`, `target-modified.css` saved locally |
| **FS Page Backups** | `backups/<site>/<page>/before/` & `after/` (secondary net) | Structured JSON, AST, HTML, CSS saved for instant rollback; authoritative backup is the PUBLIC `-old` clone |
| **Screen Dimensions** | `screens.json` Multi-Viewport Matrix | Desktop, Tablet (V/H), Mobile (Landing/Tab/Landscape) |
| **Screen Matrix (9 Viewports)** | 9 kebab-case viewport ids in `screens.json` | desktop-4k, desktop-fhd, desktop-laptop, tablet-landscape, tablet-portrait, mobile-landscape, mobile-landing-tab, mobile-landing-standard, mobile-small; desktop first |
| **Iteration Budget** | Hundreds of iterations until 100% (diff 0%) | Active self-loop; never stops below 100%; restarts if the cap is hit |
| **Pre-Flight Backup** | PUBLIC REST "-Old" Clone (`backups.json` + CSV) | Executed before first mutation: slug + `-old`, `<Title> - Old Backup`, status `publish`; original modified in place, slug unchanged |
| **Side-by-Side Comparison** | ALL screens in `screens.json`, per page, every iteration | Base vs Elementor compared side by side on Desktop, Tablet (V/H), Mobile (Landing/Tab/Landscape); never single-screen or single-page |
| **Public Invariant** | Every modified/created page PUBLIC | `status` = `publish`, Elementor-visible; verified by GET after every write; never draft / hidden / pending |
| **CSV Tracking** | `05-elementor-fix/elementor-comparison.csv` | One row per page per screen (15 columns); base, before, after, and `-old` backup covered; updated every iteration |
| **Checking Folder** | `05-elementor-fix/<page-slug>/<screen>/` | `base.png`, `elementor-before.png`, `elementor-after.png` per page per screen; never purged |
| **Summary Viewer** | `05-elementor-fix/comparison-viewer.html` | Copied from `01-prompts/34-wordpress-modification/03-elementor-comparison-viewer.html`, filled from the CSV; per-row issue field, status selector, copy button |
| **Homepage Default** | No slug given → homepage first | Homepage compared and fixed to 100% first, then page by page; never declare done below 100% |
| **Base-Truth Investigation** | Base computed styles read before any fix | Winning rule + actual font + exact technique identified; Elementor computed styles match base |
| **Four-Layer Deep Diff** | Pixels + live CSS + HTML + JS behaviour | All four layers compared per page per screen every iteration; JS triggers, timing, and result match |
| **Screenshot-Capture Gate** | Real screenshot proven before the loop | Capture verified with a real target-site screenshot; proxy / tunnel failure fixed first, never iterate blind |
| **Diff Engine** | Headless Visual Pixel Match (Pillow) | Pixel % deviation, bounding box highlights, MSE score |
| **Screenshot Hygiene** | `.gitignore` + Automated Pruning | Zero screenshots committed to Git; prior turns purged |
| **Memory Persistence**| 4-Part RCA in `.ai-memory/` | Struggle points, root causes, and fix catalog preserved |
| **Telemetry & Morning Docket** | 5-minute emoji updates (in-run output only) + morning docket | ✅ Done / ⏳ In Progress / 🛑 Blocker; non-blocking choices logged in `.ai-memory/ambiguity/new/`, Option 1 (safest default) applied |

---

## 📜 3. Verbatim Prompt Directives (Master Gist Source)

```markdown
Please learn Python Prompt First (50 Steps learn and update your memory first):
https://gist.githubusercontent.com/karim-california/fd0953a5f2bfbbc91ae6e3666c5f7c37/raw/b573e3d2cd164d74350bee9c77ccc3b608250333/python-any-task-prompt.md

Please learn WordPress Actions (50 Steps learn and update your memory first):
https://gist.githubusercontent.com/karim-california/11900295ef222d921bd646923fbcff3d/raw/957bb2b806d2bb6dae45f5d8f17c5fdefbe5aa55/universal-wp-modernizing-master-prompt.md

# Main Goal Try to understand list out the tasks please - Run Iterations and Compare Screens: high priority instruction, non-negotiable task

You are going to run 100 to 300 iteration on each page and compare three to four screens, desktop, mobile tab, mobile landing view, landscape view, tablet, horizontal and vertical view. Desktop has many different screens, so find all the screens. First, find the screen sizes and put the screen sizes as JSON. So that should be your first starting point. Then you follow the Python script, Python prompts segment, how you wanted to do stuff step by step. Then what you should do is you compare the original website and what you change. So I will give you the, let's say, the page slug that you wanted to modify and the same slug you can find in the original website. After you change or fix it to the Elementor, you should check every bits and piece with these 300 iterations. Each iteration you compare in three, four, five, six screens, compare the screenshots, check where the issues are, find the root cause, explain it to yourself where the issue is, fix it, and then again, check the screenshot on all the screens and then again, compare with the original one. So original one will also have all the screenshots, and then your version will also have all the screenshots, and then you compare, contrast, and figure out where the gap is. By these type of iterations, you will fix one page 100% accurately. Once you feel that it is 100% accurate, you complete the task. So until you do, you loop through the process and write the Python script each time to modify the site and remember the history so that in the future when we do it for the next website, you can understand where the glitches were. And at the end, you are going to write where you struggle most, what was the root cause on fixing it, and how you have fixed it every step so that next AI when reads it, they would understand from the AI memory folder that this is how it needs to be done. So at the end, you are going to ask me the original website, let's say page, and the slug of the current website that you are going to modify. And before you start modifying, make sure you take a backup draft, backup of that page or post, and then start doing the step of migration and fixing each pixel perfect screen on every screen possible. The first thing you should do is confirm that you understand the task, you know the Python prompt, how to write the Python scripts to modify each one of the layers. You know how to take the backup before you modify the page. Remember that. And then you start doing it in each step in the Elementor using the Python script, and you give the history of it, what was the root cause of it, so that any time later on. And for each one of the change, you should create the folder, and in that folder, you write this script, you write this state, history, screenshots, before, after, original and the current website. You compare, and when you go to the next version, you always remove the previous screenshot so that we don't have too many of the screenshots. Remember that. The screenshots do not commit to the Git. It should be Git ignore. So you should have a folder structure like screenshots that would be ignored from the Git as well. Also, make sure you save the password as 2 times base64 encoding in a data\config.db sqlite db so that it can be used in the future and you can do the loop once the first one is successful without asking again. Also keep the CSS saved to our file system in the css/ folder as well, and create a backup of the post, single page, before and after in our file system where we start to modify as a folder structure (backups/<site_slug>/<page_slug>-<page_id>/before and after) so that it can be used to revert if required. So make sure you work on it. If you have any question, concern, let me know. So after this, you should always ask me for the original website page and the current website page and original and the current one what you are modifying. You ask me, I will provide you. And each time I do that, you repeat the process. And remember to write the root cause so that any AI who reads it understands it, where the problem is. They would fine-tune and fix it very quickly in the future. Do you understand? Every step, every change of the CSS, how you're doing it, every change of the HTML section or the component section that you are modifying, write it like this. If you're changing a padding using the Elementor component, write it like this. So you try to find each case, a problem, an issue, so that you can rely on it. After that, I assume that you have all the information. You also know the WordPress prompt, you know the Python prompt, which I have run. And then now you are going to ask me for the two URLs. You are going to work on it. And then finally, when you are done, you complete it. Until you're done, you continue the steps. And finally, when you're done, you make sure you commit every things to the Git, like every conversation, steps that you have done. And finally, what actually made you success, root cause analysis, script history, and everything, so that any AI who runs it, they would know how to fix things in the future. Is it clear?

## task: Run Iterations and Compare Screens
## slug: run-iterations-and-compare-screens

# Actionable Items Must Follow Non-Negotiable

1. Git pull BEFORE starting any work — run `git pull` in repository folder to ensure working tree is clean and current.
2. Write spec under 02-spec/21-app/XX-run-iterations-and-compare-screens/ and enqueue plan in .ai-memory/plans/pending/XX-run-iterations-and-compare-screens.md first (NO-BUILD, NO-TEST during planning).
3. Search codebase using structured project search tools.
4. Strictly use relative Git paths (02-spec/..., .ai-memory/..., cmd/...); never add absolute paths.
5. Save credentials as 2 times Base64 encoded in local `data/config.db` (SQLite DB with PascalCase table `Credentials`) to reuse across future loops once first connection succeeds.
6. Save all captured, modified, and injected CSS directly to local filesystem in `css/` directory.
7. Create local filesystem backups of posts/single pages in `backups/<site_slug>/<page_slug>-<page_id>/` with `before/` and `after/` folders for instant reversion.
8. Run 100 to 300 iterations on each page and compare screens as specified.
9. Find screen sizes and save as JSON (`screens.json`).
10. Follow Python script prompts for step-by-step execution.
11. Compare original and modified websites, ensuring pixel-perfect accuracy.
12. Document root causes and fixes in AI memory for future reference.
13. Ensure screenshots and `data/config.db` are Git ignored and maintain a clean folder structure.

### "I am sleepy" Autopilot Checklist
- [ ] 1. Repository pulled and clean before work (`git pull`)
- [ ] 2. "I am sleepy" Autopilot Active: Pick closest sensible solution for every ambiguity without waking or prompting the operator
- [ ] 3. Ambiguities & Batch Questions: Record in `.ai-memory/ambiguity/` for morning review; never halt execution
- [ ] 4. Pragmatic Commits (`git commit -m "Feature: ..."` / `git commit -m "Chore: ..."`): Group files logically; no single-file commits; no "perfect commit" paralysis; intermediate code does not need to build
- [ ] 5. Zero Build/Test Default: Intermediate builds and tests skipped; build/E2E executed ONLY if explicitly asked in prompt
- [ ] 6. Conditional Verification & Release: Run pipeline verification ONLY if explicitly requested in prompt
- [ ] 7. Every code change committed and pushed upstream (`git push`) — No Push = Not Done

## Must follow and spawn agent using

1. @[execute-parent-task-with-n-steps-v6](directory;.agents/skills/execute-parent-task-with-n-steps-v6)
2. If any bug, error, or regression is mentioned: @[fix-with-rca](directory;.agents/skills/fix-with-rca)

## Additional Instructions

- [/goal](slashCommand;goal) Follow exactly to the high instruction which is given and the checklist that has been given on top.
- [/plan](slashCommand;plan) first before doing work for improved work or less friction, faster execution for AI and coding without errors and following Coding Guidelines.
- [/learn](slashCommand;learn) Learn from repository documentation and architectural guides for fast execution.
- After learning and planning, immediately begin executing the plan without asking for confirmation. Autonomous execution must proceed seamlessly through completion.
- Track in-flight file touches and prevent write collisions.
- Only add relative paths, never add absolute paths during work; this must be respected on release page and in release notes as well.
```

### v1.1.0 Addendum to the Verbatim Directives (NON-NEGOTIABLE)

The verbatim gist text above is preserved as the v1.0.0 source. Where it conflicts with the rules below, the rules below WIN (notably: the "backup draft" instruction inside the verbatim text is SUPERSEDED by the PUBLIC "-old" clone in §1A.3).

```text
v1.1.0 additions — follow these on every page, every screen, every iteration:
1. Compare base vs Elementor SIDE BY SIDE on ALL screens in screens.json, per page, every iteration — never a single-screen or single-page check.
2. Every page/post you modify or create MUST be PUBLIC (status publish, Elementor-visible). Verify by GET after every write. Never leave draft / hidden / pending.
3. BEFORE modifying any page/post, clone it via the REST API: slug + "-old", title "<Title> - Old Backup", status publish. Record the clone in elementor-comparison.csv. Then modify the ORIGINAL in place — its slug NEVER changes. Never create a draft backup. The filesystem before/after snapshots are a secondary safety net only; the -old clone is the authoritative backup.
4. Track every page on every screen in 05-elementor-fix/elementor-comparison.csv — one row per page per screen (base_slug, elementor_slug, backup_slug, page_title, page_type, screen, base_url, elementor_url, base_screenshot, elementor_screenshot, after_screenshot, diff_score_pct, status, issue, notes) — updated every iteration.
5. Store screenshots per page per screen in 05-elementor-fix/<page-slug>/<screen>/ as base.png, elementor-before.png, elementor-after.png. Never purge this folder.
6. Copy 01-prompts/34-wordpress-modification/03-elementor-comparison-viewer.html to 05-elementor-fix/comparison-viewer.html, fill it from the CSV, and keep it current. Each row has an issue text field, a status selector, and a copy button producing "Base slug: <base_slug> | Elementor slug: <elementor_slug> | Screen: <screen> | Issue: <operator text>", plus a copy-all-reported-issues button.
7. If no slug is given, start with the HOMEPAGE first, then proceed page by page. Run hundreds of iterations until diff is 0% on EVERY screen. ALWAYS compare after every modification; if a comparison fails, modify via the Python script and compare again. Never stop below 100% and never declare done without a passing comparison.
```

### v1.1.1 Addendum to the Verbatim Directives (NON-NEGOTIABLE)

The verbatim gist text above is preserved as the v1.0.0 source and the v1.1.0 addendum above still applies. Where the rules below add to them, the rules below apply on top — nothing below rewrites, reorders, or deletes a v1.1.0 rule.

```text
v1.1.1 additions — follow these on every page, every screen, every iteration:
1. Before fixing any difference, read the base element's COMPUTED styles (font actually rendered, weight, size, line-height, display, background-clip, color). Resolve the winning rule on base, including global `!important` blocks, and identify the actual `@font-face` file. Replicate base's exact technique (for example `display: inline` for gradient text so descenders do not clip). A fix counts ONLY when the Elementor element's computed styles match base's. Every fix carries one RCA line: the winning rule on base vs the losing rule on Elementor.
2. Diff in FOUR layers every iteration: (a) browser pixels, (b) live CSS with winning-rule resolution and dead selectors flagged, (c) HTML structure, (d) JavaScript behaviour for the same interaction (same triggers, same timing, same visual result). Use the one-command Python automation (screenshots any page at any width + real GIF comparison + deep CSS/HTML/JS diff) as the canonical tooling instead of manual browser checks. Record every layer's finding with its root cause in the CSV `issue` / `notes` columns.
3. Before the loop starts, PROVE screenshot capture works with a real screenshot from the target site. If the local browser cannot reach the internet (proxy / tunnel failure), fix the capture path first — never iterate blind on missing or stale screenshots.
```

### v1.2.0 Addendum to the Verbatim Directives (NON-NEGOTIABLE)

The verbatim gist text above is preserved as the v1.0.0 source and the v1.1.0 and v1.1.1 addenda above still apply. Where the rules below supersede the verbatim text, the rules below WIN.

```text
v1.2.0 supersessions — follow these on every page, every screen, every iteration:
1. The verbatim text's "save the password as 2 times base64 encoding in a data\config.db sqlite db" is SUPERSEDED: credentials are RSA-encrypted in credentials.db and authentication is session login (see §1 Directive 1, §4.2, §6). Never save a password as 2-times Base64, never create data/config.db, and never ask for an Application Password.
2. The verbatim text's "backup draft" is already SUPERSEDED by the PUBLIC "-old" clone (v1.1.0 addendum, §1A.3). Never create a draft backup.
3. The verbatim text's ambiguity docket path is corrected to .ai-memory/ambiguity/new/ for morning-review dockets (see §3A step 5).
4. Thresholds: 0.5% diff and 98% desktop parity are NON-TERMINAL intermediate milestones only. Quick Match advance-at-99.5% does NOT exist. The final bar is diff 0% on EVERY screen.
5. Screen ids are kebab-case everywhere (desktop-fhd, mobile-landing-standard). The flat screens.json and flat backups.json forms are canonical in all four files (§4.1, §4.6, §4.7).
```

---

## 📜 3A. End-to-End Workflow Narrative (v1.2.0)

Follow this continuous end-to-end engineering lifecycle for the base reference website and the Elementor target website. (Adapted from the gist v3.2.0 guide §3; all paths use the 05-elementor-fix structure, all thresholds use the 0% final bar.)

1. **Resolve Screen Dimensions & Verify Backends First:** Create `screens.json` listing all 9 viewports (§4.1). Load the RSA `credentials.db` vault (only after `assert_gitignore_protects_secrets()` passes, §4.2). Confirm administrator session-login connectivity on both websites. Never circumvent a WAF or anti-bot gate — pause and ask the owner.
2. **Homepage Default Resolution:** When no slug is specified, resolve the homepage in this order: operator-provided slug, then `page_on_front`, then slug `home`, then `/`; if none resolves, pause and ask the owner rather than guessing. Clone it first to `<slug>-old` (PUBLIC) and create a `before/` filesystem snapshot. Never create a draft backup.
3. **Header Menu & Desktop Alignment First:** Capture screenshots across `screens.json` (desktop first), inspect DOM/menu classes from the base website into `data/sections/<slug>.json` (§4.15), write `<elementor-fix-folder>/<page-slug>/discrepancies.md` (§1A.14), align the header navigation menu (width, viewport centering, single-line nav links, chevrons, sticky offset) and desktop home body sections using local Python AST (`_elementor_data`, validated by `validate_elementor_ast()`, §4.16) and scoped `css/` stylesheets, preferring body-class scoping and using `!important` as little as possible.
4. **Iterate 100–300 Passes to Diff 0%:** Run Playwright screenshots + Pillow pixel diffs (`visual_diff.py`, §4.5), append each result row to `<elementor-fix-folder>/elementor-comparison.csv` (15 columns, §1A.4), keep the latest `base.png` / `elementor-before.png` / `elementor-after.png` triple in `<elementor-fix-folder>/<page-slug>/<screen>/`, prune stale temporary `iteration-*` PNGs, and regenerate `comparison-viewer.html` after every iteration. Verify `status == "publish"` after every edit. 0.5% is a non-terminal intermediate milestone only; the final bar is 0%.
5. **Single-Page vs. `loop all`, Conversation Stack & Memory Retrospective:** Report completion after the target page unless `loop all` is explicitly requested (for example "yes please loop"). Persist stacked turn logs under `conversations/` with sequential descriptive names and maintain `conversations/README.md` (§1A.15), emit 5-minute emoji updates as in-run output only (§1A.7), log any deferred choices in `.ai-memory/ambiguity/new/`, record solved root causes in `.ai-memory/rca/resolved/`, and commit + push cleanly.

- **Companion Python Reference (gist-only):** The guide's companion Python modules live ONLY in the companion gist (https://gist.githubusercontent.com/karim-california/6a055a4516da1232a2b1ba1e92845cb9/raw/elementor-loop-python-scripts.md); the repo directory does not exist and MUST NOT be created. Only `css_saver.py`, `visual_diff.py`, and `finetune_loop.py` share names with the §4 scripts in this prompt, and their contents differ — the §4 scripts in this prompt are canonical for runs driven from this prompt.
- **NOT adopted in v1.2.0:** The guide's enterprise pipeline standard (`ITransformStep`, `@register_transform`, `pipeline.json`, `EnumStrBase`, `Result[T]`/`AppError`, `ScopedCssBuilder`, `elementor_schema.py`) is dropped for v1.2.0 — adopting it would rewrite §4. The multi-site profile registry (`SiteProfiles`) is deferred for v1.2.0.

---

## 💻 4. Embedded Production Reference Code

### 4.1 Canonical Screen Sizes Configuration (`screens.json`)

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "version": "1.0.0",
  "description": "Multi-viewport screen specifications for automated pixel-perfect screen comparison",
  "viewports": [
    {
      "id": "desktop-4k",
      "category": "desktop",
      "name": "Desktop 4K / Ultra-Wide",
      "width": 3840,
      "height": 2160,
      "deviceScaleFactor": 1,
      "isMobile": false,
      "hasTouch": false
    },
    {
      "id": "desktop-fhd",
      "category": "desktop",
      "name": "Desktop Full HD (Standard)",
      "width": 1920,
      "height": 1080,
      "deviceScaleFactor": 1,
      "isMobile": false,
      "hasTouch": false
    },
    {
      "id": "desktop-laptop",
      "category": "desktop",
      "name": "Laptop / MacBook Standard",
      "width": 1440,
      "height": 900,
      "deviceScaleFactor": 2,
      "isMobile": false,
      "hasTouch": false
    },
    {
      "id": "tablet-landscape",
      "category": "tablet",
      "name": "Tablet Landscape (iPad Pro / Air)",
      "width": 1024,
      "height": 768,
      "deviceScaleFactor": 2,
      "isMobile": true,
      "hasTouch": true
    },
    {
      "id": "tablet-portrait",
      "category": "tablet",
      "name": "Tablet Portrait / Vertical",
      "width": 768,
      "height": 1024,
      "deviceScaleFactor": 2,
      "isMobile": true,
      "hasTouch": true
    },
    {
      "id": "mobile-landscape",
      "category": "mobile",
      "name": "Mobile Landscape View",
      "width": 844,
      "height": 390,
      "deviceScaleFactor": 3,
      "isMobile": true,
      "hasTouch": true
    },
    {
      "id": "mobile-landing-tab",
      "category": "mobile",
      "name": "Mobile Large / Phablet View",
      "width": 428,
      "height": 926,
      "deviceScaleFactor": 3,
      "isMobile": true,
      "hasTouch": true
    },
    {
      "id": "mobile-landing-standard",
      "category": "mobile",
      "name": "Mobile Landing Standard (iPhone 14/15/Galaxy)",
      "width": 390,
      "height": 844,
      "deviceScaleFactor": 3,
      "isMobile": true,
      "hasTouch": true
    },
    {
      "id": "mobile-small",
      "category": "mobile",
      "name": "Mobile Compact (iPhone SE / Older)",
      "width": 320,
      "height": 568,
      "deviceScaleFactor": 2,
      "isMobile": true,
      "hasTouch": true
    }
  ]
}
```

### 4.2 RSA-Encrypted SQLite Credential Vault (`scripts/credential_vault.py`)

```python
#!/usr/bin/env python3
"""
credential_vault.py — RSA-Encrypted SQLite Credential Vault.
Persists WordPress/Elementor credentials into credentials.db (PascalCase table: Credentials)
using 2048-bit RSA-OAEP (SHA-256). Reuses stored credentials across future loop runs.
Session login only: passwords log in via /wp-login.php (cookie + X-WP-Nonce).
"""
from __future__ import annotations

import sqlite3
from datetime import datetime
from enum import Enum
from pathlib import Path
from typing import Final, Optional, Tuple

from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding, rsa
from cryptography.hazmat.primitives.asymmetric.rsa import RSAPrivateKey, RSAPublicKey


class EncodingConstants:
    """Standard character encoding format constants."""
    UTF8: Final[str] = "utf-8"
    ASCII: Final[str] = "ascii"


class TableType(str, Enum):
    """PascalCase SQLite database table names."""
    CREDENTIALS = "Credentials"


class SiteRoleType(str, Enum):
    """Target site classification roles."""
    BASE = "base"
    TARGET = "target"


class CredentialSqlType(str, Enum):
    """Encapsulated SQL statements for credential vault."""
    PRAGMA_BUSY_TIMEOUT = "PRAGMA busy_timeout = 5000"
    CREATE_CREDENTIALS_TABLE = (
        "CREATE TABLE IF NOT EXISTS Credentials ("
        "Id INTEGER PRIMARY KEY AUTOINCREMENT, "
        "SiteRole TEXT NOT NULL UNIQUE, "
        "SiteUrl TEXT NOT NULL, "
        "Username TEXT NOT NULL, "
        "PasswordEnc BLOB NOT NULL, "
        "CreatedAt TEXT NOT NULL, "
        "UpdatedAt TEXT NOT NULL"
        ")"
    )
    UPSERT_CREDENTIAL = (
        "INSERT INTO Credentials (SiteRole, SiteUrl, Username, PasswordEnc, CreatedAt, UpdatedAt) "
        "VALUES (?, ?, ?, ?, ?, ?) "
        "ON CONFLICT(SiteRole) DO UPDATE SET "
        "SiteUrl=excluded.SiteUrl, "
        "Username=excluded.Username, "
        "PasswordEnc=excluded.PasswordEnc, "
        "UpdatedAt=excluded.UpdatedAt"
    )
    SELECT_BY_ROLE = (
        "SELECT SiteUrl, Username, PasswordEnc FROM Credentials WHERE SiteRole = ? LIMIT 1"
    )


class VaultConstants:
    """Canonical vault file, key, and crypto constants."""
    DB_FILE: Final[str] = "credentials.db"
    KEY_DIR: Final[str] = ".keys"
    PRIVATE_KEY_FILE: Final[str] = "vault-private.pem"
    PUBLIC_KEY_FILE: Final[str] = "vault-public.pem"
    KEY_SIZE_BITS: Final[int] = 2048
    GITIGNORE_FILE: Final[str] = ".gitignore"
    GITIGNORE_DB_ENTRY: Final[str] = "credentials.db"
    GITIGNORE_KEY_ENTRY: Final[str] = ".keys/"


def assert_gitignore_protects_secrets() -> bool:
    """Return True only when .gitignore already covers the vault and keys."""
    gitignore = Path(VaultConstants.GITIGNORE_FILE)
    if gitignore.exists() is False:
        return False
    ignored = gitignore.read_text(encoding=EncodingConstants.UTF8)
    has_db_entry = VaultConstants.GITIGNORE_DB_ENTRY in ignored
    has_key_entry = VaultConstants.GITIGNORE_KEY_ENTRY in ignored
    return has_db_entry and has_key_entry


def get_key_paths() -> Tuple[Path, Path]:
    """Return the RSA private and public key paths."""
    key_dir = Path(VaultConstants.KEY_DIR)
    key_dir.mkdir(parents=True, exist_ok=True)
    return key_dir / VaultConstants.PRIVATE_KEY_FILE, key_dir / VaultConstants.PUBLIC_KEY_FILE


def load_keypair(private_path: Path, public_path: Path) -> Tuple[RSAPrivateKey, RSAPublicKey]:
    """Load an existing RSA keypair from PEM files."""
    private_key = serialization.load_pem_private_key(private_path.read_bytes(), password=None)
    public_key = serialization.load_pem_public_key(public_path.read_bytes())
    return private_key, public_key


def create_keypair(private_path: Path, public_path: Path) -> Tuple[RSAPrivateKey, RSAPublicKey]:
    """Create a 2048-bit RSA keypair and save it as PEM files."""
    private_key = rsa.generate_private_key(public_exponent=65537, key_size=VaultConstants.KEY_SIZE_BITS)
    public_key = private_key.public_key()
    private_path.write_bytes(private_key.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8, serialization.NoEncryption()))
    public_path.write_bytes(public_key.public_bytes(serialization.Encoding.PEM, serialization.PublicFormat.SubjectPublicKeyInfo))
    return private_key, public_key


def load_or_create_keypair() -> Tuple[RSAPrivateKey, RSAPublicKey]:
    """Load the RSA keypair, creating it when absent."""
    private_path, public_path = get_key_paths()
    if private_path.exists() and public_path.exists():
        return load_keypair(private_path, public_path)
    return create_keypair(private_path, public_path)


def build_oaep_padding() -> padding.OAEP:
    """Return the RSA-OAEP SHA-256 padding used for every secret."""
    return padding.OAEP(mgf=padding.MGF1(algorithm=hashes.SHA256()), algorithm=hashes.SHA256(), label=None)


def encrypt_password(public_key: RSAPublicKey, raw_password: str) -> bytes:
    """Encrypt one password with RSA-OAEP SHA-256."""
    return public_key.encrypt(raw_password.encode(EncodingConstants.UTF8), build_oaep_padding())


def decrypt_password(private_key: RSAPrivateKey, ciphertext: bytes) -> str:
    """Decrypt one RSA-OAEP SHA-256 ciphertext back to the password."""
    raw = private_key.decrypt(ciphertext, build_oaep_padding())
    return raw.decode(EncodingConstants.UTF8)


def init_credentials_db() -> None:
    """Initialize the Credentials table in credentials.db."""
    if assert_gitignore_protects_secrets() is False:
        raise RuntimeError(f"Refusing to create {VaultConstants.DB_FILE}: .gitignore does not protect secrets.")
    with sqlite3.connect(VaultConstants.DB_FILE) as conn:
        conn.execute(CredentialSqlType.PRAGMA_BUSY_TIMEOUT.value)
        conn.execute(CredentialSqlType.CREATE_CREDENTIALS_TABLE.value)
        conn.commit()


def save_credentials(site_role: str, site_url: str, username: str, raw_password: str) -> None:
    """Save or update RSA-encrypted credentials in credentials.db."""
    init_credentials_db()
    _, public_key = load_or_create_keypair()
    enc_pw = encrypt_password(public_key, raw_password)
    now_iso = datetime.now().isoformat()
    with sqlite3.connect(VaultConstants.DB_FILE) as conn:
        conn.execute(
            CredentialSqlType.UPSERT_CREDENTIAL.value,
            (site_role, site_url, username, enc_pw, now_iso, now_iso),
        )
        conn.commit()
    print(f"🔒 Credentials for [{site_role}] saved securely to {VaultConstants.DB_FILE} (RSA-OAEP SHA-256).")


def load_credentials(site_role: str) -> Optional[Tuple[str, str, str]]:
    """Load credentials from credentials.db, decrypting the RSA ciphertext."""
    init_credentials_db()
    private_key, _ = load_or_create_keypair()
    with sqlite3.connect(VaultConstants.DB_FILE) as conn:
        cursor = conn.cursor()
        cursor.execute(CredentialSqlType.SELECT_BY_ROLE.value, (site_role,))
        row = cursor.fetchone()
    if not row:
        return None
    site_url, username, enc_pw = row
    raw_pw = decrypt_password(private_key, enc_pw)
    return site_url, username, raw_pw
```

### 4.3 Filesystem Before & After Page Snapshot Engine (`scripts/fs_backup.py`)

```python
#!/usr/bin/env python3
"""
fs_backup.py — Local Filesystem Before & After Page Snapshot Engine.
Creates structured backups under backups/<site_slug>/<page_slug>-<page_id>/before/
and backups/<site_slug>/<page_slug>-<page_id>/after/ for instant filesystem rollback.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict


def get_backup_dir(site_slug: str, page_slug: str, page_id: int) -> Path:
    """Return root backup directory path for the given page."""
    return Path("backups") / site_slug / f"{page_slug}-{page_id}"


def create_page_snapshot(
    site_slug: str,
    page_slug: str,
    page_id: int,
    stage: str,  # "before" or "after"
    post_payload: Dict[str, Any],
    elementor_ast: Any,
    postmeta: Dict[str, Any],
    raw_html: str,
    style_css: str,
) -> Path:
    """Save complete page snapshot (JSON, AST, HTML, CSS) to filesystem."""
    target_dir = get_backup_dir(site_slug, page_slug, page_id) / stage
    target_dir.mkdir(parents=True, exist_ok=True)

    # 1. Full REST post payload
    with open(target_dir / "post.json", "w", encoding=EncodingConstants.UTF8) as f:
        json.dump(post_payload, f, indent=2)

    # 2. Parsed _elementor_data AST
    with open(target_dir / "elementor_data.json", "w", encoding=EncodingConstants.UTF8) as f:
        json.dump(elementor_ast, f, indent=2)

    # 3. Postmeta dictionary
    with open(target_dir / "postmeta.json", "w", encoding=EncodingConstants.UTF8) as f:
        json.dump(postmeta, f, indent=2)

    # 4. Raw live DOM HTML snapshot
    with open(target_dir / "raw_rendered.html", "w", encoding=EncodingConstants.UTF8) as f:
        f.write(raw_html)

    # 5. Extracted / active page CSS
    with open(target_dir / "style.css", "w", encoding=EncodingConstants.UTF8) as f:
        f.write(style_css)

    print(f"📦 Filesystem snapshot saved to: {target_dir}")
    return target_dir


def load_before_snapshot(site_slug: str, page_slug: str, page_id: int) -> Dict[str, Any]:
    """Load before-stage snapshot for rollback."""
    before_dir = get_backup_dir(site_slug, page_slug, page_id) / "before"
    if not before_dir.exists():
        raise FileNotFoundError(f"No before-snapshot found at: {before_dir}")

    with open(before_dir / "post.json", "r", encoding=EncodingConstants.UTF8) as f:
        post_data = json.load(f)
    with open(before_dir / "elementor_data.json", "r", encoding=EncodingConstants.UTF8) as f:
        elementor_data = json.load(f)
    with open(before_dir / "postmeta.json", "r", encoding=EncodingConstants.UTF8) as f:
        postmeta = json.load(f)

    return {
        "post": post_data,
        "elementor_data": elementor_data,
        "postmeta": postmeta,
    }
```

### 4.4 Local Filesystem CSS Persistence Engine (`scripts/css_saver.py`)

```python
#!/usr/bin/env python3
"""
css_saver.py — Local Filesystem CSS Extraction & Persistence Engine.
Saves all captured, computed, and injected CSS directly to the css/ directory.
"""
from __future__ import annotations

from pathlib import Path


def save_css_to_fs(filename: str, css_content: str) -> Path:
    """Save CSS content to local filesystem under css/ directory."""
    css_dir = Path("css")
    css_dir.mkdir(parents=True, exist_ok=True)

    target_file = css_dir / filename
    with open(target_file, "w", encoding=EncodingConstants.UTF8) as f:
        f.write(css_content)

    print(f"🎨 CSS persisted to filesystem: {target_file} ({len(css_content)} bytes)")
    return target_file
```

### 4.5 Automated Headless Visual Diff Engine (`scripts/visual_diff.py`)

```python
#!/usr/bin/env python3
"""
visual_diff.py — Automated Headless Screenshot Comparison Engine.
Compares original and target web screenshots pixel-by-pixel using Pillow.
Calculates percentage deviation, mean squared error (MSE), and produces diff heatmaps. Pass requires a diff of 0.0% on every screen; 0.5% is a non-terminal intermediate milestone only, never a pass.
"""
from __future__ import annotations

import json
import math
import os
import sys
from dataclasses import dataclass
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw


@dataclass(frozen=True)
class DiffResult:
    is_match: bool
    diff_percent: float
    mismatched_pixels: int
    total_pixels: int
    diff_image_path: str


def compute_visual_diff(
    original_path: str,
    modified_path: str,
    output_diff_path: str,
    tolerance_threshold_percent: float = 0.0,
) -> DiffResult:
    """Compare two images pixel-by-pixel and compute diff metrics."""
    orig_img = Image.open(original_path).convert("RGBA")
    mod_img = Image.open(modified_path).convert("RGBA")

    # Normalize dimensions to maximum bounding box
    max_w = max(orig_img.width, mod_img.width)
    max_h = max(orig_img.height, mod_img.height)

    canvas_orig = Image.new("RGBA", (max_w, max_h), (255, 255, 255, 0))
    canvas_mod = Image.new("RGBA", (max_w, max_h), (255, 255, 255, 0))

    canvas_orig.paste(orig_img, (0, 0))
    canvas_mod.paste(mod_img, (0, 0))

    diff = ImageChops.difference(canvas_orig, canvas_mod)
    bbox = diff.getbbox()

    if not bbox:
        return DiffResult(
            is_match=True,
            diff_percent=0.0,
            mismatched_pixels=0,
            total_pixels=max_w * max_h,
            diff_image_path="",
        )

    # Count mismatched pixels
    diff_data = diff.getdata()
    mismatched = sum(1 for pixel in diff_data if any(c > 10 for c in pixel[:3]))
    total = max_w * max_h
    diff_pct = (mismatched / total) * 100.0

    # Highlight differences with magenta overlay
    highlight = canvas_mod.copy()
    draw = ImageDraw.Draw(highlight)
    mask = diff.convert("L").point(lambda p: 255 if p > 10 else 0)
    highlight.paste((255, 0, 128, 180), (0, 0), mask)

    os.makedirs(os.path.dirname(output_diff_path), exist_ok=True)
    highlight.save(output_diff_path, "PNG")

    is_pixel_perfect = diff_pct <= tolerance_threshold_percent

    return DiffResult(
        is_match=is_pixel_perfect,
        diff_percent=diff_pct,
        mismatched_pixels=mismatched,
        total_pixels=total,
        diff_image_path=output_diff_path,
    )


if __name__ == "__main__":
    if len(sys.argv) < 4:
        print("Usage: visual_diff.py <orig.png> <mod.png> <diff.png> [tolerance_pct]")
        sys.exit(1)

    tol = float(sys.argv[4]) if len(sys.argv) > 4 else 0.0
    res = compute_visual_diff(sys.argv[1], sys.argv[2], sys.argv[3], tol)
    print(json.dumps({
        "is_match": res.is_match,
        "diff_percent": round(res.diff_percent, 3),
        "mismatched_pixels": res.mismatched_pixels,
        "total_pixels": res.total_pixels,
        "diff_image": res.diff_image_path,
    }, indent=2))
    sys.exit(0 if res.is_match else 2)
```

### 4.6 Iteration Loop Orchestrator & Screenshot Pruner (`scripts/finetune_loop.py`)

```python
#!/usr/bin/env python3
"""
finetune_loop.py — Iterative Screen Comparison & Fine-Tuning Manager.
Executes hundreds of fine-tune cycles until diff is 0% on every screen, loads/saves RSA-encrypted credentials from credentials.db,
prunes old screenshots to avoid Git bloat, and logs root cause analyses for memory persistence.
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
from pathlib import Path
from credential_vault import load_credentials, save_credentials
from fs_backup import create_page_snapshot, load_before_snapshot
from css_saver import save_css_to_fs
from visual_diff import compute_visual_diff


def prune_previous_screenshots(screenshot_dir: Path) -> None:
    """Remove previous cycle screenshots to protect disk space and prevent Git pollution."""
    if screenshot_dir.exists():
        for item in screenshot_dir.glob("*.png"):
            try:
                item.unlink()
            except OSError:
                pass


def record_rca_log(iteration: int, viewport: str, issue: str, root_cause: str, fix: str) -> None:
    """Record root cause analysis entry for memory persistence."""
    rca_file = Path(".ai-memory/rca/resolved/08-elementor-finetune-rca.md")
    rca_file.parent.mkdir(parents=True, exist_ok=True)

    entry = (
        f"\n### Iteration {iteration:03d} — Viewport: {viewport}\n"
        f"- **Discrepancy:** {issue}\n"
        f"- **Root Cause:** {root_cause}\n"
        f"- **Applied Fix:** {fix}\n"
    )

    with open(rca_file, "a", encoding=EncodingConstants.UTF8) as f:
        f.write(entry)


def run_loop(max_iterations: int = 900) -> None:
    """Run iterative comparison loop across all viewports."""
    # 1. Check or load credentials from the RSA SQLite vault
    base_creds = load_credentials("base")
    target_creds = load_credentials("elementor")

    if not base_creds or not target_creds:
        print("ℹ️ Credentials not found in credentials.db. Prompt operator once.")
    else:
        print("✅ Loaded credentials from credentials.db vault. Reusing across loop.")

    screens_path = Path("screens.json")
    if not screens_path.exists():
        print("❌ screens.json not found. Generate screen sizes JSON first.")
        return

    with open(screens_path, "r", encoding=EncodingConstants.UTF8) as f:
        viewports = json.load(f).get("viewports", [])

    screenshot_dir = Path("screenshots")
    screenshot_dir.mkdir(parents=True, exist_ok=True)

    for iteration in range(1, max_iterations + 1):
        print(f"\n🚀 Starting Iteration {iteration}/{max_iterations}...")
        # Prune ONLY transient screenshots/ — never 05-elementor-fix/.
        prune_previous_screenshots(screenshot_dir)

        all_viewports_passed = True
        for vp in viewports:
            vp_id = vp["id"]
            orig_shot = screenshot_dir / f"orig_{vp_id}.png"
            mod_shot = screenshot_dir / f"mod_{vp_id}.png"
            diff_shot = screenshot_dir / f"diff_{vp_id}.png"

            # Check if screenshot capture has run for both URLs
            if not orig_shot.exists() or not mod_shot.exists():
                print(f"⏳ Waiting for captures: {vp_id}")
                all_viewports_passed = False
                continue

            result = compute_visual_diff(str(orig_shot), str(mod_shot), str(diff_shot))
            print(f"  • Viewport {vp_id:24s} -> Match: {result.is_match} (Diff: {result.diff_percent:.2f}%)")

            if not result.is_match:
                all_viewports_passed = False

        if all_viewports_passed:
            print(f"\n🎉 100% Pixel-Perfect Match Achieved at Iteration {iteration}!")
            break


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Elementor Fine-Tune Loop Orchestrator")
    parser.add_argument("--iterations", type=int, default=900, help="Max iterations (hundreds until 100%; 900 is a safety cap, never a finish line)")
    args = parser.parse_args()
    run_loop(args.iterations)
```

### 4.7 Pre-Flight PUBLIC "-Old" Clone Backup Engine (`scripts/backup_old_clone.py`)

```python
#!/usr/bin/env python3
"""
backup_old_clone.py — Pre-Flight PUBLIC "-Old" Clone Backup Engine.
Clones the target WordPress page/post via REST API BEFORE any mutation.
The clone is PUBLIC (status publish) and is the authoritative backup.
The ORIGINAL is then modified in place; its slug NEVER changes.
The v1.0.0 draft backup ("<Title> - Backup [Timestamp]", status draft)
is SUPERSEDED and MUST NOT be created.
"""
from __future__ import annotations

import json
import os
import sys
from datetime import datetime
from pathlib import Path
from typing import Any, Final
import urllib.request
import urllib.error


class OldBackupConstants:
    """Canonical constants for the PUBLIC -old clone backup."""
    STATUS_PUBLISH: Final[str] = "publish"
    SLUG_SUFFIX: Final[str] = "-old"
    TITLE_SUFFIX: Final[str] = " - Old Backup"
    COLLECTION_PAGES: Final[str] = "pages"
    FIELD_SLUG: Final[str] = "slug"
    FIELD_TITLE: Final[str] = "title"
    FIELD_STATUS: Final[str] = "status"
    FIELD_CONTENT: Final[str] = "content"
    FIELD_META: Final[str] = "meta"


def build_old_slug(original_slug: str) -> str:
    """Return the backup slug for the given original slug."""
    return f"{original_slug}{OldBackupConstants.SLUG_SUFFIX}"


def build_old_title(raw_title: str) -> str:
    """Return the backup title for the given original title."""
    return f"{raw_title}{OldBackupConstants.TITLE_SUFFIX}"


def fetch_page_for_backup(site_url: str, collection: str, page_id: int, auth_header: str) -> dict:
    """Fetch the live page/post payload (context=edit) for cloning."""
    endpoint = f"{site_url.rstrip('/')}/wp-json/wp/v2/{collection}/{page_id}?context=edit"
    req = urllib.request.Request(endpoint, headers={"Authorization": auth_header})
    try:
        with urllib.request.urlopen(req) as resp:
            return json.loads(resp.read().decode(EncodingConstants.UTF8))
    except urllib.error.URLError as err:
        print(f"❌ Failed to fetch page for backup: {err}")
        sys.exit(1)


def find_existing_old_clone(site_url: str, collection: str, old_slug: str, auth_header: str) -> int:
    """Return the ID of an existing -old clone, or 0 when none exists."""
    endpoint = f"{site_url.rstrip('/')}/wp-json/wp/v2/{collection}?slug={old_slug}&status=publish"
    req = urllib.request.Request(endpoint, headers={"Authorization": auth_header})
    with urllib.request.urlopen(req) as resp:
        matches = json.loads(resp.read().decode(EncodingConstants.UTF8))
    has_match = len(matches) > 0
    return int(matches[0].get("id", 0)) if has_match else 0


def build_old_clone_payload(page_data: dict, old_slug: str, old_title: str) -> dict:
    """Build the PUBLIC clone payload from the fetched original."""
    return {
        OldBackupConstants.FIELD_SLUG: old_slug,
        OldBackupConstants.FIELD_TITLE: old_title,
        OldBackupConstants.FIELD_STATUS: OldBackupConstants.STATUS_PUBLISH,
        OldBackupConstants.FIELD_CONTENT: page_data.get("content", {}).get("raw", ""),
        OldBackupConstants.FIELD_META: page_data.get("meta", {}),
    }


def post_old_clone(site_url: str, collection: str, payload: dict, auth_header: str) -> dict:
    """Create the PUBLIC -old clone and return its created payload."""
    endpoint = f"{site_url.rstrip('/')}/wp-json/wp/v2/{collection}"
    body = json.dumps(payload).encode(EncodingConstants.UTF8)
    req = urllib.request.Request(endpoint, data=body, headers={"Authorization": auth_header, "Content-Type": "application/json"}, method="POST")
    try:
        with urllib.request.urlopen(req) as resp:
            return json.loads(resp.read().decode(EncodingConstants.UTF8))
    except urllib.error.URLError as err:
        print(f"❌ Failed to create -old clone: {err}")
        sys.exit(1)

def load_backup_history(backups_ledger: Path) -> list:
    """Load the backups.json ledger, returning an empty list when absent."""
    has_ledger = backups_ledger.exists()
    if has_ledger is False:
        return []
    try:
        with open(backups_ledger, "r", encoding=EncodingConstants.UTF8) as f:
            return json.load(f)
    except Exception:
        return []


def build_old_backup_record(page_id: int, clone_id: int, old_slug: str, old_title: str, page_data: dict) -> dict:
    """Build the ledger record for the -old clone."""
    return {
        "timestamp": datetime.now().isoformat(),
        "original_page_id": page_id,
        "backup_clone_id": clone_id,
        "backup_slug": old_slug,
        "backup_title": old_title,
        "elementor_data": page_data.get("meta", {}).get("_elementor_data", ""),
    }


def record_old_backup(page_id: int, clone_id: int, old_slug: str, old_title: str, page_data: dict) -> bool:
    """Record the -old clone in the local backups.json ledger."""
    backups_ledger = Path("backups.json")
    history = load_backup_history(backups_ledger)
    history.append(build_old_backup_record(page_id, clone_id, old_slug, old_title, page_data))
    with open(backups_ledger, "w", encoding=EncodingConstants.UTF8) as f:
        json.dump(history, f, indent=2)
    print(f"✅ PUBLIC -old clone backup recorded in backups.json: '{old_title}'")
    return True

def create_preflight_old_backup(site_url: str, page_id: int, auth_header: str, collection: str = "pages") -> dict:
    """Clone the page/post as a PUBLIC -old backup; return its payload."""
    page_data = fetch_page_for_backup(site_url, collection, page_id, auth_header)
    raw_title = page_data.get("title", {}).get("raw", "Page")
    old_slug = build_old_slug(page_data.get("slug", ""))
    old_title = build_old_title(raw_title)
    clone_id = find_existing_old_clone(site_url, collection, old_slug, auth_header)
    has_clone = clone_id > 0
    if has_clone:
        print(f"✅ Reusing existing -old clone (id {clone_id}): '{old_title}'")
        return {"id": clone_id, "slug": old_slug, "title": old_title}
    created = post_old_clone(site_url, collection, build_old_clone_payload(page_data, old_slug, old_title), auth_header)
    record_old_backup(page_id, int(created.get("id", 0)), old_slug, old_title, page_data)
    print(f"✅ PUBLIC -old clone backup created: '{old_title}' (slug: {old_slug})")
    return created


def main(argv: list[str]) -> bool:
    """Run the -old clone backup from CLI arguments."""
    has_args = len(argv) >= 4
    if has_args is False:
        print("Usage: backup_old_clone.py <site_url> <page_id> <auth_header> [collection]")
        return False
    has_collection = len(argv) > 4
    collection = argv[4] if has_collection else OldBackupConstants.COLLECTION_PAGES
    create_preflight_old_backup(argv[1], int(argv[2]), argv[3], collection)
    return True


if __name__ == "__main__":
    sys.exit(0 if main(sys.argv) else 1)
```

### 4.8 Mandatory Git Ignore Configuration (`.gitignore`)

```gitignore
# Screenshots MUST NEVER be committed to Git
screenshots/
*.png
*.jpg
*.jpeg
!assets/**/*.png
!assets/**/*.jpg

# Ephemeral diff artifacts
diff_*.png
temp_*.json

# Credential Vault MUST NEVER be committed to Git
credentials.db
.keys/
data/
*.db
```

### 4.9 Cross-Platform Launchers

#### `run.ps1` (PowerShell)
```powershell
#!/usr/bin/env pwsh
$ErrorActionPreference = "Stop"

Write-Host "🎨 Starting Universal Elementor Fine-Tune & Comparison Engine..." -ForegroundColor Cyan

# Step 1: Ensure screens.json exists
if (-not (Test-Path "screens.json")) {
    Write-Host "📋 Synthesizing default screens.json viewports..." -ForegroundColor Yellow
    python scripts/generate_screens_json.py
}

# Step 2: Run loop orchestrator
python scripts/finetune_loop.py --iterations 900
```

#### `run.sh` (POSIX Bash)
```bash
#!/usr/bin/env bash
set -euo pipefail

echo "🎨 Starting Universal Elementor Fine-Tune & Comparison Engine..."

if [ ! -f "screens.json" ]; then
    echo "📋 Synthesizing default screens.json viewports..."
    python3 scripts/generate_screens_json.py
fi

python3 scripts/finetune_loop.py --iterations 900
```

### 4.10 Comparison CSV Tracking Engine (`scripts/elementor_comparison_csv.py`)

One row per page per screen in `<elementor-fix-folder>/elementor-comparison.csv` (default `05-elementor-fix/elementor-comparison.csv`). Covers the base page, the before state, the after state, and the `-old` backup; updated every iteration. `status` is `pending`, `in-progress`, `pass` (ONLY at diff 0%), `fail`, or `blocked`.

```python
#!/usr/bin/env python3
"""
elementor_comparison_csv.py — Comparison CSV Tracking Engine.
One row per page per screen in <elementor-fix-folder>/elementor-comparison.csv.
Covers base, before, after, and the -old backup; updated every iteration.
"""
from __future__ import annotations

import csv
from pathlib import Path
from typing import Final


class EncodingConstants:
    """Standard character encoding format constants."""
    UTF8: Final[str] = "utf-8"


class ComparisonCsvConstants:
    """Canonical CSV file, column, and status constants."""
    FILE_NAME: Final[str] = "elementor-comparison.csv"
    FOLDER_DEFAULT: Final[str] = "05-elementor-fix"
    COLUMNS: Final[tuple[str, ...]] = (
        "base_slug", "elementor_slug", "backup_slug", "page_title",
        "page_type", "screen", "base_url", "elementor_url",
        "base_screenshot", "elementor_screenshot", "after_screenshot",
        "diff_score_pct", "status", "issue", "notes",
    )
    STATUS_PENDING: Final[str] = "pending"
    STATUS_IN_PROGRESS: Final[str] = "in-progress"
    STATUS_PASS: Final[str] = "pass"
    STATUS_FAIL: Final[str] = "fail"
    STATUS_BLOCKED: Final[str] = "blocked"


def get_csv_path(fix_folder: str) -> Path:
    """Return the comparison CSV path inside the fix folder."""
    folder = Path(fix_folder or ComparisonCsvConstants.FOLDER_DEFAULT)
    folder.mkdir(parents=True, exist_ok=True)
    return folder / ComparisonCsvConstants.FILE_NAME


def ensure_csv_header(csv_path: Path) -> bool:
    """Create the CSV with its header row when the file is missing."""
    has_csv = csv_path.exists()
    if has_csv:
        return True
    with open(csv_path, "w", encoding=EncodingConstants.UTF8, newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(ComparisonCsvConstants.COLUMNS))
        writer.writeheader()
    return True


def is_same_page_screen(left: dict[str, str], right: dict[str, str]) -> bool:
    """Check whether two rows cover the same page on the same screen."""
    has_same_slug = left.get("elementor_slug") == right.get("elementor_slug")
    has_same_screen = left.get("screen") == right.get("screen")
    return has_same_slug and has_same_screen


def read_csv_rows(csv_path: Path) -> list[dict[str, str]]:
    """Read all tracked rows from the comparison CSV."""
    with open(csv_path, "r", encoding=EncodingConstants.UTF8, newline="") as handle:
        return list(csv.DictReader(handle))


def write_csv_rows(csv_path: Path, rows: list[dict[str, str]]) -> bool:
    """Rewrite the comparison CSV with the given rows."""
    with open(csv_path, "w", encoding=EncodingConstants.UTF8, newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(ComparisonCsvConstants.COLUMNS))
        writer.writeheader()
        writer.writerows(rows)
    return True


def upsert_csv_row(csv_path: Path, row: dict[str, str]) -> bool:
    """Insert or replace the row for one page on one screen."""
    ensure_csv_header(csv_path)
    rows = read_csv_rows(csv_path)
    kept = [kept_row for kept_row in rows if is_same_page_screen(kept_row, row) is False]
    kept.append(row)
    write_csv_rows(csv_path, kept)
    return True
```

### 4.11 Checking Folder & Summary Viewer Setup (`scripts/elementor_checking_folder.py`)

Creates `<fix-folder>/<page-slug>/<screen>/` holding `base.png`, `elementor-before.png`, and `elementor-after.png`, and copies the viewer template at `01-prompts/34-wordpress-modification/03-elementor-comparison-viewer.html` into the fix folder as `comparison-viewer.html`.

```python
#!/usr/bin/env python3
"""
elementor_checking_folder.py — Checking Folder & Summary Viewer Setup.
Creates <fix-folder>/<page-slug>/<screen>/ and copies the viewer template.
"""
from __future__ import annotations

import shutil
from pathlib import Path
from typing import Final


class CheckingFolderConstants:
    """Canonical checking-folder and viewer constants."""
    FOLDER_DEFAULT: Final[str] = "05-elementor-fix"
    VIEWER_TEMPLATE: Final[str] = "01-prompts/34-wordpress-modification/03-elementor-comparison-viewer.html"
    VIEWER_FILE: Final[str] = "comparison-viewer.html"
    BASE_IMAGE: Final[str] = "base.png"
    BEFORE_IMAGE: Final[str] = "elementor-before.png"
    AFTER_IMAGE: Final[str] = "elementor-after.png"


def get_checking_dir(fix_folder: str, page_slug: str, screen: str) -> Path:
    """Return the checking directory for one page on one screen."""
    folder = Path(fix_folder or CheckingFolderConstants.FOLDER_DEFAULT)
    target_dir = folder / page_slug / screen
    target_dir.mkdir(parents=True, exist_ok=True)
    return target_dir


def copy_summary_viewer(fix_folder: str) -> Path:
    """Copy the viewer template into the fix folder as comparison-viewer.html."""
    folder = Path(fix_folder or CheckingFolderConstants.FOLDER_DEFAULT)
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / CheckingFolderConstants.VIEWER_FILE
    shutil.copyfile(Path(CheckingFolderConstants.VIEWER_TEMPLATE), target)
    return target
```

### 4.12 Base Computed-Style Reader (`scripts/computed_style_reader.py`)

Reads one element's browser-resolved styles from the base and Elementor pages (Playwright `getComputedStyle`), records the winning rule and the actual font file, and reports whether the Elementor element matches base. A fix counts only when the computed styles match.

```python
#!/usr/bin/env python3
"""
computed_style_reader.py — Base Computed-Style Reader.
Reads the font the browser actually renders, the winning rule, and the
technique base uses, so a fix copies base instead of guessing.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Final


class ComputedStyleConstants:
    """Canonical computed-style property and script constants."""
    FONT_FAMILY: Final[str] = "font-family"
    FONT_WEIGHT: Final[str] = "font-weight"
    FONT_SIZE: Final[str] = "font-size"
    LINE_HEIGHT: Final[str] = "line-height"
    DISPLAY: Final[str] = "display"
    BACKGROUND_CLIP: Final[str] = "background-clip"
    COLOR: Final[str] = "color"
    JS_FONT_FAMILY: Final[str] = "fontFamily"
    JS_FONT_WEIGHT: Final[str] = "fontWeight"
    JS_FONT_SIZE: Final[str] = "fontSize"
    JS_LINE_HEIGHT: Final[str] = "lineHeight"
    JS_DISPLAY: Final[str] = "display"
    JS_BACKGROUND_CLIP: Final[str] = "backgroundClip"
    JS_COLOR: Final[str] = "color"
    SCRIPT: Final[str] = (
        "(selector) => {"
        " const el = document.querySelector(selector);"
        " if (!el) return null;"
        " const cs = getComputedStyle(el);"
        " return { fontFamily: cs.fontFamily, fontWeight: cs.fontWeight,"
        " fontSize: cs.fontSize, lineHeight: cs.lineHeight,"
        " display: cs.display, backgroundClip: cs.backgroundClip,"
        " color: cs.color }; }"
    )


@dataclass(frozen=True)
class ComputedStyle:
    """Browser-resolved styles for one element on one site."""
    selector: str
    font_family: str
    font_weight: str
    font_size: str
    line_height: str
    display: str
    background_clip: str
    color: str
    winning_rule: str
    font_file: str

    def matches(self, other: ComputedStyle) -> bool:
        """Return True when every computed value equals the other element's."""
        return (
            self.font_family == other.font_family
            and self.font_weight == other.font_weight
            and self.font_size == other.font_size
            and self.line_height == other.line_height
            and self.display == other.display
            and self.background_clip == other.background_clip
            and self.color == other.color
        )


def read_computed_style(page, selector: str) -> dict[str, str]:
    """Read one element's computed styles from a live browser page."""
    raw = page.evaluate(ComputedStyleConstants.SCRIPT, selector)
    if raw is None:
        raise ValueError(f"No element matches selector '{selector}'")
    return raw


def build_computed_style(selector: str, raw: dict[str, str], winning_rule: str, font_file: str) -> ComputedStyle:
    """Build a ComputedStyle from raw browser values plus the winning rule."""
    keys = ComputedStyleConstants
    return ComputedStyle(
        selector=selector,
        font_family=raw[keys.JS_FONT_FAMILY],
        font_weight=raw[keys.JS_FONT_WEIGHT],
        font_size=raw[keys.JS_FONT_SIZE],
        line_height=raw[keys.JS_LINE_HEIGHT],
        display=raw[keys.JS_DISPLAY],
        background_clip=raw[keys.JS_BACKGROUND_CLIP],
        color=raw[keys.JS_COLOR],
        winning_rule=winning_rule,
        font_file=font_file,
    )


def build_rca_line(base: ComputedStyle, target: ComputedStyle) -> str:
    """Return one RCA line: the winning rule on base vs the losing rule on target."""
    return (
        f"Base wins with '{base.winning_rule}' "
        f"({base.font_family}, {base.display}); "
        f"target loses with '{target.winning_rule}' "
        f"({target.font_family}, {target.display})."
    )
```

### 4.12A Playwright Live Parity, Pseudo-Element, Timed Opacity & Hover Inspector (`scripts/playwright_inspector.py`)

Replaces static HTML fetching and legacy Selenium/WebDriver with **Playwright (`sync_playwright`, NEVER Selenium)** so every section is measured **after scrolling `.e-lazyloaded` into view**, across rest, hover (`::before`/`::after` + `--mx`/`--my`), inner gradient spans, and timed opacity loops:

```python
#!/usr/bin/env python3
"""
playwright_inspector.py — Playwright Multi-Layer Style, Hover & Timed Animation Probe.
Scrolls incrementally for .e-lazyloaded hydration before sampling computed styles,
pseudo-elements (::before/::after), inner gradient spans, and timed opacity cycles.
"""
from __future__ import annotations

import time
from contextlib import contextmanager
from typing import Any, Iterator

JS_SCROLL_HYDRATE = """
async () => {
  const h = Math.max(document.body.scrollHeight, document.documentElement.scrollHeight);
  for (let y = 0; y <= h; y += 400) {
    window.scrollTo(0, y);
    await new Promise(r => setTimeout(r, 140));
  }
  window.scrollTo(0, 0);
  await new Promise(r => setTimeout(r, 250));
  return { height: h, lazyLoaded: document.querySelectorAll('.e-lazyloaded').length };
}
"""

JS_INSPECT_NODE_AND_PSEUDOS = """
(selector) => {
  const el = document.querySelector(selector);
  if (!el) return null;
  el.scrollIntoView({ behavior: 'instant', block: 'center' });
  const cs = getComputedStyle(el);
  const b = getComputedStyle(el, '::before');
  const a = getComputedStyle(el, '::after');
  const spans = [...el.querySelectorAll('span, em')].map(s => {
    const ss = getComputedStyle(s);
    return { text: (s.textContent || '').trim(), bgImg: ss.backgroundImage, bgClip: ss.backgroundClip || ss.webkitBackgroundClip, bgSize: ss.backgroundSize };
  });
  return {
    rect: el.getBoundingClientRect().toJSON(),
    self: { fontFamily: cs.fontFamily, fontSize: cs.fontSize, color: cs.color, opacity: cs.opacity, overflow: cs.overflow, backgroundImage: cs.backgroundImage },
    before: { borderWidth: b.borderWidth, transform: b.transform, opacity: b.opacity, backgroundImage: b.backgroundImage },
    after: { borderWidth: a.borderWidth, transform: a.transform, opacity: a.opacity, backgroundImage: a.backgroundImage },
    spans
  };
}
"""


@contextmanager
def open_stealth_playwright_page(width: int = 1440, height: int = 900, is_headless: bool = True) -> Iterator[Any]:
    """Open Chromium via Playwright with navigator.webdriver cleared for staging WAF parity."""
    from playwright.sync_api import sync_playwright

    with sync_playwright() as pw:
        try:
            browser = pw.chromium.launch(channel="chrome", headless=is_headless)
        except Exception:
            browser = pw.chromium.launch(headless=is_headless)
        try:
            ctx = browser.new_context(viewport={"width": width, "height": height})
            ctx.add_init_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined});")
            page = ctx.new_page()
            yield page
        finally:
            browser.close()


def wait_and_hydrate_elementor_page(page: Any, url: str) -> dict[str, Any]:
    """Load page via Playwright and scroll incrementally until Elementor .e-lazyloaded activates."""
    page.goto(url, wait_until="domcontentloaded", timeout=30000)
    page.wait_for_selector("h1, h2, section, .elementor", timeout=15000)
    return page.evaluate(JS_SCROLL_HYDRATE)


def capture_full_page_playwright(url: str, out_png: str, width: int = 1440, height: int = 900) -> None:
    """Hydrate page, hide sticky headers if needed, and capture full-page Playwright PNG."""
    with open_stealth_playwright_page(width, height) as page:
        wait_and_hydrate_elementor_page(page, url)
        page.screenshot(path=out_png, full_page=True)


def sample_timed_opacity(page: Any, row_selector: str, duration_ms: int = 10000, step_ms: int = 250) -> list[list[float]]:
    """Sample opacity over time at 250ms cadence so timed highlights are never missed by static checks."""
    samples: list[list[float]] = []
    deadline = time.time() + (duration_ms / 1000.0)
    while time.time() < deadline:
        vals = page.evaluate("(sel) => [...document.querySelectorAll(sel)].map(n => parseFloat(getComputedStyle(n).opacity || '1'))", row_selector)
        samples.append(vals)
        time.sleep(step_ms / 1000.0)
    return samples
```

### 4.13 Four-Layer Deep Diff Engine (`scripts/deep_diff.py`)

Runs the four diff layers for one page on one screen — browser pixels, live CSS, HTML structure, and JavaScript behaviour — and records every layer's finding with its root cause in the CSV `issue` / `notes` columns.

```python
#!/usr/bin/env python3
"""
deep_diff.py — Four-Layer Deep Diff Engine.
Compares base vs Elementor on pixels, live CSS, HTML structure, and
JavaScript behaviour, and records every finding with its root cause.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Final


class DiffLayer(str, Enum):
    """The four diff layers, in evaluation order."""
    PIXELS = "pixels"
    LIVE_CSS = "live-css"
    HTML = "html"
    JAVASCRIPT = "javascript"


class DeepDiffConstants:
    """Canonical deep-diff constants."""
    PASS_SCORE: Final[float] = 0.0
    JS_TRIGGERS: Final[tuple[str, ...]] = ("hover", "click", "focus")
    JS_TIMING_TOLERANCE_MS: Final[int] = 50


@dataclass(frozen=True)
class LayerFinding:
    """One finding from one diff layer, with its root cause."""
    layer: DiffLayer
    page_slug: str
    screen: str
    is_match: bool
    detail: str
    root_cause: str

    def to_issue_text(self) -> str:
        """Return the CSV issue text for this finding."""
        return f"[{self.layer.value}] {self.detail} Root cause: {self.root_cause}"


def is_layer_pass(findings: list[LayerFinding], layer: DiffLayer) -> bool:
    """Return True when every finding in one layer matches."""
    layer_findings = [item for item in findings if item.layer == layer]
    return all(item.is_match for item in layer_findings)


def is_page_pass(findings: list[LayerFinding]) -> bool:
    """Return True when all four layers pass for the page."""
    return all(is_layer_pass(findings, layer) for layer in DiffLayer)


def build_js_comparison(page_slug: str, screen: str, interaction: str, base_ms: int, target_ms: int) -> LayerFinding:
    """Compare one JS interaction's timing between base and target."""
    tolerance = DeepDiffConstants.JS_TIMING_TOLERANCE_MS
    has_matching_timing = abs(base_ms - target_ms) <= tolerance
    detail = f"JS '{interaction}' timing base {base_ms}ms vs target {target_ms}ms"
    cause = "timing matches" if has_matching_timing else "timing differs"
    return LayerFinding(
        layer=DiffLayer.JAVASCRIPT,
        page_slug=page_slug,
        screen=screen,
        is_match=has_matching_timing,
        detail=detail,
        root_cause=cause,
    )
```

### 4.14 Screenshot-Capture Gate (`scripts/capture_gate.py`)

Proves screenshot capture works with a real screenshot from the target site before the loop starts. Detects proxy / tunnel failure and reports the capture path that works, so the loop never iterates blind on missing or stale screenshots.

```python
#!/usr/bin/env python3
"""
capture_gate.py — Screenshot-Capture Gate.
Proves a real screenshot can be captured from the target site before the
loop starts, and reports which capture path works.
"""
from __future__ import annotations

from enum import Enum
from pathlib import Path
from typing import Final


class CapturePath(str, Enum):
    """The capture paths the gate tries, in order."""
    LOCAL_BROWSER = "local-browser"
    CLOUD_BROWSER = "cloud-browser"
    LOCAL_COPY = "local-copy"


class CaptureGateConstants:
    """Canonical capture-gate constants."""
    FOLDER_DEFAULT: Final[str] = "05-elementor-fix"
    PROOF_FILE: Final[str] = "capture-proof.png"
    TUNNEL_ERROR: Final[str] = "ERR_TUNNEL_CONNECTION_FAILED"
    MIN_PROOF_BYTES: Final[int] = 1024


def is_real_screenshot(path: Path) -> bool:
    """Return True when the proof file is a real, non-empty screenshot."""
    if path.exists() is False:
        return False
    return path.stat().st_size >= CaptureGateConstants.MIN_PROOF_BYTES


def build_proof_path(fix_folder: str, page_slug: str) -> Path:
    """Return the proof-screenshot path for one page."""
    folder = Path(fix_folder or CaptureGateConstants.FOLDER_DEFAULT)
    return folder / page_slug / CaptureGateConstants.PROOF_FILE


def is_tunnel_failure(error_text: str) -> bool:
    """Return True when the error text names the proxy / tunnel failure."""
    return CaptureGateConstants.TUNNEL_ERROR in error_text


def pick_fallback_path(failed_path: CapturePath) -> CapturePath:
    """Return the next capture path after one path fails."""
    order = list(CapturePath)
    failed_index = order.index(failed_path)
    if failed_index + 1 >= len(order):
        return failed_path
    return order[failed_index + 1]


def prove_playwright_capture_gate(url: str, fix_folder: str, page_slug: str) -> Path:
    """Prove Playwright captures a real non-empty PNG from target URL before loop iteration begins."""
    from playwright.sync_api import sync_playwright

    proof_path = build_proof_path(fix_folder, page_slug)
    proof_path.parent.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True)
        try:
            ctx = browser.new_context(viewport={"width": 1440, "height": 900})
            ctx.add_init_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined});")
            page = ctx.new_page()
            page.goto(url, wait_until="domcontentloaded", timeout=30000)
            page.wait_for_selector("h1, h2, section, .elementor", timeout=15000)
            page.screenshot(path=str(proof_path), full_page=False)
        finally:
            browser.close()
    if is_real_screenshot(proof_path) is False:
        raise RuntimeError(f"Capture gate failed: empty or missing proof screenshot at {proof_path}")
    return proof_path
```

### 4.15 DOM Section & Layout Inspection (`scripts/html_section_query.py`)

Inspect rendered HTML structure and header/section CSS classes from the base website (`GET` read-only) and cache structured JSON under `data/sections/<slug>.json`. (Named-module reference: the full module lives in the companion gist, §3A; the contract below is canonical.)

```python
#!/usr/bin/env python3
"""
html_section_query.py — DOM Section & Layout Inspector.
Reads rendered HTML from the read-only base site, extracts section and
header/menu structure with CSS classes, and caches it as JSON.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Final


class SectionQueryConstants:
    """Canonical section-cache constants."""
    CACHE_DIR: Final[str] = "data/sections"
    FILE_SUFFIX: Final[str] = ".json"


def get_cache_path(page_slug: str) -> Path:
    """Return the JSON cache path for one page slug."""
    cache_dir = Path(SectionQueryConstants.CACHE_DIR)
    cache_dir.mkdir(parents=True, exist_ok=True)
    return cache_dir / f"{page_slug}{SectionQueryConstants.FILE_SUFFIX}"


def build_section_record(page_slug: str, sections: list[dict[str, Any]]) -> dict[str, Any]:
    """Build the cache record for one inspected page."""
    return {"page_slug": page_slug, "sections": sections}


def save_section_cache(page_slug: str, sections: list[dict[str, Any]]) -> Path:
    """Save the inspected section structure to the JSON cache."""
    cache_path = get_cache_path(page_slug)
    record = build_section_record(page_slug, sections)
    with open(cache_path, "w", encoding=EncodingConstants.UTF8) as handle:
        json.dump(record, handle, indent=2)
    return cache_path


def load_section_cache(page_slug: str) -> dict[str, Any]:
    """Load the cached section structure for one page slug."""
    cache_path = get_cache_path(page_slug)
    with open(cache_path, "r", encoding=EncodingConstants.UTF8) as handle:
        return json.load(handle)
```

### 4.16 Elementor AST Modifier & Validator (`scripts/elementor_component_modifier.py`)

Patch Flexbox containers and widget settings inside `_elementor_data`, always running `validate_elementor_ast()` before posting the mutated AST and after editing. A failed AST check stops the run before any write (§1A.3).

```python
#!/usr/bin/env python3
"""
elementor_component_modifier.py — Elementor AST Modifier & Validator.
Patches _elementor_data containers and widget settings, validating the
AST before every REST post so a corrupt edit never reaches the site.
"""
from __future__ import annotations

from typing import Any, Final


class AstConstants:
    """Canonical Elementor AST key constants."""
    ELEMENTS: Final[str] = "elements"
    SETTINGS: Final[str] = "settings"
    WIDGET_TYPE: Final[str] = "widgetType"


def is_valid_element(node: Any) -> bool:
    """Return True when one AST node has the required shape."""
    has_dict = isinstance(node, dict)
    if has_dict is False:
        return False
    has_elements = AstConstants.ELEMENTS in node
    has_settings = AstConstants.SETTINGS in node
    return has_elements and has_settings


def validate_elementor_ast(ast: Any) -> bool:
    """Return True only when every node in the AST has the required shape."""
    has_list = isinstance(ast, list)
    if has_list is False:
        return False
    return all(is_valid_element(node) for node in ast)


def apply_ast_patch_safely(ast: list[dict[str, Any]], patch: dict[str, Any]) -> list[dict[str, Any]]:
    """Apply one patch to the AST only when the result still validates."""
    has_valid_input = validate_elementor_ast(ast)
    if has_valid_input is False:
        raise ValueError("Refusing to patch: input AST failed validation.")
    patched = [dict(node, **patch) for node in ast]
    has_valid_output = validate_elementor_ast(patched)
    if has_valid_output is False:
        raise ValueError("Refusing to post: patched AST failed validation.")
    return patched
```

---

### 4.17 Production Field-Tested Elementor RCAs, Decision Rules & Winning Examples

> Synthesized from real 51+ page Elementor parity passes (`99%–99.4%+` pixel & interactive match) so any AI agent diagnoses the true root cause in 1 pass instead of guessing blindly.

#### A. Decision Framework (Follow in Strict Order Before Writing Backend Edits)

1. **Decision 1 — Prototype in Live Playwright DOM First, Commit Second:** Never edit `_elementor_data` or global Code Snippets blindly on guesses. Attach semantic section/component classes (`.sec-hero`, `.card-award`), inject a temporary `<style id="live-prototype">` tag inside Playwright, prove computed styles + bounding boxes + hover transforms + scroll animations match Base, log every edit to `reports/mutation_stacks/`, and **only then** persist classes (`css_classes` for containers, `_css_classes` for widgets) and CSS to the snippet/backend.
2. **Decision 2 — Always Scroll & Wait for `.e-lazyloaded` Before Measuring (`RCA-18`):** Elementor enforces `.e-con.e-parent:nth-of-type(n+3):not(.e-lazyloaded) * { background-image: none !important }`. Any gradient or background read BEFORE scrolling the container into view falsely reads `"none"` even after a valid CSS fix is deployed. Always run `JS_SCROLL_HYDRATE` in Playwright first.
3. **Decision 3 — Sample the Exact DOM Node & CSS Property Where the Effect Lives (`RCA-17`, `RCA-1`, `RCA-69-01`):**
   - Heading gradients live on **inner `<span>` / `<em>` nodes** (`backgroundImage`, `backgroundClip`), never on `getComputedStyle(h2).color`. Select spans by text content, never index `[0]` (an outer wrapper span paints behind an inner `<em>` overhang if `:has(> em)` skips the wrapper — `RCA-20`).
   - Timed highlights/shimmers live on **`opacity` + `::before`/`::after` + inset-0 overlay layers**, not static `li.backgroundColor` (`RCA-1`). Sample over `>= 10s` at `250ms` + a 4s hover phase to test pause-on-hover.
   - Footer/section borders often live on the **first full-width inner `.e-con`** rather than `<footer class="...">` itself (`RCA-69-01`). Pixel-check the edge row before stacking a duplicate border.
   - If Base appears wrong vs canonical React/HTML source on 1 legacy page (`RCA-69-02`), NEVER push a breaking change across 80 healthy pages to match 1 stale base page — document as `base-stale`.

#### B. Concrete Root Causes, Failed Guesses & Winning Elementor Fixes

| Defect Pattern | Why First Fixes Failed (Root Cause) | Winning Fix Example |
| :--- | :--- | :--- |
| **Invisible `1px` / `2px` Card Border Sweeps** (`card-hover`) | Elementor `.e-con::before` inherits `border: 1px solid #e2e8f0` with `box-sizing: border-box`; a `1px` top border on all sides consumes 100% of the box, leaving `0px` for `background: linear-gradient(...)`. | Explicitly reset `border: 0 !important; outline: 0 !important; box-shadow: none !important; margin: 0 !important;` on `.e-con::before`, keeping `isolation: isolate` on card & `z-index: 2` on `.e-con > .e-con-inner`. |
| **Broken Gradient Heading Shimmer** (`RCA-17`, `#23`, `#37`) | (1) Global styles `.elementor-heading-title span { background: linear-gradient(135deg,...)!important }` override `<span>`; (2) `background:` shorthand resets `background-size` to `auto`; (3) `!important` on `background-position` stops `@keyframes`. | Use `<em class="shared-gradient-text">` (or style both wrapper span & `em`), use `background-image:` (never shorthand `background:`) + `background-size: 200% 100% !important`, and animate `200% 0 -> -200% 0` without `!important` on `background-position`. |
| **Full-Bleed Hero Boxed to `~1200px`** (`RCA-1`) | Astra theme `.ast-container` caps width with side gutters even when Elementor container is full width. | Set Astra post meta `ast-site-content-layout: page-builder` or page-scoped `.ast-container { max-width: 100% !important; width: 100% !important; padding: 0 !important; }`. |
| **Inflated Card Heights / Switch Rows** | `.e-con > .e-con-inner` injects `28px`/`80px` default padding, and `h4`/`p` inherit `1.5em` bottom margin. | Reset `.e-con > .e-con-inner { padding: 0 !important; }`, zero out heading/text margins inside compact cards, pin bottom card links via `margin-top: auto`. |
| **Button Text Hidden by Hover Fill** (`PR-005`) | Sliding `::before` `scaleY(1)` fill sits above button background with higher/equal stacking or `z-index: -1` puts it behind opaque button body. | Put `isolation: isolate` on anchor, `z-index: 1` on `::before` fill (`transform-origin: bottom center`), and `position: relative; z-index: 2` on `.elementor-button-text`. |
| **Code Snippets SPA Dropping Edits + Stale CSS** (`PR-010`) | CodeMirror 6 / React 18 SPA ignores DOM text injection on `Save Changes`; clearing SpeedyCache alone leaves compiled `/uploads/elementor/css/*.css` stale. | Deploy via authenticated REST `POST /wp-json/code-snippets/v1/snippets/<id>` (`X-WP-Nonce`) + execute **Atomic Dual-Purge** (`elementor_clear_cache` AJAX / `#elementor-clear-cache-submit` + `speedycache_delete_cache`). |
| **Menu Fade Stalling + Dashed Arrow Artifacts** | CSS `:hover + display: none` snaps shut instead of fading, and mouse crossing gap drops hover; PNG workflow arrows pixelate. | Use JS hover-intent + invisible `::before` hover bridge (`0.4s` fade), and replace arrow PNGs with inline `<svg>` linear-gradient paths driven by scroll `--wf-op`/`--wf-scale` + `prefers-reduced-motion`. |
| **Sticky Header Offset / AST Key Mismatch** (`RCA-19`) | Elementor sticky header height only resolves at runtime (`~72px`); `_elementor_data` containers store classes in `css_classes` while widgets use `_css_classes`. | Measure live sticky height in Playwright to set hero negative offset, always inspect `st.get("css_classes") or st.get("_css_classes")`, and use key `html` (not `editor`) on HTML widgets. |

> **Page-Isolation Invariant:** Scope every CSS rule under `body.page-id-<ID> .elementor-<ID>` and prefix section tokens with `data-id` so fixing a `18px` stat label in Section 12 never halves a `36px` hero KPI in Section 2.

---

## 🏆 5. 100/100 Evaluation Rubric

| Criterion | Points | Verification Standard |
| :--- | :---: | :--- |
| **Prerequisites Gate** | 5 | Explicit confirmation of Python prompt and WP actions prompt learning (50 steps). |
| **Ownership & Read-Only Guard** | 5 | First-party ownership confirmed (our own websites); base site write-locked (`GET` + screenshots only, `ReadOnlySiteClient(is_read_only=True)`). |
| **URL & Scope Ingestion** | 5 | Operator explicitly asked for and provided both original and target website URLs. |
| **RSA Credential Vault (`credentials.db`)** | 5 | Credentials RSA-OAEP SHA-256 encrypted in `credentials.db`; `.gitignore` asserted before the vault is created; automatically reused once 1st is successful. |
| **Local Filesystem CSS & Backups** | 10 | CSS saved in `css/`; post/single page backups saved in `backups/<site>/<page>/before/` & `after/` as a SECONDARY safety net (the PUBLIC `-old` clone is authoritative); `validate_elementor_ast()` runs before every `_elementor_data` post. |
| **Multi-Screen Matrix (`screens.json`)** | 10 | Complete JSON schema defining 9 viewport sizes with kebab-case ids (Desktop, Tablet V/H, Mobile Landing/Tab/Landscape). |
| **Iterative Comparison Loop (hundreds until 100%)** | 5 | Active loop running HUNDREDS of iterations until diff is 0% on EVERY screen; homepage first when no slug is given; restarts if the cap is hit below 100%. |
| **Side-by-Side All-Screens Comparison** | 10 | Base vs Elementor compared side by side per screen per page every iteration; never a single-screen or single-page check. |
| **Public Invariant + -Old Clone Backup** | 10 | Every modified/created page `status` `publish` and Elementor-visible; PUBLIC `-old` clone (slug + `-old`, title `<Title> - Old Backup`) created before the first mutation; original modified in place with its slug unchanged. |
| **CSV Tracking + Checking Folder + Viewer** | 10 | One CSV row per page per screen in `05-elementor-fix/elementor-comparison.csv` (15 columns), updated every iteration; checking folder holds `base.png`, `elementor-before.png`, `elementor-after.png` per page per screen; `comparison-viewer.html` current, with per-row issue field, status selector, and copy button. |
| **Base-Truth Investigation + Four-Layer Deep Diff + Capture Gate** | 10 | Every fix preceded by a base computed-style read (winning rule + actual font + exact technique identified); diff covers pixels, live CSS, HTML, and JS behaviour on every page on every screen; capture proven with a real screenshot before the loop starts. |
| **Zero Git Bloat & Screenshot Rotation** | 5 | `.gitignore` active; transient screenshots purged each iteration; `05-elementor-fix/` never purged. |
| **Conversation Ledger & Telemetry** | 5 | Sequential descriptive conversation files with `conversations/README.md` ledger (`File Path`, `Type`, `Lines Read`, `Timestamp UTC`, `Architectural Insight`); 5-minute emoji updates as in-run output only. |
| **AI Memory & Struggle Point RCA** | 5 | Complete retrospective documented in `.ai-memory/` recording struggles, root causes, and solutions. |
| **Total** | **100** | **Ready for autonomous copy-paste execution anywhere.** |

---

## 👥 6. Operator Interrogation & Dual-Site Parameters Contract

Before executing any network requests or modifying Elementor widgets, the AI MUST explicitly query the user in the following exact format:

```text
Format for asking to the user

(base website, readonly)
url:

user:

password:


(elementor website, target and modify)
url:

user:

password:
```

### Parameter Contract, Security & Credential Vault Rules:
1. **Base Website (Read-Only Benchmark):**
   - **`url`**: Fully qualified URL of the reference website/page.
   - **`user`**: WordPress username for the base site.
   - **`password`**: WordPress user password for the base site, used ONLY for session login via `/wp-login.php` (cookie session + `X-WP-Nonce`). Application Passwords are NOT accepted: an Application Password cannot log in via the interactive `/wp-login.php` web form.
   - **Invariant:** Strictly read-only (`GET` calls only). The AI must NEVER execute `POST`, `PUT`, or `DELETE` requests against the base website. Used solely to inspect layout, capture reference screenshots, and extract media assets. The base client is read-only guarded (`ReadOnlySiteClient(is_read_only=True)`).
2. **Elementor Website (Target & Modify):**
   - **`url`**: Fully qualified URL of the target WordPress/Elementor site undergoing modification.
   - **`user`**: WordPress username for the target site.
   - **`password`**: WordPress user password for the target site, used ONLY for session login via `/wp-login.php` (cookie session + `X-WP-Nonce`). A user password gets `401 rest_not_logged_in` on REST HTTP Basic Auth, so session login is the method — never Basic Auth with the user password, never an Application Password.
   - **Invariant:** Target of modifications. The AI MUST create a PUBLIC "-old" clone backup (slug + `-old`, title `<Title> - Old Backup`, `status` `publish`) recorded in `backups.json` AND in `elementor-comparison.csv`, AND a filesystem snapshot in `backups/<site_slug>/<page_slug>-<page_id>/before/` (secondary safety net only), BEFORE modifying any post, page, or postmeta. The ORIGINAL is then modified in place — its slug NEVER changes — and stays PUBLIC (`status` `publish`, Elementor-visible). NEVER create a draft backup.
3. **RSA Credential Storage & Reuse Flow:**
   - On the first successful connection to the sites, the passwords are RSA-OAEP SHA-256 encrypted with the vault in §4.2 and saved into local SQLite database `credentials.db` in table `Credentials`, only after `assert_gitignore_protects_secrets()` confirms `.gitignore` protects the vault and key material.
   - On all future loops, iterations, and subsequent pages, credentials are automatically loaded from `credentials.db` without repeatedly prompting the user.

### Page Order, Tracking & Reporting Contract (v1.1.0):

4. **Homepage Default & Page Order:**
   - If the operator gives NO specific slug for the base and Elementor sites, start with the HOMEPAGE first, bring it to 100% on ALL screens, then proceed page by page (sitemap / navigation order).
   - NEVER declare the run done until EVERY page reaches diff 0% on EVERY screen.
5. **CSV Tracking:**
   - Every page on every screen is tracked in `<elementor-fix-folder>/elementor-comparison.csv` (default `05-elementor-fix/elementor-comparison.csv`), one row per page per screen, updated every iteration (see §1A.4).
6. **Checking Folder:**
   - Screenshots live per page per screen in `<elementor-fix-folder>/<page-slug>/<screen>/` as `base.png`, `elementor-before.png`, and `elementor-after.png` (see §1A.5). This folder is NEVER purged.
7. **Summary Viewer:**
   - `01-prompts/34-wordpress-modification/03-elementor-comparison-viewer.html` is copied to `<elementor-fix-folder>/comparison-viewer.html` (default `05-elementor-fix/comparison-viewer.html`), filled from the CSV, and kept current (see §1A.6). The operator opens it locally (`file://`) and pastes back per-row reports; the agent acts on them by slug, screen, and issue text in the next iteration.
8. **Default Slug Resolution Order:**
   - Use the operator-provided slug first; else resolve the homepage via `page_on_front`, then slug `home`, then `/`; if none resolves, pause cleanly and ask the site owner rather than guessing a slug. (Complements Ambiguity 11: when the front page has no slug, the CSV records `homepage`.)
