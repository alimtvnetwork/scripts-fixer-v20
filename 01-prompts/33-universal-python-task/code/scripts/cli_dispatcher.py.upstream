"""Universal CLI argument dispatcher and interactive suggestions engine."""

from __future__ import annotations

import argparse, sys, unittest
from pathlib import Path
from app_errors import AppError, Result
from core_constants import EncodingConstants, XPathFlowConstants
from core_enums import ActionType, AppErrorCodeType, ExitCodeType, GitSyncFormatType, TaskCategoryType
from git_sync_runner import parse_sync_manifest, sync_single_repo
from pipeline_engine import PipelineRunner, load_pipeline_config
from step_protocol import StepContext
from task_logger import TaskLogger
from task_runner import (check_disk_space_threshold, clean_app_cache, clean_temp_caches, execute_cache_purge, reset_vmware_network, restart_windows_audio, scan_target_directory)
from xpath_flow_engine import DryRunXPathTransport, XPathFlowEngine, load_xpath_flow_config

def _add_execution_flags(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--flow-config", default=XPathFlowConstants.DEFAULT_FLOW_CONFIG_PATH, help="Path to JSON XPath flow config")
    parser.add_argument("--page-id", default="", help="Target pageId from XPath flow config")
    parser.add_argument("--flow-id", default="", help="Target flowId from XPath flow config")
    parser.add_argument("--threshold-gb", type=float, default=10.0, help="Disk threshold in GB")
    parser.add_argument("--dry-run", action="store_true", help="Simulate execution without mutations")
    parser.add_argument("--json", action="store_true", help="Output telemetry in JSON format")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose debug logging")

def build_parser() -> argparse.ArgumentParser:
    """Construct CLI argument parser schema."""
    parser = argparse.ArgumentParser(description="Universal Python Task Automation Runner")
    parser.add_argument("action", nargs="?", default=ActionType.STATUS.value, choices=ActionType.all_values())
    parser.add_argument("--category", default=TaskCategoryType.OS_OPTIMIZATION.value, choices=TaskCategoryType.all_values())
    parser.add_argument("--target", default=".", help="Target directory or item path")
    parser.add_argument("--pipeline-config", default="config/pipeline.json", help="Path to JSON pipeline config")
    _add_execution_flags(parser)

    return parser

def print_suggestions(action: ActionType, category: TaskCategoryType, logger: TaskLogger) -> None:
    """Print helpful next-step suggestions based on selected action and category."""
    suggestions = {
        ActionType.STATUS: f"Suggestion: Run 'scan --category {category.value}' to inspect target files",
        ActionType.SCAN: f"Suggestion: Run 'purge --category {category.value} --dry-run' to simulate cleanup",
        ActionType.PURGE: f"Suggestion: Run 'status --category {category.value}' to verify freed storage",
        ActionType.RUN_FLOW: "Suggestion: Edit 'config/xpath-flows.json' to update selectors or waits cleanly",
    }
    logger.info(suggestions.get(action, "Suggestion: Check 'logs/taskSummary.json' for structured execution audit"))

def _run_test_suite(logger: TaskLogger) -> Result[int]:
    """Execute unit tests under tests directory and report result."""
    tests_dir = Path(__file__).resolve().parent.parent / "tests"
    has_dir = tests_dir.exists()
    if not has_dir:
        return Result.fail(AppError("NOT_FOUND_ERROR", f"Tests dir not found: {tests_dir}", "test"))

    test_result = unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.discover(str(tests_dir)))
    is_ok = test_result.wasSuccessful()
    if not is_ok:
        return Result.fail(AppError("TEST_FAILURE", f"Tests failed: {len(test_result.failures)}F/{len(test_result.errors)}E", "test"))

    logger.ok(f"Unit tests passed: {test_result.testsRun} tests executed successfully")

    return Result.ok(test_result.testsRun)

def _handle_git_sync(manifest_path: Path, is_dry_run: bool, logger: TaskLogger) -> Result[int]:
    """Parse manifest and sync Git repositories."""
    has_manifest = manifest_path.exists()
    if not has_manifest:
        return Result.fail(AppError("NOT_FOUND_ERROR", f"Manifest not found: {manifest_path}"))

    fmt = {".json": GitSyncFormatType.JSON, ".md": GitSyncFormatType.MARKDOWN}.get(manifest_path.suffix, GitSyncFormatType.TEXT)
    parsed_res = parse_sync_manifest(manifest_path.read_text(encoding=EncodingConstants.UTF8), fmt)
    if parsed_res.has_error:
        return Result.fail(parsed_res.error)

    for entry in parsed_res.value:
        sync_single_repo(entry, manifest_path.parent, is_dry_run, logger)

    return Result.ok(len(parsed_res.value))

def _handle_pipeline(cfg_path: Path, is_dry_run: bool, logger: TaskLogger) -> Result[int]:
    """Execute pluggable pipeline steps from JSON configuration."""
    cfg_res = load_pipeline_config(cfg_path)
    if cfg_res.has_error:
        return Result.fail(cfg_res.error)

    ctx = StepContext(task_name=cfg_res.value.pipeline_name, work_dir=Path.cwd(), logger=logger, is_dry_run=is_dry_run)
    run_res = PipelineRunner(cfg_res.value, logger).run(ctx)

    return Result.ok(len(run_res.value)) if run_res.is_safe else Result.fail(run_res.error)

def _handle_run_flow(flow_cfg: Path, flow_id: str, page_id: str, is_dry_run: bool, logger: TaskLogger) -> Result[int]:
    """Load config/xpath-flows.json and execute target browser/CDP flow."""
    doc_res = load_xpath_flow_config(flow_cfg)
    if doc_res.has_error:
        return Result.fail(doc_res.error)
    if not is_dry_run:
        return Result.fail(AppError(AppErrorCodeType.BROWSER_ERROR.value, "Live CDP transport required; pass --dry-run to simulate", "run_flow"))

    target_id = flow_id.strip() or next((fid for fid, fl in doc_res.value.flows.items() if not page_id or fl.page_id == page_id), "")
    if not target_id:
        return Result.fail(AppError(AppErrorCodeType.NOT_FOUND_ERROR.value, f"No matching flow for pageId='{page_id}'", "run_flow"))

    return XPathFlowEngine(doc_res.value, DryRunXPathTransport(logger), logger).run_flow(target_id)

def _dispatch_maintenance(action: ActionType, cat: TaskCategoryType, target: Path, args: argparse.Namespace, logger: TaskLogger) -> Result[int]:
    """Route maintenance and OS troubleshooting actions."""
    if action == ActionType.CLEAN_TEMP:
        return clean_temp_caches(args.dry_run, logger)
    if action == ActionType.RESET_NET or (action == ActionType.RESTART and cat == TaskCategoryType.VMWARE_MANAGEMENT):
        return reset_vmware_network(args.dry_run, logger)
    if action == ActionType.RESTART and cat == TaskCategoryType.WINDOWS_TROUBLESHOOTING:
        return restart_windows_audio(args.dry_run, logger)
    if action == ActionType.PURGE:
        return execute_cache_purge(target, args.dry_run, logger)

    return clean_app_cache(cat.value, target, args.dry_run, logger)

def _run_status(target_path: Path, threshold_gb: float, logger: TaskLogger) -> Result[int]:
    res = check_disk_space_threshold(target_path, threshold_gb, logger)

    return Result.ok(0) if res.is_safe else Result.fail(res.error)

def _run_scan(target_path: Path) -> Result[int]:
    scan_res = scan_target_directory(target_path)

    return Result.ok(len(scan_res.value[0])) if scan_res.is_safe else Result.fail(scan_res.error)

def _dispatch_query_action(action: ActionType, target_path: Path, args: argparse.Namespace, logger: TaskLogger) -> Result[int] | None:
    """Route pipeline, run-flow, test, git-sync, status, and scan actions."""
    handlers = {
        ActionType.PIPELINE: lambda: _handle_pipeline(Path(args.pipeline_config), args.dry_run, logger),
        ActionType.RUN_FLOW: lambda: _handle_run_flow(Path(args.flow_config), args.flow_id, args.page_id, args.dry_run, logger),
        ActionType.TEST: lambda: _run_test_suite(logger),
        ActionType.GIT_SYNC: lambda: _handle_git_sync(target_path, args.dry_run, logger),
        ActionType.STATUS: lambda: _run_status(target_path, args.threshold_gb, logger),
        ActionType.SCAN: lambda: _run_scan(target_path),
    }
    handler = handlers.get(action)

    return handler() if handler is not None else None

def dispatch_action(action: ActionType, cat: TaskCategoryType, args: argparse.Namespace, logger: TaskLogger) -> Result[int]:
    """Route validated action and category to modular runner handlers."""
    target_path = Path(args.target)
    routed = _dispatch_query_action(action, target_path, args, logger)
    if routed is not None:
        return routed

    return _dispatch_maintenance(action, cat, target_path, args, logger)

def _validate_inputs(args: argparse.Namespace) -> Result[tuple[ActionType, TaskCategoryType]]:
    """Validate action and category strings against registered enums."""
    act_res = ActionType.parse(args.action)
    if act_res.has_error:
        return Result.fail(act_res.error)

    cat_res = TaskCategoryType.parse(args.category)

    return Result.fail(cat_res.error) if cat_res.has_error else Result.ok((act_res.value, cat_res.value))

def _fail_dispatch(message: str, code: ExitCodeType, logger: TaskLogger) -> ExitCodeType:
    """Log failure telemetry and return strongly-typed error code."""
    logger.fail(message)
    logger.save_summary_log(status="fail")

    return code

def _record_success(action: ActionType, category: TaskCategoryType, is_dry_run: bool, logger: TaskLogger) -> ExitCodeType:
    """Log success telemetry and summary envelope."""
    logger.ok(f"Completed '{action.label()}' successfully")
    print_suggestions(action, category, logger)
    logger.audit(action.value, "SUCCESS", {"category": category.value, "dry_run": is_dry_run})
    logger.save_summary_log(status="ok")

    return ExitCodeType.SUCCESS

def run_dispatch(args: argparse.Namespace) -> ExitCodeType:
    """Execute command dispatch, handle logging, and return strongly-typed exit code."""
    logger = TaskLogger(is_verbose=args.verbose)
    val_res = _validate_inputs(args)
    if val_res.has_error:
        return _fail_dispatch(f"Validation failure: {val_res.error}", ExitCodeType.USAGE_ERROR, logger)

    action, category = val_res.value
    logger.info(f"Executing '{action.label()}' for '{category.label()}' (dry-run: {args.dry_run})")
    result = dispatch_action(action, category, args, logger)
    if result.has_error:
        return _fail_dispatch(f"Execution failed: {result.error}", ExitCodeType.RUNTIME_ERROR, logger)

    return _record_success(action, category, args.dry_run, logger)

def main() -> int:
    """Top-level CLI entrypoint."""
    args = build_parser().parse_args()

    return int(run_dispatch(args))

if __name__ == "__main__":
    sys.exit(main())
