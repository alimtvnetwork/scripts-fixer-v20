"""Safe Elementor _elementor_data AST modifier using ElementorKeyType enums and Result[T]."""
from __future__ import annotations

import json
from typing import Any
from scripts.app_errors import AppError, ErrorCodeType, Result
from scripts.backup_manager import validate_elementor_ast
from scripts.core_enums import ElementorKeyType


class ElementorAstModifier:
    """Surgical Elementor JSON AST walker preserving visual editor compatibility."""

    @classmethod
    def _is_matching_node(cls, node: dict[str, Any], target_id: str) -> bool:
        if node.get(ElementorKeyType.ID.value) == target_id:
            return True

        settings = node.get(ElementorKeyType.SETTINGS.value, {})

        return settings.get(ElementorKeyType.ELEMENT_ID.value) == target_id

    @classmethod
    def _patch_recursive(cls, elements: list[dict[str, Any]], target_id: str, patch: dict[str, Any]) -> bool:
        for node in elements:
            if cls._is_matching_node(node, target_id):
                node.setdefault(ElementorKeyType.SETTINGS.value, {}).update(patch)
                return True

            if cls._patch_recursive(node.get(ElementorKeyType.ELEMENTS.value, []), target_id, patch):
                return True

        return False

    @classmethod
    def validate_nodes(cls, ast: list[dict[str, Any]]) -> Result[bool]:
        """Validate Elementor AST list items contain required ID key."""
        if not isinstance(ast, list):
            return Result.fail(AppError(ErrorCodeType.AST_INVALID, "AST root must be a list."))

        for node in ast:
            if not isinstance(node, dict) or ElementorKeyType.ID.value not in node:
                return Result.fail(AppError(ErrorCodeType.AST_INVALID, "Elementor node missing 'id'."))

        return Result.ok(True)

    @classmethod
    def patch_elements_list(
        cls, elements: list[dict[str, Any]], target_id: str, patch: dict[str, Any]
    ) -> Result[list[dict[str, Any]]]:
        """Apply Flexbox or widget settings patch and return updated AST list."""
        cloned = json.loads(json.dumps(elements))
        has_patched = cls._patch_recursive(cloned, target_id, patch)
        if not has_patched:
            return Result.fail(AppError(ErrorCodeType.NOT_FOUND, f"Elementor node '{target_id}' not found."))

        return Result.ok(cloned)

    @classmethod
    def apply_ast_patch_json(cls, ast_json_str: str, target_id: str, patch: dict[str, Any]) -> Result[str]:
        """Validate JSON AST, apply settings patch, and return re-validated JSON string."""
        parsed_res = validate_elementor_ast(ast_json_str)
        if parsed_res.is_failure:
            return Result.fail(parsed_res.error)

        patched_res = cls.patch_elements_list(parsed_res.value, target_id, patch)
        if patched_res.is_failure:
            return Result.fail(patched_res.error)

        serialized = json.dumps(patched_res.value, ensure_ascii=False)
        check_res = validate_elementor_ast(serialized)

        return Result.ok(serialized) if check_res.is_success else Result.fail(check_res.error)
