"""Unified CLI dispatcher using exhaustive CliCommandType switch and dual-auth vault support."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from scripts.core_constants import DiffConstants, PathConstants
from scripts.core_enums import (
    AuthMethodType,
    CliCommandType,
    ElementorKeyType,
    EnvPrefixType,
    ExitCodeType,
    LoginPreferenceType,
    PipelineKeyType,
    SiteRoleType,
    VaultActionType,
    VaultPayloadKeyType,
    WpFieldType,
)
from scripts.elementor_schema import build_container
from scripts.finetune_loop import run_preflight_pipeline
from scripts.pipeline_engine import FileSystemCache, PipelineWrapper
from scripts.report_builder import render_report
from scripts.rsa_credential_vault import SiteProfileRecord, SqliteCredentialRepository, dispatch_vault_action
from scripts.task_logger import TaskLogger
from scripts.transform_protocol import TransformContext
from scripts.visual_diff import compute_visual_diff
from scripts.wp_client import ReadOnlySiteClient, build_client_from_vault, load_site_config_from_env, verify_admin_access


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Our Elementor Website Parity & Dual-Auth CLI")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser(CliCommandType.AUTH.value, help="Verify REST or cookie auth on our website")
    _add_vault_subparser(sub)
    _add_pipeline_and_loop_subparsers(sub)
    _add_diff_and_report_subparsers(sub)

    return parser


def _add_pipeline_and_loop_subparsers(sub: argparse._SubParsersAction) -> None:
    p_pipe = sub.add_parser(CliCommandType.PIPELINE.value, help="Execute JSON pipeline steps cleanly")
    p_pipe.add_argument("--config", default=PathConstants.PIPELINE_CONFIG)
    p_pipe.add_argument("--page-id", type=int, default=42)
    p_loop = sub.add_parser(CliCommandType.LOOP.value, help="Run pre-flight checks, clone backup, and pipeline")
    p_loop.add_argument("--page-id", type=int, default=0)
    p_loop.add_argument("--profile", default=PathConstants.DEFAULT_PROFILE_SLUG)
    p_loop.add_argument("--dry-run", action="store_true")


def _add_diff_and_report_subparsers(sub: argparse._SubParsersAction) -> None:
    p_diff = sub.add_parser(CliCommandType.DIFF.value, help="Compute visual diff between Base and Elementor PNGs")
    p_diff.add_argument("--base", required=True)
    p_diff.add_argument("--target", required=True)
    p_diff.add_argument("--out", default=PathConstants.DEFAULT_DIFF_PNG)
    p_diff.add_argument("--viewport", default=DiffConstants.DEFAULT_VIEWPORT_ID)
    sub.add_parser(CliCommandType.REPORT.value, help="Rebuild checks/report.html from checks/tracking.csv")


def _add_vault_subparser(sub: argparse._SubParsersAction) -> None:
    p_vault = sub.add_parser(CliCommandType.VAULT.value, help="Save/list App Password or User Password in data/config.db")
    p_vault.add_argument("--profile", default=PathConstants.DEFAULT_PROFILE_SLUG)
    p_vault.add_argument("--role", choices=list(SiteRoleType.all_values()), default=SiteRoleType.ELEMENTOR.value)
    p_vault.add_argument("--login-mode", choices=list(LoginPreferenceType.all_values()), default=LoginPreferenceType.APPLICATION_PASSWORD.value)
    p_vault.add_argument("--base-url", default="")
    p_vault.add_argument("--elementor-url", default="")
    p_vault.add_argument("--auth-method", choices=list(AuthMethodType.all_values()), default=AuthMethodType.APPLICATION_PASSWORD.value)
    p_vault.add_argument("--username", default="")
    p_vault.add_argument("--secret", default="")


def _resolve_auth_client() -> Result[ReadOnlySiteClient]:
    repo = SqliteCredentialRepository()
    v_res = build_client_from_vault(repo, SiteRoleType.ELEMENTOR)
    if v_res.is_success:
        return v_res

    env_res = load_site_config_from_env(EnvPrefixType.TARGET, SiteRoleType.ELEMENTOR)
    if env_res.is_failure:
        return Result.fail(env_res.error)

    return Result.ok(ReadOnlySiteClient(env_res.value))


def _handle_auth(logger: TaskLogger) -> int:
    client_res = _resolve_auth_client()
    if client_res.is_failure:
        logger.error(str(client_res.error))
        return ExitCodeType.AUTH_FAILED.value

    res = verify_admin_access(client_res.value)
    if res.is_failure:
        logger.error(str(res.error))
        return ExitCodeType.AUTH_FAILED.value

    logger.success(f"Connected via {client_res.value.cfg.auth_method.value} as {res.value.get(WpFieldType.NAME.value)}")

    return ExitCodeType.SUCCESS.value


def _save_profile_from_args(repo: SqliteCredentialRepository, args: argparse.Namespace, pref: LoginPreferenceType) -> Result[bool]:
    if not (args.base_url and args.elementor_url):
        return Result.ok(False)

    return dispatch_vault_action(repo, VaultActionType.SAVE_PROFILE, {
        VaultPayloadKeyType.PROFILE.value: SiteProfileRecord(args.profile, args.base_url, args.elementor_url, pref),
    })


def _save_credential_from_args(repo: SqliteCredentialRepository, args: argparse.Namespace) -> Result[bool]:
    if not (args.username and args.secret):
        return Result.ok(False)

    return dispatch_vault_action(repo, VaultActionType.SAVE_CREDENTIAL, {
        VaultPayloadKeyType.PROFILE_SLUG.value: args.profile, VaultPayloadKeyType.ROLE.value: SiteRoleType.parse(args.role),
        VaultPayloadKeyType.AUTH_METHOD.value: AuthMethodType.parse(args.auth_method),
        VaultPayloadKeyType.USERNAME.value: args.username, VaultPayloadKeyType.SECRET.value: args.secret,
    })


def _handle_vault(args: argparse.Namespace, logger: TaskLogger) -> int:
    repo, pref = SqliteCredentialRepository(), LoginPreferenceType.parse(args.login_mode)
    p_res = _save_profile_from_args(repo, args, pref)
    if p_res.is_failure:
        logger.error(str(p_res.error))
        return ExitCodeType.VALIDATION_FAILED.value
    c_res = _save_credential_from_args(repo, args)
    if c_res.is_failure:
        logger.error(str(c_res.error))
        return ExitCodeType.VALIDATION_FAILED.value
    if c_res.value:
        logger.success(f"Saved {args.auth_method} credentials for {args.profile}/{args.role} (mode={pref.value}).")

    return ExitCodeType.SUCCESS.value


def _handle_pipeline(args: argparse.Namespace, logger: TaskLogger) -> int:
    cache = FileSystemCache()
    pipe_res = PipelineWrapper.from_json(Path(args.config), cache)
    if pipe_res.is_failure:
        logger.error(str(pipe_res.error))
        return ExitCodeType.GENERAL_ERROR.value
    ctx = TransformContext(site_url="", page_id=args.page_id, page_slug=PathConstants.DEFAULT_HOME_SLUG, cache=cache, is_homepage=True)
    exec_res = pipe_res.value.execute(ctx, [build_container("hero-section", "hero-root", "", [])])
    if exec_res.is_failure:
        logger.error(str(exec_res.error))
        return ExitCodeType.GENERAL_ERROR.value
    logger.success(f"Pipeline '{pipe_res.value.name}' executed {exec_res.value[PipelineKeyType.STEP_COUNT.value]} step(s).")

    return ExitCodeType.SUCCESS.value


def _result_exit(res: Any, is_printed: bool = False) -> int:
    if is_printed:
        print(res.value if res.is_success else res.error)

    return ExitCodeType.SUCCESS.value if res.is_success else ExitCodeType.GENERAL_ERROR.value


def _dispatch_command(cmd: CliCommandType, args: argparse.Namespace, logger: TaskLogger) -> int:
    match cmd:
        case CliCommandType.AUTH: return _handle_auth(logger)
        case CliCommandType.VAULT: return _handle_vault(args, logger)
        case CliCommandType.PIPELINE: return _handle_pipeline(args, logger)
        case CliCommandType.DIFF: return _result_exit(compute_visual_diff(Path(args.base), Path(args.target), Path(args.out), args.viewport, DiffConstants.PASS_TOLERANCE_PERCENT))
        case CliCommandType.LOOP: return _result_exit(run_preflight_pipeline(args.page_id, args.dry_run, args.profile), is_printed=True)
        case CliCommandType.REPORT: return _result_exit(render_report(Path(PathConstants.TRACKING_CSV), Path(PathConstants.REPORT_HTML)))
        case _: return ExitCodeType.INVALID_USAGE.value


def main(argv: list[str] | None = None) -> int:
    """Dispatch CLI command via exhaustive match over CliCommandType."""
    args = _build_parser().parse_args(argv)
    cmd_res = CliCommandType.try_parse(args.command)
    logger = TaskLogger()
    if cmd_res.is_failure:
        logger.error(str(cmd_res.error))
        return ExitCodeType.INVALID_USAGE.value

    return _dispatch_command(cmd_res.value, args, logger)


if __name__ == "__main__":
    raise SystemExit(main())
