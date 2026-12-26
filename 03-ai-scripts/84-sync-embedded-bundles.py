#!/usr/bin/env python3
"""
84-sync-embedded-bundles.py — Syncs canonical skill and coding-guidelines
assets into cli/skillbundle and cli/cgbundle with LF normalization and SHA-256
manifests.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
import hashlib
import json
from pathlib import Path
import sys
from typing import Any


EXIT_OK = 0
EXIT_DRIFT = 1
SKILL_SRC = ".agents/skills/gitmap/skill.md"
CG_SPEC_DIR = "02-spec/02-coding-guidelines"
CG_MEMORY_FILE = ".ai-memory/coding-guidelines.md"


@dataclass(frozen=True)
class SyncedFile:
    rel_path: str
    sha256: str
    byte_count: int
    category: str


def repo_root() -> Path:
    return Path(__file__).resolve().parent.parent


def read_repo_version(root: Path) -> str:
    vpath = root / "version.json"
    if not vpath.is_file():
        return "0.0.0"
    data = json.loads(vpath.read_text(encoding="utf-8"))
    return str(data.get("Version", "0.0.0")).strip() or "0.0.0"


def normalize_lf_bytes(raw: bytes) -> bytes:
    return raw.replace(b"\r\n", b"\n").replace(b"\r", b"\n")


def sha256_hex(payload: bytes) -> str:
    return hashlib.sha256(payload).hexdigest()


def write_bytes_if_changed(target: Path, payload: bytes, is_check: bool) -> bool:
    is_same = target.is_file() and target.read_bytes() == payload
    if is_same:
        return False
    if is_check:
        return True
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(payload)
    return True


def sync_single_asset(src: Path, dst: Path, rel_path: str, category: str, is_check: bool) -> tuple[SyncedFile, bool]:
    payload = normalize_lf_bytes(src.read_bytes())
    is_changed = write_bytes_if_changed(dst, payload, is_check)
    entry = SyncedFile(rel_path=rel_path, sha256=sha256_hex(payload), byte_count=len(payload), category=category)
    return entry, is_changed


def sync_skill_bundle(root: Path, version: str, is_check: bool) -> int:
    src = root / SKILL_SRC
    if not src.is_file():
        raise FileNotFoundError(f"Missing canonical skill: {src.as_posix()}")
    bundle_dir = root / "cli" / "skillbundle"
    entry, is_asset_changed = sync_single_asset(src, bundle_dir / "assets" / "skill.md", "skill.md", "skill", is_check)
    manifest: dict[str, Any] = {
        "schemaVersion": 1,
        "version": version,
        "bundleSha256": entry.sha256,
        "bytes": entry.byte_count,
        "source": SKILL_SRC,
    }
    manifest_bytes = (json.dumps(manifest, indent=2) + "\n").encode("utf-8")
    is_man_changed = write_bytes_if_changed(bundle_dir / "manifest.json", manifest_bytes, is_check)
    return int(is_asset_changed or is_man_changed)


def collect_cg_sources(root: Path) -> list[tuple[Path, str, str]]:
    sources: list[tuple[Path, str, str]] = []
    spec_root = root / CG_SPEC_DIR
    if spec_root.is_dir():
        for path in sorted(spec_root.rglob("*")):
            if path.is_file():
                rel = path.relative_to(root).as_posix()
                cat = path.relative_to(spec_root).parts[0]
                sources.append((path, rel, cat))
    mem_file = root / CG_MEMORY_FILE
    if mem_file.is_file():
        sources.append((mem_file, CG_MEMORY_FILE, "memory-mirror"))
    return sources


def compute_bundle_sha(entries: list[SyncedFile]) -> str:
    joined = "".join(f"{e.rel_path}:{e.sha256}\n" for e in sorted(entries, key=lambda x: x.rel_path))
    return sha256_hex(joined.encode("utf-8"))


def sync_cg_bundle(root: Path, version: str, is_check: bool) -> int:
    bundle_dir = root / "cli" / "cgbundle"
    assets_dir = bundle_dir / "assets"
    sources = collect_cg_sources(root)
    entries: list[SyncedFile] = []
    drift_count = 0
    for src, rel, cat in sources:
        entry, is_changed = sync_single_asset(src, assets_dir / rel, rel, cat, is_check)
        entries.append(entry)
        drift_count += int(is_changed)
    manifest = build_cg_manifest(version, entries)
    manifest_bytes = (json.dumps(manifest, indent=2) + "\n").encode("utf-8")
    drift_count += int(write_bytes_if_changed(bundle_dir / "manifest.json", manifest_bytes, is_check))
    return drift_count


def build_cg_manifest(version: str, entries: list[SyncedFile]) -> dict[str, Any]:
    ver_tag = version if version.startswith("v") else f"v{version}"
    return {
        "schemaVersion": 1,
        "version": ver_tag,
        "bundleSha256": compute_bundle_sha(entries),
        "rulesCount": len(entries),
        "files": [
            {"relPath": e.rel_path, "sha256": e.sha256, "bytes": e.byte_count, "category": e.category}
            for e in entries
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Sync embedded skillbundle and cgbundle assets.")
    parser.add_argument("--check", action="store_true", help="Exit 1 if embedded bundles have drifted")
    args = parser.parse_args()
    root = repo_root()
    version = read_repo_version(root)
    changes = sync_skill_bundle(root, version, args.check) + sync_cg_bundle(root, version, args.check)
    if args.check and changes > 0:
        print(f"[DRIFT] {changes} embedded bundle asset(s) out of sync.", file=sys.stderr)
        return EXIT_DRIFT
    print(f"[SYNC] Embedded bundles synced cleanly (version={version}, changes={changes}).")
    return EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
