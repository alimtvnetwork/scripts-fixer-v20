"""Offline unit tests verifying Folder-21 improvements in 03-ai-scripts."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from importlib import import_module
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SCRIPTS_DIR))

std = import_module("70-python-task-standards-engine")
pw_eng = import_module("79-playwright-json-engine")

AppError = std.AppError
AppErrorCodeType = std.AppErrorCodeType
Result = std.Result
SqliteTaskRepository = std.SqliteTaskRepository
TaskExecutionRecord = std.TaskExecutionRecord
TaskLogger = std.TaskLogger
flatten_json_scalars = std.flatten_json_scalars
load_json_dict = std.load_json_dict
unwrap_data_envelope = std.unwrap_data_envelope
write_json_file = std.write_json_file


def _nested_boom() -> None:
    raise RuntimeError("boom_inside_leaf")


class Folder21ScriptImprovementsTests(unittest.TestCase):
    """Guarantee non-swallowed stack traces, strict JSON handling, and safe helpers."""

    def test_app_error_and_result_preserve_stack_trace(self) -> None:
        try:
            _nested_boom()
        except RuntimeError as exc:
            err = AppError.from_exception(AppErrorCodeType.BROWSER_ERROR.value, exc, "leaf_op")
        self.assertIn("_nested_boom", err.stack_trace)
        self.assertIn("RuntimeError: boom_inside_leaf", err.stack_trace)

        failed: Result[int] = Result.fail(AppError(AppErrorCodeType.CONFIG_ERROR.value, "bad cfg", "cfg_op"))
        self.assertTrue(failed.has_error)
        self.assertIn("Call Stack", failed.error.stack_trace)

    def test_load_json_dict_never_swallows_malformed_json(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            bad = Path(tmp) / "broken.json"
            bad.write_text("{broken", encoding="utf-8")
            res = load_json_dict(bad, operation="test_load", is_missing_allowed=True)
            self.assertTrue(res.has_error)
            self.assertEqual(res.error.code, AppErrorCodeType.CONFIG_ERROR.value)
            self.assertIn("JSONDecodeError", res.error.stack_trace)

            missing = Path(tmp) / "missing.json"
            self.assertTrue(load_json_dict(missing, is_missing_allowed=True).is_safe)

    def test_task_logger_and_sqlite_repo_propagate_errors(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            blocker = Path(tmp) / "file-not-dir"
            blocker.write_text("blocks mkdir", encoding="utf-8")
            repo = SqliteTaskRepository(db_path=blocker / "sub" / "tasks.db")
            self.assertTrue(repo.init_result.has_error)
            rec_res = repo.record_task(TaskExecutionRecord("t1", "status", "app-cache", "ok", ".", 1, 0.1))
            self.assertTrue(rec_res.has_error)

            log_path, sum_path = Path(tmp) / "task.log", Path(tmp) / "taskSummary.json"
            logger = TaskLogger(log_path=log_path)
            logger.fail_app_error(AppError(AppErrorCodeType.OVERLAY_BLOCKED_ERROR.value, "occluded", "click", stack_trace="Traceback (most recent call last):\nTimeout"))
            w_res = logger.write_summary("failed", summary_path=sum_path)
            self.assertTrue(w_res.is_safe)
            summary_obj = json.loads(sum_path.read_text(encoding="utf-8"))
            self.assertIn("lastError", summary_obj["data"]["attributes"])
            self.assertIn("Traceback", log_path.read_text(encoding="utf-8"))

    def test_envelope_flatten_url_drive_and_include_flow_cycle_guard(self) -> None:
        raw = {"data": {"attributes": {"user": {"email": "a@example.com"}, "tags": ["skip"]}}}
        unwrapped = unwrap_data_envelope(raw)
        flat: dict[str, str] = {}
        flatten_json_scalars(unwrapped, "", flat, is_short_key_stored=True)
        self.assertEqual(flat["user.email"], "a@example.com")
        self.assertEqual(flat["email"], "a@example.com")
        self.assertNotIn("tags", flat)

        self.assertTrue(pw_eng.is_valid_http_url("https://example.com/path"))
        self.assertFalse(pw_eng.is_valid_http_url("javascript:alert(1)"))

        kind, fid = pw_eng.parse_drive_url("https://drive.google.com/drive/folders/1AbCdEfGh_99")
        self.assertEqual(kind, pw_eng.DriveResourceKindType.FOLDER)
        self.assertEqual(fid, "1AbCdEfGh_99")
        self.assertFalse(pw_eng.is_valid_asset_payload(b"<html>login</html>" * 4, "doc.png"))
        self.assertTrue(pw_eng.is_valid_asset_payload(b"\x89PNG\r\n\x1a\n" + b"0" * 64, "doc.png"))

        flows = {
            "a": {"steps": [{"includeFlow": "b"}]},
            "b": {"steps": [{"includeFlow": "a"}]},
        }
        cycle_res = pw_eng.resolve_flow_includes("a", flows)
        self.assertTrue(cycle_res.has_error)
        self.assertIn("Circular includeFlow", cycle_res.error.message)


if __name__ == "__main__":
    unittest.main()
