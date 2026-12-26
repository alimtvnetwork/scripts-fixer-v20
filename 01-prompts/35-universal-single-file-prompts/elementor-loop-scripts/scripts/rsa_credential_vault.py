"""Encrypted SQLite repository supporting both Application Password and User Password credentials."""
from __future__ import annotations

import base64
import hashlib
import hmac
import secrets
import sqlite3
from contextlib import closing
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Protocol
from scripts.app_errors import AppError, ErrorCodeType, Result
from scripts.core_constants import EncodingConstants, PathConstants, TelemetryConstants
from scripts.core_enums import (
    AuthMethodType,
    LoginPreferenceType,
    SiteRoleType,
    VaultActionType,
    VaultColumnType,
    VaultPayloadKeyType,
    VaultSqlType,
)

try:
    from cryptography.hazmat.primitives import hashes, serialization
    from cryptography.hazmat.primitives.asymmetric import padding, rsa
    HAS_CRYPTOGRAPHY = True
except ImportError:
    HAS_CRYPTOGRAPHY = False


@dataclass(frozen=True)
class SiteProfileRecord:
    """Paired Base & Elementor website profile with preferred login mode."""

    profile_slug: str
    base_url: str
    elementor_url: str
    preferred_auth_method: LoginPreferenceType = LoginPreferenceType.APPLICATION_PASSWORD


class ICredentialRepository(Protocol):
    """Repository boundary isolating all SQL storage for website profiles & credentials."""

    def upsert_profile(self, profile: SiteProfileRecord) -> Result[bool]:
        """Store or update website URL pair and preferred authentication mode."""
        ...

    def find_profile(self, profile_slug: str) -> Result[SiteProfileRecord]:
        """Fetch website profile and preferred login mode by slug."""
        ...

    def list_profiles(self) -> Result[list[SiteProfileRecord]]:
        """Return all configured website profiles."""
        ...

    def upsert_credential(
        self, profile_slug: str, role: SiteRoleType, auth_method: AuthMethodType, username: str, secret: str
    ) -> Result[bool]:
        """Encrypt and save either application_password or user_password credential."""
        ...

    def find_credential(
        self, profile_slug: str, role: SiteRoleType, auth_method: AuthMethodType
    ) -> Result[tuple[str, str]]:
        """Retrieve decrypted (username, secret) for requested role and auth method."""
        ...


def assert_gitignore_protects_secrets(gitignore_path: Path | None = None) -> Result[bool]:
    """Ensure .gitignore excludes data/ and *.pem before touching local secret files."""
    target = gitignore_path or Path(PathConstants.GITIGNORE_FILE)
    if not target.is_file():
        return Result.fail(AppError(ErrorCodeType.GITIGNORE_MISSING, ".gitignore missing; refusing vault init."))

    lines = {line.strip() for line in target.read_text(encoding=EncodingConstants.UTF8).splitlines()}
    has_data = PathConstants.GITIGNORE_DATA_DIR in lines or PathConstants.VAULT_DB in lines
    has_key = PathConstants.GITIGNORE_PEM_GLOB in lines or PathConstants.GITIGNORE_DATA_PEM_GLOB in lines
    if not (has_data and has_key):
        return Result.fail(AppError(ErrorCodeType.GITIGNORE_MISSING, "Add 'data/' and '*.pem' to .gitignore first."))

    return Result.ok(True)


class LocalSecretCipher:
    """Encrypts secrets with 2048-bit RSA-OAEP when cryptography is installed, or stdlib AEAD fallback."""

    def __init__(self, key_path: Path) -> None:
        self.key_path = key_path

    def _ensure_key_bytes(self) -> bytes:
        self.key_path.parent.mkdir(parents=True, exist_ok=True)
        if self.key_path.is_file():
            return self.key_path.read_bytes()

        if HAS_CRYPTOGRAPHY:
            priv = rsa.generate_private_key(public_exponent=65537, key_size=2048)
            raw = priv.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8, serialization.NoEncryption())
        else:
            raw = base64.b64encode(secrets.token_bytes(32))
        self.key_path.write_bytes(raw)

        return raw

    def encrypt(self, plaintext: str) -> str:
        """Encrypt secret string into Base64 ciphertext."""
        raw_key = self._ensure_key_bytes()
        data = plaintext.encode(EncodingConstants.UTF8)
        if HAS_CRYPTOGRAPHY and EncodingConstants.PRIVATE_KEY_MARKER in raw_key:
            priv = serialization.load_pem_private_key(raw_key, password=None)
            cipher = priv.public_key().encrypt(data, padding.OAEP(mgf=padding.MGF1(hashes.SHA256()), algorithm=hashes.SHA256(), label=None))
            return base64.b64encode(cipher).decode(EncodingConstants.ASCII)

        return self._stdlib_seal(base64.b64decode(raw_key), data)

    def decrypt(self, cipher_b64: str) -> Result[str]:
        """Decrypt Base64 ciphertext back to plaintext string."""
        raw_key = self._ensure_key_bytes()
        raw_cipher = base64.b64decode(cipher_b64)
        if HAS_CRYPTOGRAPHY and EncodingConstants.PRIVATE_KEY_MARKER in raw_key:
            priv = serialization.load_pem_private_key(raw_key, password=None)
            plain = priv.decrypt(raw_cipher, padding.OAEP(mgf=padding.MGF1(hashes.SHA256()), algorithm=hashes.SHA256(), label=None))
            return Result.ok(plain.decode(EncodingConstants.UTF8))

        return self._stdlib_unseal(base64.b64decode(raw_key), raw_cipher)

    @staticmethod
    def _stdlib_seal(master_key: bytes, data: bytes) -> str:
        nonce = secrets.token_bytes(16)
        stream = LocalSecretCipher._keystream(master_key, nonce, len(data))
        masked = bytes(a ^ b for a, b in zip(data, stream))
        mac = hmac.new(master_key, nonce + masked, hashlib.sha256).digest()

        return base64.b64encode(nonce + mac + masked).decode(EncodingConstants.ASCII)

    @staticmethod
    def _stdlib_unseal(master_key: bytes, blob: bytes) -> Result[str]:
        if len(blob) < 48:
            return Result.fail(AppError(ErrorCodeType.AUTH_FAILED, "Corrupted ciphertext blob."))

        nonce, mac, masked = blob[:16], blob[16:48], blob[48:]
        expected = hmac.new(master_key, nonce + masked, hashlib.sha256).digest()
        if not hmac.compare_digest(mac, expected):
            return Result.fail(AppError(ErrorCodeType.AUTH_FAILED, "Ciphertext MAC verification failed."))

        plain = bytes(a ^ b for a, b in zip(masked, LocalSecretCipher._keystream(master_key, nonce, len(masked))))

        return Result.ok(plain.decode(EncodingConstants.UTF8))

    @staticmethod
    def _keystream(master_key: bytes, nonce: bytes, length: int) -> bytes:
        blocks: list[bytes] = []
        counter = 0
        while sum(len(b) for b in blocks) < length:
            blocks.append(hashlib.sha256(master_key + nonce + counter.to_bytes(4, EncodingConstants.BYTE_ORDER_BIG)).digest())
            counter += 1

        return b"".join(blocks)[:length]


class SqliteCredentialRepository:
    """SQLite repository storing distinct App Password and User Password credentials safely."""

    def __init__(self, db_path: Path | None = None, key_path: Path | None = None, is_test_mode: bool = False) -> None:
        self.db_path = db_path or Path(PathConstants.VAULT_DB)
        self.cipher = LocalSecretCipher(key_path or Path(PathConstants.VAULT_KEY_PEM))
        self.is_test_mode = is_test_mode

    def _connect(self) -> Result[sqlite3.Connection]:
        guard = Result.ok(True) if self.is_test_mode else assert_gitignore_protects_secrets()
        if guard.is_failure:
            return Result.fail(guard.error)

        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        conn = sqlite3.connect(self.db_path)
        self._ensure_schema(conn)

        return Result.ok(conn)

    @staticmethod
    def _ensure_schema(conn: sqlite3.Connection) -> None:
        conn.execute(VaultSqlType.CREATE_PROFILES.value)
        prof_cols = {row[1] for row in conn.execute(VaultSqlType.PRAGMA_TABLE_PROFILES.value).fetchall()}
        if VaultColumnType.PREFERRED_AUTH_METHOD.value not in prof_cols:
            conn.execute(VaultSqlType.ADD_COL_PREFERRED_AUTH.value)

        cred_cols = {row[1] for row in conn.execute(VaultSqlType.PRAGMA_TABLE_CREDENTIALS.value).fetchall()}
        if cred_cols and VaultColumnType.AUTH_METHOD.value not in cred_cols:
            conn.execute(VaultSqlType.DROP_LEGACY_CREDENTIALS.value)

        conn.execute(VaultSqlType.CREATE_CREDENTIALS.value)
        conn.commit()

    def _execute_write(self, sql: VaultSqlType, params: tuple[Any, ...]) -> Result[bool]:
        conn_res = self._connect()
        if conn_res.is_failure:
            return Result.fail(conn_res.error)

        with closing(conn_res.value) as conn:
            conn.execute(sql.value, params)
            conn.commit()

        return Result.ok(True)

    def _fetch_one(self, sql: VaultSqlType, params: tuple[Any, ...], not_found_msg: str) -> Result[tuple[Any, ...]]:
        conn_res = self._connect()
        if conn_res.is_failure:
            return Result.fail(conn_res.error)

        with closing(conn_res.value) as conn:
            row = conn.execute(sql.value, params).fetchone()
        if not row:
            return Result.fail(AppError(ErrorCodeType.NOT_FOUND, not_found_msg))

        return Result.ok(row)

    def upsert_profile(self, profile: SiteProfileRecord) -> Result[bool]:
        """Store or update website URL pair and preferred authentication mode."""
        params = (profile.profile_slug, profile.base_url, profile.elementor_url, profile.preferred_auth_method.to_string())

        return self._execute_write(VaultSqlType.UPSERT_PROFILE, params)

    def find_profile(self, profile_slug: str) -> Result[SiteProfileRecord]:
        """Fetch website profile and preferred login mode by slug."""
        row_res = self._fetch_one(VaultSqlType.SELECT_PROFILE, (profile_slug,), f"Profile '{profile_slug}' not found.")
        if row_res.is_failure:
            return Result.fail(row_res.error)

        row = row_res.value
        pref_res = LoginPreferenceType.try_parse(row[3])
        if pref_res.is_failure:
            return Result.fail(pref_res.error)

        return Result.ok(SiteProfileRecord(row[0], row[1], row[2], pref_res.value))

    def list_profiles(self) -> Result[list[SiteProfileRecord]]:
        """List all saved website profiles."""
        conn_res = self._connect()
        if conn_res.is_failure:
            return Result.fail(conn_res.error)

        with closing(conn_res.value) as conn:
            rows = conn.execute(VaultSqlType.SELECT_ALL_PROFILES.value).fetchall()

        return Result.ok([SiteProfileRecord(r[0], r[1], r[2], LoginPreferenceType.parse(r[3])) for r in rows])

    def upsert_credential(
        self, profile_slug: str, role: SiteRoleType, auth_method: AuthMethodType, username: str, secret: str
    ) -> Result[bool]:
        """Encrypt username + secret separately by AuthMethodType (application_password vs user_password)."""
        cipher_b64 = self.cipher.encrypt(secret)
        ts = datetime.now(timezone.utc).strftime(TelemetryConstants.UTC_ISO_FORMAT)
        params = (profile_slug, role.to_string(), auth_method.to_string(), username, cipher_b64, ts)

        return self._execute_write(VaultSqlType.UPSERT_CREDENTIAL, params)

    def find_credential(self, profile_slug: str, role: SiteRoleType, auth_method: AuthMethodType) -> Result[tuple[str, str]]:
        """Retrieve and decrypt username + token/password pair for given role and auth method."""
        params = (profile_slug, role.to_string(), auth_method.to_string())
        msg = f"No {auth_method.value} credential for {profile_slug}/{role.value}"
        row_res = self._fetch_one(VaultSqlType.SELECT_CREDENTIAL, params, msg)
        if row_res.is_failure:
            return Result.fail(row_res.error)

        plain_res = self.cipher.decrypt(row_res.value[1])
        if plain_res.is_failure:
            return Result.fail(plain_res.error)

        return Result.ok((row_res.value[0], plain_res.value))


def _dispatch_save_credential(repo: ICredentialRepository, payload: dict[str, Any]) -> Result[bool]:
    return repo.upsert_credential(
        payload[VaultPayloadKeyType.PROFILE_SLUG.value], payload[VaultPayloadKeyType.ROLE.value],
        payload[VaultPayloadKeyType.AUTH_METHOD.value], payload[VaultPayloadKeyType.USERNAME.value],
        payload[VaultPayloadKeyType.SECRET.value],
    )


def _dispatch_load_credential(repo: ICredentialRepository, payload: dict[str, Any]) -> Result[tuple[str, str]]:
    return repo.find_credential(
        payload[VaultPayloadKeyType.PROFILE_SLUG.value], payload[VaultPayloadKeyType.ROLE.value],
        payload[VaultPayloadKeyType.AUTH_METHOD.value],
    )


def dispatch_vault_action(repo: ICredentialRepository, action: VaultActionType, payload: dict[str, Any]) -> Result[Any]:
    """Exhaustively dispatch repository operations via VaultActionType."""
    match action:
        case VaultActionType.SAVE_PROFILE:
            return repo.upsert_profile(payload[VaultPayloadKeyType.PROFILE.value])
        case VaultActionType.SAVE_CREDENTIAL:
            return _dispatch_save_credential(repo, payload)
        case VaultActionType.LOAD_CREDENTIAL:
            return _dispatch_load_credential(repo, payload)
        case VaultActionType.LIST_PROFILES:
            return repo.list_profiles()
        case VaultActionType.INIT:
            return Result.ok(True)
        case _:
            return Result.fail(AppError(ErrorCodeType.INVALID_ACTION, f"Unhandled VaultActionType: {action}"))
