#!/usr/bin/env python3
"""Keep Cursor skills and agent skills on the same text.

A skill that exists only under .agents/skills is copied to .cursor/skills.
A skill that exists only under .cursor/skills is copied to .agents/skills.
When both exist and one text contains the other, the longer text is kept
on both sides. When both sides have unique lines, both files stay.

This does not delete a skill. The folders in this repo are the current
instruction set. A prompt that has no skill yet can mint a short skill
with --create-missing. That flag is off unless you pass it, because a
prompt file is not a second copy of a skill that already has its own name.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

SKILL_FILE_NAMES = ("skill.md", "SKILL.md")
PROMPT_ROOT_NAME = "01-prompts"
AGENT_SKILL_ROOT = Path(".agents") / "skills"
CURSOR_SKILL_ROOT = Path(".cursor") / "skills"
CREATE_MISSING_FLAG = "--create-missing"


def find_skill_file(folder: Path) -> Path | None:
    for name in SKILL_FILE_NAMES:
        candidate = folder / name
        if candidate.is_file():
            return candidate

    return None


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def copy_missing_skill(source_file: Path, dest_dir: Path) -> str:
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / "skill.md"
    if dest.exists():
        return ""

    write_text(dest, read_text(source_file))

    return dest.as_posix()


def _normalize_skill_root(text: str) -> str:
    return text.replace(".agents/skills/", "<SKILLS_ROOT>/").replace(".cursor/skills/", "<SKILLS_ROOT>/")


def longer_text(left: str, right: str) -> str:
    norm_left = _normalize_skill_root(left)
    norm_right = _normalize_skill_root(right)
    if norm_left == norm_right:
        return left
    if right in left:
        return left
    if left in right:
        return right

    return ""


def align_pair(left_file: Path, right_file: Path) -> str:
    left = read_text(left_file)
    right = read_text(right_file)
    if left == right or _normalize_skill_root(left) == _normalize_skill_root(right):
        return ""

    chosen = longer_text(left, right)
    if chosen == "":
        return "left-both " + left_file.parent.name

    if left != chosen:
        write_text(left_file, chosen)
    if right != chosen:
        write_text(right_file, chosen)

    return "aligned " + left_file.parent.name


def skill_folders(root: Path) -> dict[str, Path]:
    if not root.is_dir():
        return {}

    return {item.name: item for item in root.iterdir() if item.is_dir()}


def mirror_skills(repo: Path) -> list[str]:
    agents = skill_folders(repo / AGENT_SKILL_ROOT)
    cursor = skill_folders(repo / CURSOR_SKILL_ROOT)
    notes: list[str] = []
    for name in sorted(set(agents) | set(cursor)):
        notes.extend(mirror_one(agents.get(name), cursor.get(name), repo, name))

    return [note for note in notes if note]


def mirror_one(
    agent_folder: Path | None,
    cursor_folder: Path | None,
    repo: Path,
    name: str,
) -> list[str]:
    agent_file = find_skill_file(agent_folder) if agent_folder else None
    cursor_file = find_skill_file(cursor_folder) if cursor_folder else None
    if agent_file and cursor_file:
        return [align_pair(agent_file, cursor_file)]
    if agent_file:
        dest = repo / CURSOR_SKILL_ROOT / name

        return [copy_missing_skill(agent_file, dest)]
    if cursor_file:
        dest = repo / AGENT_SKILL_ROOT / name

        return [copy_missing_skill(cursor_file, dest)]

    return []


def prompt_files(repo: Path) -> list[Path]:
    root = repo / PROMPT_ROOT_NAME
    if not root.is_dir():
        return []

    return [path for path in root.rglob("*.md") if path.is_file()]


def skill_names(repo: Path) -> set[str]:
    names = set(skill_folders(repo / AGENT_SKILL_ROOT))
    names.update(skill_folders(repo / CURSOR_SKILL_ROOT))

    return names


def stub_body(prompt: Path, repo: Path) -> str:
    relative = prompt.relative_to(repo).as_posix()
    slug = prompt.stem.split("-", 1)[-1] if prompt.stem[:1].isdigit() else prompt.stem

    return (
        "---\n"
        f"name: {slug}\n"
        f"description: Follow the prompt at {relative}.\n"
        "---\n\n"
        f"Read and follow `{relative}`.\n"
        "Do not keep a second copy of its rules in this skill.\n"
    )


def create_missing_skills(repo: Path) -> list[str]:
    known = skill_names(repo)
    created: list[str] = []
    for prompt in prompt_files(repo):
        slug = prompt.stem
        if slug[:1].isdigit() and "-" in slug:
            slug = slug.split("-", 1)[1]
        if slug in known or slug == "readme":
            continue
        body = stub_body(prompt, repo)
        write_text(repo / AGENT_SKILL_ROOT / slug / "skill.md", body)
        write_text(repo / CURSOR_SKILL_ROOT / slug / "skill.md", body)
        known.add(slug)
        created.append(slug)

    return created


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Mirror skills and optionally mint missing ones.")
    parser.add_argument("repo", nargs="?", default=".")
    parser.add_argument(CREATE_MISSING_FLAG, action="store_true")

    return parser.parse_args()


def main() -> int:
    args = parse_args()
    repo = Path(args.repo).resolve()
    for note in mirror_skills(repo):
        print(note)
    if not args.create_missing:
        print("create-missing: off")

        return 0

    created = create_missing_skills(repo)
    print("created", len(created))
    for slug in created:
        print("skill", slug)

    return 0


if __name__ == "__main__":
    sys.exit(main())
