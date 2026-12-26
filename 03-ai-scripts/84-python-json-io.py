"""Shared encoding constants, protected filenames, and JSON/text file helpers for AI scripts."""
from __future__ import annotations

import importlib
import json
from pathlib import Path
from typing import Any, Callable

_core = importlib.import_module("80-python-error-and-json-core")
AppError = _core.AppError
AppErrorCodeType = _core.AppErrorCodeType
Result = _core.Result


class EncodingConstants:
    """Standard character encoding format constants."""

    UTF8 = "utf-8"
    ASCII = "ascii"
    UTF16 = "utf-16"


class ProtectedNameConstants:
    """Files strictly protected from deletion or modification."""

    GITKEEP = ".gitkeep"
    CONFIG_JSON = "config.json"
    SETTINGS_JSON = "settings.json"
    ENV_FILE = ".env"


def unwrap_data_envelope(raw: dict[str, Any]) -> dict[str, Any]:
    """Unwrap GitMap data.attributes envelope cleanly when present."""
    data_obj = raw.get("data")
    if isinstance(data_obj, dict) and isinstance(data_obj.get("attributes"), dict):
        return dict(data_obj["attributes"])
    return raw


def load_json_dict(path_like: Path | str, operation: str = "load_json", is_missing_allowed: bool = False) -> Any:
    """Read JSON object strictly without swallowing malformed JSON or I/O stack traces."""
    target = Path(path_like).resolve()
    if not target.is_file():
        return Result.ok({}) if is_missing_allowed else Result.fail(AppError(AppErrorCodeType.CONFIG_ERROR.value, f"Missing JSON file: {target}", operation))
    try:
        parsed = json.loads(target.read_text(encoding=EncodingConstants.UTF8))
    except (OSError, UnicodeDecodeError, ValueError, TypeError) as exc:
        return Result.fail(AppError.from_exception(AppErrorCodeType.CONFIG_ERROR.value, exc, operation, f"Invalid JSON in {target}: {exc}"))
    if not isinstance(parsed, dict):
        return Result.fail(AppError(AppErrorCodeType.CONFIG_ERROR.value, f"Expected JSON object in {target}", operation))
    return Result.ok(parsed)


def write_text_file(path_like: Path | str, text: str, operation: str = "write_text") -> Any:
    """Write UTF-8 UNIX LF text file creating parent directories cleanly."""
    target = Path(path_like)
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text.replace("\r\n", "\n"), encoding=EncodingConstants.UTF8)
        return Result.ok(target)
    except OSError as exc:
        return Result.fail(AppError.from_exception(AppErrorCodeType.IO_ERROR.value, exc, operation, f"Failed writing {target}: {exc}"))


def write_json_file(path_like: Path | str, payload: Any, operation: str = "write_json", is_ensure_ascii: bool = False) -> Any:
    """Serialize payload as indented UTF-8 JSON with full stack trace on failure."""
    try:
        rendered = json.dumps(payload, indent=2, ensure_ascii=is_ensure_ascii) + "\n"
    except (TypeError, ValueError) as exc:
        return Result.fail(AppError.from_exception(AppErrorCodeType.IO_ERROR.value, exc, operation, f"Failed encoding JSON for {path_like}: {exc}"))
    return write_text_file(path_like, rendered, operation=operation)


def flatten_json_scalars(
    node: dict[str, Any], prefix: str, out: dict[str, str], is_short_key_stored: bool = False, on_scalar: Callable[[str, str, dict[str, str]], None] | None = None
) -> None:
    """Recursively flatten nested JSON dicts while preserving list boundaries."""
    for raw_key, raw_val in node.items():
        dotted = f"{prefix}.{raw_key}" if prefix else str(raw_key)
        if isinstance(raw_val, dict):
            flatten_json_scalars(raw_val, dotted, out, is_short_key_stored, on_scalar)
            continue
        if isinstance(raw_val, bool) or raw_val is None or isinstance(raw_val, list):
            continue
        _record_flat_scalar(dotted, str(raw_key), str(raw_val).strip(), out, is_short_key_stored, on_scalar)


def _record_flat_scalar(dotted: str, short_key: str, text: str, out: dict[str, str], is_short_key_stored: bool, on_scalar: Callable[[str, str, dict[str, str]], None] | None) -> None:
    if on_scalar is not None:
        on_scalar(dotted, text, out)
    else:
        out[dotted] = text
    if is_short_key_stored:
        out.setdefault(short_key, text)
