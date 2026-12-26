"""Pluggable transformation step protocol, execution context, and registry."""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Callable, Protocol, TypeVar
from scripts.app_errors import Result


@dataclass
class TransformContext:
    """Execution context passed sequentially through added transformation steps."""

    site_url: str
    page_id: int
    page_slug: str
    cache: Any
    is_homepage: bool = False
    is_dry_run: bool = False
    has_cache: bool = True
    params: dict[str, Any] = field(default_factory=dict)


class ITransformStep(Protocol):
    """Contract for modular transformation steps added to PipelineWrapper."""

    step_id: str
    description: str

    def compile(self, context: TransformContext) -> Result[bool]:
        """Verify preconditions and required step parameters."""
        ...

    def modify_ast(self, ast: list[dict[str, Any]], context: TransformContext) -> Result[list[dict[str, Any]]]:
        """Apply Elementor AST updates and return updated list."""
        ...

    def modify_css(self, existing_css: str, context: TransformContext) -> Result[str]:
        """Add or update scoped CSS rules and return updated CSS text."""
        ...

    def validate(self, ast: list[dict[str, Any]]) -> Result[bool]:
        """Validate resulting Elementor AST integrity."""
        ...


TStep = TypeVar("TStep", bound=type)


class TransformRegistry:
    """Registry maintaining available pluggable transformation step classes."""

    _registry: dict[str, type] = {}

    @classmethod
    def register(cls, name: str, step_class: type) -> None:
        """Register step implementation by class name."""
        cls._registry[name] = step_class

    @classmethod
    def get(cls, name: str) -> type | None:
        """Lookup registered step class by name."""
        return cls._registry.get(name)

    @classmethod
    def list_registered(cls) -> list[str]:
        """Return sorted names of registered transformation steps."""
        return sorted(cls._registry.keys())


def register_transform(name: str) -> Callable[[TStep], TStep]:
    """Decorator registering an ITransformStep implementation under a unique name."""

    def decorator(cls: TStep) -> TStep:
        TransformRegistry.register(name, cls)
        return cls

    return decorator
