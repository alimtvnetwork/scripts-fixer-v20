"""Mtime-cached JSON string catalogs with placeholder-safe formatting for AI scripts."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, Optional, Tuple

_DEFAULT_CATALOGS_DIR = Path(__file__).resolve().parent / "catalogs"
_CATALOG_CACHE: Dict[Path, Tuple[int, Dict[str, Any]]] = {}


class _SafeFormatDict(dict):  # type: ignore[type-arg]
    """Format dict preserving unresolved `{placeholder}` markers defensively."""

    def __missing__(self, key: str) -> str:
        return "{" + key + "}"


def clear_catalog_cache() -> None:
    """Reset in-memory catalog cache (used in deterministic unit tests)."""
    _CATALOG_CACHE.clear()


def load_catalog(filename: str, catalogs_dir: Optional[Path] = None) -> Dict[str, Any]:
    """Load JSON catalog object with st_mtime_ns cache invalidation."""
    base = (catalogs_dir or _DEFAULT_CATALOGS_DIR).resolve()
    target = base / filename
    if not target.is_file():
        return {}
    mtime_ns = target.stat().st_mtime_ns
    cached = _CATALOG_CACHE.get(target)
    if cached is not None and cached[0] == mtime_ns:
        return cached[1]
    parsed = json.loads(target.read_text(encoding="utf-8"))
    if not isinstance(parsed, dict):
        return {}
    _CATALOG_CACHE[target] = (mtime_ns, parsed)
    return parsed


def _lookup_dotted(data: Dict[str, Any], dotted_key: str) -> str:
    node: Any = data
    for part in dotted_key.split("."):
        if not isinstance(node, dict) or part not in node:
            return dotted_key
        node = node[part]
    return str(node) if isinstance(node, (str, int, float)) else dotted_key


def format_catalog_entry(filename: str, dotted_key: str, params: Optional[Dict[str, Any]] = None, catalogs_dir: Optional[Path] = None) -> str:
    """Resolve dotted catalog key and substitute known params without raising KeyError."""
    tmpl = _lookup_dotted(load_catalog(filename, catalogs_dir=catalogs_dir), dotted_key)
    if not params:
        return tmpl
    return tmpl.format_map(_SafeFormatDict(params))


def resolve_ui_text(dotted_key: str, params: Optional[Dict[str, Any]] = None, catalogs_dir: Optional[Path] = None) -> str:
    """Resolve UI catalog string by dotted key."""
    return format_catalog_entry("ui_strings.json", dotted_key, params=params, catalogs_dir=catalogs_dir)


def resolve_error_text(dotted_key: str, params: Optional[Dict[str, Any]] = None, catalogs_dir: Optional[Path] = None) -> str:
    """Resolve error catalog string by dotted key."""
    return format_catalog_entry("error_messages.json", dotted_key, params=params, catalogs_dir=catalogs_dir)


def resolve_help_text(dotted_key: str, params: Optional[Dict[str, Any]] = None, catalogs_dir: Optional[Path] = None) -> str:
    """Resolve help catalog string by dotted key."""
    return format_catalog_entry("help_catalog.json", dotted_key, params=params, catalogs_dir=catalogs_dir)
