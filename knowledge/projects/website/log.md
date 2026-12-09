# Website Knowledge Changelog (`beerjudgemobile/website`)

All website pulls, audits, content/layout branches, `[DRAFT PREVIEW]` stagings, and live WordPress promotions are recorded here in reverse-chronological order conforming to Google's Open Knowledge Format (OKF v0.2).

---

## 2026-11-21 (Evening) - Added Multi-Engine Playwright (`Chromium` + `WebKit`/Safari) Click-Through, Video & Trace E2E Suite (`fix/website-v1-updates`)

* **Accomplished**:
  - Built [`scripts/setup_playwright.py`](../scripts/setup_playwright.py) (creates gitignored `.venv/` + installs `playwright` + `chromium` & Apple `webkit`/Safari) and [`testing/suites/test_06_playwright_e2e.py`](../testing/suites/test_06_playwright_e2e.py), wired into [`./test_site.sh e2e`](../test_site.sh) / [`test_site.bat e2e`](../test_site.bat) (`--headed` for live visual watch; `--e2e-target draft|live` for staged drafts vs. live production).
  - Uses `context.route(...)` to serve staged `preview-858.html` & `preview-1008.html` directly at `https://beerjudgemobile.com/` and `/app-download/` with **zero lingering background HTTP server tasks**, recording `.webm` videos (`testing/results/videos/`) and interactive time-travel traces (`testing/results/traces/*_trace.zip`).
  - **Verified `4/4` Playwright User-Journey E2E Checks Passing ✅ (`13/19` overall QA passing)**:
    - **`E01` (Desktop Chromium `1440×900`)**: Clicks Top Navbar `Features` (`#features`) → verifies 4 Feature Pillars & pixel-aligned 1-row 3-Card `"Simple Brewer Plans"` (`y=[3010, 3011, 3010]`) → clicks `Get the App` (`#download`) → verifies paired Apple/Google store CTAs and `0` JS errors.
    - **`E02` (iPhone Safari `WebKit` `390×844` Touch)**: Confirms `0px` horizontal overflow on real Safari, V1.0.22 `Batch #4` showcase phones loaded, and touch navigation.
    - **`E03` (Android Chrome QR Bottle Scan)**: Opens `/app-download/?id=batch4&type=EZ` (`Pixel 8` Chrome UA), verifies `EZ TASTING INVITE` pill, clicks `#openApp`, and confirms encoded Google Play `S.browser_fallback_url`.
    - **`E04` (iPhone Safari `WebKit` QR Bottle Scan)**: Opens `/app-download/?id=batch4&type=PRO` (`iPhone` Safari UA), verifies `PRO EVALUATION INVITE` pill, taps `#openApp`, and verifies the 1-second automatic fallback redirect to Apple App Store (`id6499091510`).
* **Co-Founder Summary for Steve**:
  - **Current State**: Previously, our automated tests checked static JSON/WCAG math and snapped screenshots, while clicking through menus, anchor links, or QR bottle-scan fallbacks required manual browser testing.
  - **What Changes**: `./test_site.sh e2e` (`test_site.bat e2e` on Windows) now launches both **Chrome (`Chromium`)** and **iPhone Safari (`WebKit`)** automatically in ~11 seconds, clicks through Homepage `#858` and simulates friends scanning EZ/Pro QR bottle labels on Android & iPhone, and records `.webm` videos + interactive `trace.zip` replays—with zero live WordPress changes (`main` untouched).
  - **Why / How It Improves Things**: Catches Safari-specific mobile layout/overflow bugs and broken QR store-fallback timers automatically before anything ever touches production.

---

## 2026-11-21 - Built & Staged Workstream 2 (`Homepage #858` → WordPress Draft `#1170`, `11/17` QA Passing) (`fix/website-v1-updates`)

* **Accomplished**:
  - Completed 7-point `/grill-me` alignment for **Workstream 2 (`Homepage #858`)** and uploaded two real V1.0.22 `Batch #4` screenshots from `~/marketing` to WordPress Media (`#1168` `c3_shot_qr_batch4-scaled.png` and `#1169` `c3_shot_consensus_batch4-scaled.png`, synced to `site/media/uploads/2026/11/` and `media_manifest.json`).
  - Rebuilt [`site/pages/0858-elementor-858/`](../site/pages/0858-elementor-858/) (`elementor.json`, `content.html`, `meta.json`, `copy.md`) and staged hidden WordPress Draft **`#1170`** (`https://beerjudgemobile.com/?page_id=1170&preview=true` · local `testing/results/preview-858.html`):
    - **Top Navbar Prototype**: `[BJM Banner Logo -> /] | Features (#features) · Resources · FAQ · Contact | [Get the App -> #download]` (WCAG AA `#BE4B18` `4.99:1`, responsive across desktop/tablet/mobile; ready to lift into Global Header `#9` in Workstream 3).
    - **Hero**: Category-first `H1` (*"Your Grain-to-Glass Homebrew Feedback System."*), fellow-brewer `"…It's good."` subcopy, side-by-side official Apple App Store (`#480`) & Google Play (`#481`) badges, and 2-Phone *Stick & Share QR → See Batch Consensus (43.5/50)* showcase.
    - **4 Feature Pillars (`#features` `2×2` Grid)**: *QR Request Labels & Blind Flights*, *Guided EZ & Pro Sensory Wizards*, *Batch Consensus & History Drawer*, and *NEW: Brewfather & BeerSmith Sync* (accurate 2-way Brewfather Recipe Notes writeback vs. zero-key BeerSmith `.bsmx`/BeerXML file import).
    - **Walkthrough Video**: Framed at `900px` max-width (`16:9`) below `#features`, keeping `youtu.be/V84DNsN3aa0` until swapped with `@beer-iq`'s `video01_website_intro.mp4`.
    - **Simple Brewer Plans (`3`-Column Grid, `grid_rows_grid: 1`)**: *Rate Friends' Beers (100% Free Always)* · *First Few Batches on Us (2 EZ + 1 Pro + 2 Imports)* · *Keep the Kettle Boiling ($0.99 Credit or $4.99/mo "Less than a pint!" / $39.99/yr Pro)*.
    - **Final CTA (`#download`) & SEO**: Dark `#2D1807` stout banner, paired store badges, cleaned `FAQ · Resources · Contact` links (removed `"List Item"` & `/faqs`), `hide_title: "yes"`, and clean AIOSEO metadata.
  - Upgraded [`test_04_browser_screenshots.py`](../testing/suites/test_04_browser_screenshots.py) with smooth in-preview `#anchor` click handling and `Cookiez` Shadow DOM banner suppression; automated QA scorecard jumped from **`6/17` → `11/17` Passing ✅** (`C01`, `C02`, `C03`, `A01`, `A02`, `A03` all green).
  - Documented macOS Chrome `DevToolsActivePort` TCC (`EPERM` in sandboxed `/browser` subagent vs. working top-level `chrome-devtools` MCP + Chrome's *"Allow remote debugging?"* modal prompt) in [`website_testing_workflow.md`](./playbooks/website_testing_workflow.md), and added Steve's Co-Founder Summary for Workstream 2 in [`marketing_to_website_pipeline.md`](./architecture/marketing_to_website_pipeline.md).
* **Exact Resume Point**:
  1. Have Ben inspect `http://localhost:8788/preview-858.html` & `http://localhost:8788/dashboard.html` (start server on demand via `./test_site.sh serve --port 8788`) and confirm any copy/visual tweaks on Homepage `#858` (Draft `#1170`).
  2. Proceed to **Workstream 3**: Populate **Global Header (`#9`)** (lifting `#858`'s approved top navbar site-wide and removing the inline duplicate from `#858`) and update **Global Footer (`#110`)** (`© 2026`, `/faq/`, `Privacy Policy`, `Terms of Service`, `Contact`, `mailto:info@beerjudgemobile.com`, `Facebook`, `Instagram`, `YouTube @beer-iq`).

---

## 2026-11-21 - Added Tier 2B (`/browser` + `chrome-devtools`) Interactive Gate & Node.js Setup (`fix/website-v1-updates`)

* **Accomplished**:
  - Installed `node` / `npx` via Homebrew on macOS and updated `~/.gemini/config/mcp_config.json` with `/opt/homebrew/bin/npx` so `chrome-devtools` MCP and `/browser` launch reliably.
  - Added **Tier 2B (`/browser` + `chrome-devtools` Interactive Gate)** to [`website_testing_workflow.md`](./playbooks/website_testing_workflow.md), [`~/marketing/knowledge/playbooks/unified_marketing_and_channel_engine.md`](../../../marketing/knowledge/playbooks/unified_marketing_and_channel_engine.md), and `GEMINI.md` with two permanent guardrails:
    1. **Quota Guardrail ("Script First, `/browser` Second")**: Always run zero-token `./test_site.sh local` & `preview` first; reserve `/browser` for interactive click-testing, live CSS tuning, and logged-in `?preview=true` checks.
    2. **Read/Preview Safety Boundary**: Never click *Publish*, *Update*, or *Schedule* inside logged-in browser UIs; all live writes stay locked behind `--confirm-live` CLI approval.

---

## 2026-11-21 - Unified Multi-Channel Marketing Engine & Workstream 2 (`Homepage #858`) Blueprint (`fix/website-v1-updates`)

* **Accomplished**:
  - Authored master workspace architecture [`unified_marketing_and_channel_engine.md`](../../../marketing/knowledge/playbooks/unified_marketing_and_channel_engine.md) and website blueprint [`marketing_to_website_pipeline.md`](./architecture/marketing_to_website_pipeline.md) tying together:
    1. **Ideation & Product Truth** (`beerjudgemobilev1` + `marketing-copy` guardrails + community signals).
    2. **Automated Creative Factory** (`~/marketing` + `BJM Marketing Studio` `localhost:8765` + Google Drive mirror -> lossless `9:41` screenshots, `4:5` FB video ads & community cards, `16:9` YouTube episodes + `9:16` Shorts).
    3. **Automated Guardrail & Co-Founder Review Gates** (`audit_ad_copy.py`, `Youtube_Manager` preflight, `website/test_site.sh` `localhost:8788`, `Ben ✓ + Steve ✓` sign-off).
    4. **Upstream → Downstream API/MCP Publishing** (`youtube-manager` `@beer-iq` -> `wp_sync.py` / `mcp-wordpress` `beerjudgemobile.com` -> `mcp-fb-page` Meta Graph API v21.0 + organic Homebrew Groups).
    5. **Conversion & Analytics Feedback Loop** (`fb_page_insights`, `fb_unanswered_comments`, YouTube Analytics -> next campaign idea).

---

## 2026-11-21 - QR Bottle Scan Flow, Universal Links Audit & Co-Founder Summary for Steve (`fix/website-v1-updates`)

* **Accomplished**:
  - Staged and verified initial Craft Malt & Hop card + Android Google Play fallback JS fix for `/app-download/` (`#1008` -> WordPress Draft `#1164`, `"Ready to Start? / Open App Now / The first few are on us! Cheers."`, plus permanent copy guardrail blocking `"zero paywalls"` phrasing).
  - Audited `beerjudgemobilev1` (`Runner.entitlements`, `Info.plist`, `AndroidManifest.xml`, `create_short_link.dart`, `create_long_link.dart`, `nav.dart`) and authored [`qr_deep_links_and_steve_summary.md`](./architecture/qr_deep_links_and_steve_summary.md):
    - Verified iOS Universal Links (`applinks:`) and Android HTTPS App Links (`assetlinks.json`) are not yet configured (app uses custom scheme `beerjudge://beerjudge.com/...` bridged via `/app-download/` JS).
    - Uncovered case-sensitive `GoRouter` path mismatch (`evaluationStartBeer` & `feedbackSummaryPro` in Flutter vs. `EvaluationStartBeer` & `feedbackSummaryPRO` in `/app-download/` JS).
    - Documented **Phase 1 (Immediate Website-Only Intent-Aware Copy + Route-Casing Fix)**, **Phase 2 (Native Universal Links & App Links)**, and **Phase 3 (Live Beer Preview / Post-Install Handoff / Web EZ Rating)** for Ben & Steve to review and decide on later.
  - Added **Mandatory User-Journey Impact & Co-Founder (`Steve`) Summary Rule** to `~/.gemini/config/GEMINI.md` (and `~/agy-workspace/gemini-config/GEMINI.md`).

---

## 2026-11-21 - Built 3-Tier Website QA Suite, Local Chrome Dashboard & Locked `/grill-me` Spec (`fix/website-v1-updates`)

* **Accomplished**:
  - Completed 10-point `/grill-me` alignment with Ben covering local Chrome QA dashboard, Git tracking (`LATEST_TEST_REPORT.md` tracked, PNGs gitignored), full site-wide Craft Malt & Hop unification, 4-link Global Header (`Features · Resources · FAQ · Contact`), 4-card Homebrewer-first Homepage + Pricing strip, keeping `youtu.be/V84DNsN3aa0` temporarily, branded 2-choice `/app-download/` card + Android fallback fix, clean `Contact` + `@beer-iq` socials, drafting all 4 stray pages (`#929`, `#545`, `#534`, `#15`), and one-workstream-at-a-time review cadence.
  - Built [`testing/`](../testing/) (`test_01_routes_and_qr.py`, `test_02_copy_and_seo.py`, `test_03_a11y_and_tokens.py`, `test_04_browser_screenshots.py`, `test_05_live_smoke.py`, `build_dashboard.py`, `run_tests.py`) + [`test_site.sh`](../test_site.sh) & [`test_site.bat`](../test_site.bat), and extended [`scripts/wp_sync.py`](../scripts/wp_sync.py) to support `--type templates`.

---

## 2026-11-21 - Website 3-Tier Testing & QA Workflow Specification (`fix/website-v1-updates`)

* **Accomplished**:
  - Created and pushed branch `fix/website-v1-updates` (`main` untouched).
  - Authored [`website_testing_workflow.md`](./playbooks/website_testing_workflow.md) and [`playbooks/index.md`](./playbooks/index.md) specifying the Cross-OS (`./test_site.sh` / `test_site.bat`) **3-Tier Website Testing Pipeline**:
    - **Tier 1 (`local`)**: Sub-2-second offline validation of all 8 Mobile-App Locked Routes, `/app-download/` iOS/Android QR deep-link JS unit tests, JSON/token integrity, placeholder/dead-link detection, `marketing-copy` product-truth & trademark guardrails, and WCAG AA contrast/typography checks.
    - **Tier 2 (`preview`)**: WordPress `[DRAFT PREVIEW]` staging + Headless Chrome rendering at Mobile (`390×844`), Tablet (`768×1024`), and Desktop (`1440×900`) viewports with Before/After screenshots, mobile overflow checks, broken image detection, and JS console error gates.
    - **Tier 3 (`live`)**: Post-publish read-only HTTP/SSL/SEO/route smoke verification across `https://beerjudgemobile.com` paired with `backups/` 1-command rollback.

---

## 2026-11-21 - Plain-English Website Issues & Fixes Roadmap (`docs/website-issues-roadmap`)

* **Accomplished**:
  - Merged initial baseline (`4c8c48f`) into `main` on `github.com/beerjudgemobile/website` and switched immediately off `main` onto `docs/website-issues-roadmap`.
  - Authored [`issues_and_fixes_roadmap.md`](./pages/issues_and_fixes_roadmap.md), documenting in plain English **what each page/template is**, **what visitors currently see live**, **why each item is an issue**, and **what each proposed fix addresses** across 5 workstreams:
    1. **`/app-download/` QR Router (`#1008`)** — Android Google Play fallback JS bug + table card styling.
    2. **Live Homepage (`#858` `Homev2`)** — All 6 specific issues (AI-hallucinated features vs. real V1 capabilities, missing Google Play buttons, `"List Item"` & `/faqs` bottom list bug, pre-V1 `[Sample]` prototype screenshot, video embed, and `Homev2` title/tablet line-height).
    3. **Global Header (`#9`) & Footer (`#110`)** — Empty 3-column global navbar leaving inner pages without top navigation, plus dated `2024` footer missing Privacy/Terms/Contact links.
    4. **Pre-Launch Inner Pages (`FAQ` `#53`, `Contact` `#59`, `Beer Evaluation Resources` `#889`, `Legal` `#532`)** — `"Targeting Fall of 2024"` / `"Coming Soon"` placeholders, unlinked social buttons, Anaheim map, and `Elementor #889` title/duplicate competition text.
    5. **Stray Published Test & Duplicate Pages (`#929` `"Bee"`, `#545` `"Loading…"`, `#534` Beta, `#15` old Home)**.

---

## 2026-11-21 - Deep OKF v0.2 Theme, Color Palette, Typography & Template Audit

* **Accomplished**:
  1. **Created `knowledge/design/` OKF v0.2 Domain**:
     - Authored [`color_palette_and_tokens.md`](./design/color_palette_and_tokens.md): Documented all `Default Kit` (`#7`) global system & custom tokens (`#E78455` Copper Accent, `#F4E9D3` Warm Malt Cream, `#2D1807` Roasted Stout Brown, `#627B72` Hop Sage Green, `#E7EBEB` Cool Mist Gray, `#FFFFFF` White), traced their origin to the Bottle-Cap Crest (`#485`) and Horizontal Wordmark (`#959`), cataloged hardcoded colors across Footer (`#110` `#0C0C0C`), inner pages (`#0D1301D1` hero overlay, `#F2295B` JetSticky defaults), `/app-download/` (`#D28A5C` / `#0056B3`), and A/B draft `#1149` (`#028090 -> #00A896` teal gradient), and mapped WCAG AA/AAA contrast alignment against `beerjudgemobilev1`.
     - Authored [`typography_and_components.md`](./design/typography_and_components.md): Documented all 4 live font pairings (`Roboto Slab` global kit vs. `Montserrat`+`Roboto` on `#858`, `Montserrat`+`Open Sans` on `#534`, `Vollkorn`+`Roboto Slab`+`Heebo` on 2024–2025 pages, `Arial` on `#1008`), full `rem` type scale, breakpoints (`768px`/`1025px`), the 4 co-existing Elementor/WP builder generations (v3 Section/Col + `jkit_*`, Flexbox/Grid Containers, v4 Atomic `e-*` elements, and Custom HTML), and UI component recipes.
     - Authored [`theme_templates_and_media.md`](./design/theme_templates_and_media.md): Documented `Hello Elementor` settings, why Global Header `#9` (`header-2`) is an empty 3-column shell (leaving inner pages without a top navbar), Global Footer `#110` (`footer-2`) structure, all 20 Elementor templates, and the 104-item media asset catalog (`#959` wordmark, `#485` crest, `#480`/`#481` store badges, `#1135` pre-V1 prototype screenshot).
  2. **Uncovered High-Value Live Bugs & Enriched Route/Page Docs**:
     - Found live placeholder `"List Item"` bullet + `fab fa-google-play` icon paired with `"FAQs"` (`/faqs`) in `Homev2` (`#858` `widget_hab8n74z7`), plus `0.9775em` tablet `H1` line-height collision.
     - Found live Android Intent JS fallback bug in `/app-download/` (`#1008` `content.html:180`: literal double-quoted `"${encodeURIComponent(marketUrl)}"` + `marketURL` variable casing mismatch), documented in [`app_linked_routes.md`](./architecture/app_linked_routes.md).
     - Enforced strict OKF v0.2 compliance (`okf_version: "0.2"` declared solely in root [`knowledge/index.md`](./index.md)).

---

## 2026-11-21 - Initial Repository Setup, Full Live WordPress Pull & Baseline Audit

* **Accomplished**:
  1. **Connected Scoped Read/Draft Access (`~/.gemini/config/.wp_site_secrets.json`)**:
     - Enabled WordPress Application Passwords in Wordfence on `https://beerjudgemobile.com`, generated a dedicated `Antigravity` Application Password (`0600` local-only), and verified authenticated REST + Elementor/WordPress MCP endpoints.
  2. **Built Cross-OS Git ↔ WordPress Sync Engine ([`scripts/wp_sync.py`](../scripts/wp_sync.py), [`wp_sync.sh`](../wp_sync.sh), [`wp_sync.bat`](../wp_sync.bat))**:
     - Supports `pull`, `status` (remote browser drift + local edit detection), `audit` (SEO, `H1`, 8 mobile-app route locks, & `marketing-copy` guardrails), `stage-draft` (safe `[DRAFT PREVIEW]` staging on WordPress), `publish --confirm-live` (with automatic `backups/` snapshots), and `rollback`.
     - Locked all **8 Mobile-App Critical Routes** (`#1008` `/app-download/`, `#575` `/confirmation/`, `#3` `/privacy-policy/`, `#729` `/terms-of-service/`, `#889`, `#528`, `#530`, `#532`) discovered in `beerjudgemobilev1`.
  3. **Pulled Full Live Baseline (`Option C` Hybrid Media)**:
     - Pulled all **20 pages** (`15` live + `5` drafts), **4 blog posts**, **20 Elementor templates** (incl. `Default Kit #7`, Headers, Footers), **1 navigation menu**, `settings.json`, and **103 site images** (`~20 MB`) into `site/`.
     - Documented complete architecture, route locks, and baseline audit findings in `knowledge/`.
     - Committed and pushed initial baseline on branch `feat/initial-wp-site-sync` (keeping `main` untouched per global branch-first rule).
* **Next Steps (Resume Point)**:
  1. Commit & push the expanded OKF v0.2 `knowledge/` bundle on `feat/initial-wp-site-sync` (or merge `feat/initial-wp-site-sync` into `main` via PR once approved).
  2. Tackle website improvements one item at a time on dedicated feature branches (`feat/homepage-v1-refresh`, `fix/app-download-android-fallback`, `feat/global-header-nav`) using `./wp_sync.sh stage-draft` for browser preview before any live promotion.
