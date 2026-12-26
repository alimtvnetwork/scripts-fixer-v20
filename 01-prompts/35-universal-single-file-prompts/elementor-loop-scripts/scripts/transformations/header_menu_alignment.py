"""
TRANSFORMATION STEP: header_menu_alignment
================================================================================
PURPOSE: Add desktop header mega-menu width, viewport centering, and single-line nav rules.
================================================================================
"""
from __future__ import annotations

from typing import Any
from scripts.app_errors import AppError, ErrorCodeType, Result
from scripts.core_constants import CssConstants
from scripts.core_enums import TransformActionType
from scripts.elementor_component_modifier import ElementorAstModifier
from scripts.page_css_manager import ScopedCssBuilder
from scripts.transform_protocol import TransformContext, register_transform


@register_transform("HeaderMenuAlignmentTransform")
class HeaderMenuAlignmentTransform:
    """Aligns header mega-menu width, viewport centering, and single-line nav links."""

    step_id: str = TransformActionType.ALIGN_MENU.value
    action_type: TransformActionType = TransformActionType.ALIGN_MENU
    description: str = "Adds centered desktop header mega-menu geometry rules"

    def compile(self, context: TransformContext) -> Result[bool]:
        """Verify valid positive page ID before adding menu alignment styles."""
        if context.page_id <= 0:
            return Result.fail(AppError(ErrorCodeType.STEP_INVALID_CONFIG, "Positive page_id required."))

        return Result.ok(True)

    def modify_ast(self, ast: list[dict[str, Any]], context: TransformContext) -> Result[list[dict[str, Any]]]:
        """Leave page body AST unchanged during navigation CSS step."""
        return Result.ok(ast)

    def modify_css(self, existing_css: str, context: TransformContext) -> Result[str]:
        """Add scoped header mega-menu width and viewport centering CSS rules."""
        selector = ScopedCssBuilder.build_page_selector(
            context.page_id, CssConstants.SELECTOR_NAV_SUBMENU, context.is_homepage
        )
        rules = {
            CssConstants.PROP_WIDTH: CssConstants.VAL_MENU_WIDTH,
            CssConstants.PROP_LEFT: CssConstants.VAL_HALF_WIDTH,
            CssConstants.PROP_TRANSFORM: CssConstants.VAL_CENTER_X,
        }

        return ScopedCssBuilder.add_scoped_rules(existing_css, selector, rules, color_token=CssConstants.TOKEN_HEADER_MENU)

    def validate(self, ast: list[dict[str, Any]]) -> Result[bool]:
        """Validate AST structure using ElementorAstModifier."""
        return ElementorAstModifier.validate_nodes(ast)
