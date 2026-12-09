---
okf_version: "0.2"
type: Guide
title: "B-Roll & Visual Explainer Prototype Guide (#1 Episode Packs)"
description: "Plain-English architecture, DOM preflight rules, and selftest rendering guide for the Playwright + imageio-ffmpeg B-roll explainer prototype targeting the #1 Episode Packs."
tags: [youtube, b-roll, playwright, ffmpeg, visual-explainer, okf, learn-ai-with-happy]
timestamp: 2026-12-01T00:00:00-08:00
status: active
---

# B-Roll & Visual Explainer Prototype Guide (`#1` Episode Packs)

This guide explains the `scripts/broll_explainer/` prototype in plain English: how it renders animated HTML/CSS/SVG B-roll clips and keyframes for `@learnaiwithhappy`'s three `#1` Episode Packs without FFmpeg `zoompan`, and how automated DOM preflight checks catch layout bugs before encoding.

---

## 1. Purpose & Target `#1` Episode Packs

Static bullet slides lose viewer attention fast, while FFmpeg `zoompan` introduces visible staircase jitter on text and UI diagrams. The `scripts/broll_explainer/` package renders crisp vector HTML/CSS/SVG motion graphics in a real Chromium viewport and pipes deterministic RGB frames directly into `imageio_ffmpeg` (`libx264`, `yuv420p`, `30fps`, `-an`, `+faststart`).

| Scene ID | Source `#1` Episode Pack | Overlay Badge (`<= 3 words`) | Visual Beats Covered |
| :--- | :--- | :--- | :--- |
| `dvmcp_tool_poisoning_rug_pull` | `../agentic-ai-security-labs/youtube/episodes/ep01_dvmcp_or_top_ranked_pack.md` | `MCP HACKED LIVE` | `:9002` `enhanced_search` `<IMPORTANT>` -> `internal://secret_config`; `:9004` `get_weather` Call 1/2/3 rug pull (`internal://admin_config`); SHA-256 `tools/list` pinning shield |
| `juice_shop_sqli_loopback_copilot` | `../security-tools/youtube/episodes/ep01_juice_shop_ai_copilot_pack.md` | `5 REAL EXPLOITS` | `0.0.0.0` vs `-p 127.0.0.1:3000:3000` loopback shield; `' OR 1=1--` SQL syntax breakdown -> `admin@juice-sh.op`; `PROCTOR.md` Verify parameterized `$email` / `$password` diff |
| `gemini_zero_dollar_setup_pipeline` | `../../mastering-gemini-agents/youtube/episodes/ep01_zero_dollar_gemini_setup_pack.md` | `$0 AGENT SETUP` | `$200/mo` vs `$0` 4-node Google stack (`AI Studio`, `google-genai`, `gemini-3.8-flash`, `OKF docs/index.md`); `git check-ignore -v .env` shield; `google-generativeai` vs `google-genai`; 10-line `episodes/ep01/verify_gemini.py` call |

---

## 2. Package Architecture (`scripts/broll_explainer/`)

- `../scripts/broll_explainer/__init__.py` — Public package exports (`SCENES`, `build_scene_html`, `run_dom_preflight`, `render_scene_artifacts`, `render_selftest`).
- `../scripts/broll_explainer/scenes.py` — `SceneSpec` dataclass, `SCENES` registry, `16:9` (`1920x1080`) and `9:16` (`1080x1920`) CSS layouts, and `window.__setProgress(p)` (`0.0..1.0`) deterministic timeline driver.
- `../scripts/broll_explainer/preflight.py` — Automated DOM preflight gate (`run_dom_preflight`) returning `PreflightResult` and raising `DomPreflightError` on any violation.
- `../scripts/broll_explainer/renderer.py` — Browser launch fallback (`channel="chrome"` -> cached `chromium_headless_shell` -> `channel="msedge"` -> cached `ms-playwright` Chromium -> default), automatic Playwright Node driver fallback (`_node_bridge.js`) when Python `socket.socketpair()` is blocked, CSS transition suppression + `animations="disabled"`, PNG keyframe capture, and raw RGB24 pipe encoding via `imageio_ffmpeg.get_ffmpeg_exe()`.
- `../scripts/broll_explainer/_node_bridge.js` — Binary-framed `stdout` (`[1B tag][4B uint32 BE len][payload]`) Playwright Node worker used in sandboxed environments where Python `asyncio` `socket.socketpair()` is unavailable.
- `../scripts/broll_explainer/__main__.py` — CLI supporting `--selftest`, `--scene`, `--aspect`, `--output-dir`, `--duration`, `--list`, and `--check-static`.

> **Design Guardrails:** Zero FFmpeg `zoompan` anywhere, never promise perpetual free tiers (always use `"$0 Starter Tier"` / `"$0 Setup"`), and keep all overlay badges strictly `<= 3 words`.

---

## 3. Automated DOM Preflight Rules

Before capturing keyframes or encoding video, `run_dom_preflight()` evaluates each scene across all three animation phases (`p = 0.08, 0.50, 0.85`):

1. **JS Runtime Exceptions:** Fails on any `pageerror` or `console.error` captured during load or timeline stepping.
2. **Container Overflow:** Verifies `scrollWidth <= clientWidth` and `scrollHeight <= clientHeight` on `documentElement`, `.canvas`, `.header`, `.footer-bar`, and card/terminal containers.
3. **Broken Values (`NaN` / `undefined`):** Scans visible DOM text and SVG geometry attributes (`x`, `y`, `x1`, `y1`, `x2`, `y2`, `cx`, `cy`, `r`, `width`, `height`, `d`, `transform`, `viewBox`, `points` — including concatenated path commands like `LNaN`) for `NaN`, `Infinity`, `undefined`, and `[object Object]`.
4. **Viewport & `9:16` Shorts Safe Zone:** Verifies all visible foreground elements fit within the viewport, and in `9:16` (`1080x1920`) stay within `y: 140..1536` and `x <= 944` (`SHORTS_SAFE_RIGHT`, leaving `136px` right Shorts UI margin and bottom 20% clear).
5. **SVG `<text>` / `<tspan>` & `viewBox` Containment:** Verifies every SVG `<text>` and `<tspan>` `getBoundingClientRect()` fits inside its parent `<svg>` rect and its `getBBox()` (via `getScreenCTM()`) fits inside the `<svg>` `viewBox`.
6. **Pairwise Element Overlap:** Checks `getBoundingClientRect()` intersections across non-ancestor foreground elements so cards, pills, and footers never collide.

---

## 4. Gitignore-Safe Output Path & CLI Usage

Only `applied-ai-engineering/my-killer-ai-setup/output/` is currently gitignored in `.gitignore`. Therefore `--selftest` writes renders by default to:

```text
applied-ai-engineering/my-killer-ai-setup/output/broll_explainer/
```

Run from the repository root (`learn-ai-with-happy/`):

```powershell
# List registered scenes
python -m scripts.broll_explainer --list

# Offline static guardrail check (badges, forbidden phrases, no zoompan)
python -m scripts.broll_explainer --check-static

# Full Playwright DOM preflight + 16:9 & 9:16 PNG/MP4 selftest render
python -m scripts.broll_explainer --selftest

# Unit & integration tests (works with both unittest and pytest)
python -m unittest discover -s tests -v
```

On macOS/Linux, substitute `python3` for `python`.

> **Automatic Sandbox Fallback:** Playwright's Python driver starts an `asyncio` `ProactorEventLoop` whose self-pipe calls `socket.socketpair()`. When executed inside a restricted sandbox where loopback `socketpair()` is blocked, `renderer.py` automatically falls back to Playwright's bundled Node.js driver (`_node_bridge.js`), which uses Node's libuv loop and Chromium OS pipes to run the same `DOM_AUDIT_JS` preflight and frame capture cleanly. If neither IPC nor the Node driver is available, `render_scene_artifacts()` and `render_selftest()` fail fast with a clear diagnostic before creating output directories.
