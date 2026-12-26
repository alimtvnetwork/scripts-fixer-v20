# 29: GitLab Chunked Raw Update and Binary Manifest

**Spec ID:** `UPD-29`
**Status:** Active (Normative)
**Scope:** GitLab raw and API v4 update checking, canonical `binary-info.json` schema, reachability probing, Cloudflare/auth redirect guards (RCA-80/81), multi-volume 7z LZMA2 download and verification, and `--check-update` JSON probe contract.
**Companion Specs:**

- [24-update-check-mechanism/readme.md](./24-update-check-mechanism/readme.md)
- [27-generic-installer-behavior.md](./27-generic-installer-behavior.md)
- [../16-generic-release/11-gitlab-raw-chunked-release-channel.md](../16-generic-release/11-gitlab-raw-chunked-release-channel.md)
- [../21-app/08-distribution-and-release.md](../21-app/08-distribution-and-release.md)

---

## 1. Dual-URL GitLab Raw and API v4 Resolution

When GitHub Releases is unavailable, rate-limited, or blocked by asset size/network policy, applications and CLI installers SHALL resolve updates from a public GitLab repository supporting both dedicated repositories (Mode A) and shared folder mirrors (Mode B).

### 1.1 Endpoint Model (`DeployEndpoints`)

| Field | Default / Pattern | Purpose |
|---|---|---|
| `namespace` | `rup-gitlab` (or configured owner) | GitLab group or user namespace |
| `deploy_repo` | `deploy-<project>` (e.g. `deploy-antigravity-manager`) | Mode A dedicated binary deployment repository |
| `mirror_repo` | `r-files` | Mode B shared folder-distribution mirror repository |
| `project_folder` | `<project>` (e.g. `antigravity-manager`) | Subdirectory path when using Mode B shared repo |
| `manifest_raw_url` | `https://gitlab.com/<ns>/<deploy_repo>/-/raw/main/binary-info.json` | Primary manifest URL |
| `mirror_manifest_raw_url` | `https://gitlab.com/<ns>/<mirror_repo>/-/raw/main/<folder>/binary-info.json` | Secondary public mirror manifest URL |
| `tags_api_url` | `https://gitlab.com/api/v4/projects/<ns>%2F<deploy_repo>/repository/tags?per_page=50` | Secondary version resolution fallback when raw manifest fails |

### 1.2 Raw URL Builders

Both web-raw and API v4 file-raw endpoints MUST be constructible from `(namespace, repo, branch, file_path)`:

1. **Clean Web Raw URL:**

```text
https://gitlab.com/{namespace}/{repo}/-/raw/{branch}/{file_path}
```

2. **GitLab REST API v4 Raw URL:**

```text
https://gitlab.com/api/v4/projects/{namespace}%2F{repo}/repository/files/{percent_encoded_file_path}/raw?ref={branch}
```

Where `percent_encoded_file_path` percent-encodes `/` as `%2F` and spaces as `%20`.

---

## 2. Canonical `binary-info.json` Manifest Contract

### 2.1 Top-Level Schema (`draft/2020-12`)

Every published GitLab raw release MUST publish `binary-info.json` at repository root (Mode A) or `<project>/binary-info.json` (Mode B) conforming to this schema:

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "type": "object",
  "required": [
    "$schema",
    "project",
    "latest",
    "version",
    "releaseDate",
    "binaryName",
    "archiveFormat",
    "chunks",
    "repository"
  ],
  "properties": {
    "$schema": { "const": "https://json-schema.org/draft/2020-12/schema" },
    "project": { "type": "string", "minLength": 1 },
    "latest": { "type": "string", "minLength": 1 },
    "version": { "type": "string", "minLength": 1 },
    "releaseDate": { "type": "string", "format": "date-time" },
    "binaryName": { "type": "string", "minLength": 1 },
    "binaries": { "type": "array", "items": { "type": "string" } },
    "executableWindows": { "type": "string" },
    "executableLinux": { "type": "string" },
    "archiveFormat": { "enum": ["7z", "zip"] },
    "isConfidential": { "type": "boolean" },
    "totalSizeBytes": { "type": "integer", "minimum": 0 },
    "totalArchiveSizeBytes": { "type": "integer", "minimum": 0 },
    "platform": { "type": "string" },
    "mode": { "type": "string" },
    "chunks": {
      "type": "array",
      "minItems": 1,
      "items": {
        "type": "object",
        "required": ["part", "fileName", "sizeBytes", "sha256", "downloadUrl"],
        "properties": {
          "part": { "type": "integer", "minimum": 1 },
          "fileName": { "type": "string", "minLength": 1 },
          "sizeBytes": { "type": "integer", "minimum": 1 },
          "sha256": { "type": "string", "pattern": "^[a-f0-9]{64}$" },
          "downloadUrl": { "type": "string", "format": "uri" }
        }
      }
    },
    "repository": {
      "type": "object",
      "required": ["provider", "namespace", "repo", "rawBaseUrl"],
      "properties": {
        "provider": { "const": "gitlab" },
        "namespace": { "type": "string" },
        "repo": { "type": "string" },
        "folder": { "type": "string" },
        "rawBaseUrl": { "type": "string", "format": "uri" },
        "currentSizeBytes": { "type": "integer", "minimum": 0 }
      }
    },
    "installers": {
      "type": "object",
      "properties": {
        "oneLinerWindows": { "type": "string" },
        "oneLinerLinux": { "type": "string" },
        "oneLinerMac": { "type": "string" },
        "windowsWithVersion": { "type": "string" },
        "linuxWithVersion": { "type": "string" },
        "macWithVersion": { "type": "string" }
      }
    },
    "platforms": {
      "type": "object",
      "additionalProperties": {
        "type": "object",
        "required": ["version", "chunks"],
        "properties": {
          "version": { "type": "string" },
          "releaseDate": { "type": "string", "format": "date-time" },
          "totalSizeBytes": { "type": "integer", "minimum": 0 },
          "totalArchiveSizeBytes": { "type": "integer", "minimum": 0 },
          "executable": { "type": "string" },
          "binaries": { "type": "array", "items": { "type": "string" } },
          "assetUrl": { "type": "string" },
          "assetSize": { "type": "integer", "minimum": 0 },
          "checksumUrl": { "type": "string" },
          "chunks": { "type": "array" }
        }
      }
    }
  }
}
```

### 2.2 Concrete Multi-Platform Example Payload

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "project": "antigravity-manager",
  "latest": "4.36.0",
  "version": "4.36.0",
  "releaseDate": "2026-11-29T12:00:00Z",
  "binaryName": "agm-ui",
  "binaries": ["agm-ui.exe", "agm-alim.exe", "agm.exe"],
  "executableWindows": "agm-ui.exe",
  "executableLinux": "agm-ui",
  "archiveFormat": "7z",
  "isConfidential": false,
  "totalSizeBytes": 48234496,
  "totalArchiveSizeBytes": 15728640,
  "platform": "windows-amd64",
  "chunks": [
    {
      "part": 1,
      "fileName": "dist/v4.36.0/windows-amd64/agm-v4.36.0-windows-amd64.7z.001",
      "sizeBytes": 8388608,
      "sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
      "downloadUrl": "https://gitlab.com/rup-gitlab/deploy-antigravity-manager/-/raw/main/dist/v4.36.0/windows-amd64/agm-v4.36.0-windows-amd64.7z.001"
    }
  ],
  "repository": {
    "provider": "gitlab",
    "namespace": "rup-gitlab",
    "repo": "deploy-antigravity-manager",
    "folder": "",
    "rawBaseUrl": "https://gitlab.com/rup-gitlab/deploy-antigravity-manager/-/raw/main",
    "currentSizeBytes": 148902144
  },
  "installers": {
    "oneLinerWindows": "irm https://gitlab.com/rup-gitlab/deploy-antigravity-manager/-/raw/main/install.ps1 | iex",
    "oneLinerLinux": "curl -fsSL https://gitlab.com/rup-gitlab/deploy-antigravity-manager/-/raw/main/install.sh | bash",
    "oneLinerMac": "curl -fsSL https://gitlab.com/rup-gitlab/deploy-antigravity-manager/-/raw/main/install.sh | bash",
    "windowsWithVersion": "$env:AGM_VERSION='4.36.0'; irm https://gitlab.com/rup-gitlab/deploy-antigravity-manager/-/raw/main/install.ps1 | iex",
    "linuxWithVersion": "AGM_VERSION=4.36.0 curl -fsSL https://gitlab.com/rup-gitlab/deploy-antigravity-manager/-/raw/main/install.sh | bash",
    "macWithVersion": "AGM_VERSION=4.36.0 curl -fsSL https://gitlab.com/rup-gitlab/deploy-antigravity-manager/-/raw/main/install.sh | bash"
  },
  "platforms": {
    "windows-amd64": {
      "version": "4.36.0",
      "releaseDate": "2026-11-29T12:00:00Z",
      "totalSizeBytes": 48234496,
      "totalArchiveSizeBytes": 15728640,
      "executable": "agm-ui.exe",
      "binaries": ["agm-ui.exe", "agm-alim.exe", "agm.exe"],
      "chunks": []
    }
  }
}
```

### 2.3 Platform Key Lookup & Legacy Compatibility

1. Clients MUST inspect `platforms["<os>-<arch>"]` first (for example `windows-amd64`, `linux-amd64`, `darwin-arm64`, `darwin-amd64`).
2. If `platforms` omits `<os>-<arch>` (for example single-platform legacy manifests), clients fall back to top-level `chunks`, `version`, and `executableWindows`/`executableLinux`.
3. When `mode == "muse"`, installers also reconcile optional companion file `muse-manifest.json` using the same raw URL and API v4 fallback chain.

---

## 3. Reachability Probing and Cloudflare / Auth-Redirect Guard (RCA-80 / RCA-81)

GitLab repositories accidentally created as private OR gated by Cloudflare anti-bot challenges return HTTP `302` redirects to `/users/sign_in` or HTTP `403` HTML interstitials (`Cf-Mitigated: challenge`). Unchecked clients previously parsed HTML `<html` into JSON or piped HTML straight into `iex`/`bash`/`7z`.

### 3.1 Chunk Reachability Probe (`HEAD` + `Range: bytes=0-0`)

```text
GET/HEAD Probe Sequence per Chunk URL:
  1. Send HTTP HEAD (allow redirects inspected, 8s timeout).
     - If status is 2xx and final URL does NOT contain "/users/sign_in": PASS.
  2. If HEAD returns 405, 403, or non-2xx:
     - Send HTTP GET with header `Range: bytes=0-0`.
     - Check status is 200 or 206 (`is_success()`).
     - Inspect Content-Type and first bytes for HTML challenge markers.
```

### 3.2 Mandatory HTML Challenge & Login Redirect Interception

Before decoding `binary-info.json`, evaluating an installer script, or accepting a downloaded archive chunk, clients MUST abort cleanly if ANY of these signals appear:

| Signal | Condition | Required Action |
|---|---|---|
| Login Redirect | Redirect target contains `/users/sign_in` or final URL domain switches to sign-in route | Reject as `PRIVATE_REPO_AUTH_REQUIRED`; never pass HTML to shell or JSON parser |
| Cloudflare Interstitial | `Cf-Mitigated` header contains `challenge` or HTTP `403` with `text/html` | Reject as `CLOUDFLARE_CHALLENGE_BLOCKED`; fall back to API v4 / `r-files` mirror / Tags API |
| HTML Content Sniffing | Trimmed body prefix matches `<!doctype`, `<html`, `<head`, `<`, or contains `Just a moment...` or `cUPMDTk` | Abort immediately with contextual `AppError`; never write corrupt HTML as `.7z.001` |
| Private Override Token | Caller sets explicit `GITLAB_TOKEN` for private verification tests | Attach header `PRIVATE-TOKEN: <token>`; public release distribution MUST remain unauthenticated (`visibility=public`, `enforce_auth_checks_on_uploads=false`) |

### 3.3 Tags API v4 Fallback Ordering

When `manifest_raw_url` and `mirror_manifest_raw_url` both fail or return HTML/challenge pages:

1. Query `GET https://gitlab.com/api/v4/projects/{ns}%2F{repo}/repository/tags?per_page=50`.
2. Strip leading `v` from tag `name` values and select the highest valid SemVer tag.
3. Reject blocked pre-release or forbidden major/track tags (e.g., application guard helpers such as `is_forbidden_v5` when an application blocks an incompatible channel bump).

---

## 4. Multi-Volume 7z LZMA2 Download and Verification

### 4.1 Per-Volume Acquisition Precedence

For each `ChunkInfo` entry (`part = 1..N`) resolved for the active `<os>-<arch>`:

1. **Local Stage Check (`--local-dir` / `.staging`):** If `<local_dir>/<fileName>` or `.staging/<fileName>` exists AND its SHA-256 matches `chunk.sha256`, skip network transfer and reuse the local file.
2. **Primary Downloader (`aria2c`):** If `aria2c` is present on `PATH`, download with deterministic concurrency flags:
   - `-x 16 -s 16 -j 4 --min-split-size=1M --max-concurrent-downloads=4 --file-allocation=none --auto-file-renaming=false --allow-overwrite=true`
3. **Standard HTTP Fallback:** If `aria2c` is absent or exits non-zero, use `curl -fsSL --retry 3` (POSIX) or `Invoke-WebRequest -UseBasicParsing` / `.NET HttpClient` (Windows).
4. **URL Failover Ladder per Chunk:**
   - Primary `chunk.downloadUrl` (GitLab `/-/raw/main/...`)
   - GitLab API v4 raw URL (`/api/v4/projects/.../repository/files/.../raw?ref=main`)
   - Secondary `r-files` public mirror URL (`https://gitlab.com/<ns>/r-files/-/raw/main/<project>/<fileName>`)

### 4.2 Per-Chunk SHA-256 Verification and 7z Extraction

1. After each chunk completes, compute lowercase hex SHA-256 over the downloaded bytes and assert strict equality with `chunk.sha256`. Delete corrupt partial files immediately and fail loudly rather than concatenating bad volumes.
2. Verify `7z` or `7za` availability before extracting; auto-provision if missing via repository-bundled `tools/7za.exe`, Winget/Chocolatey (Windows), or `p7zip-full`/`p7zip` (Linux/macOS).
3. Extract from volume 1 (`*.7z.001`) into an isolated temporary staging directory:

```bash
7z x -y "-o${EXTRACT_DIR}" "${FIRST_CHUNK_PATH}"
```

4. Validate non-zero extracted binary size before calling the atomic swap workflow defined in [30-multi-binary-atomic-swap-and-fleet-audit.md](./30-multi-binary-atomic-swap-and-fleet-audit.md).

---

## 5. `--check-update` / `-CheckUpdate` JSON Probe Contract

Installers (`install.sh --check-update` and `install.ps1 -CheckUpdate`) MUST expose a lightweight side-effect-free probe mode consumed by desktop/CLI updaters:

1. **Execution Budget:** Completes cleanly or times out cleanly inside `8` seconds (`await_script_output` timeout = `8s`).
2. **No Mutating Side Effects:** Probe mode MUST NOT download `*.7z.*` archives, stop processes, or modify installed binaries.
3. **Stdout Wire Format:** Exit `0` with a single compact JSON line on stdout:

```json
{"latest_version":"4.36.0","current_version":"4.35.2","has_update":true,"release_notes":"Official release v4.36.0"}
```

4. **Error Discipline:** Network failures, Cloudflare HTML challenges, or SemVer parse failures MUST exit non-zero with diagnostic text on stderr so the caller's `update_checker` surfaces an `AppError` rather than silently reporting `"up to date"`.

---

## 6. Blind-AI Acceptance Criteria

| ID | Criterion | Verification Method |
|---|---|---|
| `AC-29-01` | Manifest validator enforces `$schema` `draft/2020-12`, `chunks[].sha256` 64-hex, `repository`, and `platforms` keys | JSON Schema validation against `binary-info.json` |
| `AC-29-02` | Chunk reachability uses `HEAD` with fallback `GET Range: bytes=0-0` | HTTP mock test returning `405` on `HEAD` and `206` on `Range` |
| `AC-29-03` | HTML challenge (`<html`, `Just a moment`, `Cf-Mitigated: challenge`) or `302` `/users/sign_in` aborts before JSON/shell execution | Simulated 302/403 response asserts typed error and zero shell eval |
| `AC-29-04` | `--local-dir` / `.staging` hit skips network when chunk SHA-256 matches | Offline installer test with pre-staged chunk + manifest |
| `AC-29-05` | Corrupted chunk failing `sha256` aborts extraction prior to invoking `7z x` | Mutate 1 byte in `.7z.001` and assert non-zero exit |
| `AC-29-06` | Tags API v4 (`per_page=50`) resolves highest valid SemVer tag when raw manifest fails | Mock raw URL 404 + Tags API 200 |
| `AC-29-07` | `--check-update` / `-CheckUpdate` exits `0` within `8s` emitting compact single-line JSON with zero disk writes | Subprocess test checking stdout schema & mtime immutability |
