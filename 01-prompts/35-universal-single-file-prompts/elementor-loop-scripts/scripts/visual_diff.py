"""Pillow pixel-by-pixel visual diff comparator returning Result[VisualDiffResult]."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from PIL import Image, ImageChops
from scripts.app_errors import AppError, ErrorCodeType, Result
from scripts.core_constants import DiffConstants


@dataclass(frozen=True)
class VisualDiffResult:
    """Measured visual similarity metrics for one viewport screenshot pair."""

    viewport_id: str
    diff_percent: float
    is_passed: bool
    is_quick_match: bool
    diff_image_path: Path


def pad_to_common_bounds(img_a: Image.Image, img_b: Image.Image) -> tuple[Image.Image, Image.Image]:
    """Align two screenshots onto matching RGBA canvas sizes without scaling artifacts."""
    width = max(img_a.width, img_b.width)
    height = max(img_a.height, img_b.height)
    canvas_a = Image.new("RGBA", (width, height), DiffConstants.WHITE_RGBA)
    canvas_b = Image.new("RGBA", (width, height), DiffConstants.WHITE_RGBA)
    canvas_a.paste(img_a.convert("RGBA"), (0, 0))
    canvas_b.paste(img_b.convert("RGBA"), (0, 0))

    return canvas_a, canvas_b


def _calculate_diff_percentage(raw_diff: Image.Image) -> float:
    threshold = DiffConstants.CHANNEL_DELTA_THRESHOLD
    pixels = raw_diff.getdata()
    changed = sum(1 for r, g, b in pixels if r > threshold or g > threshold or b > threshold)

    return round((changed / max(len(pixels), 1)) * 100.0, 3)


def compute_visual_diff(
    base_png: Path, target_png: Path, diff_out: Path, viewport_id: str,
    tolerance_pct: float = DiffConstants.PASS_TOLERANCE_PERCENT,
) -> Result[VisualDiffResult]:
    """Calculate pixel diff percentage using DiffConstants and generate red heatmap overlay."""
    if not base_png.is_file() or not target_png.is_file():
        return Result.fail(AppError(ErrorCodeType.FILE_NOT_FOUND, "Base or Elementor screenshot missing."))

    img_a, img_b = pad_to_common_bounds(Image.open(base_png), Image.open(target_png))
    raw_diff = ImageChops.difference(img_a, img_b).convert("RGB")
    diff_pct = _calculate_diff_percentage(raw_diff)
    save_diff_overlay(raw_diff, img_a.size, diff_out)

    return Result.ok(VisualDiffResult(viewport_id, diff_pct, diff_pct <= tolerance_pct, (100.0 - diff_pct) >= DiffConstants.QUICK_MATCH_THRESHOLD_PERCENT, diff_out))


def save_diff_overlay(raw_diff: Image.Image, size: tuple[int, int], diff_out: Path) -> None:
    """Render red visual highlight overlay onto dark background canvas."""
    overlay = Image.new("RGB", size, DiffConstants.DARK_BG_RGB)
    highlight = Image.new("RGB", size, DiffConstants.HIGHLIGHT_RED_RGB)
    threshold = DiffConstants.CHANNEL_DELTA_THRESHOLD
    mask = raw_diff.convert("L").point(lambda p: 220 if p > threshold else 0)
    overlay.paste(highlight, mask=mask)
    diff_out.parent.mkdir(parents=True, exist_ok=True)
    overlay.save(diff_out)


def prune_old_iterations(checks_slug_dir: Path) -> None:
    """Remove stale temporary iteration-* screenshots while keeping latest triples."""
    for iter_dir in checks_slug_dir.glob(DiffConstants.ITERATION_GLOB):
        if not iter_dir.is_dir():
            continue
        for child in iter_dir.glob(DiffConstants.PNG_GLOB):
            child.unlink()
        iter_dir.rmdir()
