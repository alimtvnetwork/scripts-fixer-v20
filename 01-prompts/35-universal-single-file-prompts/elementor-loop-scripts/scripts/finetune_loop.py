"""Iteration loop coordinator prioritizing Desktop Header Menu & Home Page first."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any
from scripts.app_errors import AppError, ErrorCodeType, Result
from scripts.backup_manager import ensure_working_page_published, refresh_old_clone, save_fs_snapshot
from scripts.core_constants import DiffConstants, PathConstants, WpApiConstants
from scripts.core_enums import (
    EnvPrefixType,
    PipelineKeyType,
    PostKindType,
    PostStatusType,
    SiteRoleType,
    SnapshotStageType,
    ViewportCategoryType,
    ViewportKeyType,
    WpFieldType,
)
from scripts.pipeline_engine import FileSystemCache, PipelineWrapper
from scripts.rsa_credential_vault import SqliteCredentialRepository
from scripts.telemetry_emitter import TelemetryEmitter
from scripts.transform_protocol import TransformContext
from scripts.wp_client import (
    ReadOnlySiteClient,
    build_client_from_vault,
    load_site_config_from_env,
    verify_admin_access,
)


def load_viewports(screens_path: Path | None = None) -> Result[list[dict[str, Any]]]:
    """Load viewport matrix sorted by Desktop -> Tablet -> Mobile priority."""
    target = screens_path or Path(PathConstants.SCREENS_FILE)
    cache_res = FileSystemCache().get_json(target)
    if cache_res.is_failure:
        return Result.fail(cache_res.error)

    priority = {
        ViewportCategoryType.DESKTOP.value: 0,
        ViewportCategoryType.TABLET.value: 1,
        ViewportCategoryType.MOBILE.value: 2,
    }
    raw = cache_res.value.get(ViewportKeyType.VIEWPORTS.value, [])

    return Result.ok(sorted(raw, key=lambda vp: priority.get(vp.get(ViewportKeyType.CATEGORY.value, ViewportCategoryType.MOBILE.value), 3)))


def resolve_homepage_id(client: ReadOnlySiteClient) -> Result[int]:
    """Resolve WordPress front page ID on our Elementor website cleanly."""
    pages_endpoint = f"{WpApiConstants.NAMESPACE}/{PostKindType.PAGES.value}"
    home_res = client.get_json(pages_endpoint, params={
        WpFieldType.SLUG.value: PathConstants.DEFAULT_HOME_SLUG,
        WpFieldType.STATUS.value: PostStatusType.PUBLISH.value,
    })
    if home_res.is_success and home_res.value:
        return Result.ok(int(home_res.value[0][WpFieldType.ID.value]))

    fallback_res = client.get_json(pages_endpoint, params={WpFieldType.STATUS.value: PostStatusType.PUBLISH.value, WpFieldType.PER_PAGE.value: 1})
    if fallback_res.is_failure or not fallback_res.value:
        return Result.fail(AppError(ErrorCodeType.NOT_FOUND, "Could not resolve homepage on our Elementor website."))

    return Result.ok(int(fallback_res.value[0][WpFieldType.ID.value]))


def _resolve_target_client(profile_slug: str) -> Result[ReadOnlySiteClient]:
    repo = SqliteCredentialRepository()
    vault_res = build_client_from_vault(repo, SiteRoleType.ELEMENTOR, profile_slug)
    if vault_res.is_success:
        return vault_res

    env_res = load_site_config_from_env(EnvPrefixType.TARGET, SiteRoleType.ELEMENTOR)
    if env_res.is_failure:
        return Result.fail(env_res.error)

    return Result.ok(ReadOnlySiteClient(env_res.value))


def _fetch_page_for_run(client: ReadOnlySiteClient, page_id: int) -> Result[tuple[int, dict[str, Any]]]:
    target_id_res = Result.ok(page_id) if page_id > 0 else resolve_homepage_id(client)
    if target_id_res.is_failure:
        return Result.fail(target_id_res.error)

    url = f"{WpApiConstants.NAMESPACE}/{PostKindType.PAGES.value}/{target_id_res.value}"
    page_res = client.get_json(url, params={WpFieldType.CONTEXT.value: WpFieldType.CONTEXT_EDIT.value})
    if page_res.is_failure:
        return Result.fail(page_res.error)

    return Result.ok((target_id_res.value, page_res.value))


def run_preflight_pipeline(page_id: int, is_dry_run: bool = False, profile_slug: str = PathConstants.DEFAULT_PROFILE_SLUG) -> Result[str]:
    """Authenticate using user's chosen AuthMethodType, clone backup, and run pipeline."""
    client_res = _resolve_target_client(profile_slug)
    if client_res.is_failure:
        return Result.fail(client_res.error)

    auth_res = verify_admin_access(client_res.value)
    if auth_res.is_failure:
        return Result.fail(auth_res.error)

    fetched = _fetch_page_for_run(client_res.value, page_id)
    if fetched.is_failure:
        return Result.fail(fetched.error)

    return _prepare_page_run(client_res.value, fetched.value[1], fetched.value[0], is_dry_run)


def _execute_parity_pipeline(client: ReadOnlySiteClient, orig: dict[str, Any], target_id: int, is_dry_run: bool) -> Result[str]:
    cache = FileSystemCache()
    pipe_res = PipelineWrapper.from_json(Path(PathConstants.PIPELINE_CONFIG), cache)
    if pipe_res.is_failure:
        return Result.fail(pipe_res.error)

    raw_ast = orig.get(WpFieldType.META.value, {}).get(WpApiConstants.ELEMENTOR_DATA_KEY, WpApiConstants.EMPTY_AST_JSON)
    ctx = TransformContext(site_url=client.cfg.base_url, page_id=target_id, page_slug=orig[WpFieldType.SLUG.value], cache=cache, is_dry_run=is_dry_run)
    exec_res = pipe_res.value.execute(ctx, json.loads(raw_ast))
    if exec_res.is_failure:
        return Result.fail(exec_res.error)

    steps = exec_res.value[PipelineKeyType.STEP_COUNT.value]
    return Result.ok(TelemetryEmitter().emit_heartbeat(f"Auth={client.cfg.auth_method.value} | Pipeline={steps} steps", 0.0, "Desktop menu & home", 1, DiffConstants.MAX_ITERATIONS))


def _prepare_page_run(client: ReadOnlySiteClient, orig: dict[str, Any], target_id: int, is_dry_run: bool) -> Result[str]:
    snap_res = save_fs_snapshot(PathConstants.DEFAULT_SITE_SLUG, orig[WpFieldType.SLUG.value], orig, SnapshotStageType.BEFORE)
    if snap_res.is_failure:
        return Result.fail(snap_res.error)

    if not is_dry_run:
        refresh_old_clone(client, PostKindType.PAGES, target_id)
        ensure_working_page_published(client, PostKindType.PAGES, target_id)

    return _execute_parity_pipeline(client, orig, target_id, is_dry_run)
