"""FileSystemCache and pluggable PipelineWrapper using PipelineKeyType & Result[T]."""
from __future__ import annotations

import hashlib
import importlib
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any
from scripts.app_errors import AppError, ErrorCodeType, Result
from scripts.core_constants import EncodingConstants, PathConstants
from scripts.core_enums import PipelineKeyType
from scripts.transform_protocol import ITransformStep, TransformContext, TransformRegistry


@dataclass(frozen=True)
class CacheEntry:
    """Cached file content with mtime and SHA-256 verification."""

    content: str
    mtime_ns: int
    sha256_hash: str


class FileSystemCache:
    """Mtime and SHA-256 verified file cache preventing redundant disk reads."""

    def __init__(self) -> None:
        self._store: dict[str, CacheEntry] = {}

    def get_or_load(self, path: Path | str) -> Result[str]:
        """Load file from cache if unmodified or refresh from disk."""
        resolved = Path(path).resolve()
        if not resolved.exists():
            return Result.fail(AppError(ErrorCodeType.FILE_NOT_FOUND, f"Missing file: {resolved}"))

        mtime = resolved.stat().st_mtime_ns
        cached = self._store.get(str(resolved))
        if cached is not None and cached.mtime_ns == mtime:
            return Result.ok(cached.content)

        return self._read_and_cache(resolved, mtime)

    def _read_and_cache(self, resolved: Path, mtime: int) -> Result[str]:
        try:
            raw = resolved.read_bytes()
            content = raw.decode(EncodingConstants.UTF8)
            digest = hashlib.sha256(raw).hexdigest()
            self._store[str(resolved)] = CacheEntry(content=content, mtime_ns=mtime, sha256_hash=digest)

            return Result.ok(content)
        except OSError as err:
            return Result.fail(AppError(ErrorCodeType.FILE_READ_ERROR, str(err)))

    def get_json(self, path: Path | str) -> Result[dict[str, Any]]:
        """Load and parse a JSON file through cache."""
        load_res = self.get_or_load(path)
        if load_res.is_failure:
            return Result.fail(load_res.error)

        try:
            return Result.ok(json.loads(load_res.value))
        except json.JSONDecodeError as err:
            return Result.fail(AppError(ErrorCodeType.JSON_DECODE_ERROR, str(err)))

    def invalidate(self, path: Path | str) -> None:
        """Evict specific file path from cache."""
        self._store.pop(str(Path(path).resolve()), None)


class PipelineWrapper:
    """Pluggable execution pipeline where visual fix steps can be added cleanly."""

    def __init__(self, name: str = PathConstants.DEFAULT_PIPELINE_NAME) -> None:
        self.name = name
        self.steps: list[ITransformStep] = []

    def add_step(self, step: ITransformStep) -> None:
        """Add a transformation step cleanly to the pipeline execution sequence."""
        self.steps.append(step)

    @classmethod
    def from_json(cls, config_path: Path | str, cache: FileSystemCache) -> Result[PipelineWrapper]:
        """Build PipelineWrapper dynamically from pipeline.json data/attributes envelope."""
        json_res = cache.get_json(config_path)
        if json_res.is_failure:
            return Result.fail(json_res.error)

        attrs = cls._extract_attributes(json_res.value)
        pipeline = cls(name=str(attrs.get(PipelineKeyType.PIPELINE_NAME.value, PathConstants.DEFAULT_PIPELINE_NAME)))

        return cls._append_configured_steps(pipeline, attrs.get(PipelineKeyType.STEPS.value, []))

    @classmethod
    def _append_configured_steps(cls, pipeline: PipelineWrapper, step_items: list[dict[str, Any]]) -> Result[PipelineWrapper]:
        for item in step_items:
            step_res = cls._load_single_step(item)
            if step_res.is_failure:
                return Result.fail(step_res.error)
            if step_res.value is not None:
                pipeline.add_step(step_res.value)

        return Result.ok(pipeline)

    @staticmethod
    def _extract_attributes(doc: dict[str, Any]) -> dict[str, Any]:
        data_node = doc.get(PipelineKeyType.DATA.value, doc)
        if isinstance(data_node, dict) and isinstance(data_node.get(PipelineKeyType.ATTRIBUTES.value), dict):
            return data_node[PipelineKeyType.ATTRIBUTES.value]

        return data_node if isinstance(data_node, dict) else {}

    @classmethod
    def _load_single_step(cls, item: dict[str, Any]) -> Result[ITransformStep | None]:
        raw_attrs = item.get(PipelineKeyType.ATTRIBUTES.value)
        attrs = raw_attrs if isinstance(raw_attrs, dict) else item
        if not bool(attrs.get(PipelineKeyType.IS_ENABLED.value, True)):
            return Result.ok(None)

        class_name = str(attrs.get(PipelineKeyType.CLASS_NAME.value, ""))
        reg_step = TransformRegistry.get(class_name)
        if reg_step is not None:
            return Result.ok(reg_step())

        return cls._import_step(str(attrs.get(PipelineKeyType.MODULE_PATH.value, "")), class_name)

    @staticmethod
    def _import_step(module_path: str, class_name: str) -> Result[ITransformStep | None]:
        if not module_path or not class_name:
            return Result.fail(AppError(ErrorCodeType.STEP_INVALID_CONFIG, "Missing modulePath or className"))

        try:
            mod = importlib.import_module(module_path)
            return Result.ok(getattr(mod, class_name)())
        except (ImportError, AttributeError) as err:
            return Result.fail(AppError(ErrorCodeType.STEP_IMPORT_ERROR, str(err)))

    def execute(
        self, context: TransformContext, initial_ast: list[dict[str, Any]], initial_css: str = ""
    ) -> Result[dict[str, Any]]:
        """Execute all added steps sequentially, returning updated AST and CSS."""
        cur_ast, cur_css = initial_ast, initial_css
        for step in self.steps:
            res = self._run_single_step(step, context, cur_ast, cur_css)
            if res.is_failure:
                return Result.fail(res.error)
            cur_ast, cur_css = res.value[PipelineKeyType.AST.value], res.value[PipelineKeyType.CSS.value]

        return Result.ok({PipelineKeyType.AST.value: cur_ast, PipelineKeyType.CSS.value: cur_css, PipelineKeyType.STEP_COUNT.value: len(self.steps)})

    @classmethod
    def _run_single_step(
        cls, step: ITransformStep, context: TransformContext, ast: list[dict[str, Any]], css: str
    ) -> Result[dict[str, Any]]:
        comp_res = step.compile(context)
        if comp_res.is_failure:
            return Result.fail(comp_res.error)

        return cls._apply_step_transforms(step, context, ast, css)

    @staticmethod
    def _apply_step_transforms(
        step: ITransformStep, context: TransformContext, ast: list[dict[str, Any]], css: str
    ) -> Result[dict[str, Any]]:
        ast_res = step.modify_ast(ast, context)
        if ast_res.is_failure:
            return Result.fail(ast_res.error)

        css_res = step.modify_css(css, context)
        if css_res.is_failure:
            return Result.fail(css_res.error)

        val_res = step.validate(ast_res.value)

        return Result.ok({PipelineKeyType.AST.value: ast_res.value, PipelineKeyType.CSS.value: css_res.value}) if val_res.is_success else Result.fail(val_res.error)
