---
type: Playbook
title: Website 3-Tier Testing, Preview & Verification Workflow
description: End-to-end automated testing and human review workflow for beerjudgemobile.com across local Git edits, WordPress Draft Previews, and live production smoke checks.
resource: testing/
tags: [testing, qa, automation, headless-chrome, responsive, deep-links, wcag, wordpress]
status: stable
generated:
  by: antigravity/v1.0
  at: 2026-11-21T12:38:00-08:00
---

# Website 3-Tier Testing, Preview & Verification Workflow

Just like the mobile app (`beerjudgemobilev1`), every update to **`https://beerjudgemobile.com`** passes through an automated, repeatable **3-Tier Testing Pipeline** (`./test_site.sh` on macOS / `test_site.bat` on Windows) before and after going live.

Zero paid third-party tools are required: the suite uses **Python 3** + **Headless Google Chrome** (already installed on macOS and Windows) + **WordPress Draft Previews**.

---

## 1. End-to-End Lifecycle Diagram

```mermaid
flowchart TD
  A["1. Edit Locally on Branch\n(e.g. fix/website-v1-updates — never main)"] --> B["2. TIER 1: Local Offline Test Suite\n./test_site.sh local (< 2s)"]
  B -->|"Fails: fix locally"| A
  B -->|"Passes 100%"| C["3. Stage Safe WordPress Draft\n./wp_sync.sh stage-draft --id <ID>"]
  C --> D["4. TIER 2A: Draft Browser & Responsive Screenshots\n./test_site.sh preview --id <ID> (0 AI tokens)\n(Mobile 390px · Tablet 768px · Desktop 1440px)"]
  D --> D2["5. TIER 2B: /browser + chrome-devtools Interactive Gate\n(Click accordions/menus/forms · Logged-in WP ?preview=true · Console check)"]
  D2 --> E["6. Human Review Gate (Ben / Steve)\nInspect localhost:8788 + Interactive Preview"]
  E -->|"Tweak needed"| A
  E -->|"Explicit Approval"| F["7. Backup & Publish Live\n./wp_sync.sh publish --id <ID> --confirm-live"]
  F --> G["8. TIER 3: Live Production Smoke Test\n./test_site.sh live"]
  G -->|"If any error"| H["Instant 1-Command Restore\n./wp_sync.sh rollback --backup <file> --confirm-live"]
```

---

## 2. What Each Testing Tier Checks (Plain English)

### Tier 1 — Offline Local Test Suite (`./test_site.sh local`)
Runs **100% locally in under 2 seconds** against `site/` before anything is uploaded to WordPress:

1. **🔒 Mobile-App Locked Route Guard (`8` Critical URLs)**:
   * Confirms `#1008` (`/app-download/`), `#575` (`/confirmation/`), `#3` (`/privacy-policy/`), `#729` (`/terms-of-service/`), `#889` (`/beer-evaluation-resources/`), `#528` (`/how-to-brew-resources`), `#530` (`/home-brew-competition-resources`), and `#532` (`/legal-and-affliations`) exist, keep their exact URL slugs, and remain `status: "publish"`.
2. **QR Deep-Link Router Unit Tests (`/app-download/` `#1008`)**:
   * Simulates real QR bottle label scans (`?id=batch123&type=EZ`, `?id=batch123&type=PRO`, and bare `/app-download/`) across **iOS Safari**, **Android Chrome** (with & without app installed — verifying `S.browser_fallback_url` points cleanly to Google Play!), and **Desktop** user-agents.
3. **JSON Schema, Placeholder & Dead-Link Scanner**:
   * Validates every `meta.json` and `elementor.json` parses cleanly and references valid `Default Kit #7` color/typography tokens.
   * Blocks leftover placeholder text on published pages (`"List Item"`, `"Elementor #"`, `"Coming Soon"`, `"approach launch"`, `"Targeting Fall of 2024"`, `yourapp.com`, `com.test.android`, or raw IP URLs like `44.242.75.64`).
   * Verifies every internal link (e.g. `/faq/` vs. broken `/faqs`) matches a real published slug and flags `<a>` buttons/icons with empty `href` attributes.
   * Verifies store links match canonical Apple App Store (`id6499091510`) and Google Play (`com.mycompany.beerjudge`) URLs.
4. **Brand, Product-Truth & Trademark Guardrails**:
   * Fails if published marketing copy claims ungrounded features (`"Instant AI"`, `"AI scores"`, ABV/SRM/IBU calculator claims, fermentation tracking) or misuses prohibited third-party certification trademarks outside legal disclaimers.
5. **Accessibility, Contrast & Responsive Typography Checks**:
   * Computes WCAG 2.1 contrast ratios on button text/fill pairs (`>= 4.5:1` AA normal text, `>= 3.0:1` large text), verifies single clean `H1` hierarchy + AIOSEO title/description presence, and blocks `< 1.0em` heading line-heights that cause tablet text overlap.

---

### Tier 2 — WordPress `[DRAFT PREVIEW]` Browser & Visual Regression Suite (`./test_site.sh preview`)
Runs after `./wp_sync.sh stage-draft --id <ID>` creates a private draft on WordPress (**invisible to public visitors**):

1. **Multi-Viewport Headless Chrome Rendering**:
   * Loads both the **currently live page** (*Before*) and the **staged WordPress Draft** (*After*) at three real device viewports:
     * **Mobile Phone**: `390 × 844` (iPhone 15/16/18 viewport)
     * **Tablet**: `768 × 1024` (iPad portrait — catches tablet `em` & grid bugs)
     * **Desktop**: `1440 × 900` (Standard laptop/desktop monitor)
2. **Automated DOM & Console Diagnostics**:
   * Verifies zero horizontal scrollbar overflow (`document.documentElement.scrollWidth <= window.innerWidth`) on mobile & tablet.
   * Verifies every `<img>` loads (`complete && naturalWidth > 0`), zero mixed-content `http://` assets, and zero JavaScript `console.error` / uncaught exceptions.
3. **Visual Proof Pack (`testing/results/screenshots/`)**:
   * Saves timestamped `before_<slug>_<viewport>.png` and `after_<slug>_<viewport>.png` screenshots (gitignored, with latest summary in `testing/results/LATEST_TEST_REPORT.md` and interactive local preview at `http://localhost:8788/preview-<id>.html`) alongside `http://localhost:8788/dashboard.html`.

---

### Tier 2B — Automated Playwright Click-Through E2E (`./test_site.sh e2e`) & `chrome-devtools` Live CSS
Runs **after Tier 1 and Tier 2A pass**, verifying real stateful browser click-throughs across **both Google Chromium (Desktop & Android Chrome)** and **Apple WebKit (iPhone Mobile Safari)** for **`0` AI tokens**:

1. **Automated Multi-Engine Playwright Suite (`testing/suites/test_06_playwright_e2e.py`)**:
   * Bootstrapped once via `python3 scripts/setup_playwright.py` (`python scripts\setup_playwright.py` on Windows) into gitignored `.venv/`.
   * Uses Playwright `context.route(...)` to serve staged `preview-858.html` and `preview-1008.html` directly at `https://beerjudgemobile.com/` and `/app-download/` (so `#features` / `#download` anchors, WordPress CSS/fonts, and Elementor Pro JS execute identically to production with **zero lingering localhost server tasks**—and `--e2e-target live` runs the exact same suite against live production!).
   * **4 Real User-Journey E2E Checks (`E01`–`E04`)**:
     * **`E01` (Desktop Chromium `1440×900`)**: Clicks Top Navbar `Features` (`#features`) → verifies 4 Feature Pillars & pixel-aligned 1-row 3-Card `"Simple Brewer Plans"` (`y=[3010, 3010, 3010]`) → clicks `Get the App` (`#download`) → verifies paired App Store & Google Play CTAs and `0` JS errors.
     * **`E02` (iPhone Safari `WebKit` `390×844` Touch)**: Verifies `0px` horizontal overflow on real Safari, V1.0.22 `Batch #4` showcase phones loaded, and touch-tap navigation.
     * **`E03` (Friend Scanning Bottle QR on Android Chrome)**: Opens `/app-download/?id=batch4&type=EZ` with Pixel 8 Chrome UA, verifies `EZ TASTING INVITE` pill, clicks `#openApp`, and confirms encoded Google Play `S.browser_fallback_url`.
     * **`E04` (Friend Scanning Bottle QR on iPhone Safari `WebKit`)**: Opens `/app-download/?id=batch4&type=PRO` in iPhone WebKit, verifies `PRO EVALUATION INVITE` pill, taps `#openApp`, and verifies the 1-second automatic fallback redirect to Apple App Store (`id6499091510`).
   * **Recorded Proof Artifacts (Gitignored)**: Saves `.webm` videos (`testing/results/videos/`), step screenshots (`testing/results/screenshots/e2e/`), and interactive time-travel traces (`testing/results/traces/*_trace.zip`, viewable via `.venv/bin/playwright show-trace <trace.zip>`). Pass `--headed` to watch the browser click live on screen!
2. **Authenticated WordPress Draft Preview (`?page_id=<draft>&preview=true`)**:
   * Connects to your local logged-in Chrome (`chrome://inspect/#remote-debugging` enabled) to inspect native Elementor Pro scripts, sticky headers, and animations directly on the real WordPress draft.
   * **macOS Chrome Connection Notes (Learned `2026-11-21`)**:
     1. Antigravity's sandboxed `/browser` subagent hits macOS TCC `EPERM` reading `~/Library/Application Support/Google/Chrome/DevToolsActivePort` unless the terminal app has Full Disk / Application Data access — whereas the top-level **`chrome-devtools` MCP server** (`call_mcp_tool` on `chrome-devtools`) connects cleanly.
     2. On the very first `chrome-devtools` call after enabling `chrome://inspect/#remote-debugging`, Chrome displays a native modal dialog (**"Allow remote debugging?"** — `[Cancel] [Allow]`) inside the Chrome window; until **Allow** is clicked in Chrome, `chrome-devtools` tool calls wait synchronously. If unattended, prefer `./test_site.sh preview` (`_MiniCDP` headless Chrome, which never prompts or blocks).
3. **1-Shot Responsive CSS Prototyping**:
   * Uses `chrome-devtools` MCP to test spacing, logo sizing, and flex-wrap breakpoints live in the DOM before committing values into `elementor.json`.
4. **Two Mandatory `/browser` Guardrails**:
   * **Quota Guardrail ("Script First, `/browser` Second")**: Browser subagents consume ~5–10× more tokens than `./test_site.sh`. Always run `./test_site.sh local` + `preview` (`0` AI tokens) first; reserve `/browser` strictly for interactive behavior and layout polish.
   * **Read/Preview Safety Boundary**: Even inside a logged-in Chrome session (`wp-admin`, Meta Business Suite, YouTube Studio), `/browser` is strictly read/preview-only — **never** click *Publish*, *Update*, or *Schedule* in a browser UI. All live writes go exclusively through `--confirm-live` CLI gates.

---

### Tier 3 — Live Production Smoke Test (`./test_site.sh live`)
Runs **read-only** against live `https://beerjudgemobile.com` right after an approved `--confirm-live` publish (and anytime on demand as a health check):

1. **HTTP `200 OK` & Canonical Redirects**:
   * Verifies `https://beerjudgemobile.com/` and all **8 Mobile-App Critical Routes** return `200 OK` in `< 3s` with valid TLS.
   * Verifies `https://www.beerjudgemobile.com/` `301`-redirects cleanly to `https://beerjudgemobile.com/`.
   * Verifies unpublished/drafted test pages (such as `#929` `/beer-evaluation-resources-2/` once drafted) no longer publicly serve test content.
2. **Live SEO, Links & Asset Health**:
   * Confirms rendered live `<title>`, `<meta name="description">`, OpenGraph tags, App Store & Google Play links, and Global Header/Footer presence across public pages.
3. **Instant Rollback Safety Net**:
   * Every `./wp_sync.sh publish --id <ID> --confirm-live` saves a pre-publish snapshot in `backups/backup_...json`. If Tier 3 flags any unexpected live behavior, `./wp_sync.sh rollback --backup <file> --confirm-live` restores the exact previous live page in seconds.

---

## 3. Repository Layout (`testing/`)

```text
website/
├── test_site.sh                     # macOS / Linux 1-command test runner (local | preview | live | all)
├── test_site.bat                    # Windows 1-command test runner
├── testing/
│   ├── README.md                    # Quick-start commands for Ben & Steve (Mac & Windows)
│   ├── run_tests.py                 # Unified Cross-OS test orchestrator & Markdown report generator
│   ├── suites/
│   │   ├── test_01_routes_and_qr.py # 8 App-Locked Routes + /app-download/ JS deep-link unit tests
│   │   ├── test_02_copy_and_seo.py  # Brand guardrails, placeholders, H1s, AIOSEO & link integrity
│   │   ├── test_03_a11y_and_tokens.py # WCAG contrast math, line-height guards & Default Kit tokens
│   │   ├── test_04_browser_preview.py # Headless Chrome 3-viewport screenshots, overflow & image checks
│   │   └── test_05_live_smoke.py    # Read-only live https://beerjudgemobile.com health & SSL smoke suite
│   └── results/
│       ├── LATEST_TEST_REPORT.md    # Human-readable pass/fail report
│       └── screenshots/             # Gitignored Before/After mobile, tablet & desktop PNGs
```
