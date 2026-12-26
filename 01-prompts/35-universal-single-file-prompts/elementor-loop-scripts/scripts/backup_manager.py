"""Triple-tier backups, AST validation, <slug>-old clone, and Result-based rollback."""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from scripts.app_errors import AppError, ErrorCodeType, Result
from scripts.core_constants import EncodingConstants, PathConstants, TelemetryConstants, WpApiConstants
from scripts.core_enums import (
    CsvRowKeyType,
    ElementorKeyType,
    PostKindType,
    PostStatusType,
    SnapshotStageType,
    WpFieldType,
)
from scripts.wp_client import ReadOnlySiteClient


def _is_valid_node(node: Any) -> bool:
    return isinstance(node, dict) and ElementorKeyType.EL_TYPE.value in node and ElementorKeyType.ID.value in node


def validate_elementor_ast(ast_json_str: str) -> Result[list[dict[str, Any]]]:
    """Validate _elementor_data JSON array and required node keys."""
    try:
        parsed = json.loads(ast_json_str)
    except json.JSONDecodeError as err:
        return Result.fail(AppError(ErrorCodeType.AST_INVALID, f"Invalid AST JSON: {err}"))

    if not isinstance(parsed, list):
        return Result.fail(AppError(ErrorCodeType.AST_INVALID, "_elementor_data must be a JSON list."))

    if any(not _is_valid_node(n) for n in parsed):
        return Result.fail(AppError(ErrorCodeType.AST_INVALID, "Elementor node missing 'id' or 'elType'."))

    return Result.ok(parsed)


def save_fs_snapshot(
    site_slug: str, page_slug: str, page_payload: dict[str, Any], stage: SnapshotStageType, raw_html: str = ""
) -> Result[Path]:
    """Persist before/ or after/ REST + Elementor AST snapshots locally."""
    page_id = page_payload[WpFieldType.ID.value]
    snap_dir = Path(PathConstants.BACKUPS_DIR) / site_slug / f"{page_slug}-{page_id}" / stage.value
    snap_dir.mkdir(parents=True, exist_ok=True)
    (snap_dir / PathConstants.SNAPSHOT_POST_JSON).write_text(json.dumps(page_payload, indent=2), encoding=EncodingConstants.UTF8)
    raw_ast = page_payload.get(WpFieldType.META.value, {}).get(WpApiConstants.ELEMENTOR_DATA_KEY, WpApiConstants.EMPTY_AST_JSON)
    (snap_dir / PathConstants.SNAPSHOT_AST_JSON).write_text(raw_ast, encoding=EncodingConstants.UTF8)
    if raw_html:
        (snap_dir / PathConstants.SNAPSHOT_RAW_HTML).write_text(raw_html, encoding=EncodingConstants.UTF8)

    return Result.ok(snap_dir)


def refresh_old_clone(client: ReadOnlySiteClient, post_kind: PostKindType, page_id: int) -> Result[dict[str, Any]]:
    """Refresh immutable <slug>-old draft clone on our Elementor website."""
    collection = f"{WpApiConstants.NAMESPACE}/{post_kind.value}"
    orig_res = client.get_json(f"{collection}/{page_id}", params={WpFieldType.CONTEXT.value: WpFieldType.CONTEXT_EDIT.value})
    if orig_res.is_failure:
        return Result.fail(orig_res.error)

    orig = orig_res.value
    old_slug = f"{orig[WpFieldType.SLUG.value]}{WpApiConstants.OLD_SLUG_SUFFIX}"
    _purge_existing_clones(client, collection, old_slug)

    return client.post_json(collection, _build_clone_payload(orig, old_slug))


def _purge_existing_clones(client: ReadOnlySiteClient, collection: str, old_slug: str) -> None:
    query = {WpFieldType.SLUG.value: old_slug, WpFieldType.STATUS.value: PostStatusType.ANY.value}
    existing_res = client.get_json(collection, params=query)
    if existing_res.is_failure:
        return

    for item in existing_res.value:
        force_q = f"{WpFieldType.FORCE.value}={WpFieldType.FORCE_TRUE.value}"
        client.delete_resource(f"{collection}/{item[WpFieldType.ID.value]}?{force_q}")


def _build_clone_payload(orig: dict[str, Any], old_slug: str) -> dict[str, Any]:
    raw_ast = orig.get(WpFieldType.META.value, {}).get(WpApiConstants.ELEMENTOR_DATA_KEY, WpApiConstants.EMPTY_AST_JSON)

    return {
        WpFieldType.TITLE.value: f"{orig[WpFieldType.TITLE.value][WpFieldType.RAW.value]}{WpApiConstants.BACKUP_TITLE_OLD_SUFFIX}",
        WpFieldType.SLUG.value: old_slug,
        WpFieldType.STATUS.value: PostStatusType.DRAFT.value,
        WpFieldType.CONTENT.value: orig[WpFieldType.CONTENT.value][WpFieldType.RAW.value],
        WpFieldType.TEMPLATE.value: orig.get(WpFieldType.TEMPLATE.value, ""),
        WpFieldType.META.value: {WpApiConstants.ELEMENTOR_DATA_KEY: raw_ast},
    }


def _build_draft_payload(orig: dict[str, Any], stamp: str) -> dict[str, Any]:
    raw_title = orig[WpFieldType.TITLE.value][WpFieldType.RAW.value]
    raw_ast = orig.get(WpFieldType.META.value, {}).get(WpApiConstants.ELEMENTOR_DATA_KEY, WpApiConstants.EMPTY_AST_JSON)

    return {
        WpFieldType.TITLE.value: f"{raw_title} - Backup [{stamp}]",
        WpFieldType.STATUS.value: PostStatusType.DRAFT.value,
        WpFieldType.CONTENT.value: orig[WpFieldType.CONTENT.value][WpFieldType.RAW.value],
        WpFieldType.META.value: {WpApiConstants.ELEMENTOR_DATA_KEY: raw_ast},
    }


def create_timestamped_draft(client: ReadOnlySiteClient, post_kind: PostKindType, orig: dict[str, Any]) -> Result[dict[str, Any]]:
    """Create a secondary timestamped draft backup and record in backups.json."""
    stamp = datetime.now(timezone.utc).strftime(TelemetryConstants.BACKUP_STAMP_FORMAT)
    res = client.post_json(f"{WpApiConstants.NAMESPACE}/{post_kind.value}", _build_draft_payload(orig, stamp))
    if res.is_failure:
        return Result.fail(res.error)

    _record_backup_entry({
        WpFieldType.ID.value: res.value[WpFieldType.ID.value],
        WpFieldType.TITLE.value: res.value[WpFieldType.TITLE.value][WpFieldType.RAW.value],
        CsvRowKeyType.TIMESTAMP.value: stamp,
    })

    return res


def _record_backup_entry(entry: dict[str, Any]) -> None:
    ledger = Path(PathConstants.BACKUPS_LEDGER)
    records = json.loads(ledger.read_text(encoding=EncodingConstants.UTF8)) if ledger.is_file() else []
    records.append(entry)
    ledger.write_text(json.dumps(records, indent=2), encoding=EncodingConstants.UTF8)


def ensure_working_page_published(client: ReadOnlySiteClient, post_kind: PostKindType, page_id: int) -> Result[bool]:
    """Assert canonical working page on our Elementor website stays published."""
    url = f"{WpApiConstants.NAMESPACE}/{post_kind.value}/{page_id}"
    cur_res = client.get_json(url, params={WpFieldType.CONTEXT.value: WpFieldType.CONTEXT_EDIT.value})
    if cur_res.is_failure:
        return Result.fail(cur_res.error)

    if cur_res.value.get(WpFieldType.STATUS.value) != PostStatusType.PUBLISH.value:
        return client.post_json(url, {WpFieldType.STATUS.value: PostStatusType.PUBLISH.value})

    return Result.ok(True)


def revert_from_snapshot(client: ReadOnlySiteClient, post_kind: PostKindType, snap_dir: Path, page_id: int) -> Result[bool]:
    """Restore canonical page content and _elementor_data cleanly from before/ snapshot."""
    post_data = json.loads((snap_dir / PathConstants.SNAPSHOT_POST_JSON).read_text(encoding=EncodingConstants.UTF8))
    ast_raw = (snap_dir / PathConstants.SNAPSHOT_AST_JSON).read_text(encoding=EncodingConstants.UTF8)
    val_res = validate_elementor_ast(ast_raw)
    if val_res.is_failure:
        return Result.fail(val_res.error)

    payload = {
        WpFieldType.CONTENT.value: post_data[WpFieldType.CONTENT.value][WpFieldType.RAW.value],
        WpFieldType.META.value: {WpApiConstants.ELEMENTOR_DATA_KEY: ast_raw},
    }
    upd_res = client.post_json(f"{WpApiConstants.NAMESPACE}/{post_kind.value}/{page_id}", payload)

    return ensure_working_page_published(client, post_kind, page_id) if upd_res.is_success else Result.fail(upd_res.error)
