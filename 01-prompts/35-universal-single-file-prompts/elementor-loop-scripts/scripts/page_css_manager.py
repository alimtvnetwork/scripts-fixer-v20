"""Color-grouped WordPress body-class CSS builder enforcing zero '!important'."""
from __future__ import annotations

from scripts.app_errors import AppError, ErrorCodeType, Result
from scripts.core_constants import CssConstants


class ScopedCssBuilder:
    """Builds and adds scoped CSS blocks cleanly using WordPress body classes."""

    @staticmethod
    def format_declarations(declarations: dict[str, str]) -> Result[str]:
        """Format CSS properties and reject forbidden !important overrides."""
        joined = " ".join(declarations.values()).lower()
        if CssConstants.FORBIDDEN_IMPORTANT in joined:
            return Result.fail(AppError(ErrorCodeType.CSS_IMPORTANT_FORBIDDEN, "Do not use '!important'; use body-class specificity."))

        lines = "\n".join(f"  {prop}: {val};" for prop, val in declarations.items())

        return Result.ok(lines)

    @classmethod
    def add_scoped_rules(
        cls, existing_css: str, selector: str, declarations: dict[str, str], color_token: str = ""
    ) -> Result[str]:
        """Add color-grouped body-class CSS rules to existing stylesheet text."""
        decl_res = cls.format_declarations(declarations)
        if decl_res.is_failure:
            return Result.fail(decl_res.error)

        header = f"/* === Color Token Group: {color_token} === */\n" if color_token else ""
        block = f"{header}{selector} {{\n{decl_res.value}\n}}"
        clean = existing_css.strip()

        return Result.ok(f"{clean}\n\n{block}\n" if clean else f"{block}\n")

    @classmethod
    def build_page_selector(cls, page_id: int, raw_selector: str, is_homepage: bool) -> str:
        """Build WordPress body-class selector cleanly beating Elementor defaults."""
        prefix = CssConstants.BODY_HOME_SELECTOR if is_homepage else f"{CssConstants.BODY_PAGE_ID_PREFIX}{page_id}"

        return f"{prefix} {raw_selector.strip()}"
