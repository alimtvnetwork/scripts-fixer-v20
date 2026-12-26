"""CDP request correlation, URL/XPath safety, JSON unwrap, and JS template helpers."""

from __future__ import annotations

import itertools
import json
import threading
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Protocol

from app_errors import AppError, Result
from core_constants import CdpTimeoutConstants, EncodingConstants
from core_enums import AppErrorCodeType, FlowStepActionType, VerificationModeType
from task_logger import TaskLogger

_CDP_ID_LOCK = threading.Lock()
_CDP_ID_SEQ = itertools.count(1)

CLICK_JS_TPL = "(() => { if (document.readyState !== 'complete') return {ok:false,reason:'not_hydrated'}; const xps=__XP__, css=__CSS__, avoid=__AVOID__, ptr=__PTR__; let el=null; for (const x of xps) { const n=document.evaluate(x,document,null,9,null).singleNodeValue; if (n && n.getBoundingClientRect().width>0) { el=n; break; } } if (!el) for (const s of css) { const n=document.querySelector(s); if (n && n.getBoundingClientRect().width>0) { el=n; break; } } if (!el) return {ok:false,reason:'not_found'}; const st=getComputedStyle(el); if (el.disabled || el.getAttribute('aria-disabled')==='true' || st.display==='none' || st.visibility==='hidden' || parseFloat(st.opacity||'1')<=0.05) return {ok:false,reason:'not_interactive'}; el.scrollIntoView({behavior:'instant',block:'center'}); const r=el.getBoundingClientRect(), pts=[[0.5,0.5],[0.25,0.25],[0.25,0.75],[0.75,0.25],[0.15,0.5]]; for (const [fx,fy] of pts) { const px=r.left+r.width*fx, py=r.top+r.height*fy, h=document.elementFromPoint(px,py); if (!h) continue; const anc=h.closest('a,button,[role=button],[role=tooltip]')||h, ht=((anc.innerText||anc.getAttribute('aria-label')||'')+'').trim().toLowerCase(); if (!(avoid.some(a=>ht.includes(a)) && anc!==el && !el.contains(anc)) && (h===el || el.contains(h) || h.contains(el))) { if (ptr) ['pointerdown','mousedown','pointerup','mouseup','click'].forEach(t=>el.dispatchEvent(new MouseEvent(t,{bubbles:true,clientX:px,clientY:py}))); else el.click(); return {ok:true}; } } return {ok:false,reason:'occluded'}; })()"
INPUT_JS_TPL = "(() => { if (document.readyState !== 'complete') return {ok:false,reason:'not_hydrated'}; let el=null; for (const x of __XP__) { const n=document.evaluate(x,document,null,9,null).singleNodeValue; if (n) { el=n; break; } } if (!el) return {ok:false,reason:'not_found'}; el.focus(); const p=el.tagName==='TEXTAREA'?HTMLTextAreaElement.prototype:HTMLInputElement.prototype; const d=Object.getOwnPropertyDescriptor(p,'value'); if (d&&d.set) d.set.call(el,__VAL__); else el.value=__VAL__; if (el._valueTracker) el._valueTracker.setValue(__SENTINEL__); el.dispatchEvent(new Event('input',{bubbles:true})); el.dispatchEvent(new Event('change',{bubbles:true})); return {ok:el.value===__VAL__}; })()"
VERIFY_JS_TPL = "(() => { const xps=__XP__, mode='__MODE__', vis=x=>{ const n=document.evaluate(x,document,null,9,null).singleNodeValue; return !!n && n.getBoundingClientRect().width>0; }; const hits=xps.filter(vis); const ok=mode==='none_present'?hits.length===0:(mode==='all_present'?hits.length===xps.length:hits.length>0); return {ok, matched:hits.length}; })()"


def next_cdp_request_id() -> int:
    """Return a strictly monotonic thread-safe CDP request identifier."""
    with _CDP_ID_LOCK:
        return next(_CDP_ID_SEQ)


def is_valid_http_url(raw_url: str | None) -> bool:
    """Return True if raw_url is an HTTP(S) URL without whitespace."""
    is_str = isinstance(raw_url, str)
    trimmed = raw_url.strip().lower() if is_str else ""
    has_no_space = " " not in trimmed and "\n" not in trimmed
    has_scheme = trimmed.startswith(CdpTimeoutConstants.ALLOWED_URL_SCHEMES)

    return bool(trimmed) and has_no_space and has_scheme


def quote_xpath_literal(text: str) -> str:
    """Safely encode text as an XPath literal handling mixed quotes."""
    has_single = "'" in text
    if not has_single:
        return f"'{text}'"

    has_double = '"' in text
    if not has_double:
        return f'"{text}"'

    parts = [f"'{seg}'" for seg in text.split("'")]

    return "concat(" + ", \"'\", ".join(parts) + ")"


def _check_cdp_frame(frame: Any, target_id: int) -> Result[dict[str, Any]] | None:
    """Validate CDP frame matches target_id and surface protocol errors."""
    is_dict = isinstance(frame, dict)
    has_other_id = is_dict and "id" in frame and frame["id"] != target_id
    if not is_dict or has_other_id:
        return None

    is_target = frame.get("id") == target_id or ("id" not in frame and ("result" in frame or "error" in frame))
    if not is_target:
        return None

    res_obj = frame.get("result")
    has_err = "error" in frame or (isinstance(res_obj, dict) and "exceptionDetails" in res_obj)

    return Result.fail(AppError(AppErrorCodeType.BROWSER_ERROR.value, f"CDP error: {frame}", "cdp_recv")) if has_err else Result.ok(frame)


def _poll_cdp_once(recv_fn: Callable[[], dict[str, Any] | None], target_id: int) -> Result[dict[str, Any]] | None:
    """Read one CDP frame and validate it against target_id."""
    try:
        frame = recv_fn()
    except OSError as err:
        return Result.fail(AppError(AppErrorCodeType.BROWSER_ERROR.value, f"CDP closed: {err}", "cdp_recv"))

    return _check_cdp_frame(frame, target_id)


def cdp_recv_matching(recv_fn: Callable[[], dict[str, Any] | None], target_id: int, timeout_ms: int) -> Result[dict[str, Any]]:
    """Drain CDP frames until target_id arrives; never break early on None."""
    deadline = time.monotonic() + (max(timeout_ms, 100) / 1000.0)
    while time.monotonic() < deadline:
        checked = _poll_cdp_once(recv_fn, target_id)
        if checked is not None:
            return checked
        time.sleep(CdpTimeoutConstants.RECV_POLL_INTERVAL_SEC)

    return Result.fail(AppError(AppErrorCodeType.TIMEOUT_ERROR.value, f"CDP id={target_id} timed out", "cdp_recv"))


def unwrap_json_envelope(raw: dict[str, Any]) -> dict[str, Any]:
    """Unwrap GitMap JSON data.attributes envelopes cleanly."""
    node = raw.get("data", raw)
    is_dict = isinstance(node, dict)
    attrs = node.get("attributes", node) if is_dict else raw
    is_attrs = isinstance(attrs, dict)

    return attrs if is_attrs else raw


def read_json_envelope(config_path: Path | str) -> Result[dict[str, Any]]:
    """Read and unwrap a GitMap JSON configuration file safely."""
    path = Path(config_path).resolve()
    has_file = path.is_file()
    if not has_file:
        return Result.fail(AppError(AppErrorCodeType.NOT_FOUND_ERROR.value, f"Missing flow config: {path}", "load_flow"))

    try:
        return Result.ok(unwrap_json_envelope(json.loads(path.read_text(encoding=EncodingConstants.UTF8))))
    except Exception as exc:
        return Result.fail(AppError(AppErrorCodeType.IO_ERROR.value, f"Invalid flow JSON: {exc}", "load_flow"))


def _iter_list_items(entries: list[Any], key_name: str) -> list[tuple[str, dict[str, Any]]]:
    items: list[tuple[str, dict[str, Any]]] = []
    for entry in entries:
        is_entry = isinstance(entry, dict)
        if not is_entry:
            continue
        attrs = unwrap_json_envelope({"data": entry})
        items.append((str(attrs.get(key_name) or entry.get("id") or ""), attrs))

    return items


def iter_envelope_items(container: Any, key_name: str) -> list[tuple[str, dict[str, Any]]]:
    """Iterate dict or list of wrapped GitMap resource objects uniformly."""
    is_dict = isinstance(container, dict)
    if is_dict:
        return [(str(k), unwrap_json_envelope({"data": v})) for k, v in container.items() if isinstance(v, dict)]

    is_list = isinstance(container, list)

    return _iter_list_items(container, key_name) if is_list else []


def build_occlusion_click_js(step: Any) -> str:
    """Build hydration, interactability, and elementFromPoint occlusion click JS."""
    ptr_flag = "true" if step.action == FlowStepActionType.POINTER_CLICK else "false"
    avoid_json = json.dumps([item.lower() for item in step.overlay_avoid_texts])

    return CLICK_JS_TPL.replace("__XP__", json.dumps(list(step.ordered_xpaths))).replace("__CSS__", json.dumps(list(step.css_selectors))).replace("__AVOID__", avoid_json).replace("__PTR__", ptr_flag)


def build_react_input_js(step: Any, value_text: str) -> str:
    """Build React prototype descriptor value setter with _valueTracker reset."""
    sentinel = "'__reset__'" if value_text == "" else "''"

    return INPUT_JS_TPL.replace("__XP__", json.dumps(list(step.ordered_xpaths))).replace("__VAL__", json.dumps(value_text)).replace("__SENTINEL__", sentinel)


def build_verify_js(mode: VerificationModeType, xpaths: tuple[str, ...]) -> str:
    """Build post-action DOM verification JavaScript predicate."""
    return VERIFY_JS_TPL.replace("__XP__", json.dumps(list(xpaths))).replace("__MODE__", mode.value)


class IXPathTransport(Protocol):
    """Abstract JS/CDP transport protocol for XPathFlowEngine."""
    def eval_js(self, expression: str) -> Result[dict[str, Any]]: ...


@dataclass
class DryRunXPathTransport:
    """Deterministic simulation transport returning validated dry-run envelopes."""
    _logger: TaskLogger

    def eval_js(self, expression: str) -> Result[dict[str, Any]]:
        """Log simulated evaluation without mutating browser DOM."""
        self._logger.info(f"[DRY-RUN] Simulated JS eval ({len(expression)} chars)")

        return Result.ok({"ok": True, "isDryRun": True})
