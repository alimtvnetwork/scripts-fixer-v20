"""
STEP: xpath_flow_step
================================================================================
USER REQUEST: Execute config-driven XPath/CDP browser automation flows cleanly.
PURPOSE:      Adapter implementing IPipelineStep to execute flows from
              config/xpath-flows.json via XPathFlowEngine without hardcoded XPaths.
PROCESS:      1. Resolve config/xpath-flows.json path and target flowId.
              2. Parse declarative pages, ordered XPaths, occlusion, and waits.
              3. Execute via DryRunXPathTransport or context-bound CDP transport.
              4. Enforce post-action DOM verification and return Result[StepOutput].
CHECKLIST:
  [x] Scoped identifiers used
  [x] Pre-compilation validation passed
  [x] Monadic Result[T] error envelope returned
================================================================================
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

from app_errors import AppError, Result
from core_constants import XPathFlowConstants
from core_enums import AppErrorCodeType
from step_protocol import IPipelineStep, StepContext, StepOutput
from xpath_flow_engine import DryRunXPathTransport, IXPathTransport, XPathFlowEngine, load_xpath_flow_config


class XPathFlowStep(IPipelineStep):
    """Pipeline step executing declarative XPath flows from JSON configuration."""

    @property
    def step_id(self) -> str:
        """Unique slug identifier for the step."""
        return "xpath_flow_step"

    def _resolve_transport(self, context: StepContext) -> Result[IXPathTransport]:
        """Resolve dry-run simulator or context-injected browser transport."""
        if context.is_dry_run:
            return Result.ok(DryRunXPathTransport(context.logger))

        transport = context.get_value("xpath_transport")
        if transport is None:
            err = AppError(AppErrorCodeType.BROWSER_ERROR.value, "Live CDP transport not bound; pass --dry-run or inject xpath_transport", self.step_id)

            return Result.fail(err)

        return Result.ok(transport)

    def _resolve_flow_id(self, params: dict[str, Any], flow_keys: list[str]) -> str:
        """Select explicit flowId or first configured flow."""
        explicit = str(params.get("flowId") or params.get("flow_id") or "").strip()

        return explicit if explicit else (flow_keys[0] if flow_keys else "")

    def execute(self, context: StepContext, params: dict[str, Any]) -> Result[StepOutput]:
        """Execute declarative XPath flow step adhering to <= 15 line limit."""
        cfg_raw = str(params.get("flowConfigPath") or XPathFlowConstants.DEFAULT_FLOW_CONFIG_PATH)
        doc_res = load_xpath_flow_config(Path(cfg_raw))
        trans_res = self._resolve_transport(context)
        if doc_res.has_error or trans_res.has_error:
            return Result.fail(doc_res.error if doc_res.has_error else trans_res.error)

        flow_id = self._resolve_flow_id(params, list(doc_res.value.flows.keys()))
        run_res = XPathFlowEngine(doc_res.value, trans_res.value, context.logger).run_flow(flow_id, context.get_value("flow_vars"))
        if run_res.has_error:
            return Result.fail(run_res.error)

        return Result.ok(StepOutput(self.step_id, True, f"Flow '{flow_id}' completed {run_res.value} step(s) (dry_run={context.is_dry_run})", 0, run_res.value))
