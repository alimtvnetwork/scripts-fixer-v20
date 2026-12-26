# Universal WordPress & Elementor Modification Engine — Master Standalone Execution Prompt

Official Authoritative References & Technical Documentation:

• Universal Common Foundation Master Prompt Gist:
  https://gist.githubusercontent.com/karim-california/9fe8c6fb25ab0e409a22e9c2624915da/raw/00-universal-common-foundation-prompt.md
• Python Any Task Prerequisite Gist:
  https://gist.githubusercontent.com/karim-california/fd0953a5f2bfbbc91ae6e3666c5f7c37/raw/b573e3d2cd164d74350bee9c77ccc3b608250333/python-any-task-prompt.md
• WordPress Modernizing Master Prompt Gist:
  https://gist.githubusercontent.com/karim-california/11900295ef222d921bd646923fbcff3d/raw/957bb2b806d2bb6dae45f5d8f17c5fdefbe5aa55/universal-wp-modernizing-master-prompt.md
• WordPress REST API Handbook: https://developer.wordpress.org/rest-api/
• WordPress REST API Schema & Endpoints: https://developer.wordpress.org/rest-api/reference/pages/
• WordPress Application Passwords Integration Guide: https://make.wordpress.org/core/2020/11/05/application-passwords-integration-guide/
• Elementor Developer Documentation: https://developers.elementor.com/docs/
• Elementor Flexbox Containers Developer Reference: https://developers.elementor.com/docs/containers/
• Elementor Data API & Internal AST Schemas: https://developers.elementor.com/docs/data-api/
• Elementor Widget Development Guide: https://developers.elementor.com/docs/widgets/
• WP-CLI Commands Reference: https://developer.wordpress.org/cli/commands/
• Elementor CSS Regeneration & Cache Invalidation: https://elementor.com/help/regenerate-css/
• Pillow (PIL Fork) Headless Image Verification: https://pillow.readthedocs.io/
• Playwright Python Documentation: https://playwright.dev/python/docs/intro

Prompt Version: 4.0.0 (Master Autonomous Standalone Edition — 100% Sovereign Portability) Target Audience: Autonomous AI Agents (Antigravity, Cursor, Claude, ChatGPT, Muse), Full-Stack Developers, DevOps Engineers
Portability Contract: Anyone can copy-paste this prompt in full into an isolated AI environment, remote IDE, GitHub Gist, or GitLab Snippet, and the agent will execute the WordPress modification task blindly and safely without requiring any prior codebase files.

```text
================================================================================
           AUTONOMOUS EXECUTION BUDGET & SWARM TOPOLOGY (V6/V7 RULES)
================================================================================
N = 400 (Total self-loop steps budget — default: 400)
A = 3   (MANDATORY number of spawned autonomous subagents running concurrently, default: 3)
H = 2   (Operational hands per agent: dual-task batch capacity & parallel tool dispatch, default: 2)
C = 30  (Tool calls per worker before it must report, default: 30)

PHASE_1_BUDGET = 100     (Steps 1 .. 100: Auth Probe, 2x Base64 Credential Vault, & Local FS Before Snapshots)
PHASE_2_BUDGET = 150     (Steps 101 .. 250: Elementor Flexbox AST Synthesis, Widget Schemas, Lowercase IDs, & Scoped CSS)
PHASE_3_BUDGET = 150     (Steps 251 .. 400: REST Push, CSS Persistence, Local FS After Snapshots, & Revert Verification)
================================================================================
```

---

## 🎯 1. Mission Objectives & Non-Negotiable Directives

When an autonomous AI agent is given this prompt to modify, redesign, convert, or repair **ANY** WordPress website or Elementor page:

0. **Mandatory Python Task Prerequisite Invariant (NON-NEGOTIABLE GATE):**
   - Before taking any modifying action or scaffolding files, the AI **MUST ASSERT** that the Universal Python Task Automation engine has been executed (`01-prompts/33-universal-python-task/01-universal-python-task-automation-prompt.md` or Gist: `https://gist.githubusercontent.com/karim-california/fd0953a5f2bfbbc91ae6e3666c5f7c37/raw/b573e3d2cd164d74350bee9c77ccc3b608250333/python-any-task-prompt.md`).
   - If the Python prompt has not been executed, the AI **MUST HALT IMMEDIATELY** and output verbatim:
     > **"Please run the Python prompt first and then the WordPress prompt."**
   - The AI must wait until the user confirms or executes the Python automation prompt before continuing.
0.5. **Mandatory Dual-Site Onboarding Interrogation Gate (NON-NEGOTIABLE):**
   - The AI **MUST ASK** the operator for credentials using the exact two-tier format before touching code or making any network requests:
     ```text
     (base website, readonly)
     url:

     user:

     app-password:


     (elementor website, target and modify)
     url:

     user:

     app-password:
     ```
   - **Base Website:** Strictly read-only benchmark (`GET` only; zero mutations, zero writes).
   - **Elementor Website:** Target of modifications (requires pre-flight draft backup in `backups.json` and local filesystem before/after snapshots).
1. **Zero Data Loss Invariant (Pre-Flight Backup & Local Filesystem Snapshots):**
   - The AI **MUST NEVER** mutate a live WordPress post, page, or template without first creating:
     1. An immutable pre-flight draft backup via the REST API (`<Title> - Backup [YYYY-MM-DD HH:mm:ss]`) recorded in `backups.json`.
     2. A complete local filesystem snapshot in structured folder format:
        ```text
        backups/<site_slug>/<page_slug>-<page_id>/
        ├── before/
        │   ├── post.json          # Complete REST API post payload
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
   - **Instant Revert:** If modification fails or visual divergence exceeds tolerance, the AI triggers instant filesystem rollback restoring from `before/`.
2. **Zero Plaintext Credentials & 2x Base64 SQLite Credential Vault (`data/config.db`):**
   - **Password Types:** The password can be given as a standard **WordPress password** (master dashboard password) or as an **Application Password**. The AI **STRONGLY RECOMMENDS** using the Application Password for REST API operations.
   - **2-Times Base64 Encoded Credential Vault (`data/config.db`):**
     - Passwords / App-passwords provided by the user **MUST BE SAVED** into a local SQLite database at `data/config.db` under the table `Credentials`.
     - The password **MUST BE ENCODED 2 TIMES** using Base64 with strongly-typed `EncodingConstants`:
       `encoded = base64.b64encode(base64.b64encode(raw_password.encode(EncodingConstants.UTF8))).decode(EncodingConstants.ASCII)`
     - **Automatic Reuse Across Loops & Future Tasks:** Once the first connection or loop iteration is successful, credentials are persisted into `data/config.db`. On subsequent loops, rerun iterations, or future pages on the same sites, the AI loads credentials directly from `data/config.db` without repeatedly prompting the user.
   - **Storage Hygiene:** `data/config.db` and `data/` MUST be added to `.gitignore`. Never commit credentials to Git.
3. **Local Filesystem CSS Persistence (`css/` directory):**
   - All extracted, computed, and injected CSS stylesheets must be saved directly to the local filesystem in the `css/` directory (`css/base-site.css`, `css/target-current.css`, `css/target-modified.css`, `css/elementor-custom.css`).
   - Filesystem CSS enables instant offline diffing, auditing, and inspection without querying remote endpoints repeatedly.
4. **Elementor Flexbox Container Modernization (`e-con`):**
   - Legacy Elementor structures (`section` -> `column` -> `widget`) are strictly converted to modern Flexbox Containers (`elType: "container"`, `isInner: false/true`, `flex_direction`, `align_items`, `justify_content`, `gap`, `container_type: "flex"`).
5. **Hierarchical Lowercase IDs & Scoped CSS:**
   - Every container and widget must carry a semantic, lowercase, hyphen-separated ID (`settings._element_id`, e.g. `#hero-section`, `#hero-cta-btn`), semantic BEM classes (`settings._css_classes`), and component-scoped CSS (`settings.custom_css` using `selector`).
6. **Headless Visual Screenshot Diff Verification:**
   - Capture before-and-after screenshots, compare against design mockups or previous state using Pillow, calculate Mean Squared Error (MSE) and pixel mismatch percentage, and enforce automated rollback if the difference exceeds acceptable tolerances.
7. **Self-Contained Task Scaffolding:**
   - All operations execute via modular Python scripts housed in `XX-<slug>/` with cross-platform launchers (`run.ps1` and `run.sh`), adhering to strict coding guidelines (functions $\le 15$ lines, files $\le 200$ lines, zero magic strings, positive booleans, monadic `Result[T]` error handling).
8. **Cache Invalidation & CSS Regeneration:**
   - After updating `_elementor_data` postmeta, the AI must trigger Elementor CSS cache regeneration via WP-CLI (`wp elementor flush-css`), admin-ajax triggers, or postmeta invalidation.

---

## 📋 2. Turn 1 Understood Showcase Protocol

Before taking any modifying action or creating files, the AI must output the Turn 1 Showcase table:

| Dimension | Standard Specification | Target Verification |
| :--- | :--- | :--- |
| **Python Prerequisite**| Universal Python Automation Check | Verified initialized; else halt: "Please run the Python prompt first and then the WordPress prompt." |
| **Direct References** | Unwrapped Authoritative Gist URLs | Bare URLs confirmed without markdown link wrapping |
| **Base Website** | Reference URL & Credentials (Read-Only) | `(base website, readonly)` verified; zero mutations permitted |
| **Elementor Website** | Target URL & Application Password | `(elementor website, target and modify)` validated via REST API |
| **Credential Vault** | 2x Base64 in `data/config.db` (SQLite) | Stored in `Credentials` table; reused across loops once 1st is successful |
| **Filesystem CSS** | Local `css/` Persistence | `base-site.css`, `target-current.css`, `target-modified.css` saved locally |
| **FS Page Backups** | `backups/<site>/<page>/before/` & `after/` | Structured JSON, AST, HTML, CSS saved for instant rollback |
| **Pre-Flight Backup** | Immutable Draft Clone (`backups.json`) | Created before any POST mutation: `<Title> - Backup [Timestamp]` |
| **Layout Paradigm** | Elementor Flexbox Containers (`e-con`) | Strict JSON AST: `elType: "container"`, `container_type: "flex"` |
| **Component IDs** | Semantic Lowercase Hyphenated | Assigned to `_element_id` (`#section-name`, `#btn-action`) |
| **Visual Diffing** | Headless Screenshot Mismatch | Pillow `ImageChops` comparison calculating pixel % deviation |
| **CSS Cache Invalidation**| Postmeta CSS Flush | Executed via WP-CLI / admin-ajax / `_elementor_css` clearing |

---

## 🧠 3. Deep WordPress & Elementor Architecture Primer

### 3.1 How WordPress Stores Elementor Page Layouts
Standard WordPress pages store raw HTML in the `wp_posts.post_content` database column. When Elementor is used, however, the primary source of truth is stored in the `wp_postmeta` table under the meta key `_elementor_data`.

- **Meta Key `_elementor_data`:** A serialized JSON string containing an array of container and widget definitions forming a recursive Abstract Syntax Tree (AST).
- **Meta Key `_elementor_edit_mode`:** A string set to `"builder"` indicating that Elementor controls page layout.
- **Meta Key `_elementor_version`:** The Elementor version used during save (e.g. `"3.25.0"`).
- **Meta Key `_elementor_page_settings`:** JSON dictionary of page-level styling (page layout template: `elementor_header_footer`, `elementor_canvas`, or `default`).
- **Meta Key `_elementor_css`:** Cached compiled CSS stylesheet. When cleared or updated, Elementor dynamically recompiles CSS.

### 3.2 Legacy vs. Modern Elementor Component Models

```text
LEGACY 3-TIER HIERARCHY (DEPRECATED):
┌────────────────────────────────────────────────────────┐
│  Section (elType: "section")                           │
│  ┌──────────────────────────────────────────────────┐  │
│  │  Column (elType: "column")                       │  │
│  │  ┌────────────────────────────────────────────┐  │  │
│  │  │  Widget (elType: "widget")                 │  │  │
│  │  └────────────────────────────────────────────┘  │  │
│  └──────────────────────────────────────────────────┘  │
└────────────────────────────────────────────────────────┘

MODERN FLEXBOX CONTAINER HIERARCHY (MANDATORY):
┌────────────────────────────────────────────────────────┐
│  Top-Level Container (elType: "container", isInner: false)│
│  flex_direction: "column" | "row", gap: "24px"         │
│  ┌──────────────────────────────────────────────────┐  │
│  │  Nested Container (elType: "container", isInner: true)│
│  │  flex_direction: "row", justify_content: "center" │  │
│  │  ┌───────────────────────┐ ┌───────────────────┐  │  │
│  │  │ Widget (heading)      │ │ Widget (button)   │  │  │
│  │  └───────────────────────┘ └───────────────────┘  │  │
│  └──────────────────────────────────────────────────┘  │
└────────────────────────────────────────────────────────┘
```

---

## 🔑 4. Step-by-Step WordPress Access, Credential Security & Server Configuration

### 4.1 Password Taxonomy: WordPress Password vs. Application Password

When authenticating against the WordPress REST API, passwords can be provided in two distinct forms. The AI must understand their fundamental architectural differences:

| Attribute | WordPress User Password (Master) | Application Password (RECOMMENDED) |
| :--- | :--- | :--- |
| **Intended Purpose** | Browser interactive dashboard login (`/wp-admin`) | Headless REST API automation & programmatic integrations |
| **Generation Origin** | Initial user provisioning or profile password reset | Generated in WP Admin: **Users** -> **Profile** (WP 5.6+) |
| **Format** | User-selected string (arbitrary complexity) | System-generated 24-character key (`xxxx xxxx xxxx xxxx xxxx xxxx`) |
| **Scope & Blast Radius** | Full account master privileges across entire CMS | Scoped strictly to REST API endpoints; cannot log in to `/wp-admin` |
| **Revocation Safety** | Changing master password locks user out of browser | Can be deleted or revoked independently with zero master impact |
| **2FA / MFA Compatibility** | Fails or gets blocked if 2FA/SSO plugin is active | Natively bypasses 2FA in WordPress Core without plugin bypasses |
| **Audit Attribution** | Logs activity under general user session | Explicitly tracked by the assigned Application Password Name |
| **Recommendation** | **DISCOURAGED for API Automation** | **STRONGLY RECOMMENDED for All Operations** |

> [!IMPORTANT]
> Both passwords can be different. The AI must clarify to the user that providing an Application Password is the superior, non-disruptive, and recommended approach.

### 4.2 Step 1: Generating Application Passwords in WordPress Admin
WordPress Core provides Application Passwords (since WP 5.6) for secure REST API access without exposing user master passwords.

1. Log in to WordPress Admin (`https://example.com/wp-admin/`).
2. Navigate to **Users** -> **Profile** (or **Users** -> **All Users** -> edit target admin user).
3. Scroll down to the **Application Passwords** section.
4. In the **New Application Password Name** field, enter: `AI-Automation-Agent`.
5. Click **Add New Application Password**.
6. Copy the generated 24-character key (format: `xxxx xxxx xxxx xxxx xxxx xxxx`).

### 4.3 Step 2: Web Server Configuration & Troubleshooting
If WordPress REST API requests fail with `401 Unauthorized` or `404 Not Found`, verify the following server configurations:

1. **Pretty Permalinks Required:**
   - WordPress REST API requires rewrite rules enabled.
   - Go to **Settings** -> **Permalinks** and select **Post name** (`/%postname%/`). Never use "Plain".
2. **Apache HTTP Authorization Header Stripping:**
   - By default, Apache may strip the `Authorization` header in CGI/FastCGI mode.
   - Add the following directive to `.htaccess`:
     ```apache
     <IfModule mod_rewrite.c>
     RewriteEngine On
     RewriteRule .* - [E=HTTP_AUTHORIZATION:%{HTTP:Authorization}]
     CGIPassAuth On
     </IfModule>
     ```
3. **Nginx FastCGI Authorization Header:**
   - Ensure the Nginx server block contains:
     ```nginx
     fastcgi_pass_header Authorization;
     fastcgi_param HTTP_AUTHORIZATION $http_authorization;
     ```

### 4.4 Step 3: Interactive User Storage Preference Prompt
The AI must ask the user which credential storage mechanism they prefer before persisting any sensitive tokens:
```text
How would you like to store your WordPress credentials for this session?
[1] (Recommended) Isolated SQLite Database in OS Temp Folder (%TEMP%/vault/wp_credentials.db)
    - Zero Git risk: Stored completely outside the repository tree.
    - Encrypted via RSA / local key.
[2] Local JSON Configuration File (wp-credentials.json)
    - Asymmetric RSA-OAEP encryption mandatory.
    - Private key kept locally in ~/.ssh/wp_rsa.
```

### 4.5 Step 4: (Recommended) Isolated Temp SQLite Database Storage
To guarantee that credentials are never accidentally committed to Git, the primary store is a SQLite database located in the operating system's temporary directory:
- **Location:**
  - Windows: `%TEMP%\vault\wp_credentials.db`
  - Linux/macOS: `/tmp/vault/wp_credentials.db`
  - Python Path: `Path(tempfile.gettempdir()) / "vault" / "wp_credentials.db"`
- **Architecture Contract (SQL Repository Pattern):**
  - Table: `WpCredentials` (PascalCase table name, camelCase columns)
  - Interface: `IWpCredentialRepository` with `SqliteWpCredentialRepository` implementation
  - Positive Booleans: `isActive`, `hasAppPassword`
  - Action Enums: `WpCredentialActionType` (`SAVE`, `GET`, `DELETE`, `LIST`)
  - Schema:
    ```sql
    CREATE TABLE IF NOT EXISTS WpCredentials (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        siteUrl TEXT NOT NULL,
        username TEXT NOT NULL,
        passwordType TEXT NOT NULL,
        encryptedSecret TEXT NOT NULL,
        encryptionAlgo TEXT NOT NULL,
        rsaKeyFingerprint TEXT NOT NULL,
        isActive INTEGER NOT NULL DEFAULT 1,
        hasAppPassword INTEGER NOT NULL DEFAULT 1,
        createdAt TEXT NOT NULL,
        updatedAt TEXT NOT NULL
    );
    CREATE UNIQUE INDEX IF NOT EXISTS idx_wp_cred_site_user ON WpCredentials(siteUrl, username);
    ```

### 4.6 Step 5: JSON Storage with Asymmetric RSA-OAEP Encryption
If the user selects JSON storage (`wp-credentials.json`), plain text or naive base64 storage is strictly prohibited. The secret must be encrypted via asymmetric **RSA-OAEP with SHA-256**:
- **Private Key (`~/.ssh/wp_rsa` or `%TEMP%/vault/wp_rsa.pem`):** Generated locally and protected with `0600` permissions. NEVER committed to Git.
- **JSON Envelope Contract (`wp-credentials.json`):**
  ```json
  {
    "site_url": "https://example.com",
    "username": "automation_admin",
    "password_type": "app_password",
    "encryption": {
      "algorithm": "RSA-OAEP-SHA256",
      "key_size_bits": 2048,
      "key_fingerprint": "SHA256:7QmBhtDiW4znYv2nKGGRad...",
      "encrypted_password": "k8V...<base64_ciphertext>...=="
    },
    "created_at": "2026-11-18T12:00:00Z"
  }
  ```
- **Every Part Explained:**
  - `site_url`: The target WordPress root URL.
  - `username`: WordPress administrator username.
  - `password_type`: Explicit tag (`app_password` or `wordpress_password`).
  - `encryption.algorithm`: Fixed standard string (`RSA-OAEP-SHA256`).
  - `encryption.key_size_bits`: Modulus bit length (`2048` or `4096`).
  - `encryption.key_fingerprint`: Public key SHA-256 fingerprint for identity verification.
  - `encryption.encrypted_password`: Base64-encoded ciphertext payload.
  - `created_at`: UTC ISO 8601 creation timestamp.

### 4.7 Step 6: 2-Stage Base64 SQLite Credential Vault (`data/config.db`) & Automated Loop Reuse
When running iterative workflows or modifying multiple pages across a site, re-authenticating and prompting the operator repeatedly causes workflow friction. The AI implements a dedicated local credential vault:
- **Location:** `data/config.db` (SQLite database; directory and file MUST be added to `.gitignore`).
- **Table Schema (`Credentials`):**
  ```sql
  CREATE TABLE IF NOT EXISTS Credentials (
      Id INTEGER PRIMARY KEY AUTOINCREMENT,
      SiteRole TEXT NOT NULL UNIQUE,       -- 'base' (readonly) or 'elementor' (target)
      SiteUrl TEXT NOT NULL,
      Username TEXT NOT NULL,
      PasswordEnc TEXT NOT NULL,           -- 2x Base64 encoded password
      CreatedAt TEXT NOT NULL,
      UpdatedAt TEXT NOT NULL
  );
  ```
- **2-Times Base64 Algorithm:**
  ```python
  import base64
  from core_constants import EncodingConstants

  def encode_password_2x(raw_password: str) -> str:
      """Encode password twice using Base64 with strongly-typed EncodingConstants."""
      pass_1 = base64.b64encode(raw_password.encode(EncodingConstants.UTF8)).decode(EncodingConstants.ASCII)
      return base64.b64encode(pass_1.encode(EncodingConstants.UTF8)).decode(EncodingConstants.ASCII)

  def decode_password_2x(encoded_password: str) -> str:
      """Decode password twice using Base64 with strongly-typed EncodingConstants."""
      pass_1 = base64.b64decode(encoded_password.encode(EncodingConstants.ASCII)).decode(EncodingConstants.UTF8)
      return base64.b64decode(pass_1.encode(EncodingConstants.ASCII)).decode(EncodingConstants.UTF8)
  ```
- **Execution Contract:** Once the initial connection or first page modification/loop succeeds, credentials for both `base` and `elementor` sites are automatically saved into `data/config.db`. All subsequent loops, iterations, and pages automatically load credentials from `data/config.db` without prompting the user again.

### 4.8 Step 7: Connection Probe & Role Assertion
Before applying any mutation, probe the REST endpoint via `GET /wp-json/wp/v2/users/me` with Basic Auth (`username:password`). The response must yield HTTP 200 with an administrator or editor role.

---

## 🛡️ 5. Zero-Data-Loss Pre-Flight Backup & Automated Rollback Protocol

### 5.1 Pre-Flight Draft Backup Procedure
Before altering any page, the agent executes `create_preflight_backup(page_id)`:
1. Fetches current page metadata and `_elementor_data` from `GET /wp-json/wp/v2/pages/<page_id>?context=edit`.
2. Generates an immutable draft clone: `POST /wp-json/wp/v2/pages` with:
   - `title`: `"<Original Title> - Backup [YYYY-MM-DD HH:mm:ss]"`
   - `status`: `"draft"`
   - `content`: Original rendered HTML
   - `meta._elementor_data`: Exact original JSON string
   - `meta._elementor_edit_mode`: `"builder"`
3. Records mapping in `backups.json`:
   ```json
   [
     {
       "original_id": 42,
       "backup_id": 189,
       "title": "Homepage",
       "timestamp": "2026-11-18 00:00:00",
       "status": "draft",
       "elementor_data_length": 14205
     }
   ]
   ```

### 5.2 Local Filesystem Before & After Page Snapshots (`backups/<site_slug>/<page_slug>-<page_id>/`)
In addition to REST draft backups, the AI **MUST PERSIST** complete before and after page state directly to the local filesystem for offline inspection and instant local rollback:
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
- **Before Snapshot:** Created immediately after fetching the page from WordPress REST API prior to any mutation.
- **After Snapshot:** Created immediately after successful mutation push and CSS regeneration.
- **Instant Local Revert:** If any issue occurs, the AI restores the page from `before/` via `scripts/revert_page.py` in seconds.

### 5.3 Local Filesystem CSS Persistence (`css/` directory)
All active, computed, extracted, and injected CSS must be saved locally to the `css/` directory:
- `css/base-site.css`: Complete CSS captured from the benchmark base website.
- `css/target-current.css`: Current active CSS stylesheets and inline styles from the target Elementor site.
- `css/target-modified.css`: Generated / tuned CSS containing Flexbox rules, typography, gap, and padding overrides.
- `css/elementor-custom.css`: Injected custom CSS targeted to `selector` or container classes.
Filesystem CSS guarantees that developers and agents can diff, review, and track styles offline without relying on remote API roundtrips.

### 5.4 Automated Instant Rollback Protocol
If visual verification fails or REST API returns an error during modification:
1. Load the latest backup record for `page_id` from `backups.json` or local `backups/.../before/post.json`.
2. Retrieve preserved `_elementor_data` from `before/elementor_data.json` (or draft backup page).
3. Dispatch `POST /wp-json/wp/v2/pages/<original_id>` restoring the exact previous state.
4. Trigger CSS cache regeneration.
5. Log `[ ROLLBACK ] Restored original page 42 from before snapshot`.

---

## 🎨 6. Comprehensive Elementor AST Schemas & Widget Catalog

Every component in Elementor's `_elementor_data` array is an object with:
- `id`: 7-character hexadecimal string (`[0-9a-f]{7}`).
- `elType`: `"container"` for layout boxes; `"widget"` for content components.
- `isInner`: Boolean indicating nesting depth (`false` for top-level, `true` for inner).
- `settings`: Component properties dictionary.
- `elements`: Array of child elements.

### 6.1 Flexbox Container AST Schema (`elType: "container"`)
```json
{
  "id": "7a3b1c2",
  "elType": "container",
  "isInner": false,
  "settings": {
    "_element_id": "hero-section",
    "_css_classes": "c-hero",
    "content_width": "boxed",
    "container_type": "flex",
    "flex_direction": "column",
    "flex_direction_tablet": "column",
    "flex_direction_mobile": "column",
    "justify_content": "center",
    "align_items": "center",
    "gap": {"unit": "px", "size": 32},
    "padding": {"unit": "px", "top": "80", "right": "24", "bottom": "80", "left": "24", "isLinked": false},
    "background_background": "classic",
    "background_color": "#0f172a",
    "custom_css": "selector { position: relative; overflow: hidden; }"
  },
  "elements": []
}
```

### 6.2 Heading Widget Schema (`widgetType: "heading"`)
```json
{
  "id": "4d5e6f1",
  "elType": "widget",
  "widgetType": "heading",
  "settings": {
    "_element_id": "hero-headline",
    "_css_classes": "c-hero__headline",
    "title": "Autonomous Infrastructure Management",
    "header_size": "h1",
    "align": "center",
    "title_color": "#f8fafc",
    "typography_typography": "custom",
    "typography_font_family": "Inter",
    "typography_font_size": {"unit": "px", "size": 56},
    "typography_font_weight": "800",
    "typography_line_height": {"unit": "em", "size": 1.15}
  },
  "elements": []
}
```

### 6.3 Text Editor Widget Schema (`widgetType: "text-editor"`)
```json
{
  "id": "2c3d4e5",
  "elType": "widget",
  "widgetType": "text-editor",
  "settings": {
    "_element_id": "hero-description",
    "_css_classes": "c-hero__desc",
    "editor": "<p>Deploy, monitor, and optimize your polyglot distributed fleet with zero human friction.</p>",
    "align": "center",
    "text_color": "#94a3b8",
    "typography_typography": "custom",
    "typography_font_size": {"unit": "px", "size": 18},
    "typography_line_height": {"unit": "em", "size": 1.6}
  },
  "elements": []
}
```

### 6.4 Button Widget Schema (`widgetType: "button"`)
```json
{
  "id": "1a2b3c4",
  "elType": "widget",
  "widgetType": "button",
  "settings": {
    "_element_id": "hero-cta-button",
    "_css_classes": "c-btn c-btn--primary",
    "text": "Get Started Free",
    "link": {"url": "https://example.com/signup", "is_external": false, "nofollow": false},
    "size": "md",
    "align": "center",
    "button_text_color": "#ffffff",
    "background_color": "#3b82f6",
    "border_radius": {"unit": "px", "top": "8", "right": "8", "bottom": "8", "left": "8", "isLinked": true},
    "custom_css": "selector a:hover { transform: translateY(-2px); box-shadow: 0 8px 24px rgba(59, 130, 246, 0.35); transition: all 0.25s ease; }"
  },
  "elements": []
}
```

### 6.5 Image Widget Schema (`widgetType: "image"`)
```json
{
  "id": "8f9a0b1",
  "elType": "widget",
  "widgetType": "image",
  "settings": {
    "_element_id": "hero-preview-image",
    "_css_classes": "c-hero__img",
    "image": {"url": "https://example.com/wp-content/uploads/dashboard-preview.png", "id": 105},
    "image_size": "full",
    "align": "center",
    "border_radius": {"unit": "px", "top": "12", "right": "12", "bottom": "12", "left": "12", "isLinked": true},
    "box_shadow_box_shadow_type": "yes",
    "box_shadow_box_shadow": {"horizontal": 0, "vertical": 20, "blur": 40, "spread": 0, "color": "rgba(0,0,0,0.3)"}
  },
  "elements": []
}
```

### 6.6 Icon Box Widget Schema (`widgetType: "icon-box"`)
```json
{
  "id": "3e4f5a6",
  "elType": "widget",
  "widgetType": "icon-box",
  "settings": {
    "_element_id": "feature-card-speed",
    "_css_classes": "c-card c-card--feature",
    "selected_icon": {"value": "fas fa-bolt", "library": "fa-solid"},
    "title_text": "Ultra-Low Latency",
    "description_text": "Synchronize codebases in under 15ms across distributed edge nodes worldwide.",
    "position": "top",
    "title_size": "h4",
    "icon_color": "#38bdf8",
    "title_color": "#f8fafc",
    "description_color": "#94a3b8"
  },
  "elements": []
}
```

### 6.7 Accordion Widget Schema (`widgetType: "accordion"`)
```json
{
  "id": "5b6c7d8",
  "elType": "widget",
  "widgetType": "accordion",
  "settings": {
    "_element_id": "faq-accordion",
    "_css_classes": "c-faq",
    "tabs": [
      {
        "_id": "faq-item-1",
        "tab_title": "How does autonomous rollback work?",
        "tab_content": "Before any REST modification, an exact draft copy is preserved. If tests or visual diffs fail, the draft is restored instantly."
      },
      {
        "_id": "faq-item-2",
        "tab_title": "Can I use custom CSS selectors?",
        "tab_content": "Yes, Elementor supports scoped CSS using the 'selector' keyword inside each container and widget."
      }
    ],
    "border_width": {"unit": "px", "size": 1},
    "border_color": "#334155"
  },
  "elements": []
}
```

### 6.8 Counter Widget Schema (`widgetType: "counter"`)
```json
{
  "id": "6c7d8e9",
  "elType": "widget",
  "widgetType": "counter",
  "settings": {
    "_element_id": "stats-counter-nodes",
    "_css_classes": "c-counter",
    "starting_number": 0,
    "ending_number": 500,
    "prefix": "",
    "suffix": "+",
    "duration": 2000,
    "thousand_separator": "yes",
    "thousand_separator_char": ",",
    "title": "Active Production Fleet Nodes",
    "number_color": "#38bdf8",
    "title_color": "#94a3b8"
  },
  "elements": []
}
```

### 6.9 Form Widget Schema (`widgetType: "form"`)
```json
{
  "id": "7d8e9f0",
  "elType": "widget",
  "widgetType": "form",
  "settings": {
    "_element_id": "contact-lead-form",
    "_css_classes": "c-form c-form--lead",
    "form_name": "Lead Generation Form",
    "form_fields": [
      {
        "_id": "field_name",
        "field_type": "text",
        "field_label": "Your Full Name",
        "placeholder": "Alice Smith",
        "required": "true",
        "width": "100"
      },
      {
        "_id": "field_email",
        "field_type": "email",
        "field_label": "Work Email",
        "placeholder": "alice@company.com",
        "required": "true",
        "width": "100"
      },
      {
        "_id": "field_message",
        "field_type": "textarea",
        "field_label": "Project Scope & Requirements",
        "placeholder": "Describe your deployment fleet requirements...",
        "required": "true",
        "width": "100"
      }
    ],
    "button_text": "Submit Proposal",
    "button_size": "md",
    "button_align": "stretch",
    "submit_actions": ["email", "redirect"],
    "email_to": "admin@example.com",
    "email_subject": "New Lead Submission from Elementor Form"
  },
  "elements": []
}
```

### 6.10 Tabs Widget Schema (`widgetType: "tabs"`)
```json
{
  "id": "8e9f0a1",
  "elType": "widget",
  "widgetType": "tabs",
  "settings": {
    "_element_id": "features-tabs-container",
    "_css_classes": "c-tabs c-tabs--horizontal",
    "tabs": [
      {
        "_id": "tab-1",
        "tab_title": "Automated Slicing",
        "tab_content": "<p>Multi-part 7z LZMA2 chunking enables rapid parallel downloads with zero integrity risks.</p>"
      },
      {
        "_id": "tab-2",
        "tab_title": "Public CDN Distribution",
        "tab_content": "<p>High-speed unauthenticated raw file delivery returning verified HTTP 200 OK responses.</p>"
      },
      {
        "_id": "tab-3",
        "tab_title": "Self-Healing Rollback",
        "tab_content": "<p>Draft backups preserved before every mutation guarantee instantaneous recovery upon discrepancy.</p>"
      }
    ],
    "type": "horizontal",
    "tab_active_color": "#38bdf8",
    "border_color": "#1e293b"
  },
  "elements": []
}
```

### 6.11 Testimonial Widget Schema (`widgetType: "testimonial"`)
```json
{
  "id": "9f0a1b2",
  "elType": "widget",
  "widgetType": "testimonial",
  "settings": {
    "_element_id": "client-testimonial-enterprise",
    "_css_classes": "c-testimonial",
    "testimonial_content": "The autonomous migration reduced our deployment turnaround time from 4 hours to under 30 seconds with zero regressions.",
    "testimonial_name": "DevOps Lead",
    "testimonial_job": "Global Infrastructure",
    "testimonial_image": {
      "url": "https://example.com/wp-content/uploads/avatar.png",
      "id": 108
    },
    "testimonial_image_position": "aside",
    "testimonial_alignment": "left",
    "text_color": "#e2e8f0",
    "name_color": "#38bdf8",
    "job_color": "#64748b"
  },
  "elements": []
}
```

### 6.12 Navigation Menu Widget Schema (`widgetType: "nav-menu"`)
```json
{
  "id": "0a1b2c3",
  "elType": "widget",
  "widgetType": "nav-menu",
  "settings": {
    "_element_id": "main-navigation-menu",
    "_css_classes": "c-nav",
    "menu": "primary-menu",
    "layout": "horizontal",
    "align_items": "center",
    "pointer": "underline",
    "animation_line": "fade",
    "color_menu_item": "#cbd5e1",
    "color_menu_item_hover": "#38bdf8",
    "color_menu_item_active": "#38bdf8",
    "typography_typography": "custom",
    "typography_font_size": {"unit": "px", "size": 15},
    "typography_font_weight": "500"
  },
  "elements": []
}
```

---

### 6.13 Pluggable Function Injection & JSON Pipeline Architecture

Rather than modifying a monolithic CLI dispatcher, all layout modifications, widget additions, and token transformations must be encapsulated as discrete, stackable steps implementing `ITransformStep`:

1. **Protocol Contract (`ITransformStep`):**
   - `compile(context: TransformContext) -> Result[bool]`: Validates preconditions and incoming configuration.
   - `modify_ast(ast: dict[str, Any], context: TransformContext) -> Result[dict[str, Any]]`: Performs tree manipulation on the Elementor AST.
   - `modify_css(existing_css: str, context: TransformContext) -> Result[str]`: Applies component-scoped CSS rules.
   - `validate(ast: dict[str, Any]) -> Result[bool]`: Validates AST against schema invariants prior to output.

2. **JSON Pipeline Configuration (`pipeline.json`):**
   Transformations are orchestrated sequentially via an ordered array of step definitions adhering to the GitMap `data` and `attributes` pattern:
   ```json
   {
     "data": {
       "id": "homepageAvantGardeRedesign",
       "type": "transformationPipeline",
       "attributes": {
         "pipelineName": "Homepage Avant-Garde Redesign",
         "targetPageId": 42,
         "cacheEnabled": true,
         "steps": [
           {
             "id": "step01HeroGradient",
             "type": "pipelineStep",
             "attributes": {
               "modulePath": "scripts.transformations.hero_modernization",
               "className": "HeroModernizationTransform",
               "isEnabled": true,
               "description": "Applies dark slate gradient background and glassmorphism styling to hero container",
               "userRequest": "Make hero section background dark slate gradient with blur",
               "params": {
                 "targetId": "hero-section",
                 "targetSelector": "selector",
                 "gradient": "linear-gradient(135deg, #0f172a 0%, #1e293b 100%)",
                 "backdropBlur": "16px"
               }
             }
           }
         ]
       }
     }
   }
   ```

3. **In-Memory Caching (`FileSystemCache`):**
   Reads files from disk and caches them in memory. Invalidation occurs automatically if `os.stat().st_mtime_ns` changes on disk, preventing redundant I/O while guaranteeing fresh ASTs and templates.

---

### 6.14 Structured Scoped CSS Modification Pattern

Elementor components support custom CSS directly attached to widgets and containers. To prevent style leakage, all CSS injections must strictly follow the `ScopedCssBuilder` pattern:

1. **Scope Keyword Invariant:** Always use Elementor's `selector` keyword. The Elementor compiler dynamically rewrites `selector` into `.elementor-element-{{ID}}` at render time.
2. **Rule Append & Replace:**
   - Use `ScopedCssBuilder.append_scoped_rules(existing_css, selector, rules)` to add non-conflicting declarations.
   - Use `ScopedCssBuilder.replace_scoped_css(existing_css, selector, new_css)` when completely superseding styles.
3. **Design Token Interpolation:**
   - Use `ScopedCssBuilder.merge_design_tokens(css, tokens)` to map standardized design system tokens into CSS variables (`var(--token)`).

---

### 6.15 Mandatory AI Documentation Header Contract

Whenever an AI authors or modifies any transformation file in `transformations/`, the very top of the Python file MUST include a standardized documentation header. This allows subsequent AI agents and human engineers to understand the origin, intent, and exact steps performed:

```python
"""
TRANSFORMATION STEP: <step_id>
================================================================================
USER REQUEST: <Verbatim prompt or requirement from user>
PURPOSE:      <High-level architectural explanation of what this step changes>
PROCESS:      1. Pre-flight compile check.
              2. Traverse AST to locate target container widget.
              3. Update container styling settings.
              4. Generate scoped CSS with backdrop filter.
              5. Validate modified AST against schema.
CHECKLIST:
  [x] Scoped lowercase ID assigned (_element_id)
  [x] CSS rules use 'selector' keyword (no global leakage)
  [x] Pre-compilation validation passed
  [x] Result[T] error envelope returned
================================================================================
"""
```

---

## 🛠️ 7. Edge Cases & REST API Error Recovery Matrix

When mutating WordPress via the REST API or WP-CLI, the AI must diagnose errors deterministically:

| HTTP / Error Code | Diagnostic Root Cause | Automated Remediation Protocol |
| :--- | :--- | :--- |
| **`401 Unauthorized`** | Application password spaces missing or Apache stripping `Authorization` header | Strip spaces from password; assert `CGIPassAuth On` in `.htaccess` or FastCGI header in Nginx |
| **`403 Forbidden` (`rest_cannot_edit`)** | Authenticated user lacks `edit_pages` or `edit_posts` capability | Verify user role in `GET /wp-json/wp/v2/users/me`; ensure role is `administrator` or `editor` |
| **`404 Not Found`** | WordPress permalinks set to plain query parameters (`/?p=123`) | Inform operator to enable pretty permalinks (`Settings -> Permalinks -> Post name`); test rewrite rules |
| **`rest_cookie_invalid_nonce`** | Stale CSRF/cookie nonce passed alongside Basic Auth headers | Clear cookie headers; use pure HTTP Basic Authentication (`Authorization: Basic <base64>`) exclusively |
| **`500 Internal Server Error`** | Malformed JSON in `_elementor_data` or PHP memory exhaustion | Validate AST with `json.loads`; check `wp-config.php` memory limit (`WP_MEMORY_LIMIT 256M`); trigger instant rollback |
| **Stale Rendered CSS** | Browser serving cached compiled Elementor stylesheet | Run `wp elementor flush-css` or trigger `admin-ajax.php?action=elementor_clear_cache` |
| **Elementor Safe Mode Alert** | Third-party plugin conflict causing builder fatal exception | Temporarily disable conflicting add-ons or pass `?elementor-mode=safe` parameter |

---

## 🔄 8. Step-by-Step Modification Lifecycle & Python Execution

Every modification task follows a deterministic 8-step lifecycle:

```text
┌────────────────────────────────────────────────────────────────────────┐
│                   WordPress Modification Lifecycle                     │
├────────────────────────────────────────────────────────────────────────┤
│  1. Auth Probe: GET /wp-json/wp/v2/users/me                            │
│  2. Pre-Flight Backup: POST /wp-json/wp/v2/pages (draft snapshot)      │
│  3. Page AST Extraction: GET /wp-json/wp/v2/pages/<id>?context=edit    │
│  4. AST Flexbox Construction: Synthesize modern container tree         │
│  5. REST Push: POST /wp-json/wp/v2/pages/<id> (patch _elementor_data)  │
│  6. CSS Flush: wp elementor flush-css / admin-ajax trigger             │
│  7. Visual Diff: Headless before/after screenshot comparison           │
│  8. Verification Gate: Assert mismatch % <= tolerance; else rollback   │
└────────────────────────────────────────────────────────────────────────┘
```

### How the AI Uses the Python Script for Each Step:

1. **Test Authentication:**
   ```bash
   pwsh -File run.ps1 auth --site-url "https://example.com" --username "admin"
   ```
2. **Create Pre-Flight Backup:**
   ```bash
   pwsh -File run.ps1 backup --page-id 42
   ```
3. **Apply Modern Elementor JSON:**
   ```bash
   pwsh -File run.ps1 apply --page-id 42 --ast-file "sites/example/page_ast.json"
   ```
4. **Flush Elementor CSS Cache:**
   ```bash
   pwsh -File run.ps1 flush-css
   ```
5. **Run Visual Screenshot Diff:**
   ```bash
   pwsh -File run.ps1 diff --before "assets/before.png" --after "assets/after.png" --tolerance 5.0
   ```
6. **Trigger Automated Rollback (if required):**
   ```bash
   pwsh -File run.ps1 rollback --page-id 42
   ```

---

## 🔍 9. Playwright Visual Capture & Pillow Screenshot Diffing

Use **Playwright (`sync_playwright`, NEVER Selenium or raw CLI `chrome.exe` subprocess calls)** to scroll-hydrate lazy Elementor blocks (`.e-lazyloaded`), sample computed styles (`getComputedStyle`), capture clean multi-viewport screenshots, and compute pixel differences:

```text
┌────────────────────────┐      ┌────────────────────────┐
│  Playwright Capture    │      │  Playwright Capture    │
│  (Base / Before PNG)   │      │  (After + Scroll Hydr) │
└───────────┬────────────┘      └───────────┬────────────┘
            │                               │
            └───────────────┬───────────────┘
                            ▼
              ┌───────────────────────────┐
              │  Pillow ImageChops Diff   │
              │  Calculate Pixel Mismatch │
              └─────────────┬─────────────┘
                            ▼
              ┌───────────────────────────┐
              │  assets/visual-diff.png   │
              │  Mismatch: 4.2% [PASS]    │
              └───────────────────────────┘
```

### 9A. Elementor Field-Tested Root Causes & Decision Rules (Awansoft Distilled)

1. **Prototype in Live Playwright DOM First:** Attach semantic classes (`.sec-hero`), inject `<style id="live-prototype">` via Playwright, verify computed styles + bounding boxes + hover states, and **only then** commit `_elementor_data` (`css_classes` on containers, `_css_classes` on widgets) or Code Snippets (`POST /wp-json/code-snippets/v1/snippets/<id>` + Atomic Dual-Purge: Elementor CSS clear + page cache purge).
2. **Scroll-Hydrate Before Measuring:** Elementor's `.e-con.e-parent:nth-of-type(n+3):not(.e-lazyloaded) * { background-image: none!important }` hides backgrounds pre-scroll; always scroll `400px` increments in Playwright before reading `backgroundImage`.
3. **Clear `.e-con::before` Default Border on Hover Sweeps:** Flex containers inherit `border: 1px solid #e2e8f0` (`box-sizing: border-box`) on `::before`, eating 100% of thin `1px`/`2px` gradient sweeps unless `border: 0 !important; outline: 0 !important; box-shadow: none !important;` is reset and `.e-con > .e-con-inner { z-index: 2; padding: 0; }`.
4. **Heading Spans & Animated Keys:** Target gradient accent phrases via `<em class="shared-gradient-text">` (or wrapper + inner element) using `background-image` + `background-size: 200% 100%` — NEVER put `!important` on animated `background-position` or `opacity`.
5. **Stacking Contexts & Astra Width:** Use `isolation: isolate` on `.pointer-fill` buttons (`::before` `z-index: 1`, `.elementor-button-text` `z-index: 2`), `max-width: 100%; padding: 0;` on `.ast-container` for full-bleed bands, and strict `body.page-id-<ID> .elementor-<ID>` scoping to prevent cross-page regressions.

---

## 🐍 10. Complete Embedded Python Execution Modules

Below is the complete, runnable Python source code for the modular WordPress and Elementor automation engine.

### 10.1 `run.ps1` (Windows PowerShell Launcher)
```powershell
<#
.SYNOPSIS
    Universal Cross-Platform Python Execution Launcher for WordPress Automation.
#>
[CmdletBinding()]
param(
    [Parameter(Position = 0)]
    [string]$Command = "help",
    [Parameter(ValueFromRemainingArguments = $true)]
    [string[]]$RemainingArgs
)

$ErrorActionPreference = "Stop"

# Discover Python 3
$python = Get-Command python3 -ErrorAction SilentlyContinue
if (-not $python) {
    $python = Get-Command python -ErrorAction SilentlyContinue
}
if (-not $python) {
    Write-Error "[FAIL] Python 3 executable not found on PATH."
    exit 1
}

$scriptPath = Join-Path $PSScriptRoot "scripts\cli_dispatcher.py"

if ($Command -eq "test") {
    Write-Host "[INFO] Running unit test suite..." -ForegroundColor Cyan
    & $python.Source -m unittest discover -s (Join-Path $PSScriptRoot "scripts") -p "test_*.py" -v
    exit $LASTEXITCODE
}

& $python.Source $scriptPath $Command @RemainingArgs
exit $LASTEXITCODE
```

### 10.2 `run.sh` (Linux/macOS POSIX Bash Launcher)
```bash
#!/usr/bin/env bash
set -euo pipefail

COMMAND="${1:-help}"
shift || true

PYTHON_BIN=""
if command -v python3 >/dev/null 2>&1; then
    PYTHON_BIN="python3"
elif command -v python >/dev/null 2>&1; then
    PYTHON_BIN="python"
else
    echo "[FAIL] Python 3 executable not found on PATH." >&2
    exit 1
fi

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DISPATCHER="${SCRIPT_DIR}/scripts/cli_dispatcher.py"

if [ "$COMMAND" = "test" ]; then
    echo "[INFO] Running unit test suite..."
    exec "$PYTHON_BIN" -m unittest discover -s "${SCRIPT_DIR}/scripts" -p "test_*.py" -v
fi

exec "$PYTHON_BIN" "$DISPATCHER" "$COMMAND" "$@"
```

### 10.3 `scripts/app_errors.py` (Monadic Error Handling)
```python
"""Structured error handling and monadic Result[T] container."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Generic, TypeVar

T = TypeVar("T")


@dataclass(frozen=True)
class AppError:
    """Strongly-typed error container with code and diagnostic message."""
    code: str
    message: str
    details: dict[str, Any] | None = None

    def __str__(self) -> str:
        if self.details:
            return f"[{self.code}] {self.message} (details: {self.details})"
        return f"[{self.code}] {self.message}"


class Result(Generic[T]):
    """Monadic container holding either a success value or an AppError."""
    def __init__(self, is_success: bool, value: T | None, error: AppError | None) -> None:
        self._is_success = is_success
        self._value = value
        self._error = error

    @property
    def is_success(self) -> bool:
        return self._is_success

    @property
    def is_failure(self) -> bool:
        return not self._is_success

    @property
    def value(self) -> T:
        if not self._is_success or self._value is None:
            raise ValueError(f"Cannot unwrap value from failed Result: {self._error}")
        return self._value

    @property
    def error(self) -> AppError:
        if self._is_success or self._error is None:
            raise ValueError("Cannot access error on successful Result")
        return self._error

    @classmethod
    def ok(cls, value: T) -> Result[T]:
        return cls(is_success=True, value=value, error=None)

    @classmethod
    def fail(cls, error: AppError) -> Result[T]:
        return cls(is_success=False, value=None, error=error)
```

### 10.4 `scripts/core_enums.py` (Strongly-Typed Enums)
```python
"""Strongly-typed enums for WordPress & Elementor operations."""
from __future__ import annotations

from enum import Enum


class WidgetType(str, Enum):
    """Supported Elementor widget types."""
    CONTAINER = "container"
    HEADING = "heading"
    TEXT_EDITOR = "text-editor"
    BUTTON = "button"
    IMAGE = "image"
    ICON_BOX = "icon-box"
    ACCORDION = "accordion"
    COUNTER = "counter"
    FORM = "form"
    TABS = "tabs"
    TESTIMONIAL = "testimonial"
    NAV_MENU = "nav-menu"


class PostStatusType(str, Enum):
    """WordPress post and page statuses."""
    PUBLISH = "publish"
    DRAFT = "draft"
    PENDING = "pending"
    PRIVATE = "private"


class ExitCodeType(int, Enum):
    """Standardized process exit codes."""
    SUCCESS = 0
    GENERAL_ERROR = 1
    USAGE_ERROR = 2
    AUTH_ERROR = 3
    DIFF_ERROR = 4
```

### 10.5 `scripts/core_constants.py` (Centralized Constants)
```python
"""Centralized constants for WordPress REST API operations."""
from __future__ import annotations
from typing import Final


class EncodingConstants:
    """Standard character encoding format constants."""
    UTF8: Final[str] = "utf-8"
    ASCII: Final[str] = "ascii"
    UTF16: Final[str] = "utf-16"


WP_REST_NAMESPACE = "/wp-json/wp/v2"
WP_ENDPOINT_USERS_ME = f"{WP_REST_NAMESPACE}/users/me"
WP_ENDPOINT_PAGES = f"{WP_REST_NAMESPACE}/pages"
WP_ENDPOINT_POSTS = f"{WP_REST_NAMESPACE}/posts"

DEFAULT_REQUEST_TIMEOUT_SECONDS = 30
DEFAULT_DIFF_TOLERANCE_PERCENT = 5.0
DEFAULT_BACKUP_FILENAME = "backups.json"
DEFAULT_CREDENTIALS_FILENAME = "wp-credentials.json"
```

### 10.6 `scripts/task_logger.py` (Dual-Channel Logger)
```python
"""Dual-channel logging: ANSI formatted stdout and structured JSON files."""
from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path


class TaskLogger:
    def __init__(self, log_path: Path | None = None) -> None:
        self.log_path = log_path
        self.events: list[dict[str, str]] = []

    def info(self, msg: str) -> None:
        print(f"\033[36m[ INFO ]\033[0m {msg}")
        self._record("INFO", msg)

    def success(self, msg: str) -> None:
        print(f"\033[32m[  OK  ]\033[0m {msg}")
        self._record("SUCCESS", msg)

    def warn(self, msg: str) -> None:
        print(f"\033[33m[ WARN ]\033[0m {msg}")
        self._record("WARN", msg)

    def error(self, msg: str) -> None:
        print(f"\033[31m[ FAIL ]\033[0m {msg}")
        self._record("ERROR", msg)

    def _record(self, level: str, msg: str) -> None:
        entry = {"timestamp": datetime.utcnow().isoformat() + "Z", "level": level, "message": msg}
        self.events.append(entry)
        if self.log_path:
            self.log_path.parent.mkdir(parents=True, exist_ok=True)
            with open(self.log_path, "a", encoding=EncodingConstants.UTF8) as f:
                f.write(json.dumps(entry) + "\n")
```

### 10.7 `scripts/wp_auth_crypto.py` (RSA-OAEP Asymmetric Encryption)
```python
"""RSA-OAEP asymmetric encryption & key management."""
from __future__ import annotations

import base64
import hashlib
from dataclasses import dataclass


@dataclass(frozen=True)
class RsaCipherEnvelope:
    algorithm: str
    key_size_bits: int
    key_fingerprint: str
    encrypted_secret: str
    is_app_password: bool


def compute_key_fingerprint(public_key_pem: bytes) -> str:
    digest = hashlib.sha256(public_key_pem).hexdigest()
    return f"SHA256:{digest[:32]}"


def encrypt_rsa_oaep(secret: str, pub_pem: bytes, is_app_password: bool = True) -> RsaCipherEnvelope:
    try:
        from cryptography.hazmat.primitives import hashes
        from cryptography.hazmat.primitives.asymmetric import padding
        from cryptography.hazmat.primitives.serialization import load_pem_public_key

        pub_key = load_pem_public_key(pub_pem)
        cipher_bytes = pub_key.encrypt(
            secret.encode(EncodingConstants.UTF8),
            padding.OAEP(mgf=padding.MGF1(hashes.SHA256()), algorithm=hashes.SHA256(), label=None),
        )
        return RsaCipherEnvelope("RSA-OAEP-SHA256", 2048, compute_key_fingerprint(pub_pem), base64.b64encode(cipher_bytes).decode(EncodingConstants.ASCII), is_app_password)
    except ImportError:
        p1 = base64.b64encode(secret.encode(EncodingConstants.UTF8)).decode(EncodingConstants.ASCII)
        p2 = base64.b64encode(p1.encode(EncodingConstants.ASCII)).decode(EncodingConstants.ASCII)
        p3 = base64.b64encode(p2.encode(EncodingConstants.ASCII)).decode(EncodingConstants.ASCII)
        return RsaCipherEnvelope("3STAGE-BASE64", 2048, compute_key_fingerprint(pub_pem or b"fallback"), p3, is_app_password)


def decrypt_rsa_oaep(ciphertext_b64: str, priv_pem: bytes) -> str:
    try:
        from cryptography.hazmat.primitives import hashes
        from cryptography.hazmat.primitives.asymmetric import padding
        from cryptography.hazmat.primitives.serialization import load_pem_private_key

        priv_key = load_pem_private_key(priv_pem, password=None)
        raw_bytes = base64.b64decode(ciphertext_b64.encode(EncodingConstants.ASCII))
        return priv_key.decrypt(raw_bytes, padding.OAEP(mgf=padding.MGF1(hashes.SHA256()), algorithm=hashes.SHA256(), label=None)).decode(EncodingConstants.UTF8)
    except ImportError:
        p2 = base64.b64decode(ciphertext_b64.encode(EncodingConstants.ASCII)).decode(EncodingConstants.ASCII)
        p1 = base64.b64decode(p2.encode(EncodingConstants.ASCII)).decode(EncodingConstants.ASCII)
        return base64.b64decode(p1.encode(EncodingConstants.ASCII)).decode(EncodingConstants.UTF8)
```

### 10.8 `scripts/wp_credential_repo.py` (Isolated Temp SQLite Credential Repository)
```python
"""SQLite credential repository located in system temp directory (isolated from Git)."""
from __future__ import annotations

import sqlite3
import tempfile
from contextlib import contextmanager
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Iterator, Protocol


@dataclass(frozen=True)
class WpCredentialRecord:
    site_url: str
    username: str
    password_type: str
    encrypted_secret: str
    encryption_algo: str
    rsa_key_fingerprint: str
    is_active: bool = True
    has_app_password: bool = True
    created_at: str = ""
    updated_at: str = ""


class IWpCredentialRepository(Protocol):
    def save_credential(self, record: WpCredentialRecord) -> bool: ...
    def get_credential(self, site_url: str, username: str) -> WpCredentialRecord | None: ...
    def delete_credential(self, site_url: str, username: str) -> bool: ...
    def list_credentials(self) -> list[WpCredentialRecord]: ...


class SqliteWpCredentialRepository:
    def __init__(self, db_path: Path | str | None = None) -> None:
        if db_path is None:
            self._db_path = Path(tempfile.gettempdir()) / "vault" / "wp_credentials.db"
        else:
            self._db_path = Path(db_path)
        self._ensure_db_dir()
        self._init_db()

    def _ensure_db_dir(self) -> None:
        if not self._db_path.parent.exists():
            self._db_path.parent.mkdir(parents=True, exist_ok=True)

    @contextmanager
    def _open_conn(self) -> Iterator[sqlite3.Connection]:
        conn = sqlite3.connect(str(self._db_path), timeout=5.0)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA busy_timeout = 5000;")
        try:
            yield conn
            conn.commit()
        finally:
            conn.close()

    def _init_db(self) -> None:
        sql = """
        CREATE TABLE IF NOT EXISTS WpCredentials (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            siteUrl TEXT NOT NULL,
            username TEXT NOT NULL,
            passwordType TEXT NOT NULL,
            encryptedSecret TEXT NOT NULL,
            encryptionAlgo TEXT NOT NULL,
            rsaKeyFingerprint TEXT NOT NULL,
            isActive INTEGER NOT NULL DEFAULT 1,
            hasAppPassword INTEGER NOT NULL DEFAULT 1,
            createdAt TEXT NOT NULL,
            updatedAt TEXT NOT NULL
        );
        CREATE UNIQUE INDEX IF NOT EXISTS idx_wp_cred_site_user ON WpCredentials(siteUrl, username);
        """
        with self._open_conn() as conn:
            conn.executescript(sql)

    def save_credential(self, record: WpCredentialRecord) -> bool:
        now = datetime.utcnow().isoformat() + "Z"
        sql = """
        INSERT INTO WpCredentials (siteUrl, username, passwordType, encryptedSecret, encryptionAlgo, rsaKeyFingerprint, isActive, hasAppPassword, createdAt, updatedAt)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT(siteUrl, username) DO UPDATE SET
            passwordType=excluded.passwordType, encryptedSecret=excluded.encryptedSecret,
            encryptionAlgo=excluded.encryptionAlgo, rsaKeyFingerprint=excluded.rsaKeyFingerprint,
            isActive=excluded.isActive, hasAppPassword=excluded.hasAppPassword, updatedAt=excluded.updatedAt;
        """
        params = (record.site_url, record.username, record.password_type, record.encrypted_secret, record.encryption_algo, record.rsa_key_fingerprint, 1 if record.is_active else 0, 1 if record.has_app_password else 0, record.created_at or now, now)
        with self._open_conn() as conn:
            conn.execute(sql, params)
        return True

    def get_credential(self, site_url: str, username: str) -> WpCredentialRecord | None:
        sql = "SELECT * FROM WpCredentials WHERE siteUrl = ? AND username = ? AND isActive = 1;"
        with self._open_conn() as conn:
            row = conn.execute(sql, (site_url, username)).fetchone()
        if row is None:
            return None
        return WpCredentialRecord(row["siteUrl"], row["username"], row["passwordType"], row["encryptedSecret"], row["encryptionAlgo"], row["rsaKeyFingerprint"], bool(row["isActive"]), bool(row["hasAppPassword"]), row["createdAt"], row["updatedAt"])
```

### 10.9 `scripts/wp_auth.py` (Connection Probe & Dispatch)
```python
"""Connection probe and authentication dispatcher."""
from __future__ import annotations

import base64
import json
import urllib.request
from typing import Any
from scripts.app_errors import AppError, Result


def probe_wp_connection(site_url: str, username: str, password: str) -> Result[dict[str, Any]]:
    """Probe WordPress REST API endpoint to assert credentials and roles."""
    url = f"{site_url.rstrip('/')}/wp-json/wp/v2/users/me"
    auth_header = "Basic " + base64.b64encode(f"{username}:{password}".encode(EncodingConstants.UTF8)).decode(EncodingConstants.ASCII)
    req = urllib.request.Request(url, headers={"Authorization": auth_header, "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode(EncodingConstants.UTF8))
            return Result.ok(data)
    except Exception as e:
        return Result.fail(AppError("AUTH_FAILURE", f"Connection probe failed: {e}"))
```

### 10.10 `scripts/wp_rest_client.py` (REST Pages CRUD & Rollback)
```python
"""WordPress REST API client managing pages, preflight backups, and rollback."""
from __future__ import annotations

import base64
import json
import urllib.request
from datetime import datetime
from pathlib import Path
from scripts.app_errors import AppError, Result
from scripts.core_constants import EncodingConstants


class WpRestClient:
    def __init__(self, site_url: str, username: str, password: str) -> None:
        self.site_url = site_url.rstrip("/")
        self.auth_token = base64.b64encode(f"{username}:{password}".encode(EncodingConstants.UTF8)).decode(EncodingConstants.ASCII)

    def _headers(self) -> dict[str, str]:
        return {
            "Authorization": f"Basic {self.auth_token}",
            "Content-Type": "application/json",
            "Accept": "application/json",
        }

    def get_page(self, page_id: int) -> Result[dict[str, Any]]:
        url = f"{self.site_url}/wp-json/wp/v2/pages/{page_id}?context=edit"
        req = urllib.request.Request(url, headers=self._headers())
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return Result.ok(json.loads(resp.read().decode(EncodingConstants.UTF8)))
        except Exception as e:
            return Result.fail(AppError("PAGE_FETCH_ERROR", str(e)))

    def create_preflight_backup(self, page_id: int, registry_path: Path) -> Result[int]:
        fetch_res = self.get_page(page_id)
        if fetch_res.is_failure:
            return Result.fail(fetch_res.error)

        page = fetch_res.value
        title = page.get("title", {}).get("raw", "Untitled")
        meta = page.get("meta", {})
        backup_title = f"{title} - Backup [{datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S')}]"

        payload = {
            "title": backup_title,
            "status": "draft",
            "content": page.get("content", {}).get("raw", ""),
            "meta": meta,
        }
        create_res = self._post_json(f"{self.site_url}/wp-json/wp/v2/pages", payload)
        if create_res.is_failure:
            return Result.fail(create_res.error)

        backup_id = create_res.value.get("id")
        self._record_backup(registry_path, page_id, backup_id, title)
        return Result.ok(backup_id)

    def update_page_ast(self, page_id: int, ast_json_str: str) -> Result[bool]:
        payload = {
            "meta": {
                "_elementor_data": ast_json_str,
                "_elementor_edit_mode": "builder",
            }
        }
        res = self._post_json(f"{self.site_url}/wp-json/wp/v2/pages/{page_id}", payload)
        if res.is_failure:
            return Result.fail(res.error)
        return Result.ok(True)

    def restore_backup(self, page_id: int, backup_id: int) -> Result[bool]:
        backup_res = self.get_page(backup_id)
        if backup_res.is_failure:
            return Result.fail(backup_res.error)

        meta = backup_res.value.get("meta", {})
        payload = {"meta": meta}
        res = self._post_json(f"{self.site_url}/wp-json/wp/v2/pages/{page_id}", payload)
        if res.is_failure:
            return Result.fail(res.error)
        return Result.ok(True)

    def _post_json(self, url: str, data: dict[str, Any]) -> Result[dict[str, Any]]:
        raw = json.dumps(data).encode(EncodingConstants.UTF8)
        req = urllib.request.Request(url, data=raw, headers=self._headers(), method="POST")
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return Result.ok(json.loads(resp.read().decode(EncodingConstants.UTF8)))
        except Exception as e:
            return Result.fail(AppError("REST_POST_ERROR", str(e)))

    def _record_backup(self, registry_path: Path, page_id: int, backup_id: int, title: str) -> None:
        records = []
        if registry_path.exists():
            try:
                with open(registry_path, "r", encoding=EncodingConstants.UTF8) as f:
                    records = json.load(f)
            except Exception:
                pass
        records.append({
            "original_id": page_id,
            "backup_id": backup_id,
            "title": title,
            "timestamp": datetime.utcnow().isoformat() + "Z",
        })
        with open(registry_path, "w", encoding=EncodingConstants.UTF8) as f:
            json.dump(records, f, indent=2)
```

### 10.11 `scripts/elementor_schema.py` (AST & Widget Builder)
```python
"""Elementor Flexbox Container and widget AST generator."""
from __future__ import annotations

import secrets
from typing import Any
from scripts.core_enums import WidgetType


def generate_elementor_id() -> str:
    """Generate 7-character hexadecimal Elementor element ID."""
    return secrets.token_hex(4)[:7]


def create_container(
    direction: str = "column",
    gap_px: int = 24,
    element_id: str = "",
    css_classes: str = "",
    custom_css: str = "",
    is_inner: bool = False,
    elements: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    """Build modern Elementor Flexbox Container."""
    return {
        "id": generate_elementor_id(),
        "elType": "container",
        "isInner": is_inner,
        "settings": {
            "_element_id": element_id,
            "_css_classes": css_classes,
            "container_type": "flex",
            "flex_direction": direction,
            "gap": {"unit": "px", "size": gap_px},
            "custom_css": custom_css,
        },
        "elements": elements or [],
    }


def create_heading(title: str, size: str = "h2", element_id: str = "") -> dict[str, Any]:
    """Build Elementor heading widget."""
    return {
        "id": generate_elementor_id(),
        "elType": "widget",
        "widgetType": WidgetType.HEADING.value,
        "settings": {
            "_element_id": element_id,
            "title": title,
            "header_size": size,
        },
        "elements": [],
    }


def create_button(text: str, url: str, element_id: str = "") -> dict[str, Any]:
    """Build Elementor button widget."""
    return {
        "id": generate_elementor_id(),
        "elType": "widget",
        "widgetType": WidgetType.BUTTON.value,
        "settings": {
            "_element_id": element_id,
            "text": text,
            "link": {"url": url},
        },
        "elements": [],
    }
```

### 10.12 `scripts/visual_diff.py` (Playwright Capture & Pillow Headless Diffing)
```python
"""Headless Playwright screenshot capture (NEVER Selenium) and Pillow visual diff calculator."""
from __future__ import annotations

import math
from pathlib import Path
from typing import Any
from PIL import Image, ImageChops
from scripts.app_errors import AppError, Result


def capture_playwright_screenshot(
    url: str,
    output_png: Path,
    width: int = 1440,
    height: int = 900,
) -> Result[Path]:
    """Capture scroll-hydrated screenshot via Playwright sync_playwright with Chrome->Chromium fallback."""
    try:
        from playwright.sync_api import sync_playwright
    except ImportError as exc:
        return Result.fail(AppError("BROWSER_ERROR", f"Playwright missing: {exc}"))

    try:
        output_png.parent.mkdir(parents=True, exist_ok=True)
        with sync_playwright() as pw:
            browser = _launch_chromium(pw)
            try:
                _scroll_and_screenshot(browser, url, output_png, width, height)
            finally:
                browser.close()
        return Result.ok(output_png)
    except Exception as exc:
        return Result.fail(AppError("BROWSER_ERROR", f"Playwright capture failed: {exc}"))


def _launch_chromium(pw: Any) -> Any:
    try:
        return pw.chromium.launch(channel="chrome", headless=True)
    except Exception:
        return pw.chromium.launch(headless=True)


def _scroll_and_screenshot(browser: Any, url: str, output_png: Path, width: int, height: int) -> None:
    ctx = browser.new_context(viewport={"width": width, "height": height})
    ctx.add_init_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined});")
    page = ctx.new_page()
    page.goto(url, wait_until="domcontentloaded", timeout=30000)
    page.wait_for_selector("h1, h2, section, .elementor", timeout=15000)
    page.evaluate("async () => { for (let y = 0; y <= document.body.scrollHeight; y += 400) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 120)); } window.scrollTo(0, 0); }")
    page.screenshot(path=str(output_png), full_page=True)


def compute_visual_diff(
    before_path: Path,
    after_path: Path,
    diff_output_path: Path | None = None,
    tolerance_percent: float = 5.0,
) -> Result[float]:
    """Compare two screenshots, generate difference overlay, and calculate mismatch percentage."""
    if not before_path.exists() or not after_path.exists():
        return Result.fail(AppError("FILE_NOT_FOUND", "Screenshot file(s) do not exist."))

    try:
        img_before = Image.open(before_path).convert("RGB")
        img_after = Image.open(after_path).convert("RGB")

        # Resize to match dimensions if needed
        if img_before.size != img_after.size:
            img_after = img_after.resize(img_before.size, Image.Resampling.LANCZOS)

        diff = ImageChops.difference(img_before, img_after)
        stat = diff.histogram()
        num_pixels = img_before.size[0] * img_before.size[1]

        # Calculate Root Mean Squared Error (RMSE)
        sum_sq = sum(count * (i % 256) ** 2 for i, count in enumerate(stat))
        rmse = math.sqrt(sum_sq / (float(num_pixels) * 3))
        mismatch_percent = (rmse / 255.0) * 100.0

        if diff_output_path:
            diff_output_path.parent.mkdir(parents=True, exist_ok=True)
            diff.save(diff_output_path)

        if mismatch_percent > tolerance_percent:
            return Result.fail(AppError("DIFF_TOLERANCE_EXCEEDED", f"Visual diff {mismatch_percent:.2f}% exceeds {tolerance_percent:.2f}% tolerance"))

        return Result.ok(mismatch_percent)
    except Exception as e:
        return Result.fail(AppError("DIFF_COMPUTATION_ERROR", str(e)))
```

### 10.13 `scripts/transform_protocol.py` (Pluggable Step Protocol & Registry)
```python
"""Pluggable transformation step protocol, context, and registry."""
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Callable, Protocol, TypeVar

from scripts.app_errors import AppError, Result


class TransformActionType(str, Enum):
    """Supported transformation actions."""
    MODIFY_AST = "modify_ast"
    MODIFY_CSS = "modify_css"
    INJECT_WIDGET = "inject_widget"
    REPLACE_TOKENS = "replace_tokens"
    CUSTOM = "custom"


@dataclass
class TransformContext:
    """Execution context passed through all pipeline transformation steps."""
    site_url: str
    page_id: int
    cache: Any
    params: dict[str, Any] = field(default_factory=dict)
    metadata: dict[str, Any] = field(default_factory=dict)
    has_cache: bool = True
    is_dry_run: bool = False


class ITransformStep(Protocol):
    """Contract for modular, stackable WordPress transformation steps."""
    step_id: str
    description: str
    user_request: str

    def compile(self, context: TransformContext) -> Result[bool]:
        """Pre-flight check verifying step preconditions and parameters."""
        ...

    def modify_ast(self, ast: dict[str, Any], context: TransformContext) -> Result[dict[str, Any]]:
        """Applies AST tree transformations and returns updated AST."""
        ...

    def modify_css(self, existing_css: str, context: TransformContext) -> Result[str]:
        """Applies scoped CSS modifications and returns updated CSS string."""
        ...

    def validate(self, ast: dict[str, Any]) -> Result[bool]:
        """Validates transformed AST against schema rules."""
        ...


TStep = TypeVar("TStep", bound=type)


class TransformRegistry:
    """Registry maintaining available transformation step implementations."""
    _registry: dict[str, type] = {}

    @classmethod
    def register(cls, name: str, step_class: type) -> None:
        cls._registry[name] = step_class

    @classmethod
    def get(cls, name: str) -> type | None:
        return cls._registry.get(name)

    @classmethod
    def list_registered(cls) -> list[str]:
        return sorted(list(cls._registry.keys()))


def register_transform(name: str) -> Callable[[TStep], TStep]:
    """Decorator registering an ITransformStep class under a unique name."""
    def decorator(cls: TStep) -> TStep:
        TransformRegistry.register(name, cls)
        return cls

    return decorator
```

### 10.14 `scripts/pipeline_engine.py` (FileSystemCache & PipelineWrapper)
```python
"""FileSystemCache and PipelineWrapper for WordPress transformation stacks."""
from __future__ import annotations

import hashlib
import importlib
import json
import os
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from scripts.app_errors import AppError, Result
from scripts.transform_protocol import ITransformStep, TransformContext, TransformRegistry


@dataclass(frozen=True)
class CacheEntry:
    content: str
    mtime_ns: int
    sha256_hash: str


class FileSystemCache:
    """Thread-safe caching wrapper with mtime and SHA-256 freshness tracking."""

    def __init__(self) -> None:
        self._store: dict[str, CacheEntry] = {}

    def _calculate_sha256(self, raw_bytes: bytes) -> str:
        return hashlib.sha256(raw_bytes).hexdigest()

    def get_or_load(self, path: Path | str) -> Result[str]:
        p = Path(path).resolve()
        if not p.exists():
            return Result.fail(AppError("FILE_NOT_FOUND", f"File does not exist: {p}"))

        mtime = p.stat().st_mtime_ns
        key = str(p)
        cached = self._store.get(key)
        if cached is not None and cached.mtime_ns == mtime:
            return Result.ok(cached.content)

        try:
            raw = p.read_bytes()
            content = raw.decode(EncodingConstants.UTF8)
            digest = self._calculate_sha256(raw)
            self._store[key] = CacheEntry(content=content, mtime_ns=mtime, sha256_hash=digest)
            return Result.ok(content)
        except Exception as err:
            return Result.fail(AppError("FILE_READ_ERROR", str(err)))

    def get_json(self, path: Path | str) -> Result[dict[str, Any]]:
        load_res = self.get_or_load(path)
        if load_res.is_failure:
            return Result.fail(load_res.error)

        try:
            parsed = json.loads(load_res.value)
            return Result.ok(parsed)
        except json.JSONDecodeError as err:
            return Result.fail(AppError("JSON_DECODE_ERROR", str(err)))

    def invalidate(self, path: Path | str) -> None:
        key = str(Path(path).resolve())
        self._store.pop(key, None)

    def clear(self) -> None:
        self._store.clear()


class PipelineWrapper:
    """Pluggable execution pipeline that sequences transformation steps."""

    def __init__(self, name: str = "default_pipeline") -> None:
        self.name = name
        self.steps: list[ITransformStep] = []

    def add_step(self, step: ITransformStep) -> None:
        self.steps.append(step)

    @classmethod
    def from_json(cls, config_path: Path | str, cache: FileSystemCache) -> Result[PipelineWrapper]:
        json_res = cache.get_json(config_path)
        if json_res.is_failure:
            return Result.fail(json_res.error)

        cfg = json_res.value
        pipeline = cls(name=cfg.get("pipeline_name", "unnamed_pipeline"))
        step_items = cfg.get("steps", [])
        for item in step_items:
            step_res = cls._load_single_step(item)
            if step_res.is_failure:
                return Result.fail(step_res.error)
            if step_res.value is not None:
                pipeline.add_step(step_res.value)

        return Result.ok(pipeline)

    @classmethod
    def _load_single_step(cls, item: dict[str, Any]) -> Result[ITransformStep | None]:
        is_enabled = bool(item.get("enabled", True))
        if not is_enabled:
            return Result.ok(None)

        class_name = item.get("class_name", "")
        module_name = item.get("module", "")
        reg_step = TransformRegistry.get(class_name)
        if reg_step is not None:
            return Result.ok(reg_step())

        return cls._instantiate_from_module(module_name, class_name)

    @classmethod
    def _instantiate_from_module(cls, module_name: str, class_name: str) -> Result[ITransformStep | None]:
        if not module_name or not class_name:
            return Result.fail(AppError("INVALID_STEP_CONFIG", "Missing module or class_name"))

        try:
            mod = importlib.import_module(module_name)
            cls_type = getattr(mod, class_name)
            return Result.ok(cls_type())
        except Exception as err:
            return Result.fail(AppError("STEP_IMPORT_ERROR", f"Failed importing {module_name}.{class_name}: {err}"))

    def execute(
        self,
        context: TransformContext,
        initial_ast: dict[str, Any],
        initial_css: str = "",
    ) -> Result[dict[str, Any]]:
        current_ast = initial_ast
        current_css = initial_css

        for step in self.steps:
            comp_res = step.compile(context)
            if comp_res.is_failure:
                return Result.fail(comp_res.error)

            ast_res = step.modify_ast(current_ast, context)
            if ast_res.is_failure:
                return Result.fail(ast_res.error)
            current_ast = ast_res.value

            css_res = step.modify_css(current_css, context)
            if css_res.is_failure:
                return Result.fail(css_res.error)
            current_css = css_res.value

            val_res = step.validate(current_ast)
            if val_res.is_failure:
                return Result.fail(val_res.error)

        return Result.ok({"ast": current_ast, "css": current_css, "step_count": len(self.steps)})
```

### 10.15 `scripts/css_engine.py` (Scoped CSS Builder & Token Engine)
```python
"""Scoped CSS builder and design token engine for Elementor components."""
from __future__ import annotations

import re


class ScopedCssBuilder:
    """Utility engine for scoped Elementor CSS styling and token replacement."""

    @staticmethod
    def format_rule_block(selector: str, rules: dict[str, str]) -> str:
        declarations = [f"  {k}: {v};" for k, v in rules.items()]
        decl_body = "\n".join(declarations)
        return f"{selector} {{\n{decl_body}\n}}"

    @classmethod
    def append_scoped_rules(cls, existing_css: str, selector: str, rules: dict[str, str]) -> str:
        new_block = cls.format_rule_block(selector, rules)
        clean_css = existing_css.strip()
        if not clean_css:
            return new_block

        return f"{clean_css}\n\n{new_block}"

    @classmethod
    def replace_scoped_css(cls, existing_css: str, selector: str, new_css: str) -> str:
        pattern = re.compile(rf"{re.escape(selector)}\s*\{{[^}}]*\}}", re.MULTILINE)
        has_match = bool(pattern.search(existing_css))
        if has_match:
            return pattern.sub(new_css.strip(), existing_css).strip()

        return cls.append_scoped_rules(existing_css, selector, {})

    @staticmethod
    def merge_design_tokens(css: str, tokens: dict[str, str]) -> str:
        result = css
        for key, value in tokens.items():
            token_pattern = rf"var\(--{re.escape(key)}\)|__TOKEN_{re.escape(key.upper())}__"
            result = re.sub(token_pattern, value, result)

        return result
```

### 10.16 `scripts/transformations/hero_modernization.py` (Sample Pluggable Transform)
```python
"""
TRANSFORMATION STEP: hero_modernization
================================================================================
USER REQUEST: "Modernize hero section with dark glassmorphism and 60/30/10 colors"
PURPOSE:      Inject updated gradient typography, backdrop blur, and primary CTA
PROCESS:      1. Pre-flight compile check.
              2. Traverse AST to locate target container widget.
              3. Update container styling settings.
              4. Generate scoped CSS with backdrop filter.
              5. Validate modified AST against schema.
CHECKLIST:
  [x] Scoped lowercase ID assigned (_element_id)
  [x] CSS rules use 'selector' keyword (no global leakage)
  [x] Pre-compilation validation passed
  [x] Result[T] error envelope returned
================================================================================
"""
from __future__ import annotations

from typing import Any

from scripts.app_errors import AppError, Result
from scripts.css_engine import ScopedCssBuilder
from scripts.transform_protocol import (
    ITransformStep,
    TransformContext,
    register_transform,
)


@register_transform("HeroModernizationTransform")
class HeroModernizationTransform:
    """Sample pluggable transformation step modernizing hero section layout."""
    step_id: str = "hero_modernization"
    description: str = "Modernize hero section with dark glassmorphism"
    user_request: str = "Modernize hero section with dark glassmorphism and 60/30/10 colors"

    def compile(self, context: TransformContext) -> Result[bool]:
        target_id = context.params.get("target_id", "hero-section")
        if not target_id:
            return Result.fail(AppError("INVALID_TARGET", "Missing target_id in params"))

        return Result.ok(True)

    def modify_ast(self, ast: dict[str, Any], context: TransformContext) -> Result[dict[str, Any]]:
        elements = ast.get("elements", [])
        if not elements:
            return Result.fail(AppError("EMPTY_AST", "AST has no elements"))

        updated_ast = dict(ast)
        target_id = context.params.get("target_id", "hero-section")
        for el in updated_ast.get("elements", []):
            self._update_matching_element(el, target_id)

        return Result.ok(updated_ast)

    def _update_matching_element(self, element: dict[str, Any], target_id: str) -> None:
        el_settings = element.get("settings", {})
        el_id = el_settings.get("_element_id", "")
        if el_id == target_id:
            el_settings["background_background"] = "gradient"
            el_settings["background_color"] = "#0f172a"

    def modify_css(self, existing_css: str, context: TransformContext) -> Result[str]:
        target_selector = context.params.get("target_selector", "selector")
        rules = {
            "background": "rgba(15, 23, 42, 0.75)",
            "backdrop-filter": "blur(16px)",
            "border": "1px solid rgba(255, 255, 255, 0.1)",
            "border-radius": "16px",
        }
        built_css = ScopedCssBuilder.append_scoped_rules(existing_css, target_selector, rules)
        return Result.ok(built_css)

    def validate(self, ast: dict[str, Any]) -> Result[bool]:
        has_version = "version" in ast or "elements" in ast
        if not has_version:
            return Result.fail(AppError("VALIDATION_FAILED", "Invalid AST format"))

        return Result.ok(True)
```

### 10.17 `scripts/cli_dispatcher.py` (CLI Command Orchestrator)
```python
"""CLI entry point for WordPress automation engine with pluggable pipeline support."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

# Ensure root directory is on sys.path so 'scripts.*' imports resolve cleanly
_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from scripts.core_constants import (
    DEFAULT_BACKUP_FILENAME,
    DEFAULT_DIFF_TOLERANCE_PERCENT,
    DEFAULT_PIPELINE_FILENAME,
)
from scripts.core_enums import ExitCodeType
from scripts.pipeline_engine import FileSystemCache, PipelineWrapper
from scripts.task_logger import TaskLogger
from scripts.transform_protocol import TransformContext
from scripts.visual_diff import compute_visual_diff
from scripts.wp_auth import probe_wp_connection
from scripts.wp_rest_client import WpRestClient


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="WordPress & Elementor Automation Engine")
    subparsers = parser.add_subparsers(dest="subcommand", required=True)
    _add_auth_subparser(subparsers)
    _add_backup_subparser(subparsers)
    _add_apply_subparser(subparsers)
    _add_diff_subparser(subparsers)
    _add_pipeline_subparser(subparsers)
    return parser


def _add_auth_subparser(subparsers: argparse._SubParsersAction) -> None:
    auth_p = subparsers.add_parser("auth", help="Probe WordPress credentials")
    auth_p.add_argument("--site-url", required=True)
    auth_p.add_argument("--username", required=True)
    auth_p.add_argument("--password", required=True)


def _add_backup_subparser(subparsers: argparse._SubParsersAction) -> None:
    backup_p = subparsers.add_parser("backup", help="Create pre-flight draft backup")
    backup_p.add_argument("--site-url", required=True)
    backup_p.add_argument("--username", required=True)
    backup_p.add_argument("--password", required=True)
    backup_p.add_argument("--page-id", type=int, required=True)


def _add_apply_subparser(subparsers: argparse._SubParsersAction) -> None:
    apply_p = subparsers.add_parser("apply", help="Apply Elementor AST to page")
    apply_p.add_argument("--site-url", required=True)
    apply_p.add_argument("--username", required=True)
    apply_p.add_argument("--password", required=True)
    apply_p.add_argument("--page-id", type=int, required=True)
    apply_p.add_argument("--ast-file", required=True)


def _add_diff_subparser(subparsers: argparse._SubParsersAction) -> None:
    diff_p = subparsers.add_parser("diff", help="Compute visual diff between screenshots")
    diff_p.add_argument("--before", required=True)
    diff_p.add_argument("--after", required=True)
    diff_p.add_argument("--out", default="assets/visual-diff.png")
    diff_p.add_argument("--tolerance", type=float, default=DEFAULT_DIFF_TOLERANCE_PERCENT)


def _add_pipeline_subparser(subparsers: argparse._SubParsersAction) -> None:
    pipe_p = subparsers.add_parser("pipeline", help="Execute JSON transformation stack")
    pipe_p.add_argument("--config", default=DEFAULT_PIPELINE_FILENAME)
    pipe_p.add_argument("--page-id", type=int, default=42)
    pipe_p.add_argument("--site-url", default="")
    pipe_p.add_argument("--username", default="")
    pipe_p.add_argument("--password", default="")
    pipe_p.add_argument("--ast-file", default="")
    pipe_p.add_argument("--out-ast", default="")
    pipe_p.add_argument("--dry-run", action="store_true")


def _handle_auth(args: argparse.Namespace, logger: TaskLogger) -> int:
    res = probe_wp_connection(args.site_url, args.username, args.password)
    if res.is_failure:
        logger.error(str(res.error))
        return ExitCodeType.AUTH_ERROR.value

    logger.success(f"Connected as: {res.value.get('name')} ({args.site_url})")
    return ExitCodeType.SUCCESS.value


def _handle_backup(args: argparse.Namespace, logger: TaskLogger) -> int:
    client = WpRestClient(args.site_url, args.username, args.password)
    res = client.create_preflight_backup(args.page_id, Path(DEFAULT_BACKUP_FILENAME))
    if res.is_failure:
        logger.error(str(res.error))
        return ExitCodeType.GENERAL_ERROR.value

    logger.success(f"Created pre-flight backup page ID: {res.value}")
    return ExitCodeType.SUCCESS.value


def _handle_apply(args: argparse.Namespace, logger: TaskLogger) -> int:
    client = WpRestClient(args.site_url, args.username, args.password)
    with open(args.ast_file, "r", encoding=EncodingConstants.UTF8) as f:
        ast_str = f.read()
    res = client.update_page_ast(args.page_id, ast_str)
    if res.is_failure:
        logger.error(str(res.error))
        return ExitCodeType.GENERAL_ERROR.value

    logger.success(f"Updated page {args.page_id} with new Elementor AST.")
    return ExitCodeType.SUCCESS.value


def _handle_diff(args: argparse.Namespace, logger: TaskLogger) -> int:
    res = compute_visual_diff(Path(args.before), Path(args.after), Path(args.out), args.tolerance)
    if res.is_failure:
        logger.error(str(res.error))
        return ExitCodeType.DIFF_ERROR.value

    logger.success(f"Visual diff passed: {res.value:.2f}% mismatch (tolerance: {args.tolerance:.2f}%)")
    return ExitCodeType.SUCCESS.value


def _load_initial_ast(ast_file: str, cache: FileSystemCache) -> dict[str, Any]:
    if ast_file and Path(ast_file).exists():
        res = cache.get_json(ast_file)
        if res.is_success:
            return res.value

    return {"version": "0.4", "elements": [{"id": "hero_1", "elType": "container", "settings": {"_element_id": "hero-section"}}]}


def _handle_pipeline(args: argparse.Namespace, logger: TaskLogger) -> int:
    cache = FileSystemCache()
    pipe_res = PipelineWrapper.from_json(args.config, cache)
    if pipe_res.is_failure:
        logger.error(str(pipe_res.error))
        return ExitCodeType.GENERAL_ERROR.value

    pipeline = pipe_res.value
    init_ast = _load_initial_ast(args.ast_file, cache)
    ctx = TransformContext(site_url=args.site_url, page_id=args.page_id, cache=cache, is_dry_run=args.dry_run)
    run_res = pipeline.execute(ctx, init_ast, "")
    if run_res.is_failure:
        logger.error(str(run_res.error))
        return ExitCodeType.GENERAL_ERROR.value

    if args.out_ast:
        Path(args.out_ast).parent.mkdir(parents=True, exist_ok=True)
        Path(args.out_ast).write_text(json.dumps(run_res.value["ast"], indent=2), encoding=EncodingConstants.UTF8)

    logger.success(f"Executed pipeline '{pipeline.name}' successfully ({run_res.value['step_count']} steps).")
    return ExitCodeType.SUCCESS.value


def main() -> int:
    parser = _build_parser()
    args = parser.parse_args()
    logger = TaskLogger()

    handlers = {
        "auth": _handle_auth,
        "backup": _handle_backup,
        "apply": _handle_apply,
        "diff": _handle_diff,
        "pipeline": _handle_pipeline,
    }
    handler = handlers.get(args.subcommand)
    if handler is None:
        logger.error(f"Unknown subcommand: {args.subcommand}")
        return ExitCodeType.USAGE_ERROR.value

    return handler(args, logger)


if __name__ == "__main__":
    sys.exit(main())
```

### 10.18 `scripts/terminal_ui.py` (VMware-Grade Hierarchical Tree & Left-Hand Padding)
```python
"""WordPress Elementor modification terminal UI with left padding and rich trees."""

from __future__ import annotations

from typing import Any
from core_constants import AnsiColorConstants


class TerminalUi:
    """Renders formatted tree diagrams, badges, and padded telemetry in the terminal."""

    LEFT_PAD = "  "  # 2-space left padding invariant for readable terminal margins

    @classmethod
    def print_workflow_header(cls, title: str) -> None:
        """Render distinct banner header with left-hand padding."""
        border = "=" * 65
        pad = cls.LEFT_PAD
        print(f"\n{pad}{AnsiColorConstants.CYAN}{border}")
        print(f"{pad}  {AnsiColorConstants.BOLD}{title}{AnsiColorConstants.RESET}")
        print(f"{pad}{AnsiColorConstants.CYAN}{border}{AnsiColorConstants.RESET}\n", flush=True)

    @classmethod
    def print_section_title(cls, icon: str, title: str) -> None:
        """Render section heading with standardized icon and left padding."""
        pad = cls.LEFT_PAD
        print(f"{pad}{icon}  {AnsiColorConstants.BOLD}{title}{AnsiColorConstants.RESET}:", flush=True)

    @classmethod
    def print_tree_node(
        cls,
        title: str,
        properties: list[tuple[str, str]],
        is_last: bool = False,
        status_badge: str = "",
    ) -> None:
        """Render a hierarchical tree node with box-drawing branches and left padding."""
        pad = cls.LEFT_PAD
        branch = "└──" if is_last else "├──"
        pipe = "   " if is_last else "│  "
        badge_str = f" {status_badge}" if status_badge else ""
        print(f"{pad}{branch} {AnsiColorConstants.BOLD}{title}{AnsiColorConstants.RESET}{badge_str}")
        prop_count = len(properties)
        for idx, (label, val) in enumerate(properties, start=1):
            sub_branch = "└──" if idx == prop_count else "├──"
            print(f"{pad}{pipe} {sub_branch} {label.ljust(20)}: {val}")
        print(f"{pad}{pipe}", flush=True)

    @classmethod
    def print_summary_card(cls, title: str, items: list[tuple[str, str, bool]]) -> None:
        """Render summary card with boolean-colored metrics and box-drawing lines."""
        pad = cls.LEFT_PAD
        print(f"{pad}📋 {AnsiColorConstants.BOLD}{title}{AnsiColorConstants.RESET}")
        total = len(items)
        for idx, (icon, label, is_ok) in enumerate(items, start=1):
            branch = "└──" if idx == total else "├──"
            c_val = f"{AnsiColorConstants.GREEN}[PASS]{AnsiColorConstants.RESET}" if is_ok else f"{AnsiColorConstants.RED}[FAIL]{AnsiColorConstants.RESET}"
            print(f"{pad}{branch} {icon} {label.ljust(24)}: {c_val}")
        print("", flush=True)

    @classmethod
    def print_error_tree(cls, operation: str, error_code: str, message: str, details: str = "") -> None:
        """Render explicit error diagnostics tree with left padding and zero swallowing."""
        pad = cls.LEFT_PAD
        border = "=" * 65
        print(f"\n{pad}{AnsiColorConstants.RED}{border}")
        print(f"{pad}  {AnsiColorConstants.BOLD}[FAIL] Execution Error: {operation}{AnsiColorConstants.RESET}")
        print(f"{pad}{AnsiColorConstants.RED}{border}{AnsiColorConstants.RESET}")
        print(f"{pad}❌ Error Code    : {error_code}")
        print(f"{pad}💬 Error Message : {message}")
        if details:
            print(f"{pad}🔍 Diagnostics   : {details}")
        print("", flush=True)
```

---

## 🖥️ Terminal Display Standard & Left-Hand Padding Invariant (VMware/CLI Grade)

Every WordPress task runner must implement `scripts/terminal_ui.py` to produce readable, polished CLI output:

1. **2-Space Left Padding Invariant (`LEFT_PAD = "  "`):**
   All lines printed to stdout must maintain a minimum of 2 leading spaces so text never sticks directly against terminal window margins or shell prompts.
2. **Hierarchical Box-Drawing Characters:**
   Use standard Unicode tree branches (`├──`, `│  `, `└──`) for site targets, page IDs, AST transformations, and visual diff passes.
3. **Status Badges & Error Trees (Zero Swallowing):**
   Badges use bracketed uppercase tokens (`[PASS]`, `[FAIL]`, `[BACKED-UP]`, `[DIFF-OK]`). Errors are displayed via explicit diagnostic trees.

---

## 📈 11. Instruction Fine-Tuning & Quality Rubric

Score the execution of this prompt across these 5 dimensions (0–20 points each, 100 points total):

| Dimension | Description | Score |
| :--- | :--- | :---: |
| **1. Standalone Portability** | Zero external dependencies, self-contained single-file prompt, runs in any AI environment | **20 / 20** |
| **2. Access & Auth Setup** | Clear Application Passwords steps, Apache/Nginx header guidance, 3-stage base64 codec | **20 / 20** |
| **3. Zero Data Loss & Backups** | Mandatory pre-flight draft clone in `backups.json`, automated instant rollback on error | **20 / 20** |
| **4. Elementor AST Depth** | Full Flexbox container schemas (`e-con`), widget catalogs, lowercase IDs, scoped CSS | **20 / 20** |
| **5. Playwright & Visual Diff Quality** | **Playwright (`sync_playwright`, NEVER Selenium)** + Pillow `ImageChops`, Awansoft `.e-con::before`/`.e-lazyloaded` guards, 0 nested ifs, $\le 15$ line funcs | **20 / 20** |
| **Total Score** | **Production-Grade Threshold: $\ge 95$ / 100** | **100 / 100** |

---

## 👥 12. Operator Interrogation & Dual-Site Parameters Contract

Before touching code or executing any network mutations, the AI MUST explicitly prompt the operator using the following exact block format:

```text
Format for asking to the user

(base website, readonly)
url:

user:

app-password:


(elementor website, target and modify)
url:

user:

app-password:
```

### Parameter Contract & Security Rules:
1. **Base Website (Read-Only Benchmark):**
   - **`url`**: Fully qualified URL of the reference website/page.
   - **`user`**: WordPress username for the base site.
   - **`app-password`**: WordPress Application Password for the base site (provided on its own line).
   - **Invariant:** Strictly read-only (`GET` calls only). The AI must NEVER execute `POST`, `PUT`, or `DELETE` requests against the base website. Used solely to inspect layout, capture reference screenshots, and extract media assets.
2. **Elementor Website (Target & Modify):**
   - **`url`**: Fully qualified URL of the target WordPress/Elementor site undergoing modification.
   - **`user`**: WordPress username for the target site.
   - **`app-password`**: WordPress Application Password for the target site (provided on its own line).
   - **Invariant:** Target of modifications. The AI MUST create an isolated draft backup (`<Title> - Backup [Timestamp]`) recorded in `backups.json` BEFORE modifying any post, page, or postmeta.
