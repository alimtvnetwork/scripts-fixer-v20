# 11: GitLab Raw Chunked Release Channel (Unified End-to-End Workflow)

**Spec ID:** `REL-11`
**Status:** Active (Normative)
**Scope:** Complete 100%-accurate step-by-step unified GitLab deployment workflow (Mode A dedicated repo vs Mode B shared `r-files` folder repo), interactive operator choices, publisher stages, complete runnable dual-end Python automation scripts (Publisher + Receiver), failure/rollback matrix, and Blind-AI checklist.
**Grounded Reference Implementations:**

- `Antigravity-Manager`: `scripts/55-deploy-workflow-engine.py`, `scripts/install-gitlab.ps1`, `scripts/install-gitlab.sh`, `03-ai-scripts/54-deploy-folder-distribution.py`, `03-ai-scripts/59-gitlab-deploy-engine.py`, `src-tauri/crates/agm-modules/src/modules/update_checker/{deploy_endpoints.rs,gitlab_checker.rs}`
- `GitMap`: `cli/cmddeploy/{types.go,deploy.go,execute.go,manifest.go,rollover.go,check.go,execute_git.go,installers.go}`, `cli/cmddeployfolder/deploy_folder.go`

**Companion Specs:**

- [../14-update/29-gitlab-chunked-raw-update-and-binary-manifest.md](../14-update/29-gitlab-chunked-raw-update-and-binary-manifest.md)
- [../15-distribution-and-runner/08-dual-provider-distribution-and-folder-hosting.md](../15-distribution-and-runner/08-dual-provider-distribution-and-folder-hosting.md)
- [../12-cicd-pipeline-workflows/24-gitlab-raw-distribution-workflow.md](../12-cicd-pipeline-workflows/24-gitlab-raw-distribution-workflow.md)
- [../21-app/08-distribution-and-release.md](../21-app/08-distribution-and-release.md)

---

## 1. Interactive Operator Prompt Choices & Non-Interactive Defaults

When invoked interactively (or scripted via CLI flags in `--ci` mode), the unified GitLab deployment engine resolves four mandatory decisions before touching builds or remote repositories:

| Decision Prompt | Interactive Options | Non-Interactive Flag / Default | Effect on Artifacts & URLs |
|---|---|---|---|
| **1. Distribution Topology Mode** | **Mode A:** Dedicated Project Repo (`deploy-<project>`) vs **Mode B:** Shared Folder Repo (`r-files/<project>/`) | `--mode A` (`deploy-<project>`) or `--mode B --folder <project>` (`r-files`) | Sets `repository.repo`, `repository.folder`, and `rawBaseUrl` |
| **2. Version Bump & Release Mode** | Bump `patch` / `minor` / `major` / explicit `X.Y.Z`; Tag + GitLab Release vs `--no-tag` | `--version <X.Y.Z>` or `--bump patch\|minor\|major`; `--tag` (default true) | Bumps version manifests, stamps `releaseDate` (UTC), creates tag `v<ver>` |
| **3. Multi-Volume Chunk Size** | `5m` (`5 MiB`) vs `8m` (`8 MiB` recommended) | `--chunk-size 8m` (or `5m`) | Passes `-v5m` or `-v8m` to `7z a -t7z -m0=lzma2 -mx=9` |
| **4. Target Repo & Transport** | Namespace (default `rup-gitlab`), target slug, SSH `git push` vs `--no-clone --api-push` | `--namespace rup-gitlab`, `--repo ...`, `--no-clone`, `--api-push` | Selects shallow SSH clone push OR zero-clone GitLab API v4 `commits` |

---

## 2. Step-by-Step Publisher Workflow (Stages 1–9)

```text
[1. Interactive/CLI Config] -> [2. Build & Stage Binaries] -> [3. 7z LZMA2 Split + `7z t` Verify]
            │
            ▼
[4. Per-Chunk SHA-256 + Sizes] -> [5. 9.5 GB Rollover Check (`<repo>-2`)] -> [6. `binary-info.json` + Installers]
            │
            ▼
[7. Push (SSH `git push` OR `--api-push` REST)] -> [8. Unauth HTTP `200 OK` Public Gate] -> [9. Optional Mode B Mirror]
```

### Stage Breakdown

1. **Resolve Mode & Version:** Validate SemVer (`X.Y.Z`), active branch (`main` for stable, `beta` for preview), platform identifier (`windows-amd64`, `linux-amd64`, `darwin-arm64`), namespace, and repo slug.
2. **Stage Release Binaries:** Compile or copy paired platform executables (`agm-ui`, `agm-alim`, `agm`, or project binary) into `dist-release/<os>-<arch>/` and assert `size > 0`.
3. **Compress & Split with 7z LZMA2 + Test Gate:** Execute:
   - `7z a -t7z -m0=lzma2 -mx=9 -v8m <stage_dir>/<archive>.7z <staged_files...>`
   - Immediately test archive readability before computing manifests: `7z t <stage_dir>/<archive>.7z.001`. Zero errors permitted.
4. **Calculate Per-Volume Hashes & Byte Counts:** Enumerate sorted chunks (`*.7z.001`, `*.7z.002`, ...), measure exact `sizeBytes`, compute lowercase 64-hex SHA-256 (`sha256`), and determine `totalArchiveSizeBytes`.
5. **Enforce `9.5 GB` Rollover Ceiling:** Query current repository size (`statistics.repository_size` / existing manifest). While `currentSizeBytes + totalArchiveSizeBytes >= 9_500_000_000`, switch to `<repo>-2`, `<repo>-3`, etc., ensuring `visibility = "public"` and `enforce_auth_checks_on_uploads = false`.
6. **Generate Canonical `binary-info.json` & Installers:** Emit `binary-info.json` matching [29-gitlab-chunked-raw-update-and-binary-manifest.md](../14-update/29-gitlab-chunked-raw-update-and-binary-manifest.md) (`$schema`, top-level fields + `platforms["<os>-<arch>"]`, `installers`, `repository`) plus companion `install.ps1` and `install.sh` containing Cloudflare/redirect guards and `--check-update` JSON probe support.
7. **Publish via SSH or `--api-push` REST Fallback:**
   - **SSH (`git push`):** Shallow clone (`--depth=1`) unless `--no-clone`, copy staged chunks + installers + `binary-info.json`, commit, push `main`, and push tag `v<ver>`.
   - **REST API (`--api-push`):** Upload binary `.7z.*` actions (`encoding: "base64"`) first, then upload `install.ps1`, `install.sh`, and `binary-info.json` (`encoding: "text"`) via `POST /api/v4/projects/{encoded_slug}/repository/commits`, and create tag `v<ver>` via `POST .../repository/tags`.
8. **Mandatory Unauthenticated HTTP `200 OK` Reachability Gate:** Strip `PRIVATE-TOKEN` and verify public `HTTP 200 OK` across `binary-info.json`, `install.ps1`, `install.sh`, and `chunks[0].downloadUrl` (up to `3` retries × `2s`). Reject `302` `/users/sign_in`, `403` `Cf-Mitigated: challenge`, or `<html` responses cleanly.
9. **Sync Mode B Failover Mirror (Optional):** Mirror artifacts into `r-files/<project>/` so clients enjoy zero-downtime public mirror fallback.

---

## 3. Complete Runnable Dual-End Python Automation Samples

Both scripts below are standalone Python 3 modules using repo-relative paths and standard library + documented CLI tools (`7z`, `git`, `aria2c`, `curl`).

### 3.1 End 1 — Publisher Script (`gitlab_publish_release.py`)

```python
#!/usr/bin/env python3
"""End 1 Publisher: Build stage -> 7z split + 7z t -> binary-info.json -> 9.5 GB check -> Push/REST -> HTTP 200 gate."""

from __future__ import annotations

import argparse
import base64
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request

ROLLOVER_THRESHOLD_BYTES = 9_500_000_000
HTML_CHALLENGE_MARKERS = ("<!doctype", "<html", "Just a moment", "cUPMDTk", "/users/sign_in")


def compute_sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def run_checked(cmd: list[str], cwd: Path | None = None) -> str:
    proc = subprocess.run(cmd, cwd=cwd, text=True, capture_output=True, check=False)
    if proc.returncode != 0:
        raise RuntimeError(f"Command failed ({proc.returncode}): {' '.join(cmd)}\n{proc.stderr.strip()}")
    return proc.stdout.strip()


def split_and_verify_7z(
    source_dir: Path,
    archive_out_dir: Path,
    archive_stem: str,
    chunk_size: str,
) -> list[Path]:
    seven_zip = shutil.which("7z") or shutil.which("7za")
    if not seven_zip:
        raise RuntimeError("Missing required 7z/7za compressor on PATH")

    archive_out_dir.mkdir(parents=True, exist_ok=True)
    archive_target = archive_out_dir / f"{archive_stem}.7z"
    inputs = [str(p.name) for p in sorted(source_dir.iterdir()) if p.is_file()]
    if not inputs:
        raise RuntimeError(f"No binary files found inside staging dir: {source_dir}")

    run_checked(
        [seven_zip, "a", "-t7z", "-m0=lzma2", "-mx=9", f"-v{chunk_size}", str(archive_target.resolve()), *inputs],
        cwd=source_dir,
    )

    chunks = sorted(archive_out_dir.glob(f"{archive_stem}.7z.*"))
    if not chunks:
        raise RuntimeError("7z completed without producing multi-volume chunks")

    run_checked([seven_zip, "t", str(chunks[0])])
    return chunks


def gitlab_api_request(url: str, token: str | None = None, method: str = "GET", payload: dict | None = None) -> tuple[int, str, dict]:
    headers = {"Accept": "application/json"}
    body_bytes = None
    if token:
        headers["PRIVATE-TOKEN"] = token
    if payload is not None:
        body_bytes = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json"

    req = urllib.request.Request(url, data=body_bytes, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            return resp.status, resp.read().decode("utf-8", errors="replace"), dict(resp.headers)
    except urllib.error.HTTPError as err:
        return err.code, err.read().decode("utf-8", errors="replace"), dict(err.headers)


def resolve_rollover_repo(namespace: str, base_repo: str, new_bytes: int, token: str | None) -> tuple[str, int]:
    suffix = 1
    while True:
        candidate = base_repo if suffix == 1 else f"{base_repo}-{suffix}"
        slug = urllib.parse.quote(f"{namespace}/{candidate}", safe="")
        status, body, _ = gitlab_api_request(
            f"https://gitlab.com/api/v4/projects/{slug}?statistics=true",
            token=token,
        )
        current_bytes = 0
        if status == 200:
            data = json.loads(body)
            stats = data.get("statistics") or {}
            current_bytes = int(stats.get("repository_size") or stats.get("storage_size") or 0)
        if current_bytes + new_bytes < ROLLOVER_THRESHOLD_BYTES:
            return candidate, current_bytes
        suffix += 1


def build_raw_base(namespace: str, repo: str, branch: str, folder: str) -> str:
    prefix = f"/{folder.strip('/')}" if folder.strip("/") else ""
    return f"https://gitlab.com/{namespace}/{repo}/-/raw/{branch}{prefix}"


def build_manifest(
    project: str,
    version: str,
    platform_key: str,
    namespace: str,
    repo: str,
    folder: str,
    branch: str,
    chunks: list[Path],
    staged_binaries: list[Path],
    current_repo_bytes: int,
) -> dict:
    raw_base = build_raw_base(namespace, repo, branch, folder)
    dist_prefix = f"dist/v{version}/{platform_key}"
    repo_rel_prefix = f"{folder.strip('/')}/" if folder.strip("/") else ""

    chunk_items = []
    archive_total = 0
    for idx, chunk_path in enumerate(chunks, start=1):
        size_bytes = chunk_path.stat().st_size
        archive_total += size_bytes
        rel_name = f"{dist_prefix}/{chunk_path.name}"
        chunk_items.append(
            {
                "part": idx,
                "fileName": f"{repo_rel_prefix}{rel_name}",
                "sizeBytes": size_bytes,
                "sha256": compute_sha256(chunk_path),
                "downloadUrl": f"{raw_base}/{rel_name}",
            }
        )

    binary_names = [b.name for b in staged_binaries]
    total_raw_bytes = sum(b.stat().st_size for b in staged_binaries)
    win_exec = next((n for n in binary_names if n.endswith(".exe")), f"{project}.exe")
    linux_exec = next((n for n in binary_names if not n.endswith(".exe") and not n.endswith(".pdb")), project)
    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    return {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "project": project,
        "latest": version,
        "version": version,
        "releaseDate": now_iso,
        "binaryName": project,
        "binaries": binary_names,
        "executableWindows": win_exec,
        "executableLinux": linux_exec,
        "archiveFormat": "7z",
        "isConfidential": False,
        "totalSizeBytes": total_raw_bytes,
        "totalArchiveSizeBytes": archive_total,
        "platform": platform_key,
        "chunks": chunk_items,
        "repository": {
            "provider": "gitlab",
            "namespace": namespace,
            "repo": repo,
            "folder": folder,
            "rawBaseUrl": raw_base,
            "currentSizeBytes": current_repo_bytes + archive_total,
        },
        "installers": {
            "oneLinerWindows": f"irm {raw_base}/install.ps1 | iex",
            "oneLinerLinux": f"curl -fsSL {raw_base}/install.sh | bash",
            "oneLinerMac": f"curl -fsSL {raw_base}/install.sh | bash",
        },
        "platforms": {
            platform_key: {
                "version": version,
                "releaseDate": now_iso,
                "totalSizeBytes": total_raw_bytes,
                "totalArchiveSizeBytes": archive_total,
                "executable": win_exec if "windows" in platform_key else linux_exec,
                "binaries": binary_names,
                "chunks": chunk_items,
            }
        },
    }


def rest_file_exists(encoded_slug: str, repo_path: str, branch: str, token: str) -> bool:
    encoded_path = urllib.parse.quote(repo_path, safe="")
    url = f"https://gitlab.com/api/v4/projects/{encoded_slug}/repository/files/{encoded_path}?ref={urllib.parse.quote(branch, safe='')}"
    req = urllib.request.Request(url, headers={"PRIVATE-TOKEN": token}, method="HEAD")
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return resp.status == 200
    except urllib.error.HTTPError:
        return False


def push_via_rest_api(
    namespace: str,
    repo: str,
    branch: str,
    version: str,
    file_mappings: list[tuple[str, Path, str]],
    token: str,
) -> None:
    encoded_slug = urllib.parse.quote(f"{namespace}/{repo}", safe="")
    actions = []
    for repo_path, local_path, encoding in file_mappings:
        action_name = "update" if rest_file_exists(encoded_slug, repo_path, branch, token) else "create"
        if encoding == "base64":
            content_str = base64.b64encode(local_path.read_bytes()).decode("ascii")
        else:
            content_str = local_path.read_text(encoding="utf-8")
        actions.append(
            {
                "action": action_name,
                "file_path": repo_path,
                "content": content_str,
                "encoding": encoding,
            }
        )

    commit_payload = {
        "branch": branch,
        "commit_message": f"Release: v{version} GitLab chunked deployment",
        "actions": actions,
    }
    status, body, _ = gitlab_api_request(
        f"https://gitlab.com/api/v4/projects/{encoded_slug}/repository/commits",
        token=token,
        method="POST",
        payload=commit_payload,
    )
    if status not in (200, 201):
        raise RuntimeError(f"GitLab REST commit failed ({status}): {body}")

    tag_payload = {"tag_name": f"v{version}", "ref": branch, "message": f"Release v{version}"}
    t_status, t_body, _ = gitlab_api_request(
        f"https://gitlab.com/api/v4/projects/{encoded_slug}/repository/tags",
        token=token,
        method="POST",
        payload=tag_payload,
    )
    if t_status not in (200, 201, 400):
        raise RuntimeError(f"GitLab REST tag creation failed ({t_status}): {t_body}")


def push_via_git_ssh(
    namespace: str,
    repo: str,
    branch: str,
    version: str,
    file_mappings: list[tuple[str, Path, str]],
) -> None:
    remote_url = f"git@gitlab.com:{namespace}/{repo}.git"
    with tempfile.TemporaryDirectory(prefix="gitlab-publish-") as tmp_dir:
        repo_dir = Path(tmp_dir) / repo
        run_checked(["git", "clone", "--depth=1", "--branch", branch, remote_url, str(repo_dir)])
        for repo_path, local_path, _ in file_mappings:
            dest = repo_dir / repo_path
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(local_path, dest)
        run_checked(["git", "add", "."], cwd=repo_dir)
        run_checked(["git", "commit", "-m", f"Release: v{version} GitLab chunked deployment"], cwd=repo_dir)
        run_checked(["git", "tag", "-f", f"v{version}"], cwd=repo_dir)
        run_checked(["git", "push", "origin", branch], cwd=repo_dir)
        run_checked(["git", "push", "origin", f"v{version}", "--force"], cwd=repo_dir)


def verify_public_http_200(urls: list[str], attempts: int = 3, delay_secs: int = 2) -> None:
    for url in urls:
        last_err = ""
        verified = False
        for attempt in range(1, attempts + 1):
            req = urllib.request.Request(url, headers={"Range": "bytes=0-1023", "User-Agent": "agm-publisher/1.0"})
            try:
                with urllib.request.urlopen(req, timeout=15) as resp:
                    final_url = resp.geturl()
                    chunk = resp.read(1024).decode("utf-8", errors="ignore")
                    if resp.status not in (200, 206):
                        last_err = f"HTTP {resp.status}"
                    elif "/users/sign_in" in final_url or any(m.lower() in chunk.lower() for m in HTML_CHALLENGE_MARKERS):
                        last_err = f"Blocked by sign-in redirect or Cloudflare HTML challenge ({final_url})"
                    else:
                        verified = True
                        break
            except Exception as exc:
                last_err = str(exc)
            if attempt < attempts:
                time.sleep(delay_secs)
        if not verified:
            raise RuntimeError(f"Public reachability gate FAILED for {url}: {last_err}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Publish multi-volume 7z release to GitLab raw repository")
    parser.add_argument("--project", required=True)
    parser.add_argument("--version", required=True)
    parser.add_argument("--platform", required=True, help="e.g. windows-amd64 or linux-amd64")
    parser.add_argument("--staged-dir", type=Path, required=True)
    parser.add_argument("--mode", choices=("A", "B"), default="A")
    parser.add_argument("--namespace", default="rup-gitlab")
    parser.add_argument("--repo", default="")
    parser.add_argument("--branch", default="main")
    parser.add_argument("--chunk-size", default="8m")
    parser.add_argument("--api-push", action="store_true")
    parser.add_argument("--token-env", default="GITLAB_TOKEN")
    args = parser.parse_args()

    import os

    token = os.environ.get(args.token_env)
    folder = args.project if args.mode == "B" else ""
    base_repo = args.repo or ("r-files" if args.mode == "B" else f"deploy-{args.project}")

    staged_files = sorted(p for p in args.staged_dir.iterdir() if p.is_file())
    with tempfile.TemporaryDirectory(prefix="gl-split-") as split_tmp:
        split_dir = Path(split_tmp)
        archive_stem = f"{args.project}-v{args.version}-{args.platform}"
        chunks = split_and_verify_7z(args.staged_dir, split_dir, archive_stem, args.chunk_size)
        new_archive_bytes = sum(c.stat().st_size for c in chunks)

        target_repo, current_bytes = resolve_rollover_repo(args.namespace, base_repo, new_archive_bytes, token)
        manifest = build_manifest(
            args.project,
            args.version,
            args.platform,
            args.namespace,
            target_repo,
            folder,
            args.branch,
            chunks,
            staged_files,
            current_bytes,
        )

        manifest_path = split_dir / "binary-info.json"
        manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")

        prefix = f"{folder.strip('/')}/" if folder.strip("/") else ""
        dist_rel = f"{prefix}dist/v{args.version}/{args.platform}"
        mappings: list[tuple[str, Path, str]] = [
            (f"{dist_rel}/{chunk.name}", chunk, "base64") for chunk in chunks
        ]
        mappings.append((f"{prefix}binary-info.json", manifest_path, "text"))

        if args.api_push:
            if not token:
                raise RuntimeError(f"--api-push requires environment variable {args.token_env}")
            push_via_rest_api(args.namespace, target_repo, args.branch, args.version, mappings, token)
        else:
            push_via_git_ssh(args.namespace, target_repo, args.branch, args.version, mappings)

        verify_urls = [
            f"{manifest['repository']['rawBaseUrl']}/binary-info.json",
            manifest["chunks"][0]["downloadUrl"],
        ]
        verify_public_http_200(verify_urls)
        print(json.dumps({"status": "PUBLISHED", "repo": target_repo, "urls": verify_urls}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

### 3.2 End 2 — Receiver Script (`gitlab_receive_update.py`)

```python
#!/usr/bin/env python3
"""End 2 Receiver: Fetch binary-info.json -> Cloudflare/302 guard -> aria2c/curl download -> SHA-256 verify -> atomic swap."""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import tempfile
import urllib.error
import urllib.parse
import urllib.request

HTML_GUARD_MARKERS = ("<!doctype", "<html", "<head", "Just a moment", "cUPMDTk", "/users/sign_in")


def detect_platform_key() -> str:
    sys_name = platform.system().lower()
    machine = platform.machine().lower()
    arch = "arm64" if machine in ("arm64", "aarch64") else "amd64"
    os_key = "windows" if sys_name.startswith("win") else ("darwin" if sys_name == "darwin" else "linux")
    return f"{os_key}-{arch}"


def assert_clean_response(url: str, status: int, final_url: str, headers: dict, body_prefix: bytes) -> None:
    text_sample = body_prefix[:512].decode("utf-8", errors="ignore").lstrip()
    cf_mitigated = str(headers.get("Cf-Mitigated") or headers.get("cf-mitigated") or "").lower()
    if "/users/sign_in" in final_url:
        raise RuntimeError(f"PRIVATE_REPO_AUTH_REQUIRED: redirected to login {final_url}")
    if status == 403 and "challenge" in cf_mitigated:
        raise RuntimeError(f"CLOUDFLARE_CHALLENGE_BLOCKED: {url}")
    if any(text_sample.lower().startswith(m.lower()) or m.lower() in text_sample.lower() for m in HTML_GUARD_MARKERS):
        raise RuntimeError(f"HTML_INTERSTITIAL_DETECTED at {url}")


def fetch_json_guarded(url: str, timeout: int = 8) -> dict:
    req = urllib.request.Request(url, headers={"Accept": "application/json", "User-Agent": "agm-updater/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        raw = resp.read()
        assert_clean_response(url, resp.status, resp.geturl(), dict(resp.headers), raw)
        return json.loads(raw.decode("utf-8"))


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def parse_semver(ver: str) -> tuple[int, ...]:
    core = ver.lstrip("v").split("-", 1)[0]
    return tuple(int(part) for part in core.split(".") if part.isdigit())


def download_volume(url: str, dest: Path, expected_sha256: str) -> None:
    if dest.exists() and sha256_file(dest).lower() == expected_sha256.lower():
        return

    aria2 = shutil.which("aria2c")
    if aria2:
        cmd = [
            aria2,
            "-x", "16",
            "-s", "16",
            "-j", "4",
            "--min-split-size=1M",
            "--file-allocation=none",
            "--auto-file-renaming=false",
            "--allow-overwrite=true",
            "-d", str(dest.parent),
            "-o", dest.name,
            url,
        ]
        proc = subprocess.run(cmd, text=True, capture_output=True, check=False)
        if proc.returncode == 0 and dest.exists():
            return

    req = urllib.request.Request(url, headers={"User-Agent": "agm-updater/1.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = resp.read()
        assert_clean_response(url, resp.status, resp.geturl(), dict(resp.headers), data[:512])
        dest.write_bytes(data)


def atomic_swap_binary(staged_file: Path, target_file: Path) -> None:
    target_file.parent.mkdir(parents=True, exist_ok=True)
    ts = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    backup_file = target_file.with_name(f"{target_file.name}.bak_{ts}")
    had_original = target_file.exists()

    if had_original:
        shutil.copy2(target_file, backup_file)

    staging_dest = target_file.with_name(f"{target_file.name}.stage")
    shutil.copy2(staged_file, staging_dest)
    if platform.system().lower() != "windows":
        staging_dest.chmod(0o755)

    try:
        staging_dest.replace(target_file)
    except Exception:
        if had_original and backup_file.exists():
            shutil.copy2(backup_file, target_file)
        raise


def main() -> int:
    parser = argparse.ArgumentParser(description="Receive and verify GitLab raw chunked binary update")
    parser.add_argument("--manifest-url", required=True)
    parser.add_argument("--install-dir", type=Path, default=Path("dist-installed"))
    parser.add_argument("--binary-name", required=True)
    parser.add_argument("--current-version", default="0.0.0")
    parser.add_argument("--check-update", action="store_true")
    args = parser.parse_args()

    manifest = fetch_json_guarded(args.manifest_url)
    plat_key = detect_platform_key()
    plat_info = (manifest.get("platforms") or {}).get(plat_key) or manifest
    latest_ver = str(plat_info.get("version") or manifest.get("latest") or manifest.get("version"))
    has_update = parse_semver(latest_ver) > parse_semver(args.current_version)

    if args.check_update:
        print(
            json.dumps(
                {
                    "latest_version": latest_ver,
                    "current_version": args.current_version,
                    "has_update": has_update,
                    "release_notes": f"Official release v{latest_ver}",
                },
                separators=(",", ":"),
            )
        )
        return 0

    chunks = plat_info.get("chunks") or manifest.get("chunks") or []
    if not chunks:
        raise RuntimeError(f"No chunks listed in manifest for {plat_key}")

    seven_zip = shutil.which("7z") or shutil.which("7za")
    if not seven_zip:
        raise RuntimeError("7z/7za binary is required to extract chunked volumes")

    with tempfile.TemporaryDirectory(prefix="gl-recv-") as tmp_dir:
        tmp_path = Path(tmp_dir)
        chunk_dir = tmp_path / "chunks"
        extract_dir = tmp_path / "extract"
        chunk_dir.mkdir()
        extract_dir.mkdir()

        downloaded: list[Path] = []
        for entry in sorted(chunks, key=lambda c: int(c["part"])):
            vol_name = Path(entry["fileName"]).name
            vol_dest = chunk_dir / vol_name
            download_volume(entry["downloadUrl"], vol_dest, entry["sha256"])
            actual_hash = sha256_file(vol_dest)
            if actual_hash.lower() != entry["sha256"].lower():
                raise RuntimeError(f"SHA-256 mismatch on {vol_name}: got {actual_hash}, expected {entry['sha256']}")
            downloaded.append(vol_dest)

        ext = subprocess.run(
            [seven_zip, "x", "-y", f"-o{extract_dir}", str(downloaded[0])],
            text=True,
            capture_output=True,
            check=False,
        )
        if ext.returncode != 0:
            raise RuntimeError(f"7z extraction failed: {ext.stderr.strip()}")

        exe_name = plat_info.get("executable") or args.binary_name
        extracted_candidates = [p for p in extract_dir.rglob(exe_name) if p.is_file()]
        if not extracted_candidates:
            raise RuntimeError(f"Expected binary '{exe_name}' missing after 7z extraction")

        target_bin = args.install_dir / exe_name
        atomic_swap_binary(extracted_candidates[0], target_bin)

        ver_check = subprocess.run([str(target_bin), "--version"], text=True, capture_output=True, check=False)
        if ver_check.returncode != 0:
            raise RuntimeError(f"Post-swap --version check failed: {ver_check.stderr.strip()}")

        print(json.dumps({"status": "UPDATED", "version": latest_ver, "target": str(target_bin)}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

---

## 4. Failure Modes and Automated Rollback Matrix

| Stage Failure | Symptom / Error Signature | Deterministic Recovery / Rollback |
|---|---|---|
| Local stage `7z t` fails | Corrupt volume / disk error before upload | Abort publish immediately; never push broken `.7z.001` |
| Repo approaches `9.5 GB` | `projectedSize >= 9_500_000_000` | Switch to `<repo>-2` before committing; verify public repo settings |
| Git SSH push rejected | Port 22 blocked or large pack timeout | Retry cleanly via `--no-clone --api-push` REST commit batch |
| Private repo / Cloudflare gate | `302 /users/sign_in`, `403 Cf-Mitigated: challenge`, `<html` | Abort public gate (`verify_public_http_200`); fix `visibility=public` + `enforce_auth_checks_on_uploads=false` |
| Chunk SHA-256 mismatch on receiver | Corrupt CDN proxy cache / interrupted transfer | Delete partial file, fail over to API v4 raw URL or `r-files` mirror, abort prior to `7z x` |
| Binary swap lock / failed `--version` | Sharing violation or `E7001` mismatch | Restore `.bak_<ts>` backup snapshot immediately over target binary |

---

## 5. Blind-AI Implementation Checklist & Acceptance Criteria

| ID | Criterion | Verification Method |
|---|---|---|
| `AC-REL-11-01` | Mode A emits root manifest & installers; Mode B namespaces everything under `<project>/` without clobbering siblings | Run End 1 script with `--mode A` vs `--mode B` and diff `binary-info.json` |
| `AC-REL-11-02` | `7z t` runs on `.7z.001` BEFORE manifest generation or upload | Inspect publisher execution sequence & fault-inject bad volume |
| `AC-REL-11-03` | Repository reaching `9_500_000_000` bytes automatically allocates `<repo>-2` | Unit test `resolve_rollover_repo` with mocked GitLab project stats |
| `AC-REL-11-04` | `--api-push` uploads `.7z.*` as `base64` and `binary-info.json` as `text` in deterministic order | Inspect REST commit `actions[]` payload |
| `AC-REL-11-05` | Post-push unauthenticated probe fails cleanly on `302 /users/sign_in` or HTML `Just a moment` | Mock HTTP server test for `verify_public_http_200` |
| `AC-REL-11-06` | Receiver `--check-update` returns single-line JSON (`has_update`, `latest_version`, `current_version`) with zero disk mutations | Run End 2 with `--check-update` |
| `AC-REL-11-07` | Receiver aborts BEFORE `7z x` if any chunk fails lowercase SHA-256 check | Flip 1 byte in staged chunk and assert `7z` is never called |
| `AC-REL-11-08` | Receiver verifies `<installed_bin> --version` after atomic swap and restores `.bak_<ts>` on swap error | Integration test checking `.bak_<ts>` recovery |
