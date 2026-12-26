#!/usr/bin/env python3
"""Cross-platform GitLab release packaging, manifest sync, and deploy orchestrator for GitMap."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from typing import Dict, List, Optional
import urllib.error
import urllib.request

ROOT_DIR = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = ROOT_DIR / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from gitlab_deploy_api import publish_via_gitlab_api, verify_gitlab_raw_endpoints, write_manifest_and_installers  # noqa: E402
from gitlab_deploy_common import (  # noqa: E402
    DeployMode, PlatformTarget, ROLLOVER_LIMIT_BYTES, compare_semver, ensure_gitattributes_lfs_rules, find_7z_binary,
    measure_dir_bytes, package_docs_site_archive, package_platform_artifacts, parse_semver, prune_stale_releases, sync_git_checkout,
)

DEFAULT_TARGETS = (PlatformTarget.WINDOWS_AMD64, PlatformTarget.LINUX_AMD64, PlatformTarget.DARWIN_ARM64, PlatformTarget.DARWIN_AMD64)


@dataclass
class GitMapDeployConfig:
    deploy_dir: str = ""
    repo_slug: str = "rup-gitlab/deploy-gitmap"
    branch: str = "main"
    version: str = ""
    binary_path: str = ""
    os_arch: str = "all"
    chunk_size: str = "8m"
    ssh_key: str = ""
    keep_recent: int = 5
    is_build: bool = False
    is_no_push: bool = False
    is_dry_run: bool = False
    is_api_push: bool = False
    is_no_clone: bool = False
    is_allow_redeploy: bool = False
    is_skip_ui_rebuild: bool = False


def resolve_release_version(explicit_version: str) -> str:
    """Resolve and validate SemVer release version from flag or root version.json."""
    raw = explicit_version.strip().lstrip("vV")
    if not raw:
        vfile = ROOT_DIR / "version.json"
        if not vfile.is_file():
            raise RuntimeError(f"Missing version.json at {vfile}")
        data = {k.lower(): v for k, v in json.loads(vfile.read_text(encoding="utf-8-sig")).items()}
        raw = str(data.get("version") or "").strip().lstrip("vV")
    if parse_semver(raw) is None:
        raise ValueError(f"Invalid or missing SemVer version '{raw}' in version.json")
    return raw


def resolve_deploy_dir(raw_dir: str) -> Path:
    """Resolve sibling deploy repository dynamically without hardcoded drive paths."""
    chosen = raw_dir.strip() or (os.environ.get("GITMAP_DEPLOY_DIR") or os.environ.get("DEPLOY_DIR") or "").strip()
    return Path(chosen).resolve() if chosen else (ROOT_DIR.parent / "deploy" / "gitmap").resolve()


def check_live_gitlab_version(raw_base: str, version: str, is_allow_redeploy: bool, is_dry_run: bool) -> None:
    """Block accidental downgrades or duplicate version deploys against live GitLab manifest."""
    manifest_url = os.environ.get("LIVE_MANIFEST_URL", f"{raw_base}/binary-info.json")
    try:
        with urllib.request.urlopen(urllib.request.Request(manifest_url), timeout=12) as resp:
            live_ver = str(json.loads(resp.read().decode("utf-8", errors="replace")).get("latest") or "").strip().lstrip("vV")
    except (urllib.error.URLError, ValueError, OSError) as exc:
        print(f" [WARN] Live GitLab manifest check skipped ({manifest_url}): {exc}")
        return
    if not live_ver or parse_semver(live_ver) is None:
        return
    cmp_res = compare_semver(version, live_ver)
    print(f" [INFO] Live GitLab version: v{live_ver} | Local target: v{version}")
    if cmp_res == "EQ" and not is_allow_redeploy and not is_dry_run:
        raise RuntimeError(f"v{version} is already deployed on GitLab. Bump version.json or pass --allow-redeploy.")
    if cmp_res == "LT" and not is_allow_redeploy and not is_dry_run:
        raise RuntimeError(f"Target v{version} is behind live GitLab v{live_ver} (downgrade blocked).")


def resolve_targets(os_arch: str) -> List[PlatformTarget]:
    """Expand --os-arch selector into concrete platform targets."""
    clean = os_arch.strip().lower()
    return list(DEFAULT_TARGETS) if clean == PlatformTarget.ALL.value else [PlatformTarget(clean)]


def resolve_or_build_binary(target: PlatformTarget, version: str, explicit_bin: str, is_build: bool, is_dry_run: bool) -> Optional[Path]:
    """Locate or cross-compile gitmap binary for target platform."""
    goos, goarch = target.value.split("-", 1)
    host_os = "windows" if sys.platform == "win32" else sys.platform
    if explicit_bin.strip() and goos == host_os and Path(explicit_bin.strip()).is_file():
        return Path(explicit_bin.strip())
    bin_name = "gitmap.exe" if goos == "windows" else ("gitmap" if target == PlatformTarget.LINUX_AMD64 else f"gitmap-{target.value}")
    out_path = ROOT_DIR / "bin" / bin_name
    if out_path.is_file() and not is_build:
        return out_path
    if is_dry_run:
        print(f" [DRY-RUN] Would cross-compile {target.value} -> {out_path.relative_to(ROOT_DIR)}")
        return out_path
    if not is_build:
        return None
    out_path.parent.mkdir(parents=True, exist_ok=True)
    env = {**os.environ, "GOOS": goos, "GOARCH": goarch, "CGO_ENABLED": "0"}
    ldflags = f"-s -w -X github.com/karim-california/gitmap-v28/cli/constants.Version={version}"
    res = subprocess.run(["go", "build", "-ldflags", ldflags, "-o", str(out_path), "."], cwd=str(ROOT_DIR / "cli"), env=env, check=False)
    return out_path if res.returncode == 0 and out_path.is_file() else None


def _push_and_verify(cfg: GitMapDeployConfig, mode: DeployMode, deploy_dir: Path, rel_root: Path, raw_base: str, version: str, sample_urls: List[str], git_env: Dict[str, str]) -> None:
    if mode == DeployMode.GIT_SSH:
        stage_paths = ["releases", "binary-info.json", "install.ps1", "install.sh", "checksums.txt"]
        for extra in ("docs-site.zip", ".gitattributes"):
            if (deploy_dir / extra).is_file():
                stage_paths.append(extra)
        for cmd in (["add", "-A", *stage_paths], ["commit", "-m", f"chore(release): v{version} binary distribution manifest", "--allow-empty"], ["tag", "-f", f"v{version}"]):
            subprocess.run(["git", "-C", str(deploy_dir), *cmd], env=git_env, check=True)
        if subprocess.run(["git", "-C", str(deploy_dir), "push", "origin", cfg.branch, f"+refs/tags/v{version}"], env=git_env, check=False).returncode != 0:
            publish_via_gitlab_api(deploy_dir, rel_root, cfg.repo_slug, "gitlab.com", cfg.branch, version)
        verify_gitlab_raw_endpoints(raw_base, sample_urls[:2])
    elif mode == DeployMode.GITLAB_API:
        publish_via_gitlab_api(deploy_dir, rel_root, cfg.repo_slug, "gitlab.com", cfg.branch, version)
        verify_gitlab_raw_endpoints(raw_base, sample_urls[:2])


def assert_embedded_ui_index(dst_dist: Path) -> None:
    """Fail closed if embedded React dist index.html is missing or stub-sized."""
    index_file = dst_dist / "index.html"
    if not index_file.is_file() or index_file.stat().st_size < 500:
        raise RuntimeError(f"Embedded UI index.html missing or < 500 bytes: {index_file}")


def sync_embedded_bundles_and_ui(is_build: bool, is_dry_run: bool, is_skip_ui_rebuild: bool = False) -> None:
    """Refresh embedded skill/cg bundles and React dist before go build/deploy."""
    if is_dry_run:
        return
    subprocess.run([sys.executable, str(ROOT_DIR / "03-ai-scripts" / "84-sync-embedded-bundles.py")], cwd=str(ROOT_DIR), check=True)
    if (ROOT_DIR / "package.json").is_file() and is_build and not is_skip_ui_rebuild:
        npm_bin = shutil.which("npm")
        if npm_bin:
            subprocess.run([npm_bin, "run", "build"], cwd=str(ROOT_DIR), check=True)
    src_dist, dst_dist = ROOT_DIR / "dist", ROOT_DIR / "cli" / "cmdui" / "dist"
    if src_dist.is_dir():
        shutil.rmtree(dst_dist, ignore_errors=True)
        shutil.copytree(src_dist, dst_dist)
    assert_embedded_ui_index(dst_dist)


def run_deploy(cfg: GitMapDeployConfig) -> int:
    """Execute GitLab release deploy pipeline."""
    sync_embedded_bundles_and_ui(cfg.is_build, cfg.is_dry_run, cfg.is_skip_ui_rebuild)
    version, deploy_dir = resolve_release_version(cfg.version), resolve_deploy_dir(cfg.deploy_dir)
    raw_base = f"https://gitlab.com/{cfg.repo_slug}/-/raw/{cfg.branch}"
    check_live_gitlab_version(raw_base, version, cfg.is_allow_redeploy or os.environ.get("ALLOW_REDEPLOY") == "1", cfg.is_dry_run)
    targets = resolve_targets(cfg.os_arch)
    mode = DeployMode.LOCAL_DRY if (cfg.is_no_push or cfg.is_dry_run) else (DeployMode.GITLAB_API if cfg.is_api_push else DeployMode.GIT_SSH)
    print(f" [INFO] GitLab target: {cfg.repo_slug} | v{version} | mode={mode.value} | deploy_dir={deploy_dir}")
    rel_root = deploy_dir / "releases" / f"v{version}"
    if cfg.is_dry_run:
        for t in targets:
            resolve_or_build_binary(t, version, cfg.binary_path, cfg.is_build, True)
        package_docs_site_archive(ROOT_DIR, deploy_dir, rel_root, raw_base, version, cfg.is_build, True)
        print(f" [DRY-RUN] Target URLs: {raw_base}/binary-info.json | {raw_base}/docs-site.zip | {raw_base}/install.ps1 | {raw_base}/install.sh")
        return 0
    seven_zip = find_7z_binary()
    if not seven_zip:
        raise RuntimeError("7-Zip (7z / 7za) executable not found.")
    git_env = {**os.environ, "GIT_TERMINAL_PROMPT": "0"}
    if mode == DeployMode.GIT_SSH:
        sync_git_checkout(deploy_dir, f"git@gitlab.com:{cfg.repo_slug}.git", cfg.branch, cfg.ssh_key, "gitlab.com", cfg.is_no_clone, git_env)
    deploy_dir.mkdir(parents=True, exist_ok=True)
    ensure_gitattributes_lfs_rules(deploy_dir)
    platforms, chk_lines, sample_urls = {}, [], []
    for t in targets:
        bin_p = resolve_or_build_binary(t, version, cfg.binary_path, cfg.is_build, False)
        if bin_p is not None:
            meta, lines = package_platform_artifacts(seven_zip, deploy_dir / ".staging", rel_root, t, bin_p, cfg.chunk_size, raw_base, version)
            platforms[t.value], _ = meta, (chk_lines.extend(lines), sample_urls.append(meta["assetUrl"]))
    if not platforms:
        raise RuntimeError("No target platform binaries found or built; pass --build or --binary-path.")
    docs_meta, docs_chk = package_docs_site_archive(ROOT_DIR, deploy_dir, rel_root, raw_base, version, cfg.is_build, False)
    chk_lines.extend(docs_chk)
    if docs_meta and docs_meta.get("versionedUrl"):
        sample_urls.append(docs_meta["versionedUrl"])
    write_manifest_and_installers(deploy_dir, SCRIPTS_DIR, rel_root, cfg.repo_slug, raw_base, version, platforms, chk_lines, docs_meta=docs_meta)
    prune_stale_releases(deploy_dir, cfg.keep_recent)
    if measure_dir_bytes(deploy_dir) >= ROLLOVER_LIMIT_BYTES:
        raise RuntimeError(f"Deploy repository exceeded 9.5 GB ceiling ({ROLLOVER_LIMIT_BYTES} bytes).")
    _push_and_verify(cfg, mode, deploy_dir, rel_root, raw_base, version, sample_urls, git_env)
    print(f" [OK]   GitLab release v{version} staged ({len(platforms)} platform(s) + docs-site.zip).")
    return 0


def parse_args() -> GitMapDeployConfig:
    p = argparse.ArgumentParser(description="GitMap GitLab release packager and deploy engine")
    p.add_argument("--deploy-dir", "--deploy-repo", dest="deploy_dir", default="", help="Local deploy git directory")
    p.add_argument("--repo-slug", default="rup-gitlab/deploy-gitmap", help="GitLab <namespace>/<repo> slug")
    p.add_argument("--branch", default="main", help="Target branch (default: main)")
    p.add_argument("--version", default="", help="Override version from version.json")
    p.add_argument("--binary-path", default="", help="Explicit host binary path")
    p.add_argument("--os-arch", default="all", help="Target platform (all, windows-amd64, linux-amd64, darwin-amd64, darwin-arm64)")
    p.add_argument("--chunk-size", "--volume-size", dest="chunk_size", default="8m", help="7z split volume size (default: 8m)")
    p.add_argument("--ssh-key", default="", help="Explicit SSH key path")
    p.add_argument("--keep-recent", type=int, default=5, help="Number of recent releases to retain")
    p.add_argument("--build", action="store_true", dest="is_build", help="Cross-compile binaries before packaging")
    p.add_argument("--no-push", action="store_true", dest="is_no_push", help="Stage locally without pushing")
    p.add_argument("--dry-run", action="store_true", dest="is_dry_run", help="Print deployment plan without writing")
    p.add_argument("--api-push", action="store_true", dest="is_api_push", help="Push via GitLab REST API")
    p.add_argument("--no-clone", action="store_true", dest="is_no_clone", help="Do not clone missing deploy dir")
    p.add_argument("--allow-redeploy", action="store_true", dest="is_allow_redeploy", help="Allow redeploying existing version")
    p.add_argument("--skip-ui-rebuild", action="store_true", dest="is_skip_ui_rebuild", help="Skip npm run build but still sync dist/ and validate embedded index.html")
    return GitMapDeployConfig(**vars(p.parse_args()))


if __name__ == "__main__":
    sys.exit(run_deploy(parse_args()))
