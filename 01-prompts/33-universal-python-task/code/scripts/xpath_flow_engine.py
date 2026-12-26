"""Config-driven XPath flow engine with hydration, occlusion, and CDP guards."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from app_errors import AppError, Result
from core_constants import XPathFlowConstants
from core_enums import AppErrorCodeType, FlowStepActionType, SelectorStrategyType, VerificationModeType
from task_logger import TaskLogger
from xpath_cdp_helpers import (
    DryRunXPathTransport, IXPathTransport, build_occlusion_click_js,
    build_react_input_js, build_verify_js, cdp_recv_matching, is_valid_http_url,
    iter_envelope_items, next_cdp_request_id, quote_xpath_literal, read_json_envelope,
)

__all__ = [
    "DryRunXPathTransport", "IXPathTransport", "XPathFlowConfig", "XPathFlowEngine",
    "XPathFlowsDocument", "XPathStepConfig", "build_occlusion_click_js", "build_react_input_js",
    "build_verify_js", "cdp_recv_matching", "is_valid_http_url", "load_xpath_flow_config",
    "next_cdp_request_id", "quote_xpath_literal",
]


@dataclass(frozen=True)
class XPathStepConfig:
    """Declarative step inside an XPath UI flow."""
    step_id: str
    action: FlowStepActionType
    selector_strategy: SelectorStrategyType = SelectorStrategyType.XPATH_FIRST
    ordered_xpaths: tuple[str, ...] = ()
    css_selectors: tuple[str, ...] = ()
    overlay_avoid_texts: tuple[str, ...] = XPathFlowConstants.DEFAULT_AVOID_TEXTS
    input_key: str = ""
    timeout_ms: int = XPathFlowConstants.DEFAULT_TIMEOUT_MS
    poll_interval_ms: int = XPathFlowConstants.DEFAULT_POLL_INTERVAL_MS
    is_critical: bool = True
    verification_mode: VerificationModeType = VerificationModeType.ANY_PRESENT
    verification_xpaths: tuple[str, ...] = ()


@dataclass(frozen=True)
class XPathFlowConfig:
    """Named sequence of XPath automation steps for a page."""
    flow_id: str
    page_id: str
    steps: tuple[XPathStepConfig, ...] = ()


@dataclass(frozen=True)
class XPathFlowsDocument:
    """Parsed declarative XPath flows container."""
    version: str
    pages: dict[str, tuple[str, ...]] = field(default_factory=dict)
    flows: dict[str, XPathFlowConfig] = field(default_factory=dict)


def _parse_step_enums(raw: dict[str, Any], defaults: dict[str, Any]) -> Result[tuple[FlowStepActionType, SelectorStrategyType, VerificationModeType]]:
    act = FlowStepActionType.parse(str(raw.get("action", "wait_ready")))
    strat = SelectorStrategyType.parse(str(raw.get("selectorStrategy") or defaults.get("selectorStrategy") or "xpath_first"))
    ver = VerificationModeType.parse(str(raw.get("verificationMode", "any_present")))
    if act.has_error or strat.has_error or ver.has_error:
        return Result.fail(act.error if act.has_error else (strat.error if strat.has_error else ver.error))

    return Result.ok((act.value, strat.value, ver.value))


def _build_step_cfg(raw: dict[str, Any], defaults: dict[str, Any], enums: tuple[FlowStepActionType, SelectorStrategyType, VerificationModeType]) -> XPathStepConfig:
    avoid = tuple(raw.get("overlayAvoidTexts") or defaults.get("overlayAvoidTexts") or XPathFlowConstants.DEFAULT_AVOID_TEXTS)
    t_ms = int(raw.get("timeoutMs", defaults.get("timeoutMs", XPathFlowConstants.DEFAULT_TIMEOUT_MS)))
    p_ms = int(raw.get("pollIntervalMs", defaults.get("pollIntervalMs", XPathFlowConstants.DEFAULT_POLL_INTERVAL_MS)))

    return XPathStepConfig(
        str(raw.get("stepId") or raw.get("step_id") or "step"), enums[0], enums[1],
        tuple(raw.get("orderedXpaths") or raw.get("xpaths") or ()), tuple(raw.get("cssSelectors") or ()),
        avoid, str(raw.get("inputKey") or ""), t_ms, p_ms, bool(raw.get("isCritical", True)),
        enums[2], tuple(raw.get("verificationXpaths") or ()),
    )


def _parse_step(raw: dict[str, Any], defaults: dict[str, Any]) -> Result[XPathStepConfig]:
    enums_res = _parse_step_enums(raw, defaults)
    if enums_res.has_error:
        return Result.fail(enums_res.error)

    return Result.ok(_build_step_cfg(raw, defaults, enums_res.value))


def _parse_flows(raw_flows: Any, defaults: dict[str, Any]) -> Result[dict[str, XPathFlowConfig]]:
    flows: dict[str, XPathFlowConfig] = {}
    for fid, fcfg in iter_envelope_items(raw_flows, "flowId"):
        steps = [_parse_step(s, defaults) for s in fcfg.get("steps", [])]
        failed = next((r for r in steps if r.has_error), None)
        if failed is not None:
            return Result.fail(failed.error)
        flows[fid] = XPathFlowConfig(fid, str(fcfg.get("pageId") or ""), tuple(r.value for r in steps))

    return Result.ok(flows)


def load_xpath_flow_config(config_path: Path | str) -> Result[XPathFlowsDocument]:
    """Load and validate config/xpath-flows.json supporting GitMap envelope."""
    doc_res = read_json_envelope(config_path)
    if doc_res.has_error:
        return Result.fail(doc_res.error)

    root = doc_res.value
    pages = {pid: tuple(cfg.get("readyXpaths") or cfg.get("ready_xpaths") or ()) for pid, cfg in iter_envelope_items(root.get("pages"), "pageId")}
    flows_res = _parse_flows(root.get("flows"), root.get("defaults", {}))

    return Result.fail(flows_res.error) if flows_res.has_error else Result.ok(XPathFlowsDocument(str(root.get("version", "1.0.0")), pages, flows_res.value))


@dataclass
class XPathFlowEngine:
    """Executes declarative Page -> Flow -> Step pipelines with strict verification."""
    _doc: XPathFlowsDocument
    _transport: IXPathTransport
    _logger: TaskLogger

    def _build_step_js(self, step: XPathStepConfig, vars_map: dict[str, str]) -> str:
        is_input = step.action in (FlowStepActionType.TYPE_TEXT, FlowStepActionType.CLEAR_INPUT)
        if is_input:
            return build_react_input_js(step, "" if step.action == FlowStepActionType.CLEAR_INPUT else vars_map.get(step.input_key, ""))

        is_click = step.action in (FlowStepActionType.CLICK, FlowStepActionType.POINTER_CLICK)

        return build_occlusion_click_js(step) if is_click else build_verify_js(step.verification_mode, step.verification_xpaths or step.ordered_xpaths)

    def _verify_step(self, step: XPathStepConfig) -> Result[bool]:
        has_verify = bool(step.verification_xpaths)
        if not has_verify:
            return Result.ok(True)

        ver_res = self._transport.eval_js(build_verify_js(step.verification_mode, step.verification_xpaths))
        is_ok = ver_res.is_safe and bool(ver_res.value.get("ok"))

        return Result.ok(True) if is_ok else Result.fail(AppError(AppErrorCodeType.VERIFICATION_ERROR.value, f"Post-verify failed for '{step.step_id}'", "verify"))

    def _run_step(self, step: XPathStepConfig, vars_map: dict[str, str]) -> Result[bool]:
        eval_res = self._transport.eval_js(self._build_step_js(step, vars_map))
        if eval_res.has_error:
            return Result.fail(eval_res.error)

        is_ok = bool(eval_res.value.get("ok"))
        if is_ok:
            return self._verify_step(step)

        reason = str(eval_res.value.get("reason", "step_failed"))
        code = AppErrorCodeType.OVERLAY_BLOCKED_ERROR.value if reason == "occluded" else AppErrorCodeType.VERIFICATION_ERROR.value

        return Result.fail(AppError(code, f"Step '{step.step_id}' failed: {reason}", "run_step"))

    def _execute_steps(self, flow: XPathFlowConfig, vars_map: dict[str, str]) -> Result[int]:
        for step in flow.steps:
            step_res = self._run_step(step, vars_map)
            if step_res.has_error and step.is_critical:
                return Result.fail(step_res.error)

        return Result.ok(len(flow.steps))

    def run_flow(self, flow_id: str, context_vars: dict[str, str] | None = None) -> Result[int]:
        """Execute all configured steps in flow_id sequentially with strict error checking."""
        flow = self._doc.flows.get(flow_id)
        if flow is None:
            return Result.fail(AppError(AppErrorCodeType.NOT_FOUND_ERROR.value, f"Unknown flow: {flow_id}", "run_flow"))

        run_res = self._execute_steps(flow, context_vars or {})
        if run_res.has_error:
            return Result.fail(run_res.error)

        self._logger.ok(f"Executed XPath flow '{flow_id}' ({run_res.value} steps)")

        return run_res
