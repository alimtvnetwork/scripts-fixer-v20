"""Hermetic pytest suite for 03-ai-scripts/86-migrate-github-user-namespace.py."""

from __future__ import annotations

import importlib.util
import io
import json
from pathlib import Path
import sqlite3
import subprocess
import sys

SCRIPT_PATH = Path(__file__).resolve().parent.parent / "86-migrate-github-user-namespace.py"


def _load_mod():
    spec = importlib.util.spec_from_file_location("migrate_github_user", SCRIPT_PATH)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


def test_preserves_email_by_default(tmp_path: Path) -> None:
    mod = _load_mod()
    sample = tmp_path / "readme.md"
    sample.write_text(
        "Repo: https://github.com/alimtvnetwork/demo\n"
        "Email: alimtvnetwork@gmail.com\n"
        "SSH: git@github.com:alimtvnetwork/demo.git\n",
        encoding="utf-8",
    )
    opts = mod.MigrationOptions(
        action=mod.MigrationAction.MIGRATE,
        from_user="alimtvnetwork",
        to_user="karim-california",
        roots=[tmp_path],
        is_dry_run=False,
        backup_base=tmp_path / ".migration-backups",
    )
    mod.run_migration(opts)
    text = sample.read_text(encoding="utf-8")
    assert "https://github.com/karim-california/demo" in text
    assert "git@github.com:karim-california/demo.git" in text
    assert "alimtvnetwork@gmail.com" in text


def test_include_emails_flag_rewrites_email(tmp_path: Path) -> None:
    mod = _load_mod()
    sample = tmp_path / "contact.txt"
    sample.write_text("Owner: alimtvnetwork@gmail.com\n", encoding="utf-8")
    opts = mod.MigrationOptions(
        action=mod.MigrationAction.MIGRATE,
        from_user="alimtvnetwork",
        to_user="karim-california",
        roots=[tmp_path],
        is_dry_run=False,
        is_include_emails=True,
        backup_base=tmp_path / ".migration-backups",
    )
    mod.run_migration(opts)
    assert sample.read_text(encoding="utf-8") == "Owner: karim-california@gmail.com\n"


def test_skips_binary_and_git_objects(tmp_path: Path) -> None:
    mod = _load_mod()
    png = tmp_path / "logo.png"
    png.write_bytes(b"https://github.com/alimtvnetwork/img")
    null_file = tmp_path / "blob.txt"
    null_file.write_bytes(b"abc\x00github.com/alimtvnetwork/blob")
    git_obj = tmp_path / ".git" / "objects" / "ab" / "cd"
    git_obj.parent.mkdir(parents=True)
    git_obj.write_text("github.com/alimtvnetwork/obj", encoding="utf-8")
    opts = mod.MigrationOptions(
        action=mod.MigrationAction.MIGRATE,
        from_user="alimtvnetwork",
        to_user="karim-california",
        roots=[tmp_path],
        is_dry_run=False,
        backup_base=tmp_path / ".migration-backups",
    )
    mod.run_migration(opts)
    assert b"alimtvnetwork" in png.read_bytes()
    assert b"alimtvnetwork" in null_file.read_bytes()
    assert "alimtvnetwork" in git_obj.read_text(encoding="utf-8")


def test_rewrites_go_module_and_imports(tmp_path: Path) -> None:
    mod = _load_mod()
    gomod = tmp_path / "cli" / "go.mod"
    gomod.parent.mkdir(parents=True)
    gomod.write_text("module github.com/alimtvnetwork/gitmap-v28/cli\n", encoding="utf-8")
    go_file = tmp_path / "cli" / "main.go"
    go_file.write_text('import "github.com/alimtvnetwork/gitmap-v28/cli/cmd"\n', encoding="utf-8")
    wf = tmp_path / ".github" / "workflows" / "ci.yml"
    wf.parent.mkdir(parents=True)
    wf.write_text("LDFLAGS: -X github.com/alimtvnetwork/gitmap-v28/cli/constants.Owner=alimtvnetwork\n", encoding="utf-8")
    opts = mod.MigrationOptions(
        action=mod.MigrationAction.MIGRATE,
        from_user="alimtvnetwork",
        to_user="karim-california",
        roots=[tmp_path],
        is_dry_run=False,
        backup_base=tmp_path / ".migration-backups",
    )
    mod.run_migration(opts)
    assert "karim-california" in gomod.read_text(encoding="utf-8")
    assert "karim-california" in go_file.read_text(encoding="utf-8")
    assert "alimtvnetwork" not in wf.read_text(encoding="utf-8")


def test_git_remote_rewriter_preserves_ssh_and_https(tmp_path: Path) -> None:
    mod = _load_mod()
    repo = tmp_path / "demo-repo"
    repo.mkdir()
    subprocess.run(["git", "init", str(repo)], check=True, capture_output=True)
    subprocess.run(["git", "-C", str(repo), "remote", "add", "origin", "git@github.com:alimtvnetwork/demo-repo.git"], check=True)
    subprocess.run(["git", "-C", str(repo), "remote", "add", "https_mirror", "https://github.com/alimtvnetwork/demo-repo.git"], check=True)
    opts = mod.MigrationOptions(
        action=mod.MigrationAction.MIGRATE,
        from_user="alimtvnetwork",
        to_user="karim-california",
        roots=[tmp_path],
        is_dry_run=False,
        is_include_git_remotes=True,
        backup_base=tmp_path / ".migration-backups",
    )
    mod.run_migration(opts)
    out = subprocess.run(["git", "-C", str(repo), "remote", "-v"], check=True, capture_output=True, text=True).stdout
    assert "git@github.com:karim-california/demo-repo.git" in out
    assert "https://github.com/karim-california/demo-repo.git" in out


def test_sqlite_safe_updater_integrity_and_fts_skip(tmp_path: Path) -> None:
    mod = _load_mod()
    db_path = tmp_path / "sample.db"
    conn = sqlite3.connect(str(db_path))
    conn.execute("CREATE TABLE Repos (Id INTEGER PRIMARY KEY, Meta TEXT)")
    conn.execute("INSERT INTO Repos (Meta) VALUES (?)", ("https://github.com/alimtvnetwork/r1 alimtvnetwork@gmail.com",))
    conn.execute("CREATE VIRTUAL TABLE ReposFts USING fts5(Body)")
    conn.execute("INSERT INTO ReposFts (Body) VALUES (?)", ("https://github.com/alimtvnetwork/fts",))
    conn.commit()
    conn.close()
    opts = mod.MigrationOptions(
        action=mod.MigrationAction.MIGRATE,
        from_user="alimtvnetwork",
        to_user="karim-california",
        roots=[tmp_path],
        is_dry_run=False,
        is_include_sqlite=True,
        backup_base=tmp_path / ".migration-backups",
    )
    report = mod.run_migration(opts)
    assert report["summary"]["sqliteDbs"] == 1
    conn = sqlite3.connect(str(db_path))
    meta = conn.execute("SELECT Meta FROM Repos").fetchone()[0]
    fts_body = conn.execute("SELECT Body FROM ReposFts").fetchone()[0]
    chk = conn.execute("PRAGMA integrity_check").fetchone()[0]
    conn.close()
    assert "https://github.com/karim-california/r1" in meta
    assert "alimtvnetwork@gmail.com" in meta
    assert "alimtvnetwork" in fts_body
    assert chk == "ok"


class _FakeHTTPResp(io.BytesIO):
    def __init__(self, payload: bytes, headers: dict[str, str] | None = None) -> None:
        super().__init__(payload)
        self.headers = headers or {}

    def __enter__(self) -> _FakeHTTPResp:
        return self

    def __exit__(self, *args: object) -> bool:
        return False


def test_gist_updater_patches_matching_content_mocked(tmp_path: Path) -> None:
    mod = _load_mod()
    calls: list[tuple[str, str, bytes | None]] = []
    secret_tok = "gho_super_secret_token_value_123"

    def fake_urlopen(req, timeout=20):
        calls.append((req.method, req.full_url, req.data))
        if req.method == "GET" and req.full_url.endswith("per_page=100"):
            return _FakeHTTPResp(json.dumps([{"id": "gist123"}]).encode("utf-8"))
        if req.method == "GET" and req.full_url.endswith("/gists/gist123"):
            body = {
                "id": "gist123",
                "description": "Mirror github.com/alimtvnetwork/prompt",
                "files": {"prompt.md": {"content": "https://github.com/alimtvnetwork/p alimtvnetwork@gmail.com"}},
            }
            return _FakeHTTPResp(json.dumps(body).encode("utf-8"))
        return _FakeHTTPResp(b"{}")

    opts = mod.MigrationOptions(
        action=mod.MigrationAction.MIGRATE,
        from_user="alimtvnetwork",
        to_user="karim-california",
        roots=[],
        is_dry_run=False,
        is_include_gists=True,
        backup_base=tmp_path / ".migration-backups",
    )
    gu = mod.GitHubGistUpdater(opts, tmp_path / "run", urlopen_fn=fake_urlopen, token=secret_tok, known_ids=[])
    recs = gu.run()
    assert len(recs) == 1 and recs[0].status == mod.ItemStatus.UPDATED.value
    patch_calls = [c for c in calls if c[0] == "PATCH"]
    assert len(patch_calls) == 1
    patch_payload = json.loads(patch_calls[0][2].decode("utf-8"))
    assert "karim-california" in patch_payload["description"]
    assert "alimtvnetwork@gmail.com" in patch_payload["files"]["prompt.md"]["content"]
    snap_text = (tmp_path / "run" / "gists" / "gist123.json").read_text(encoding="utf-8")
    assert secret_tok not in snap_text


def test_rollback_restores_files_remotes_and_db(tmp_path: Path) -> None:
    mod = _load_mod()
    repo = tmp_path / "r"
    repo.mkdir()
    subprocess.run(["git", "init", str(repo)], check=True, capture_output=True)
    subprocess.run(["git", "-C", str(repo), "remote", "add", "origin", "git@github.com:alimtvnetwork/r.git"], check=True)
    txt = repo / "doc.md"
    txt.write_text("https://github.com/alimtvnetwork/r\n", encoding="utf-8")
    db_path = repo / "meta.db"
    conn = sqlite3.connect(str(db_path))
    conn.execute("CREATE TABLE T (Id INTEGER PRIMARY KEY, V TEXT)")
    conn.execute("INSERT INTO T (V) VALUES (?)", ("https://github.com/alimtvnetwork/db",))
    conn.commit()
    conn.close()
    opts = mod.MigrationOptions(
        action=mod.MigrationAction.MIGRATE,
        from_user="alimtvnetwork",
        to_user="karim-california",
        roots=[repo],
        is_dry_run=False,
        is_include_git_remotes=True,
        is_include_sqlite=True,
        backup_base=tmp_path / ".migration-backups",
    )
    report = mod.run_migration(opts)
    manifest_path = Path(report["manifestPath"])
    assert "karim-california" in txt.read_text(encoding="utf-8")
    rb = mod.run_rollback(manifest_path)
    assert rb["failedCount"] == 0 and rb["restoredCount"] == 3
    assert "alimtvnetwork" in txt.read_text(encoding="utf-8")
    remote_out = subprocess.run(["git", "-C", str(repo), "remote", "get-url", "origin"], check=True, capture_output=True, text=True).stdout.strip()
    assert remote_out == "git@github.com:alimtvnetwork/r.git"
    conn = sqlite3.connect(str(db_path))
    restored_v = conn.execute("SELECT V FROM T").fetchone()[0]
    conn.close()
    assert restored_v == "https://github.com/alimtvnetwork/db"
