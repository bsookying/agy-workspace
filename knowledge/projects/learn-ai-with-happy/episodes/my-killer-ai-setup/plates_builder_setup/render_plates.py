"""Render all 19 1920x1080 builder-setup HTML/CSS studio plates into ../media/ via Playwright Chromium."""

from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright

PLATES_DIR = Path(__file__).resolve().parent
MEDIA_DIR = PLATES_DIR.parent / "media"

PLATES = [
    "plate_h1_file_chaos",
    "plate_h2_messy_vs_okf",
    "plate_h3_five_steps_map",
    "plate_s1_three_build_methods",
    "plate_s1_inputs_outputs",
    "plate_s1_data_vs_tools",
    "plate_s1_guardrails_dod",
    "plate_s2_grounding_wins",
    "plate_s3_okf_folder",
    "plate_s3_nlm_install",
    "plate_s3_nlm_auth_check",
    "plate_s3_skill_anatomy",
    "plate_s3_skill_symmetry",
    "plate_s4_env_security",
    "plate_s5_adk_install",
    "plate_s5_agent_py",
    "plate_s5_adk_run",
    "plate_w1_studio_vs_pipeline",
    "plate_w2_five_step_recap",
]


def main() -> None:
    MEDIA_DIR.mkdir(parents=True, exist_ok=True)
    overflow_warnings = []
    with sync_playwright() as p:
        browser = None
        for kwargs in (
            {"channel": "chrome", "headless": True},
            {"channel": "msedge", "headless": True},
            {"headless": True},
        ):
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

            # Check for vertical/horizontal overflow on .canvas or clipped containers
            overflow = page.evaluate("""() => {
                const canvas = document.querySelector('.canvas');
                const issues = [];
                if (canvas) {
                    if (canvas.scrollHeight > canvas.clientHeight + 2) {
                        issues.push(`canvas scrollHeight ${canvas.scrollHeight} > ${canvas.clientHeight}`);
                    }
                    if (canvas.scrollWidth > canvas.clientWidth + 2) {
                        issues.push(`canvas scrollWidth ${canvas.scrollWidth} > ${canvas.clientWidth}`);
                    }
                }
                for (const el of document.querySelectorAll('.glass-card, .term-window, .term-body, .window-card')) {
                    if (el.scrollHeight > el.clientHeight + 4) {
                        issues.push(`${el.className} vertical overflow ${el.scrollHeight}>${el.clientHeight}`);
                    }
                    if (el.scrollWidth > el.clientWidth + 4) {
                        issues.push(`${el.className} horizontal overflow ${el.scrollWidth}>${el.clientWidth}`);
                    }
                }
                return issues;
            }""")
            if overflow:
                overflow_warnings.append((name, overflow))

            page.screenshot(path=str(out_path), full_page=False)
            with Image.open(out_path) as im:
                w, h = im.size
            if (w, h) != (1920, 1080):
                raise ValueError(f"{out_path.name} rendered at {w}x{h}, expected 1920x1080")
            status = "WARN" if overflow else "OK"
            print(f"[{status}] {out_path.name} ({w}x{h}, {out_path.stat().st_size:,} bytes)")
            for issue in overflow:
                print(f"       -> {issue}")
        browser.close()

    print(f"\nRendered {len(PLATES)}/{len(PLATES)} plates to {MEDIA_DIR}")
    if overflow_warnings:
        print(f"Overflow warnings in {len(overflow_warnings)} plate(s).")
    else:
        print("Zero overflow/clipping detected across all 19 plates!")


if __name__ == "__main__":
    main()
