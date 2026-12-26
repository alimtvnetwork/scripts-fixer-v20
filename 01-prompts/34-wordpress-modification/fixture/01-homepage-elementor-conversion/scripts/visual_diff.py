"""scripts/visual_diff.py — Playwright headless screenshot capture (NEVER Selenium) and pixel diffing."""

from pathlib import Path
from PIL import Image, ImageChops


def capture_screenshot_headless(url: str, output_png: Path, width: int = 1920, height: int = 1080) -> bool:
    """Capture scroll-hydrated page screenshot using Playwright Chromium."""
    try:
        from playwright.sync_api import sync_playwright

        output_png.parent.mkdir(parents=True, exist_ok=True)
        with sync_playwright() as pw:
            browser = pw.chromium.launch(headless=True)
            try:
                ctx = browser.new_context(viewport={"width": width, "height": height})
                ctx.add_init_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined});")
                page = ctx.new_page()
                page.goto(url, wait_until="domcontentloaded", timeout=30000)
                page.wait_for_selector("body", timeout=15000)
                page.screenshot(path=str(output_png), full_page=True)
            finally:
                browser.close()
        return output_png.exists() and output_png.stat().st_size > 0
    except Exception:
        return False


def compute_visual_diff(img_a_path: Path, img_b_path: Path, diff_output_path: Path) -> float:
    if not img_a_path.exists() or not img_b_path.exists():
        return 100.0
    im_a = Image.open(img_a_path).convert("RGB")
    im_b = Image.open(img_b_path).convert("RGB").resize(im_a.size)
    diff = ImageChops.difference(im_a, im_b)
    diff.save(diff_output_path)
    stat = sum(diff.convert("L").getdata())
    max_stat = 255 * im_a.size[0] * im_a.size[1]
    divergence_percent = round((stat / max_stat) * 100, 2)
    return divergence_percent
