# 24: GitLab Raw Distribution CI/CD Workflow

**Spec ID:** `CICD-24`
**Status:** Active (Normative)
**Scope:** Automated CI/CD job integration publishing multi-volume 7z LZMA2 raw binary distributions (`binary-info.json` + platform chunks + installers) to GitLab raw repositories (`deploy-<project>` Mode A or `r-files` Mode B) with `9.5 GB` rollover protection, `--api-push` REST support, and mandatory HTTP `200 OK` verification gates.
**Authoritative Companion Specs:**

- [../16-generic-release/11-gitlab-raw-chunked-release-channel.md](../16-generic-release/11-gitlab-raw-chunked-release-channel.md)
- [../21-app/08-distribution-and-release.md](../21-app/08-distribution-and-release.md)
- [../14-update/29-gitlab-chunked-raw-update-and-binary-manifest.md](../14-update/29-gitlab-chunked-raw-update-and-binary-manifest.md)
- [../15-distribution-and-runner/08-dual-provider-distribution-and-folder-hosting.md](../15-distribution-and-runner/08-dual-provider-distribution-and-folder-hosting.md)

---

## 1. Pipeline Trigger & Position in Release Topology

The GitLab raw distribution workflow runs immediately after build artifacts are signed/verified in the primary release pipeline (see [05-release-pipeline.md](./05-release-pipeline.md)), OR on explicit `workflow_dispatch` triggers targeting re-publication of a tested tag:

```text
Build Matrix (win-amd64, linux-amd64, darwin-arm64)
  │
  ▼
Artifact Collection -> [7z LZMA2 Split (`8m`) + `7z t`] -> [`9.5 GB` Rollover Check]
  │
  ▼
[Generate `binary-info.json` + `install.{ps1,sh}`] -> [REST `--api-push` / SSH Push] -> [Unauth HTTP `200 OK` Gate]
```

---

## 2. CI Runner Requirements & Authentication

| Requirement | Standard Configuration | Rationale |
|---|---|---|
| Archive Compression | `p7zip-full` (`7z`) on Linux/macOS, `7za.exe` on Windows | Deterministic LZMA2 multi-volume splits (`-v8m`) and `7z t` pre-upload verification |
| Authentication Secret | `GITLAB_TOKEN` CI secret (`api` + `write_repository` scope) or deploy SSH key | Enables `--no-clone --api-push` REST commits without mutating runner SSH host config |
| Target Public Policy | Enforces `visibility=public` + `enforce_auth_checks_on_uploads=false` | Prevents RCA-80 `302 /users/sign_in` failure for end-user installers |
| Zero Artifact Storage | Clean staging temp directories after push verification | Preserves `0.0 GB` GitHub Actions artifact storage discipline |

---

## 3. Mandatory CI Stages

1. **Stage 1 — Collect Matrix Binaries:** Download built binaries for each `<os>-<arch>` into `dist-release/<os>-<arch>/` within runner scratch workspace (`$RUNNER_TEMP`).
2. **Stage 2 — Package & Verify Split Volumes:** Run publisher automation (`scripts/55-deploy-workflow-engine.py` / `03-ai-scripts/59-gitlab-deploy-engine.py` / `gitmap deploy` per [11-gitlab-raw-chunked-release-channel.md](../16-generic-release/11-gitlab-raw-chunked-release-channel.md)):
   - Compresses each platform target using `7z a -t7z -m0=lzma2 -mx=9 -v8m`.
   - Executes `7z t *.7z.001` integrity validation before network transmission.
3. **Stage 3 — `9.5 GB` Rollover & Repo Selection:** Checks GitLab repository footprint against `9_500_000_000` (`9.5 GB`), incrementing `<repo>-2` when exceeded.
4. **Stage 4 — Commit via `--no-clone --api-push` (or SSH Push):** Commits binary `.7z.*` chunks (`encoding: base64`) BEFORE writing `install.ps1`, `install.sh`, and `binary-info.json` (`encoding: text`), then creates matching tag `v<version>`.
5. **Stage 5 — Unauthenticated Public Verification Gate (`200 OK`):**
   - Strips `GITLAB_TOKEN` completely from the verification HTTP client.
   - Polls `binary-info.json`, `install.ps1`, `install.sh`, and chunk `.7z.001` (`Range: bytes=0-511`) across up to `3` attempts (`2s` sleep).
   - Fails the CI job loudly on HTTP `302` `/users/sign_in`, HTTP `403` `Cf-Mitigated: challenge`, `404`, or HTML markers (`<!doctype`, `<html`, `Just a moment`).
   - Also exercises `install.sh --check-update` / `install.ps1 -CheckUpdate` smoke check asserting compact single-line JSON output inside `8s`.

---

## 4. Reference CI Job Snippet

```yaml
publish-gitlab-raw:
  needs: [build-windows, build-linux, build-macos]
  if: startsWith(github.ref, 'refs/tags/v')
  runs-on: ubuntu-latest
  steps:
    - uses: actions/checkout@v4
    - name: Install 7z archive tools
      run: sudo apt-get update && sudo apt-get install -y p7zip-full
    - name: Stage built platform binaries
      uses: actions/download-artifact@v4
      with:
        path: dist-release
    - name: Publish chunked release and verify public HTTP 200
      env:
        GITLAB_TOKEN: ${{ secrets.GITLAB_TOKEN }}
      run: |
        python3 scripts/55-deploy-workflow-engine.py \
          --mode A \
          --version "${GITHUB_REF_NAME#v}" \
          --chunk-size 8m \
          --no-clone \
          --api-push \
          --ci
```

---

## 5. Blind-AI Acceptance Criteria

| ID | Criterion | Verification Method |
|---|---|---|
| `AC-CICD-24-01` | CI job installs `p7zip-full` (`7z`) and fails fast if `7z t` reports non-zero | Inspect workflow YAML & simulate corrupt archive test |
| `AC-CICD-24-02` | Publish step enforces `9_500_000_000` (`9.5 GB`) rollover check before REST API commit | Dry-run against threshold boundary mock |
| `AC-CICD-24-03` | Post-publish verification drops `GITLAB_TOKEN` so private repos fail the CI gate immediately | Verify unauthenticated check fails on HTTP `302` `/users/sign_in` |
| `AC-CICD-24-04` | CI pipeline executes `--check-update` JSON probe smoke check after push succeeds | Assert single-line JSON contains `latest_version == tag` |
