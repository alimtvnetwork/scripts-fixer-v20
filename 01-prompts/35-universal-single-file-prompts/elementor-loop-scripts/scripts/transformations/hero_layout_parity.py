"""
TRANSFORMATION STEP: hero_layout_parity
================================================================================
PURPOSE: Apply Elementor Flexbox container settings cleanly inside _elementor_data.
================================================================================
"""
from __future__ import annotations

from typing import Any
from scripts.app_errors import AppError, ErrorCodeType, Result
from scripts.core_constants import CssConstants
from scripts.core_enums import ElementorKeyType, PipelineKeyType, TransformActionType
from scripts.elementor_component_modifier import ElementorAstModifier
from scripts.transform_protocol import TransformContext, register_transform


@register_transform("HeroLayoutParityTransform")
class HeroLayoutParityTransform:
    """Updates hero Elementor container Flexbox settings safely via ElementorAstModifier."""

    step_id: str = TransformActionType.MODIFY_AST.value
    action_type: TransformActionType = TransformActionType.MODIFY_AST
    description: str = "Applies Flexbox spacing and layout settings to hero container"

    def compile(self, context: TransformContext) -> Result[bool]:
        """Verify AST list parameters before patching hero node."""
        if context.page_id <= 0:
            return Result.fail(AppError(ErrorCodeType.STEP_INVALID_CONFIG, "Positive page_id required."))

        return Result.ok(True)

    def modify_ast(self, ast: list[dict[str, Any]], context: TransformContext) -> Result[list[dict[str, Any]]]:
        """Patch hero container Flexbox settings when target ID is specified in context."""
        target_id = str(context.params.get(PipelineKeyType.HERO_ELEMENT_ID.value, ""))
        if not target_id:
            return Result.ok(ast)

        default_patch = {ElementorKeyType.FLEX_DIRECTION.value: CssConstants.DEFAULT_FLEX_DIRECTION}
        patch = dict(context.params.get(PipelineKeyType.HERO_PATCH.value, default_patch))

        return ElementorAstModifier.patch_elements_list(ast, target_id, patch)

    def modify_css(self, existing_css: str, context: TransformContext) -> Result[str]:
        """Preserve existing CSS unchanged during AST pass."""
        return Result.ok(existing_css)

    def validate(self, ast: list[dict[str, Any]]) -> Result[bool]:
        """Validate resulting Elementor AST nodes."""
        return ElementorAstModifier.validate_nodes(ast)
