"""Modular Elementor JSON component builders using ElementorKeyType and ElementorWidgetType enums."""
from __future__ import annotations

import uuid
from typing import Any
from scripts.core_constants import CssConstants
from scripts.core_enums import ElementorKeyType, ElementorWidgetType


def generate_element_id() -> str:
    """Return deterministic-length 7-char Elementor element identifier."""
    return uuid.uuid4().hex[:7]


def build_container(element_id: str, css_classes: str, custom_css: str, children: list[dict[str, Any]]) -> dict[str, Any]:
    """Build native Elementor Flexbox container dictionary."""
    return {
        ElementorKeyType.ID.value: generate_element_id(),
        ElementorKeyType.EL_TYPE.value: ElementorKeyType.EL_TYPE_CONTAINER.value,
        ElementorKeyType.IS_INNER.value: False,
        ElementorKeyType.SETTINGS.value: {
            ElementorKeyType.ELEMENT_ID.value: element_id,
            ElementorKeyType.CSS_CLASSES.value: css_classes,
            ElementorKeyType.CUSTOM_CSS.value: custom_css,
            ElementorKeyType.FLEX_DIRECTION.value: CssConstants.DEFAULT_FLEX_DIRECTION,
        },
        ElementorKeyType.ELEMENTS.value: children,
    }


def build_heading(title: str, header_size: str, element_id: str, css_classes: str) -> dict[str, Any]:
    """Build native Elementor heading widget dictionary."""
    return {
        ElementorKeyType.ID.value: generate_element_id(),
        ElementorKeyType.EL_TYPE.value: ElementorKeyType.EL_TYPE_WIDGET.value,
        ElementorKeyType.WIDGET_TYPE.value: ElementorWidgetType.HEADING.value,
        ElementorKeyType.SETTINGS.value: {
            ElementorKeyType.ELEMENT_ID.value: element_id,
            ElementorKeyType.CSS_CLASSES.value: css_classes,
            ElementorKeyType.TITLE.value: title,
            ElementorKeyType.HEADER_SIZE.value: header_size,
        },
    }


def build_button(text: str, url: str, button_type: str, element_id: str, css_classes: str) -> dict[str, Any]:
    """Build native Elementor button widget dictionary."""
    return {
        ElementorKeyType.ID.value: generate_element_id(),
        ElementorKeyType.EL_TYPE.value: ElementorKeyType.EL_TYPE_WIDGET.value,
        ElementorKeyType.WIDGET_TYPE.value: ElementorWidgetType.BUTTON.value,
        ElementorKeyType.SETTINGS.value: {
            ElementorKeyType.ELEMENT_ID.value: element_id,
            ElementorKeyType.CSS_CLASSES.value: css_classes,
            ElementorKeyType.TEXT.value: text,
            ElementorKeyType.LINK.value: {ElementorKeyType.URL.value: url},
            ElementorKeyType.BUTTON_TYPE.value: button_type,
        },
    }
