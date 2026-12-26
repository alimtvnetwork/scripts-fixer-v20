"""Inspect rendered HTML DOM layout and header menu structure from our Base website."""
from __future__ import annotations

import json
from html.parser import HTMLParser
from pathlib import Path
from typing import Final
from scripts.app_errors import AppError, ErrorCodeType, Result
from scripts.core_constants import EncodingConstants, PathConstants
from scripts.core_enums import CssSourceType, DomAttrType, DomTagType

TARGET_TAGS: Final[frozenset[str]] = frozenset(DomTagType.all_values())


class LayoutStructureParser(HTMLParser):
    """Collect semantic header, nav, section, and heading class inventories."""

    def __init__(self) -> None:
        super().__init__()
        self.nodes: list[dict[str, str]] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        """Record target layout DOM nodes with their inferred CSS source layer."""
        if tag not in TARGET_TAGS:
            return

        attr_map = dict(attrs)
        is_header_nav = tag in {DomTagType.HEADER.value, DomTagType.NAV.value}
        layer = CssSourceType.THEME_BUILDER if is_header_nav else CssSourceType.SECTION_CONTAINER
        self.nodes.append({
            DomAttrType.TAG.value: tag,
            DomAttrType.ID.value: attr_map.get(DomAttrType.ID.value) or "",
            DomAttrType.CLASS.value: attr_map.get(DomAttrType.CLASS.value) or "",
            DomAttrType.CSS_SOURCE_LAYER.value: layer.value,
        })


def extract_and_save_dom_layout(html_text: str, slug: str, out_dir: Path | None = None) -> Result[Path]:
    """Parse HTML layout skeleton from our Base website and write under data/sections/."""
    parser = LayoutStructureParser()
    parser.feed(html_text)
    target_dir = out_dir or Path(PathConstants.SECTIONS_DIR)
    target_dir.mkdir(parents=True, exist_ok=True)
    out = target_dir / f"{slug}.json"
    try:
        out.write_text(json.dumps(parser.nodes, indent=2), encoding=EncodingConstants.UTF8)
        return Result.ok(out)
    except OSError as err:
        return Result.fail(AppError(ErrorCodeType.FILE_READ_ERROR, str(err)))
