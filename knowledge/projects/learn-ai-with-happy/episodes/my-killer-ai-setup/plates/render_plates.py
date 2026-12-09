"""Render all 1920x1080 HTML/CSS studio plates into ../media/ via Playwright Chromium."""

from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright

PLATES_DIR = Path(__file__).resolve().parent
MEDIA_DIR = PLATES_DIR.parent / "media"

PLATES = [
    "plate_01_10_vs_100",
    "plate_02_four_pillars",
    "plate_03_prompt_formula",
    "plate_04_rule_of_three_gems",
    "plate_05_3_schedules",
    "plate_06_pro_dual_pool",
    "plate_07_meta_reference_nb",
    "plate_08_four_day_challenge",
    "plate_09_part2_bridge",
]


def main() -> None:
    MEDIA_DIR.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = None
        for kwargs in ({"channel": "chrome", "headless": True}, {"channel": "msedge", "headless": True}, {"headless": True}):
            try:
                browser = p.chromium.launch(**kwargs)
                break
            except Exception:
                continue
        if browser is None:
            raise RuntimeError("Could not launch Chromium/Chrome/Edge via Playwright")
        page = browser.new_page(viewport={"width": 1920, "height": 1080}, device_scale_factor=1)
        for name in PLATES:
            html_path = PLATES_DIR / f"{name}.html"
            out_path = MEDIA_DIR / f"{name}.png"
            if not html_path.exists():
                raise FileNotFoundError(f"Missing plate HTML: {html_path}")
            page.goto(html_path.as_uri(), wait_until="networkidle")
            page.screenshot(path=str(out_path), full_page=False)
            with Image.open(out_path) as im:
                w, h = im.size
            if (w, h) != (1920, 1080):
                raise ValueError(f"{out_path.name} rendered at {w}x{h}, expected 1920x1080")
            print(f"[OK] {out_path.name} ({w}x{h}, {out_path.stat().st_size:,} bytes)")
        browser.close()


if __name__ == "__main__":
    main()
