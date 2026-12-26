#!/usr/bin/env python3
"""Synchronize shared prompts, coding-guideline specs, skills, and memory templates from GitMap Root SSOT."""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

SOURCE_NAMES = ("gitmap", "gitmap-v28")
TARGET_SLUGS = ("coding-guidelines", "coding-guidelines-v24", "antigravity-manager")
EXCLUDED_REPOS = {"setup", "lxdc/setup"}
SYNC_ROOTS = ("01-prompts", "02-spec/02-coding-guidelines", ".agents/skills", ".agents/rules", ".cursor/skills", ".ai-memory/avoid", ".ai-memory/templates")
SYNC_FILES = (
    ".ai-memory/coding-guidelines.md",
    ".ai-memory/folder-structure.md",
    ".cursorrules",
    ".editorconfig",
    ".gitattributes",
    "02-spec/17-consolidated-guidelines/34-compiled-simple-coding-guidelines.md",
    "02-spec/01-spec-authoring-guide/09-memory-folder-guide.md",
)
TEMPLATE_HEADERS = ("what-to-read.md", "strictly-avoid.md")
LOCAL_DELIMITER = "<!-- gitmap-local -->"
TEXT_SUFFIXES = {".md", ".json", ".yml", ".yaml"}
SCREENSHOT_IMAGE_SUFFIXES = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".bmp", ".svg", ".mp4"}
SAMPLE_SCREENSHOT_DIRS = (".ai-memory/screenshots", "assets/screenshots")
PROTECTED_MARKERS = ("PERMANENT_GITMAP_PROTECTED_SKILL", "DO NOT REMOVE OR DELETE THIS SKILL")
PATH_REWRITES = (
    (".ai-memory/ambiguous-questions/01-new-ambiguity/", ".ai-memory/ambiguity/new/"),
    (".ai-memory/ambiguous-questions/02-ambiguity-resolved/", ".ai-memory/ambiguity/resolved/"),
    ("./ambiguous-questions/01-new-ambiguity/", "./ambiguity/new/"),
    ("./ambiguous-questions/02-ambiguity-resolved/", "./ambiguity/resolved/"),
)
LEGACY_FOLD_RULES = (
    ("ambiguity/01-new-ambiguity", "ambiguity/new", ""), ("question-and-ambiguity", "ambiguity/resolved", ""),
    ("pending-issues", "rca/new", ""), ("issues", "rca/resolved", ""), ("solved-issues", "rca/resolved", ""),
    ("resolved-issues", "rca/resolved", ""), ("cicd-issues", "rca/resolved", "cicd-"),
    ("learned/rca/resolved", "rca/resolved", ""), ("memory/learned", "learned", ""), ("memory", "learned", ""),
    ("learn-memory", "learned", ""), ("old-coding-guidelines", "learned", ""), ("release", "learned", "release-"),
    ("archive", "plans/completed", ""), ("suggestions", "plans/suggestions", ""),
    ("audits", "research", "audit-"), ("assets", "screenshots", ""),
)


def repo_root() -> Path:
    return Path(__file__).resolve().parents[1]


def has_setup_remote(repo_dir: Path) -> bool:
    git_cfg = repo_dir / ".git" / "config"
    if not git_cfg.is_file():
        return False
    text = git_cfg.read_text(encoding="utf-8", errors="ignore").lower()
    for line in text.splitlines():
        if "url" not in line or "=" not in line:
            continue
        url = line.split("=", 1)[1].strip().rstrip("/")
        if "lxdc/setup" in url or url.endswith(("/setup", "/setup.git", ":setup", ":setup.git")):
            return True

    return False


def is_excluded_setup_target(target: Path) -> bool:
    return target.name.lower() in EXCLUDED_REPOS or has_setup_remote(target)


def filter_targets(raw_targets: list[Path], is_include_setup: bool) -> list[Path]:
    allowed: list[Path] = []
    for target in raw_targets:
        if not is_include_setup and is_excluded_setup_target(target):
            print(f"[SKIP] {target.name} is strictly read-only (excluded repo)")
            continue
        allowed.append(target)

    return allowed


def fleet_targets(source: Path) -> list[Path]:
    if not source.parent.is_dir():
        return []
    found: list[Path] = []
    for item in sorted(source.parent.iterdir(), key=lambda x: x.name.lower()):
        if not item.is_dir() or item == source or is_excluded_setup_target(item):
            continue
        is_cg_or_agm = (item / "coding-guideline.json").is_file() or item.name.lower() in TARGET_SLUGS
        if (item / ".git").is_dir() and is_cg_or_agm:
            found.append(item)

    return found


def default_targets(source: Path) -> list[Path]:
    if not source.parent.is_dir():
        return []

    return [p for p in sorted(source.parent.iterdir(), key=lambda x: x.name.lower()) if p.is_dir() and p != source and p.name.lower() in TARGET_SLUGS and not is_excluded_setup_target(p)]


def rewrite_paths(text: str) -> str:
    for old_token, new_token in PATH_REWRITES:
        text = text.replace(old_token, new_token)

    return text


def is_screenshot_image_rel(rel_posix: str) -> bool:
    norm = rel_posix.lower().lstrip("./")
    has_shots_dir = norm.startswith(("screenshots/", ".ai-memory/screenshots/", "assets/screenshots/")) or "/screenshots/" in norm

    return has_shots_dir and Path(norm).suffix in SCREENSHOT_IMAGE_SUFFIXES


def list_shared_files(root: Path) -> dict[str, Path]:
    found: dict[str, Path] = {}
    for scope in SYNC_ROOTS:
        base = root / scope
        if not base.is_dir():
            continue
        for path in base.rglob("*"):
            rel = path.relative_to(root).as_posix()
            if path.is_file() and path.suffix.lower() in TEXT_SUFFIXES and not is_screenshot_image_rel(rel):
                found[rel] = path
    for rel_file in SYNC_FILES:
        if (root / rel_file).is_file():
            found[rel_file] = root / rel_file

    return found


def write_lf_text(path: Path, text: str, is_dry_run: bool) -> None:
    if is_dry_run:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.replace("\r\n", "\n"), encoding="utf-8", newline="\n")


def sync_one(source_path: Path, target_path: Path, is_dry_run: bool) -> str:
    source_text = rewrite_paths(source_path.read_text(encoding="utf-8")).replace("\r\n", "\n")
    if not target_path.exists():
        write_lf_text(target_path, source_text, is_dry_run)

        return "copied"
    raw_target = target_path.read_text(encoding="utf-8").replace("\r\n", "\n")
    if source_text == raw_target:
        return "same"
    upper_target = raw_target.upper()
    upper_source = source_text.upper()
    if any(marker in upper_target for marker in PROTECTED_MARKERS) and not any(marker in upper_source for marker in PROTECTED_MARKERS):
        return "kept-protected"
    write_lf_text(target_path, source_text, is_dry_run)

    return "took-source"


def sync_delimited_headers(source: Path, target: Path, is_dry_run: bool) -> int:
    updated_count = 0
    for name in TEMPLATE_HEADERS:
        tpl_path = source / ".ai-memory" / "templates" / name
        dst_path = target / ".ai-memory" / name
        if not tpl_path.is_file() or not dst_path.is_file():
            continue
        header = tpl_path.read_text(encoding="utf-8").replace("\r\n", "\n").rstrip("\n")
        current = dst_path.read_text(encoding="utf-8").replace("\r\n", "\n")
        if LOCAL_DELIMITER not in current:
            continue
        _old_head, local_tail = current.split(LOCAL_DELIMITER, 1)
        combined = f"{header}\n\n{LOCAL_DELIMITER}{local_tail}"
        if combined != current:
            write_lf_text(dst_path, combined, is_dry_run)
            updated_count += 1

    return updated_count


def ensure_sample_screenshot_dirs(repo: Path, is_dry_run: bool) -> list[str]:
    notes: list[str] = []
    mem_shots = repo / ".ai-memory" / "screenshots"
    has_readme = mem_shots.is_dir() and any(p.name.lower() == "readme.md" for p in mem_shots.iterdir() if p.is_file())
    if not has_readme:
        write_lf_text(mem_shots / "readme.md", "# UI Ground Truth Screenshots\n", is_dry_run)
        notes.append("ensured .ai-memory/screenshots/readme.md")
    for rel_dir in SAMPLE_SCREENSHOT_DIRS:
        folder = repo / rel_dir
        has_images = folder.is_dir() and any(p.is_file() and p.suffix.lower() in SCREENSHOT_IMAGE_SUFFIXES for p in folder.iterdir())
        if not has_images and not (folder / ".gitkeep").exists():
            write_lf_text(folder / ".gitkeep", "", is_dry_run)
            notes.append(f"ensured {rel_dir}/.gitkeep")

    return notes


def move_legacy_tree(memory: Path, is_dry_run: bool) -> list[str]:
    notes: list[str] = []
    for src_rel, dst_rel, prefix in LEGACY_FOLD_RULES:
        src_dir, dst_dir = memory / src_rel, memory / dst_rel
        if not src_dir.is_dir():
            continue
        for item in sorted(p for p in src_dir.rglob("*") if p.is_file()):
            dest = dst_dir / f"{prefix}{item.name}"
            if dest.exists():
                continue
            if not is_dry_run:
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.move(str(item), str(dest))
            notes.append(f"moved {dest.name}")

    return notes


def sync_repo(source: Path, target: Path, is_dry_run: bool, is_align_memory: bool) -> dict[str, int]:
    counts: dict[str, int] = {"copied": 0, "took-source": 0, "kept-protected": 0, "header-synced": 0, "same": 0}
    if is_align_memory and (target / ".ai-memory").is_dir():
        for note in move_legacy_tree(target / ".ai-memory", is_dry_run):
            print("memory-note", target.name, note)
    for note in ensure_sample_screenshot_dirs(target, is_dry_run):
        print("memory-note", target.name, note)
    for relative, source_path in sorted(list_shared_files(source).items()):
        action = sync_one(source_path, target / relative, is_dry_run)
        counts[action] = counts.get(action, 0) + 1
    counts["header-synced"] = sync_delimited_headers(source, target, is_dry_run)

    return counts


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Sync shared prompts, specs, skills, and sample .gitkeep dirs from GitMap.")
    parser.add_argument("--source", default="")
    parser.add_argument("--target", action="append", default=[])
    parser.add_argument("--fleet", action="store_true", dest="is_fleet")
    parser.add_argument("--align-memory", action="store_true", dest="is_align_memory")
    parser.add_argument("--dry-run", "-n", action="store_true", dest="is_dry_run")
    parser.add_argument("--include-setup", action="store_true", dest="is_include_setup")

    return parser.parse_args()


def main() -> int:
    args = parse_args()
    source = Path(args.source).resolve() if args.source else repo_root()
    if source.name.lower() not in SOURCE_NAMES and not (source / "01-prompts").is_dir():
        print("source is not GitMap", source)

        return 1
    raw_targets = [Path(item).resolve() for item in args.target] if args.target else (fleet_targets(source) if args.is_fleet else default_targets(source))
    targets = filter_targets(raw_targets, args.is_include_setup)
    print(f"mode\t{'dry-run' if args.is_dry_run else 'live'}\tsource\t{source.name}\ttargets\t{len(targets)}")
    for target in targets:
        print("summary", target.name, sync_repo(source, target, args.is_dry_run, args.is_align_memory))

    return 0


if __name__ == "__main__":
    sys.exit(main())
