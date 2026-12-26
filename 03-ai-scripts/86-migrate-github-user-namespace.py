#!/usr/bin/env python3
"""Safe GitHub namespace migrator (5 engines + atomic backup + rollback)."""

from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from enum import Enum
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request
from typing import Any, Callable, Iterable


class MigrationAction(str, Enum):
    MIGRATE = "migrate"
    ROLLBACK = "rollback"


class TargetKind(str, Enum):
    TEXT_FILE = "text_file"
    GIT_REMOTE = "git_remote"
    SQLITE_ROW = "sqlite_row"
    HOME_CONFIG = "home_config"
    GITHUB_GIST = "github_gist"


class ItemStatus(str, Enum):
    PLANNED = "planned"
    UPDATED = "updated"
    SKIPPED = "skipped"
    FAILED = "failed"
    ROLLED_BACK = "rolled_back"


DEFAULT_SKIP_DIRS = frozenset({
    ".git",
    ".migration-backups",
    "node_modules",
    "dist",
    "build",
    "out",
    "vendor",
    "__pycache__",
    ".venv",
    "target",
    ".next",
    ".cache",
})

BINARY_EXTENSIONS = frozenset({
    ".exe", ".dll", ".so", ".dylib", ".png", ".jpg", ".jpeg", ".gif", ".webp",
    ".ico", ".zip", ".7z", ".tar", ".gz", ".pdf", ".wasm", ".db", ".db-wal",
    ".db-shm", ".sqlite", ".sqlite3", ".pyc", ".class", ".jar",
})

FTS_SHADOW_SUFFIXES = ("_data", "_idx", "_content", "_docsize", "_config", "_fts")

KNOWN_GIST_IDS = (
    "fd0953a5f2bfbbc91ae6e3666c5f7c37",
    "11900295ef222d921bd646923fbcff3d",
    "9ee32e9568d0afc4ee4c49c86bedb9e8",
    "9fe8c6fb25ab0e409a22e9c2624915da",
    "faa0881913e4029b36951828418f5316",
    "e75dbfc1ff43a8c8f88195f68e96a5f4",
    "4d6e347794cedca220f78c1ad5a7dc35",
    "029a817118a07a7ff270eb1d8b20a6eb",
)

TEXT_AFFINITIES = ("TEXT", "VARCHAR", "CHAR", "CLOB", "")


@dataclass
class MigrationOptions:
    action: MigrationAction
    from_user: str = ""
    to_user: str = ""
    roots: list[Path] = field(default_factory=list)
    is_dry_run: bool = True
    is_include_git_remotes: bool = False
    is_include_sqlite: bool = False
    is_include_home_configs: bool = False
    is_include_gists: bool = False
    is_include_emails: bool = False
    excludes: list[str] = field(default_factory=list)
    backup_base: Path = Path(".migration-backups")
    rollback_manifest: Path | None = None
    is_json: bool = False


@dataclass
class ItemRecord:
    kind: str
    target: str
    status: str
    replacements: int = 0
    old_value: str = ""
    new_value: str = ""
    backup_path: str = ""
    error: str = ""


def compile_namespace_regex(old_user: str, is_include_emails: bool) -> re.Pattern[str]:
    esc = re.escape(old_user)
    tail = r"(?![A-Za-z0-9._%+-])" if is_include_emails else r"(?![A-Za-z0-9._%+-]|@)"
    return re.compile(rf"(?<![A-Za-z0-9._%+-]){esc}{tail}")


def apply_namespace_replace(text: str, old_user: str, new_user: str, is_include_emails: bool) -> tuple[str, int]:
    pat = compile_namespace_regex(old_user, is_include_emails)
    out, count = pat.subn(new_user, text)
    old_low = old_user.lower()
    if old_low != old_user:
        pat_low = compile_namespace_regex(old_low, is_include_emails)
        out, extra = pat_low.subn(new_user.lower(), out)
        count += extra
    return out, count


def is_binary_file(path: Path) -> bool:
    if path.suffix.lower() in BINARY_EXTENSIONS:
        return True
    try:
        with path.open("rb") as fh:
            return b"\x00" in fh.read(8192)
    except OSError:
        return True


def is_excluded_path(path: Path, extra_excludes: Iterable[str]) -> bool:
    parts = set(path.parts)
    if parts & DEFAULT_SKIP_DIRS:
        return True
    norm = path.as_posix()
    return any(tok and tok in norm for tok in extra_excludes)


def atomic_write_bytes(path: Path, data: bytes) -> None:
    mode = path.stat().st_mode if path.exists() else 0o644
    fd, tmp_name = tempfile.mkstemp(prefix=".mig-", dir=str(path.parent))
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(data)
        try:
            os.chmod(tmp_name, mode)
        except OSError:
            pass
        os.replace(tmp_name, path)
    except Exception:
        if os.path.exists(tmp_name):
            os.unlink(tmp_name)
        raise


def backup_file_bytes(path: Path, backup_run_dir: Path, raw: bytes) -> Path:
    digest = hashlib.sha256(str(path).encode("utf-8")).hexdigest()[:24]
    dst = backup_run_dir / "files" / f"{digest}.bak"
    dst.parent.mkdir(parents=True, exist_ok=True)
    if not dst.exists():
        dst.write_bytes(raw)
    return dst


def rewrite_remote_url(url: str, old_user: str, new_user: str) -> str:
    esc = re.escape(old_user)
    ssh_pat = re.compile(rf"^((?:ssh://)?git@github\.com[:/]){esc}(/[^/\s]+)$", re.IGNORECASE)
    https_pat = re.compile(rf"^(https?://(?:[^@/]+@)?github\.com/){esc}(/[^/\s]+)$", re.IGNORECASE)
    for pat in (ssh_pat, https_pat):
        m = pat.match(url.strip())
        if m:
            return f"{m.group(1)}{new_user}{m.group(2)}"
    return url


def discover_git_repos(roots: list[Path], extra_excludes: list[str]) -> list[Path]:
    repos: list[Path] = []
    seen: set[str] = set()
    for root in roots:
        if not root.exists():
            continue
        for dirpath, dirnames, _ in os.walk(root):
            cur = Path(dirpath)
            if ".git" in dirnames or (cur / ".git").is_file():
                key = str(cur.resolve())
                if key not in seen:
                    seen.add(key)
                    repos.append(cur)
                if ".git" in dirnames:
                    dirnames.remove(".git")
            dirnames[:] = [d for d in dirnames if d not in DEFAULT_SKIP_DIRS and not is_excluded_path(cur / d, extra_excludes)]
    return repos


class TextReplacer:
    def __init__(self, opts: MigrationOptions, backup_run_dir: Path) -> None:
        self.opts = opts
        self.backup_run_dir = backup_run_dir

    def run(self) -> list[ItemRecord]:
        items: list[ItemRecord] = []
        for root in self.opts.roots:
            if not root.exists():
                continue
            items.extend(self._scan_root(root))
        return items

    def _scan_root(self, root: Path) -> list[ItemRecord]:
        if root.is_file():
            rec = self._process_file(root)
            return [rec] if rec else []
        out: list[ItemRecord] = []
        for dirpath, dirnames, filenames in os.walk(root):
            cur = Path(dirpath)
            dirnames[:] = [d for d in dirnames if d not in DEFAULT_SKIP_DIRS and not is_excluded_path(cur / d, self.opts.excludes)]
            for name in filenames:
                rec = self._process_file(cur / name)
                if rec:
                    out.append(rec)
        return out

    def _process_file(self, path: Path) -> ItemRecord | None:
        if is_excluded_path(path, self.opts.excludes) or is_binary_file(path):
            return None
        try:
            raw = path.read_bytes()
            text = raw.decode("utf-8")
        except (OSError, UnicodeDecodeError):
            return None
        updated, count = apply_namespace_replace(text, self.opts.from_user, self.opts.to_user, self.opts.is_include_emails)
        if count == 0:
            return None
        if self.opts.is_dry_run:
            return ItemRecord(TargetKind.TEXT_FILE.value, str(path), ItemStatus.PLANNED.value, count)
        bak = backup_file_bytes(path, self.backup_run_dir, raw)
        atomic_write_bytes(path, updated.encode("utf-8"))
        return ItemRecord(TargetKind.TEXT_FILE.value, str(path), ItemStatus.UPDATED.value, count, backup_path=str(bak))


class GitRemoteReplacer:
    def __init__(self, opts: MigrationOptions) -> None:
        self.opts = opts

    def run(self) -> list[ItemRecord]:
        if not self.opts.is_include_git_remotes:
            return []
        items: list[ItemRecord] = []
        for repo in discover_git_repos(self.opts.roots, self.opts.excludes):
            items.extend(self._process_repo(repo))
        return items

    def _process_repo(self, repo: Path) -> list[ItemRecord]:
        proc = subprocess.run(["git", "-C", str(repo), "remote", "-v"], capture_output=True, text=True, check=False)
        if proc.returncode != 0:
            return []
        remotes: dict[str, str] = {}
        for line in proc.stdout.splitlines():
            parts = line.split()
            if len(parts) >= 2 and parts[0] not in remotes:
                remotes[parts[0]] = parts[1]
        return [rec for name, url in remotes.items() if (rec := self._update_remote(repo, name, url))]

    def _update_remote(self, repo: Path, name: str, url: str) -> ItemRecord | None:
        new_url = rewrite_remote_url(url, self.opts.from_user, self.opts.to_user)
        if new_url == url:
            return None
        target = f"{repo}::{name}"
        if self.opts.is_dry_run:
            return ItemRecord(TargetKind.GIT_REMOTE.value, target, ItemStatus.PLANNED.value, 1, old_value=url, new_value=new_url)
        res = subprocess.run(["git", "-C", str(repo), "remote", "set-url", name, new_url], capture_output=True, text=True, check=False)
        if res.returncode != 0:
            return ItemRecord(TargetKind.GIT_REMOTE.value, target, ItemStatus.FAILED.value, 0, old_value=url, new_value=new_url, error=res.stderr.strip())
        return ItemRecord(TargetKind.GIT_REMOTE.value, target, ItemStatus.UPDATED.value, 1, old_value=url, new_value=new_url)


def is_fts_or_virtual_table(name: str, sql_def: str) -> bool:
    low_name = name.lower()
    if any(low_name.endswith(sfx) for sfx in FTS_SHADOW_SUFFIXES):
        return True
    return "VIRTUAL TABLE" in (sql_def or "").upper()


def is_text_column_type(col_type: str) -> bool:
    up = (col_type or "").upper()
    return any(up.startswith(aff) if aff else up == "" for aff in TEXT_AFFINITIES)


def discover_sqlite_dbs(roots: list[Path], extra_excludes: list[str], is_include_local_appdata: bool) -> list[Path]:
    dbs: list[Path] = []
    seen: set[str] = set()
    scan_roots = list(roots)
    if is_include_local_appdata:
        local = os.environ.get("LOCALAPPDATA", "")
        if local:
            scan_roots.append(Path(local) / "gitmap-cli" / "data")
    for root in scan_roots:
        if not root.exists():
            continue
        if root.is_file() and root.suffix.lower() in {".db", ".sqlite", ".sqlite3"}:
            key = str(root.resolve())
            if key not in seen:
                seen.add(key)
                dbs.append(root)
            continue
        for dirpath, dirnames, filenames in os.walk(root):
            cur = Path(dirpath)
            dirnames[:] = [d for d in dirnames if d not in DEFAULT_SKIP_DIRS and not is_excluded_path(cur / d, extra_excludes)]
            for name in filenames:
                p = cur / name
                if p.suffix.lower() in {".db", ".sqlite", ".sqlite3"} and not name.endswith(".bak"):
                    key = str(p.resolve())
                    if key not in seen:
                        seen.add(key)
                        dbs.append(p)
    return dbs


class SqliteSafeUpdater:
    def __init__(self, opts: MigrationOptions, backup_run_dir: Path) -> None:
        self.opts = opts
        self.backup_run_dir = backup_run_dir

    def run(self, is_include_local_appdata: bool = False) -> list[ItemRecord]:
        if not self.opts.is_include_sqlite:
            return []
        items: list[ItemRecord] = []
        for db_path in discover_sqlite_dbs(self.opts.roots, self.opts.excludes, is_include_local_appdata):
            items.append(self._process_db(db_path))
        return [it for it in items if it.status != ItemStatus.SKIPPED.value]

    def _backup_db(self, db_path: Path) -> Path:
        digest = hashlib.sha256(str(db_path).encode("utf-8")).hexdigest()[:24]
        bak = self.backup_run_dir / "dbs" / f"{db_path.name}.{digest}.bak"
        bak.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(db_path, bak)
        return bak

    def _process_db(self, db_path: Path) -> ItemRecord:
        try:
            conn = sqlite3.connect(str(db_path))
        except sqlite3.Error as exc:
            return ItemRecord(TargetKind.SQLITE_ROW.value, str(db_path), ItemStatus.FAILED.value, error=str(exc))
        try:
            if not self.opts.is_dry_run:
                self._try_checkpoint_wal(conn)
            hits = self._count_or_update_rows(conn, is_write=False)
            if hits == 0:
                return ItemRecord(TargetKind.SQLITE_ROW.value, str(db_path), ItemStatus.SKIPPED.value, 0)
            if self.opts.is_dry_run:
                return ItemRecord(TargetKind.SQLITE_ROW.value, str(db_path), ItemStatus.PLANNED.value, hits)
            bak = self._backup_db(db_path)
            updated = self._apply_db_tx(conn, bak, db_path)
            return ItemRecord(TargetKind.SQLITE_ROW.value, str(db_path), ItemStatus.UPDATED.value, updated, backup_path=str(bak))
        except sqlite3.Error as exc:
            return ItemRecord(TargetKind.SQLITE_ROW.value, str(db_path), ItemStatus.FAILED.value, error=str(exc))
        finally:
            conn.close()

    def _try_checkpoint_wal(self, conn: sqlite3.Connection) -> None:
        try:
            conn.execute("PRAGMA wal_checkpoint(TRUNCATE);")
        except sqlite3.Error:
            pass

    def _apply_db_tx(self, conn: sqlite3.Connection, bak: Path, db_path: Path) -> int:
        conn.execute("BEGIN IMMEDIATE")
        try:
            updated = self._count_or_update_rows(conn, is_write=True)
            row = conn.execute("PRAGMA integrity_check;").fetchone()
            if not row or str(row[0]).lower() != "ok":
                conn.rollback()
                shutil.copy2(bak, db_path)
                raise sqlite3.DatabaseError(f"integrity_check failed: {row}")
            conn.commit()
            return updated
        except Exception:
            conn.rollback()
            raise

    def _count_or_update_rows(self, conn: sqlite3.Connection, is_write: bool) -> int:
        total = 0
        tables = conn.execute("SELECT name, sql FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'").fetchall()
        for tname, tsql in tables:
            if is_fts_or_virtual_table(tname, tsql or ""):
                continue
            total += self._process_table(conn, tname, is_write)
        return total

    def _process_table(self, conn: sqlite3.Connection, tname: str, is_write: bool) -> int:
        qtable = tname.replace('"', '""')
        cols = conn.execute(f'PRAGMA table_info("{qtable}")').fetchall()
        text_cols = [c[1] for c in cols if is_text_column_type(str(c[2] or ""))]
        if not text_cols:
            return 0
        hits = 0
        like_pat = f"%{self.opts.from_user}%"
        for col in text_cols:
            qcol = col.replace('"', '""')
            rows = conn.execute(
                f'SELECT rowid, "{qcol}" FROM "{qtable}" WHERE "{qcol}" LIKE ?',
                (like_pat,),
            ).fetchall()
            for rowid, val in rows:
                if not isinstance(val, str):
                    continue
                new_val, cnt = apply_namespace_replace(val, self.opts.from_user, self.opts.to_user, self.opts.is_include_emails)
                if cnt == 0:
                    continue
                hits += cnt
                if is_write:
                    conn.execute(f'UPDATE "{qtable}" SET "{qcol}" = ? WHERE rowid = ?', (new_val, rowid))
        return hits


class HomeConfigUpdater:
    def __init__(self, opts: MigrationOptions, backup_run_dir: Path, home_dir: Path | None = None) -> None:
        self.opts = opts
        self.backup_run_dir = backup_run_dir
        self.home_dir = home_dir or Path.home()

    def run(self) -> list[ItemRecord]:
        if not self.opts.is_include_home_configs:
            return []
        items: list[ItemRecord] = []
        gitconfig = self.home_dir / ".gitconfig"
        if gitconfig.is_file():
            items.extend(self._update_gitconfig(gitconfig))
        ssh_cfg = self.home_dir / ".ssh" / "config"
        if ssh_cfg.is_file():
            items.extend(self._update_plain_config(ssh_cfg))
        for skill_root in (self.home_dir / ".gemini" / "antigravity" / "skills", self.home_dir / ".cursor" / "skills"):
            if skill_root.is_dir():
                sub_opts = MigrationOptions(**{**asdict(self.opts), "roots": [skill_root]})
                items.extend(TextReplacer(sub_opts, self.backup_run_dir).run())
        return items

    def _update_gitconfig(self, path: Path) -> list[ItemRecord]:
        raw = path.read_bytes()
        text = raw.decode("utf-8", errors="replace")
        lines = text.splitlines(keepends=True)
        in_url = False
        changed = 0
        out: list[str] = []
        for line in lines:
            stripped = line.strip()
            if stripped.startswith("[") and stripped.endswith("]"):
                in_url = stripped.lower().startswith("[url ")
                if in_url:
                    line, cnt = apply_namespace_replace(line, self.opts.from_user, self.opts.to_user, self.opts.is_include_emails)
                    changed += cnt
                out.append(line)
                continue
            if in_url and stripped.lower().startswith("insteadof"):
                line, cnt = apply_namespace_replace(line, self.opts.from_user, self.opts.to_user, self.opts.is_include_emails)
                changed += cnt
            elif self.opts.is_include_emails and stripped.lower().startswith("email"):
                line, cnt = apply_namespace_replace(line, self.opts.from_user, self.opts.to_user, True)
                changed += cnt
            out.append(line)
        if changed == 0:
            return []
        if self.opts.is_dry_run:
            return [ItemRecord(TargetKind.HOME_CONFIG.value, str(path), ItemStatus.PLANNED.value, changed)]
        bak = backup_file_bytes(path, self.backup_run_dir, raw)
        atomic_write_bytes(path, "".join(out).encode("utf-8"))
        return [ItemRecord(TargetKind.HOME_CONFIG.value, str(path), ItemStatus.UPDATED.value, changed, backup_path=str(bak))]

    def _update_plain_config(self, path: Path) -> list[ItemRecord]:
        raw = path.read_bytes()
        text = raw.decode("utf-8", errors="replace")
        updated, cnt = apply_namespace_replace(text, self.opts.from_user, self.opts.to_user, self.opts.is_include_emails)
        if cnt == 0:
            return []
        if self.opts.is_dry_run:
            return [ItemRecord(TargetKind.HOME_CONFIG.value, str(path), ItemStatus.PLANNED.value, cnt)]
        bak = backup_file_bytes(path, self.backup_run_dir, raw)
        atomic_write_bytes(path, updated.encode("utf-8"))
        return [ItemRecord(TargetKind.HOME_CONFIG.value, str(path), ItemStatus.UPDATED.value, cnt, backup_path=str(bak))]


def resolve_github_token() -> str:
    for env_key in ("GH_TOKEN", "GITHUB_TOKEN"):
        val = os.environ.get(env_key, "").strip()
        if val:
            return val
    proc = subprocess.run(["gh", "auth", "token"], capture_output=True, text=True, check=False)
    if proc.returncode == 0 and proc.stdout.strip():
        return proc.stdout.strip()
    return ""


def parse_next_link(header_val: str) -> str:
    for part in (header_val or "").split(","):
        if 'rel="next"' in part:
            m = re.search(r"<([^>]+)>", part)
            if m:
                return m.group(1)
    return ""


def load_gitmap_gist_ids() -> list[str]:
    proc = subprocess.run(["gitmap", "gist", "list", "--json"], capture_output=True, text=True, check=False)
    if proc.returncode != 0 or not proc.stdout.strip():
        return []
    try:
        payload = json.loads(proc.stdout)
    except json.JSONDecodeError:
        return []
    rows = payload if isinstance(payload, list) else payload.get("gists", payload.get("data", []))
    ids: list[str] = []
    if isinstance(rows, list):
        for r in rows:
            if isinstance(r, dict):
                gid = str(r.get("id") or r.get("gistId") or "").strip()
                if gid:
                    ids.append(gid)
    return ids


class GitHubGistUpdater:
    def __init__(
        self,
        opts: MigrationOptions,
        backup_run_dir: Path,
        urlopen_fn: Callable[..., Any] | None = None,
        token: str | None = None,
        known_ids: Iterable[str] | None = None,
    ) -> None:
        self.opts = opts
        self.backup_run_dir = backup_run_dir
        self.urlopen_fn = urlopen_fn or urllib.request.urlopen
        self.token = token if token is not None else resolve_github_token()
        self.known_ids = list(known_ids) if known_ids is not None else list(dict.fromkeys([*KNOWN_GIST_IDS, *load_gitmap_gist_ids()]))

    def run(self) -> list[ItemRecord]:
        if not self.opts.is_include_gists:
            return []
        if not self.token:
            return [ItemRecord(
                TargetKind.GITHUB_GIST.value,
                "github.com/gists",
                ItemStatus.FAILED.value,
                error="BLOCKED_AUTH: missing GitHub token with gist scope; run 'gh auth login -s gist' or set GH_TOKEN",
            )]
        gists = self._fetch_all_gists()
        items: list[ItemRecord] = []
        for gist in gists:
            rec = self._process_gist(gist)
            if rec:
                items.append(rec)
        return items

    def _api_request(self, url: str, method: str = "GET", body: dict[str, Any] | None = None) -> tuple[Any, Any]:
        headers = {
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {self.token}",
            "User-Agent": "gitmap-namespace-migrator/1.0",
        }
        data = None
        if body is not None:
            data = json.dumps(body).encode("utf-8")
            headers["Content-Type"] = "application/json"
        req = urllib.request.Request(url, data=data, headers=headers, method=method)
        with self.urlopen_fn(req, timeout=20) as resp:
            raw = resp.read().decode("utf-8")
            parsed = json.loads(raw) if raw else {}
            return parsed, getattr(resp, "headers", {})

    def _fetch_all_gists(self) -> list[dict[str, Any]]:
        collected: dict[str, dict[str, Any]] = {}
        next_url = "https://api.github.com/gists?per_page=100"
        while next_url:
            try:
                page, hdrs = self._api_request(next_url)
            except (urllib.error.URLError, json.JSONDecodeError, OSError):
                break
            if isinstance(page, list):
                for entry in page:
                    if isinstance(entry, dict) and entry.get("id"):
                        collected[str(entry["id"])] = entry
            next_url = parse_next_link(hdrs.get("Link", "") if hasattr(hdrs, "get") else "")
        for gid in self.known_ids:
            if gid not in collected:
                try:
                    detail, _ = self._api_request(f"https://api.github.com/gists/{gid}")
                    if isinstance(detail, dict) and detail.get("id"):
                        collected[gid] = detail
                except (urllib.error.URLError, json.JSONDecodeError, OSError):
                    continue
        return list(collected.values())

    def _process_gist(self, gist: dict[str, Any]) -> ItemRecord | None:
        gid = str(gist.get("id", ""))
        if not gid:
            return None
        try:
            detail, _ = self._api_request(f"https://api.github.com/gists/{gid}")
        except (urllib.error.URLError, json.JSONDecodeError, OSError) as exc:
            return ItemRecord(TargetKind.GITHUB_GIST.value, gid, ItemStatus.FAILED.value, error=str(exc))
        desc = str(detail.get("description") or "")
        new_desc, total = apply_namespace_replace(desc, self.opts.from_user, self.opts.to_user, self.opts.is_include_emails)
        patch_files: dict[str, dict[str, str]] = {}
        for fname, fmeta in (detail.get("files") or {}).items():
            content = str((fmeta or {}).get("content") or "")
            new_content, cnt = apply_namespace_replace(content, self.opts.from_user, self.opts.to_user, self.opts.is_include_emails)
            if cnt > 0:
                total += cnt
                patch_files[fname] = {"content": new_content}
        if total == 0:
            return None
        if self.opts.is_dry_run:
            return ItemRecord(TargetKind.GITHUB_GIST.value, gid, ItemStatus.PLANNED.value, total)
        snap = self.backup_run_dir / "gists" / f"{gid}.json"
        snap.parent.mkdir(parents=True, exist_ok=True)
        snap.write_text(json.dumps(detail, indent=2), encoding="utf-8")
        payload: dict[str, Any] = {"description": new_desc}
        if patch_files:
            payload["files"] = patch_files
        try:
            self._api_request(f"https://api.github.com/gists/{gid}", method="PATCH", body=payload)
        except (urllib.error.URLError, json.JSONDecodeError, OSError) as exc:
            return ItemRecord(TargetKind.GITHUB_GIST.value, gid, ItemStatus.FAILED.value, total, backup_path=str(snap), error=str(exc))
        return ItemRecord(TargetKind.GITHUB_GIST.value, gid, ItemStatus.UPDATED.value, total, backup_path=str(snap))


def run_rollback(manifest_path: Path, urlopen_fn: Callable[..., Any] | None = None, token: str | None = None) -> dict[str, Any]:
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    restored: list[ItemRecord] = []
    for raw in manifest.get("items", []):
        if raw.get("status") != ItemStatus.UPDATED.value:
            continue
        kind = raw.get("kind")
        target = str(raw.get("target", ""))
        bak = str(raw.get("backup_path", ""))
        if kind in {TargetKind.TEXT_FILE.value, TargetKind.HOME_CONFIG.value} and bak and Path(bak).is_file():
            atomic_write_bytes(Path(target), Path(bak).read_bytes())
            restored.append(ItemRecord(kind, target, ItemStatus.ROLLED_BACK.value, 1, backup_path=bak))
        elif kind == TargetKind.SQLITE_ROW.value and bak and Path(bak).is_file():
            shutil.copy2(bak, target)
            restored.append(ItemRecord(kind, target, ItemStatus.ROLLED_BACK.value, 1, backup_path=bak))
        elif kind == TargetKind.GIT_REMOTE.value and "::" in target:
            repo_s, remote = target.rsplit("::", 1)
            old_url = str(raw.get("old_value", ""))
            proc = subprocess.run(["git", "-C", repo_s, "remote", "set-url", remote, old_url], capture_output=True, text=True, check=False)
            st = ItemStatus.ROLLED_BACK.value if proc.returncode == 0 else ItemStatus.FAILED.value
            restored.append(ItemRecord(kind, target, st, 1, old_value=raw.get("new_value", ""), new_value=old_url, error=proc.stderr.strip()))
        elif kind == TargetKind.GITHUB_GIST.value and bak and Path(bak).is_file():
            detail = json.loads(Path(bak).read_text(encoding="utf-8"))
            files = {fn: {"content": str((fm or {}).get("content") or "")} for fn, fm in (detail.get("files") or {}).items()}
            opts = MigrationOptions(MigrationAction.ROLLBACK, is_include_gists=True)
            gu = GitHubGistUpdater(opts, manifest_path.parent, urlopen_fn=urlopen_fn, token=token, known_ids=[])
            try:
                gu._api_request(f"https://api.github.com/gists/{target}", method="PATCH", body={"description": detail.get("description", ""), "files": files})
                restored.append(ItemRecord(kind, target, ItemStatus.ROLLED_BACK.value, 1, backup_path=bak))
            except Exception as exc:
                restored.append(ItemRecord(kind, target, ItemStatus.FAILED.value, error=str(exc)))
    return {
        "action": MigrationAction.ROLLBACK.value,
        "manifestPath": str(manifest_path),
        "restoredCount": sum(1 for r in restored if r.status == ItemStatus.ROLLED_BACK.value),
        "failedCount": sum(1 for r in restored if r.status == ItemStatus.FAILED.value),
        "items": [asdict(r) for r in restored],
    }


SECRET_TOKEN_RE = re.compile(r"(?:gh[pousr]_[A-Za-z0-9_]+|github_pat_[A-Za-z0-9_]+)")


def redact_secrets(text: str) -> str:
    if not text:
        return text
    return SECRET_TOKEN_RE.sub("REDACTED_TOKEN", text)


def _redact_report_items(items: list[dict[str, Any]]) -> list[dict[str, Any]]:
    cleaned: list[dict[str, Any]] = []
    for entry in items:
        copy = dict(entry)
        for field_name in ("old_value", "new_value", "error"):
            if isinstance(copy.get(field_name), str):
                copy[field_name] = redact_secrets(copy[field_name])
        cleaned.append(copy)
    return cleaned


def run_migration(opts: MigrationOptions, is_include_local_appdata: bool = False) -> dict[str, Any]:
    if opts.action == MigrationAction.ROLLBACK:
        if not opts.rollback_manifest:
            raise ValueError("--rollback requires a manifest.json path")
        return run_rollback(opts.rollback_manifest)
    if not opts.from_user or not opts.to_user:
        raise ValueError("--from and --to are required for migration")
    ts = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    backup_run_dir = opts.backup_base / f"change-user-{ts}"
    items: list[ItemRecord] = []
    if opts.from_user != opts.to_user:
        items.extend(TextReplacer(opts, backup_run_dir).run())
        items.extend(GitRemoteReplacer(opts).run())
        items.extend(SqliteSafeUpdater(opts, backup_run_dir).run(is_include_local_appdata=is_include_local_appdata))
        items.extend(HomeConfigUpdater(opts, backup_run_dir).run())
        items.extend(GitHubGistUpdater(opts, backup_run_dir).run())
    report = {
        "action": opts.action.value,
        "from": opts.from_user,
        "to": opts.to_user,
        "isDryRun": opts.is_dry_run,
        "isIncludeEmails": opts.is_include_emails,
        "roots": [str(r) for r in opts.roots],
        "manifestPath": "" if opts.is_dry_run else str(backup_run_dir / "manifest.json"),
        "summary": {
            "totalItems": len(items),
            "textFiles": sum(1 for i in items if i.kind == TargetKind.TEXT_FILE.value),
            "gitRemotes": sum(1 for i in items if i.kind == TargetKind.GIT_REMOTE.value),
            "sqliteDbs": sum(1 for i in items if i.kind == TargetKind.SQLITE_ROW.value),
            "homeConfigs": sum(1 for i in items if i.kind == TargetKind.HOME_CONFIG.value),
            "gists": sum(1 for i in items if i.kind == TargetKind.GITHUB_GIST.value),
            "failed": sum(1 for i in items if i.status == ItemStatus.FAILED.value),
            "totalReplacements": sum(i.replacements for i in items),
        },
        "items": _redact_report_items([asdict(i) for i in items]),
    }
    if not opts.is_dry_run:
        backup_run_dir.mkdir(parents=True, exist_ok=True)
        (backup_run_dir / "manifest.json").write_text(redact_secrets(json.dumps(report, indent=2)), encoding="utf-8")
    return report


def parse_args(argv: list[str] | None = None) -> MigrationOptions:
    p = argparse.ArgumentParser(description="Safe GitHub user/namespace migrator with backup and rollback.")
    p.add_argument("--from", dest="from_user", default="", help="Previous GitHub username/namespace")
    p.add_argument("--to", dest="to_user", default="", help="New GitHub username/namespace")
    p.add_argument("--roots", default=".", help="Comma-separated root directories to scan")
    p.add_argument("--dry-run", action="store_true", dest="is_dry_run", help="Preview without mutating disk or remote")
    p.add_argument("--apply", action="store_true", dest="is_apply", help="Apply mutations with atomic backup manifest")
    p.add_argument("--include-git-remotes", action="store_true", dest="is_include_git_remotes")
    p.add_argument("--include-sqlite", action="store_true", dest="is_include_sqlite")
    p.add_argument("--include-home-configs", action="store_true", dest="is_include_home_configs")
    p.add_argument("--include-gists", action="store_true", dest="is_include_gists")
    p.add_argument("--include-emails", action="store_true", dest="is_include_emails")
    p.add_argument("--exclude", default="", help="Comma-separated extra directory/path exclusions")
    p.add_argument("--backup-dir", default=".migration-backups", help="Base directory for backup manifests")
    p.add_argument("--rollback", default="", help="Restore state from a manifest.json path")
    p.add_argument("--json", action="store_true", dest="is_json", help="Emit JSON report to stdout")
    ns = p.parse_args(argv)
    action = MigrationAction.ROLLBACK if ns.rollback else MigrationAction.MIGRATE
    roots = [Path(r.strip()) for r in ns.roots.split(",") if r.strip()]
    excludes = [e.strip() for e in ns.exclude.split(",") if e.strip()]
    is_dry = not ns.is_apply or ns.is_dry_run
    return MigrationOptions(
        action=action,
        from_user=ns.from_user.strip(),
        to_user=ns.to_user.strip(),
        roots=roots,
        is_dry_run=is_dry,
        is_include_git_remotes=ns.is_include_git_remotes,
        is_include_sqlite=ns.is_include_sqlite,
        is_include_home_configs=ns.is_include_home_configs,
        is_include_gists=ns.is_include_gists,
        is_include_emails=ns.is_include_emails,
        excludes=excludes,
        backup_base=Path(ns.backup_dir),
        rollback_manifest=Path(ns.rollback) if ns.rollback else None,
        is_json=ns.is_json,
    )


def main(argv: list[str] | None = None) -> int:
    opts = parse_args(argv)
    is_include_local = opts.is_include_sqlite and len(opts.roots) > 1
    report = run_migration(opts, is_include_local_appdata=is_include_local)
    if opts.is_json:
        print(json.dumps(report, indent=2))
    else:
        print(f"action={report['action']} summary={report.get('summary', report.get('restoredCount'))}")
        if report.get("manifestPath"):
            print(f"manifest={report['manifestPath']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
