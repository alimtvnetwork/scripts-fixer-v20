"""
TRANSFORMATION STEP: color_token_grouping
================================================================================
PURPOSE: Add color-token grouped WordPress body-class CSS rules without !important.
================================================================================
"""
from __future__ import annotations

from typing import Any
from scripts.app_errors import AppError, ErrorCodeType, Result
from scripts.core_constants import CssConstants
from scripts.core_enums import PipelineKeyType, TransformActionType
from scripts.elementor_component_modifier import ElementorAstModifier
from scripts.page_css_manager import ScopedCssBuilder
from scripts.transform_protocol import TransformContext, register_transform


@register_transform("ColorTokenGroupingTransform")
class ColorTokenGroupingTransform:
    """Adds color-token grouped WordPress body-class CSS rules cleanly."""

    step_id: str = TransformActionType.MODIFY_CSS.value
    action_type: TransformActionType = TransformActionType.MODIFY_CSS
    description: str = "Adds color-token grouped CSS rules using body-class specificity"

    def compile(self, context: TransformContext) -> Result[bool]:
        """Confirm context defines valid page_id."""
        if context.page_id <= 0:
            return Result.fail(AppError(ErrorCodeType.STEP_INVALID_CONFIG, "Positive page_id required."))

        return Result.ok(True)

    def modify_ast(self, ast: list[dict[str, Any]], context: TransformContext) -> Result[list[dict[str, Any]]]:
        """Leave AST unchanged during CSS grouping step."""
        return Result.ok(ast)

    def modify_css(self, existing_css: str, context: TransformContext) -> Result[str]:
        """Add button text-transform override and color-token group to page CSS."""
        selector = ScopedCssBuilder.build_page_selector(
            context.page_id, CssConstants.SELECTOR_ELEMENTOR_BTN, context.is_homepage
        )
        default_rules = {CssConstants.PROP_TEXT_TRANSFORM: CssConstants.VAL_NONE}
        rules = dict(context.params.get(PipelineKeyType.CSS_RULES.value, default_rules))
        token = str(context.params.get(PipelineKeyType.COLOR_TOKEN.value, CssConstants.TOKEN_CTA_BUTTON))

        return ScopedCssBuilder.add_scoped_rules(existing_css, selector, rules, color_token=token)

    def validate(self, ast: list[dict[str, Any]]) -> Result[bool]:
        """Validate AST structure via ElementorAstModifier."""
        return ElementorAstModifier.validate_nodes(ast)
