# 08: Dual-Provider Distribution and Folder Hosting

**Spec ID:** `DIST-08`
**Status:** Active (Normative)
**Scope:** Unified distribution across GitHub Releases (primary standard channel) and GitLab Raw chunked repositories (Mode A dedicated `deploy-<project>` vs Mode B shared `r-files/<project>/`), `9.5 GB` (`9_500_000_000`) repository rollover ceiling, `--no-clone` / `--api-push` REST API commits, and unauthenticated HTTP `200 OK` public verification gates.
**Companion Specs:**

- [04-release-pipeline.md](./04-release-pipeline.md)
- [../14-update/29-gitlab-chunked-raw-update-and-binary-manifest.md](../14-update/29-gitlab-chunked-raw-update-and-binary-manifest.md)
- [../16-generic-release/11-gitlab-raw-chunked-release-channel.md](../16-generic-release/11-gitlab-raw-chunked-release-channel.md)
- [../21-app/08-distribution-and-release.md](../21-app/08-distribution-and-release.md)

---

## 1. Dual-Provider Distribution Strategy

Public project delivery supports two complementary release backbones so users behind corporate firewalls, GitHub rate limits, or GitLab CDN proxies always retain a fast, verifiable install path:

| Channel | Hosting Model | Archive Format | Max Single File Constraint | Client Entrypoint |
|---|---|---|---|---|
| **GitHub Releases** | Version-tagged release assets on primary source repo | Native binary / `.zip` / `.tar.gz` + `.sha256` | `2 GB` per asset; `generateReleaseNotes: false` | `install.{ps1,sh}` (`09-version-pinned-release-installers.md`) |
| **GitLab Raw Chunked** | Mode A (`deploy-<project>`) or Mode B (`r-files/<project>/`) on `main` + tags | `7z` LZMA2 split volumes (`5m` or `8m` bytes, `.7z.001..N`) | `9.5 GB` per Git repo before automatic rollover | `binary-info.json` + `install-gitlab.{ps1,sh}` |

---

## 2. GitLab Topology: Mode A vs Mode B

Publishers select between dedicated per-project repositories and multi-project folder distribution inside one shared hosting repository:

### 2.1 Mode A — Dedicated Project Repository (`deploy-<project>`)

- **Repository Slug:** `<namespace>/deploy-<project>` (default namespace `rup-gitlab`, e.g., `rup-gitlab/deploy-antigravity-manager`).
- **Layout:**
  - `binary-info.json` (root manifest)
  - `install.ps1` / `install.sh` (root platform installers pointing to relative `dist/...` chunks)
  - `dist/v<version>/<os>-<arch>/<binary>-v<version>-<os>-<arch>.7z.001..N`
  - Optional `CHANGELOG.md` / `README.md` with install one-liners.
- **Best For:** Flagship desktop apps and large multi-platform binaries requiring independent rollover lifecycles (`deploy-<project>-2`) and isolated Git history.

### 2.2 Mode B — Shared Folder Distribution Repository (`r-files/<project>/`)

- **Repository Slug:** `<namespace>/r-files` (`folder = <project>`).
- **Layout:**
  - `<project>/binary-info.json`
  - `<project>/install.ps1` / `<project>/install.sh`
  - `<project>/dist/v<version>/<os>-<arch>/*.7z.001..N`
- **Best For:** Small CLI utilities, internal SDK mirrors, documentation/binary sidecars, or secondary public failover mirrors referenced by `mirror_manifest_raw_url` in [29-gitlab-chunked-raw-update-and-binary-manifest.md](../14-update/29-gitlab-chunked-raw-update-and-binary-manifest.md).
- **Root Pointer Isolation:** Files inside `<project>/` MUST NEVER overwrite sibling `<other-project>/` directories or shared top-level scripts (`install.ps1` unless explicitly publishing root pointer). Both `downloadUrl` and `rawBaseUrl` MUST include `/<project>/` cleanly.

---

## 3. `9.5 GB` (`9_500_000_000`) Repository Rollover Ceiling

GitLab enforces a hard `10 GB` (`10_000_000_000` / `MaxRepoSizeBytes`) repository limit. Exceeding `10 GB` blocks all future pushes until storage is purged or pruned.

### 3.1 Proactive Rollover Algorithm

1. Query current repository storage footprint via GitLab project statistics API (`statistics.repository_size` + `storage_size`), or read `repository.currentSizeBytes` from existing `binary-info.json` combined with local staged volume sum.
2. Compute `projectedSizeBytes = currentSizeBytes + newReleaseArchiveBytes`.
3. Enforce constant threshold **`ROLLOVER_THRESHOLD_BYTES = 9_500_000_000` (`9.5 GB`)**:
   - While `projectedSizeBytes >= 9_500_000_000`:
     - Increment numeric suffix: `deploy-<project>` -> `deploy-<project>-2` -> `deploy-<project>-3` (or `r-files` -> `r-files-2`).
     - Ensure rolled-over repo exists and has `visibility = "public"` and `enforce_auth_checks_on_uploads = false`.
     - Update generated `binary-info.json` (`repository.repo`, `repository.rawBaseUrl`, `chunks[].downloadUrl`, and `installers.*`) to point exclusively to the newly active rollover repository.
     - Keep prior manifest pointer in the legacy root repo updated so older installers discover the rollover seamlessly.

---

## 4. `--no-clone` and `--api-push` REST API Commit Fallback

Cloning multi-gigabyte release history slows releases and risks Windows path/lock contention. Publishers MUST support zero-clone API publishing alongside shallow SSH pushes:

| Flag / Mode | Mechanism | Ideal Use Case |
|---|---|---|
| `--no-clone` | Skip full git clone; fetch only `binary-info.json` via raw/API HTTP before staging commit | CI/CD runners, bandwidth-constrained publishers, Mode B multi-project `r-files` |
| Standard SSH `git push` | Shallow temp clone (`--depth=1`) + commit + `git push origin main` + annotated/lightweight tag push | Workstation release runs with fast SSH keys |
| `--api-push` (REST fallback) | Commit all files in an atomic multi-action payload via `glab api` or GitLab REST `POST /api/v4/projects/{encoded_slug}/repository/commits` + tag endpoint `POST .../repository/tags` | Environments where port 22 SSH is firewalled or `git push` rejects large packs |

### 4.1 REST Commit Action Encoding Rules

- Binary `.7z.001..N` chunks MUST specify `"encoding": "base64"` and dynamically determine `"action": "create"` vs `"action": "update"` (inspecting whether the target path exists on `branch` via repository tree/file HEAD probe).
- Text manifests (`binary-info.json`, `install.ps1`, `install.sh`, `README.md`) use `"encoding": "text"` so diffs remain readable in GitLab commit UI.
- Batch actions safely within payload size budgets (splitting multi-part releases into bounded multi-commit batches if total base64 body approaches API request ceilings, writing `binary-info.json` and installers LAST so partial uploads never expose broken manifests).

---

## 5. Mandatory HTTP `200 OK` Public Reachability Gate (RCA-80/81)

A publish pipeline MUST NOT report success immediately after `git push` or `POST .../commits`.

### 5.1 Required Public Gate Sequence

1. Verify GitLab project flags via API:
   - `visibility == "public"`
   - `enforce_auth_checks_on_uploads == false`
   - If private, stop immediately (or call `PUT /api/v4/projects/{id}` to apply public visibility ONLY when explicitly permitted by release policy; never leave private silently).
2. Execute **unauthenticated** HTTP GET checks (stripping any `PRIVATE-TOKEN` header for the verification request) against:
   - `binary-info.json` (validates valid JSON + matching `version`)
   - `install.ps1` (validates non-HTML script content)
   - `install.sh` (validates non-HTML script content)
   - First archive volume (`chunks[0].downloadUrl`, e.g., `*.7z.001`, reading leading `512` bytes / `Range: bytes=0-511`)
3. Retry transient CDN propagation up to `3` attempts spaced `2` seconds apart (`verify_gitlab_raw_endpoints`).
4. Fail pipeline immediately if ANY URL returns HTTP `302` redirecting to `/users/sign_in`, HTTP `403` `Cf-Mitigated: challenge`, `404`, or HTML markers (`<!doctype`, `<html`, `Just a moment`).

---

## 6. Blind-AI Acceptance Criteria

| ID | Criterion | Verification Method |
|---|---|---|
| `AC-DIST-08-01` | Mode A emits root paths (`binary-info.json`); Mode B prefixes all paths and `rawBaseUrl` with `<folder>/` cleanly | Dry-run manifest inspection for both modes |
| `AC-DIST-08-02` | Repository size `>= 9_500_000_000` (`9.5 GB`) automatically selects `<repo>-2` before push | Unit test setting `currentSizeBytes = 9_495_000_000` + `10 MB` release |
| `AC-DIST-08-03` | `--no-clone` completes release generation without running `git clone` | Integration trace verifying zero `git clone` subprocess calls |
| `AC-DIST-08-04` | `--api-push` encodes `.7z.*` as `base64` and `binary-info.json` last after chunks succeed | Mock HTTP server recording REST `commits` action order |
| `AC-DIST-08-05` | Post-push verifier drops auth tokens and asserts `200 OK` on manifest, installers, and `.7z.001` within `3 x 2s` retries | Simulated `404` -> `200` retry pass + simulated `302` `/users/sign_in` hard fail |
| `AC-DIST-08-06` | Cloudflare HTML / login redirect on public check blocks release gate exit `0` | Feed `<html` `Just a moment` body to verifier and assert non-zero exit |
