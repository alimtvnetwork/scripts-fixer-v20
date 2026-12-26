#!/usr/bin/env python3
"""79-playwright-json-engine.py — Folder-21 Playwright, DOM Guard & Drive Asset Engine."""

from __future__ import annotations

import argparse
from contextlib import contextmanager
from dataclasses import dataclass
from enum import Enum
from importlib import import_module
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time
from typing import Any, Callable, Iterator, TypeVar
from urllib.parse import urlparse

sys.path.insert(0, str(Path(__file__).resolve().parent))
core = import_module("80-python-error-and-json-core")
probes = import_module("81-playwright-dom-probes")

AppError = core.AppError
AppErrorCodeType = core.AppErrorCodeType
EncodingConstants = core.EncodingConstants
ExitCodeType = core.ExitCodeType
Result = core.Result
load_json_dict = core.load_json_dict
unwrap_data_envelope = core.unwrap_data_envelope
write_json_file = core.write_json_file
write_text_file = core.write_text_file

JS_IS_VISIBLE = probes.JS_IS_VISIBLE
JS_FIND_TARGETS = probes.JS_FIND_TARGETS
JS_CHECK_UNOCCLUDED_POINT = probes.JS_CHECK_UNOCCLUDED_POINT
JS_SET_NATIVE_INPUT = probes.JS_SET_NATIVE_INPUT
JS_SAMPLE_COMPUTED_STYLE_AND_PSEUDO = probes.JS_SAMPLE_COMPUTED_STYLE_AND_PSEUDO
JS_CHECK_HORIZONTAL_OVERFLOW = probes.JS_CHECK_HORIZONTAL_OVERFLOW
JS_CHECK_CONTRAST_PAIRS = probes.JS_CHECK_CONTRAST_PAIRS
JS_CHECK_BROKEN_MEDIA_AND_LINKS = probes.JS_CHECK_BROKEN_MEDIA_AND_LINKS
JS_RUN_DOM_AUDIT = probes.JS_RUN_DOM_AUDIT

T = TypeVar("T")

_FOLDER_ID_RE = re.compile(r"/folders/([A-Za-z0-9_-]+)")
_FILE_ID_RE = re.compile(r"/file/d/([A-Za-z0-9_-]+)|[?&]id=([A-Za-z0-9_-]+)")
_FOLDER_ENTRY_RE = re.compile(r'id="entry-([A-Za-z0-9_-]+)".*?class="flip-entry-title">([^<]+)<', re.DOTALL)


class DriveResourceKindType(str, Enum):
    """Supported public Google Drive link classifications."""

    FILE = "file"
    FOLDER = "folder"
    UNKNOWN = "unknown"


class PlaywrightActionType(str, Enum):
    """CLI actions supported by the Playwright JSON engine."""

    STATUS = "status"
    CHECK_URL = "check-url"
    AUDIT = "audit"


@dataclass(frozen=True)
class PlaywrightInspectConfig:
    """Configuration options for opening an isolated Playwright inspection context."""

    is_headless: bool = True
    channel: str = "chrome"
    viewport_width: int = 1440
    viewport_height: int = 900
    timeout_ms: int = 15000
    is_stealth_enabled: bool = True


def is_valid_http_url(raw_url: str) -> bool:
    """Validate HTTP or HTTPS target URL strictly before Playwright navigation."""
    parsed = urlparse(raw_url.strip())

    return parsed.scheme in ("http", "https") and bool(parsed.netloc)


def parse_drive_url(raw_url: str) -> tuple[DriveResourceKindType, str]:
    """Classify public Google Drive URL into (DriveResourceKindType, resourceId)."""
    clean = raw_url.strip()
    folder_hit = _FOLDER_ID_RE.search(clean)
    if folder_hit:
        return DriveResourceKindType.FOLDER, folder_hit.group(1)

    file_hit = _FILE_ID_RE.search(clean)
    if file_hit:
        return DriveResourceKindType.FILE, (file_hit.group(1) or file_hit.group(2))

    return DriveResourceKindType.UNKNOWN, ""


def parse_embedded_folder_entries(folder_html: str) -> dict[str, str]:
    """Extract {filename: file_id} map in order from public Drive embeddedfolderview HTML."""
    return {match.group(2).strip(): match.group(1).strip() for match in _FOLDER_ENTRY_RE.finditer(folder_html)}


def is_valid_asset_payload(raw_bytes: bytes, file_name: str) -> bool:
    """Verify non-empty binary payload signature and block HTML/login error pages."""
    if len(raw_bytes) < 32:
        return False

    head = raw_bytes[:256].lstrip().lower()
    if head.startswith((b"<html", b"<!doctype", b"<script")):
        return False

    signatures: dict[str, tuple[bytes, ...]] = {".jpg": (b"\xff\xd8\xff",), ".jpeg": (b"\xff\xd8\xff",), ".png": (b"\x89PNG\r\n\x1a\n",), ".pdf": (b"%PDF", b"%pdf")}
    allowed = signatures.get(Path(file_name).suffix.lower())

    return True if allowed is None else any(raw_bytes.startswith(sig) for sig in allowed)


def resolve_flow_includes(
    flow_id: str,
    raw_flows: dict[str, dict[str, Any]],
    visiting: tuple[str, ...] = (),
) -> Result[list[dict[str, Any]]]:
    """Expand includeFlow references cleanly while detecting circular cycles."""
    if flow_id in visiting:
        chain = " -> ".join([*visiting, flow_id])

        return Result.fail(AppError(AppErrorCodeType.CONFIG_ERROR.value, f"Circular includeFlow detected: {chain}", "resolve_flow_includes"))

    flow_cfg = raw_flows.get(flow_id)
    if not isinstance(flow_cfg, dict):
        return Result.fail(AppError(AppErrorCodeType.CONFIG_ERROR.value, f"Missing flow definition '{flow_id}'", "resolve_flow_includes"))

    return _expand_flow_steps(flow_cfg.get("steps") or [], raw_flows, (*visiting, flow_id))


def _expand_flow_steps(raw_steps: Any, raw_flows: dict[str, dict[str, Any]], trail: tuple[str, ...]) -> Result[list[dict[str, Any]]]:
    """Expand inline steps and nested includeFlow blocks sequentially."""
    if not isinstance(raw_steps, list):
        return Result.fail(AppError(AppErrorCodeType.CONFIG_ERROR.value, "Expected steps array in flow definition", "resolve_flow_includes"))

    resolved: list[dict[str, Any]] = []
    for raw_step in raw_steps:
        if not isinstance(raw_step, dict):
            return Result.fail(AppError(AppErrorCodeType.CONFIG_ERROR.value, "Flow step entry must be a JSON object", "resolve_flow_includes"))

        inc_id = str(raw_step.get("includeFlow") or "").strip()
        if not inc_id:
            resolved.append(raw_step)
            continue

        sub_res = resolve_flow_includes(inc_id, raw_flows, trail)
        if sub_res.has_error:
            return sub_res
        resolved.extend(sub_res.value)

    return Result.ok(resolved)


def safe_page_evaluate(page: Any, expr: str, arg: Any = None) -> tuple[bool, Any]:
    """Evaluate Playwright JS safely across navigations while preserving real stack traces."""
    try:
        return True, (page.evaluate(expr) if arg is None else page.evaluate(expr, arg))
    except Exception as exc:
        msg = str(exc).lower()
        if "execution context was destroyed" in msg or "cannot find context" in msg:
            return True, {}

        return False, AppError.from_exception(AppErrorCodeType.BROWSER_ERROR.value, exc, "safe_page_evaluate")


def poll_until_result(
    probe_fn: Callable[[], tuple[bool, T | None, AppError | None]],
    timeout_ms: int,
    poll_ms: int,
    on_timeout: Callable[[], AppError],
) -> Result[T]:
    """Poll probe_fn until success, fatal error, or deadline expiry without hiding exceptions."""
    deadline = time.time() + (max(200, timeout_ms) / 1000.0)
    interval = max(0.05, poll_ms / 1000.0)
    while True:
        step = _probe_once_safe(probe_fn)
        if step is not None:
            return step
        if time.time() >= deadline:
            return Result.fail(on_timeout())
        time.sleep(interval)


def _probe_once_safe(probe_fn: Callable[[], tuple[bool, T | None, AppError | None]]) -> Result[T] | None:
    """Run one polling probe and convert exception or terminal outcome cleanly."""
    try:
        is_done, value, err = probe_fn()
    except Exception as exc:
        return Result.fail(AppError.from_exception(AppErrorCodeType.BROWSER_ERROR.value, exc, "poll_until_result"))

    if err is not None:
        return Result.fail(err)
    if is_done and value is not None:
        return Result.ok(value)

    return None


class PlaywrightSession:
    """Manages Playwright Chromium lifecycle with channel fallback and webdriver stealth guard."""

    def __init__(self, cfg: PlaywrightInspectConfig | None = None) -> None:
        self._cfg = cfg or PlaywrightInspectConfig()

    @contextmanager
    def open_page(self) -> Iterator[Result[Any]]:
        """Launch Playwright browser page cleanly inside context manager."""
        try:
            from playwright.sync_api import sync_playwright
        except ImportError as exc:
            yield Result.fail(AppError.from_exception(AppErrorCodeType.BROWSER_ERROR.value, exc, "open_page", f"Playwright missing: {exc}"))
            return

        with sync_playwright() as pw:
            yield from self._with_launched_browser(pw)

    def _with_launched_browser(self, pw: Any) -> Iterator[Result[Any]]:
        """Launch browser, configure page context, and guarantee clean closure."""
        browser_res = self._launch_browser(pw)
        if browser_res.has_error:
            yield Result.fail(browser_res.error)
            return

        browser = browser_res.value
        try:
            yield self._create_configured_page(browser)
        finally:
            browser.close()

    def _launch_browser(self, pw: Any) -> Result[Any]:
        """Try requested browser channel first, falling back cleanly to bundled Chromium."""
        try:
            if self._cfg.channel:
                return Result.ok(pw.chromium.launch(channel=self._cfg.channel, headless=self._cfg.is_headless))
            return Result.ok(pw.chromium.launch(headless=self._cfg.is_headless))
        except Exception as primary_exc:
            return self._launch_chromium_fallback(pw, primary_exc)

    def _launch_chromium_fallback(self, pw: Any, primary_exc: Exception) -> Result[Any]:
        """Fallback to default Chromium executable while preserving both error causes."""
        try:
            return Result.ok(pw.chromium.launch(headless=self._cfg.is_headless))
        except Exception as fallback_exc:
            msg = f"Channel failed ({primary_exc}); fallback failed ({fallback_exc})"

            return Result.fail(AppError.from_exception(AppErrorCodeType.BROWSER_ERROR.value, fallback_exc, "launch_browser", msg, {"primaryError": str(primary_exc)}))

    def _create_configured_page(self, browser: Any) -> Result[Any]:
        """Create configured viewport context and inject optional webdriver stealth hook."""
        try:
            context = browser.new_context(viewport={"width": self._cfg.viewport_width, "height": self._cfg.viewport_height})
            if self._cfg.is_stealth_enabled:
                context.add_init_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined});")
            page = context.new_page()
            page.set_default_timeout(self._cfg.timeout_ms)

            return Result.ok(page)
        except Exception as exc:
            return Result.fail(AppError.from_exception(AppErrorCodeType.BROWSER_ERROR.value, exc, "create_page"))


def build_dom_audit_envelope(url: str, audit_payload: dict[str, Any] | None, err: AppError | None = None) -> dict[str, Any]:
    """Build strict JSON API envelope for DOM audit probe results."""
    if err is not None:
        return {"isSuccess": False, "data": {"type": "playwrightDomAudit", "attributes": {"url": url, "error": err.to_dict()}}}

    body = dict(audit_payload or {})
    body["url"] = url
    is_ok = bool(body.get("isOk", False))

    return {"isSuccess": is_ok, "data": {"type": "playwrightDomAudit", "attributes": body}}


def _run_node_playwright_audit(url: str, cfg: PlaywrightInspectConfig, selectors: list[str]) -> Result[dict[str, Any]]:
    """Run DOM audit via workspace Node @playwright/test when Python playwright is absent."""
    repo_root = Path(__file__).resolve().parent.parent
    node_script = (
        "import { chromium } from '@playwright/test';\n"
        "const cfg = JSON.parse(process.env.PW_AUDIT_CFG || '{}');\n"
        "const browser = await chromium.launch({ headless: cfg.isHeadless !== false });\n"
        "const ctx = await browser.newContext({ viewport: { width: cfg.width || 1440, height: cfg.height || 900 } });\n"
        "const page = await ctx.newPage();\n"
        "const pageErrors = [];\n"
        "page.on('pageerror', (e) => pageErrors.push(e.message));\n"
        "await page.goto(cfg.url, { waitUntil: 'networkidle', timeout: cfg.timeoutMs || 15000 });\n"
        "const auditFn = eval('(' + cfg.probeExpr + ')');\n"
        "const result = await page.evaluate(auditFn, { selectors: cfg.selectors || [] });\n"
        "result.pageErrors = pageErrors;\n"
        "result.isOk = Boolean(result.isOk) && pageErrors.length === 0;\n"
        "await browser.close();\n"
        "console.log(JSON.stringify(result));\n"
    )
    env_cfg = json.dumps({"url": url, "isHeadless": cfg.is_headless, "width": cfg.viewport_width, "height": cfg.viewport_height, "timeoutMs": cfg.timeout_ms, "selectors": selectors, "probeExpr": JS_RUN_DOM_AUDIT})
    try:
        proc = subprocess.run(["node", "--input-type=module", "-e", node_script], cwd=repo_root, capture_output=True, text=True, encoding="utf-8", env={**os.environ, "PW_AUDIT_CFG": env_cfg}, timeout=max(30, int(cfg.timeout_ms / 1000) + 15))
    except Exception as exc:
        return Result.fail(AppError.from_exception(AppErrorCodeType.BROWSER_ERROR.value, exc, "run_node_playwright_audit"))
    if proc.returncode != 0:
        return Result.fail(AppError(AppErrorCodeType.BROWSER_ERROR.value, proc.stderr.strip() or proc.stdout.strip() or "Node Playwright audit failed", "run_node_playwright_audit"))
    try:
        parsed = json.loads((proc.stdout or "").strip().splitlines()[-1])
    except Exception as exc:
        return Result.fail(AppError.from_exception(AppErrorCodeType.BROWSER_ERROR.value, exc, "parse_node_audit_json"))

    return Result.ok(parsed)


def run_dom_audit(url: str, cfg: PlaywrightInspectConfig | None = None, selectors: list[str] | None = None) -> Result[dict[str, Any]]:
    """Navigate to url and execute horizontal overflow, occlusion, contrast, and link/image probes."""
    if not is_valid_http_url(url):
        return Result.fail(AppError(AppErrorCodeType.VALIDATION_ERROR.value, f"Invalid HTTP URL: {url}", "run_dom_audit"))

    eff_cfg = cfg or PlaywrightInspectConfig()
    target_selectors = list(selectors or [])
    session = PlaywrightSession(eff_cfg)
    with session.open_page() as page_res:
        if page_res.has_error:
            return _run_node_playwright_audit(url, eff_cfg, target_selectors)
        page = page_res.value
        page_errors: list[str] = []
        page.on("pageerror", lambda err: page_errors.append(str(err)))
        page.goto(url, wait_until="networkidle")
        is_ok, payload = safe_page_evaluate(page, f"({JS_RUN_DOM_AUDIT})", {"selectors": target_selectors})
        if not is_ok:
            return Result.fail(payload)
        audit_dict = dict(payload) if isinstance(payload, dict) else {}
        audit_dict["pageErrors"] = page_errors
        audit_dict["isOk"] = bool(audit_dict.get("isOk", False)) and len(page_errors) == 0

        return Result.ok(audit_dict)


def _execute_audit_cli(url: str, selectors: list[str], is_json: bool) -> int:
    """Execute DOM audit CLI flow and emit strict JSON envelope."""
    res = run_dom_audit(url, selectors=selectors)
    if res.has_error:
        envelope = build_dom_audit_envelope(url, None, res.error)
        print(json.dumps(envelope, indent=2))

        return ExitCodeType.GENERAL_ERROR.value

    envelope = build_dom_audit_envelope(url, res.value)
    print(json.dumps(envelope, indent=2) if is_json or True else json.dumps(envelope))

    return ExitCodeType.SUCCESS.value if envelope["isSuccess"] else ExitCodeType.GENERAL_ERROR.value


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint for inspecting URLs, running DOM audits, or verifying engine availability."""
    parser = argparse.ArgumentParser(description="Folder-21 Playwright, DOM Guard & JSON Automation Engine")
    parser.add_argument("action", nargs="?", default="", choices=("", "status", "check-url", "audit"))
    parser.add_argument("--url", default="")
    parser.add_argument("--selector", action="append", default=[], dest="selectors")
    parser.add_argument("--json", action="store_true", dest="is_json")
    args = parser.parse_args(argv)
    action = args.action or (PlaywrightActionType.AUDIT.value if args.url else PlaywrightActionType.STATUS.value)

    if action == PlaywrightActionType.CHECK_URL.value:
        is_ok = is_valid_http_url(args.url)
        print(json.dumps({"isSuccess": is_ok, "url": args.url}) if args.is_json else f"valid={is_ok} url={args.url}")

        return ExitCodeType.SUCCESS.value if is_ok else ExitCodeType.USAGE_ERROR.value

    if action == PlaywrightActionType.AUDIT.value:
        target_url = args.url or "http://127.0.0.1:4173"

        return _execute_audit_cli(target_url, args.selectors, args.is_json)

    print("[  OK  ] 79-playwright-json-engine loaded (Folder-21 DOM guards + Awansoft style probe)")

    return ExitCodeType.SUCCESS.value


if __name__ == "__main__":
    sys.exit(main())
