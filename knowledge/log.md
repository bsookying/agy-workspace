# Master Workspace Portfolio Log

## 2026-11-20 (Late Night) - Live Facebook Page Connected (`Expires: NEVER`), Concept 3 Locked & Unified `BJM Marketing Studio` Built

* **Marketing (`github.com/beerjudgemobile/marketing`)**:
  - **Official Concept 3 (`concept03_brewfather_sync_4x5.mp4`, `47.0s`)**: Built 100% Brewfather-focused `4:5` video ad (`campaigns/grain-to-glass-fb/concept3_plugin.py`) completing the 3-ad Grain-to-Glass suite (`Concept 1` + `Concept 2` + `Concept 3`), documented in [`grain_to_glass_fb_ads.md`](file:///Users/happylife/marketing/knowledge/campaigns/grain_to_glass_fb_ads.md).
  - **Unified `BJM Marketing Studio (Facebook + YouTube)` (`studio.sh` / `studio.bat`, `http://127.0.0.1:8765`)**: Built self-contained [`scripts/fb_page_service.py`](file:///Users/happylife/marketing/scripts/fb_page_service.py) + [`scripts/fb_studio_ui.js`](file:///Users/happylife/marketing/scripts/fb_studio_ui.js) with realistic Facebook Mobile Feed Previews, **Dual Co-Founder Sign-Off (`Ben ✓ + Steve ✓` required to unlock scheduling)**, Meta Graph API `v21.0` server-side scheduling, external Homebrew Group copy-paste tracker, and live Page feed/comment triage, documented in [`bjm_marketing_studio_and_fb_scheduler.md`](file:///Users/happylife/marketing/knowledge/playbooks/bjm_marketing_studio_and_fb_scheduler.md).
  - **100% Visual 20-Item Queue (`campaigns/community-page/`)**: Generated 4 text-free brewhouse photos + rendered 14 custom `1080×1350` (`4:5`) poll, sensory-tip, weekend check-in, and brand-free group cards via [`scripts/render_community_page_cards.py`](file:///Users/happylife/marketing/scripts/render_community_page_cards.py) (`0` guardrail/fold issues across all 20 items).
* **Portable AGY Global Workspace (`github.com/bsookying/agy-workspace`)**:
  - Connected live **Beer Judge Mobile Facebook Page (`477952378732661`)** via Meta App `1660090715855369` with a never-expiring Page Access Token (`~/.gemini/config/.fb_page_secrets.json`, `0600`, all 7 Page + Business Portfolio scopes) and hardened `fb_page_cli.py` + `fb_mcp_server.py` (`importlib.reload`, `debug_token` scope inspection, `v21.0` insights metrics, and unified `post_queue.json` schema).

---

## 2026-11-20 (Evening) - Baked `fb-community-manager` Plugin, `marketing-copy` Skill & Weekly Quota Pacing Gate into Portable AGY Setup

* **Portable AGY Global Workspace (`github.com/bsookying/agy-workspace`)**:
  - **New Global Plugin — `fb-community-manager` (`~/.gemini/config/plugins/fb-community-manager/`)**: Packaged `plugin.json`, `rules/AGENTS.md` (human-in-the-loop `confirm_live` approval gate, 70/30 brewer community mix, non-promotional Homebrew Group etiquette), `skills/fb-community-page/SKILL.md` + `references/meta_graph_setup.md`, and zero-dependency `scripts/fb_page_cli.py` + `fb_mcp_server.py` (`mcp-fb-page` registered in `~/.gemini/config/mcp_config.json`). Secrets live strictly in local gitignored `~/.gemini/config/.fb_page_secrets.json` (`0600`).
  - **New Global Skill — `marketing-copy` (`~/.gemini/config/skills/marketing-copy/`)**: Spoken video scriptwriting & social ad rules plus deterministic linter `scripts/audit_ad_copy.py`.
  - **Mandatory Per-Task Model Fitness + 5-Hour & 7-Day Weekly Daily Allocation Gate (`~/.gemini/config/GEMINI.md`, `~/knowledge/scripts/log_model_usage.py`)**: Upgraded `log_model_usage.py` to read exact `PLANNER_RESPONSE.model` IDs from `transcript.jsonl`, track server weekly reset anchors (`Week Start → Week End`), and compute `Recommended Safe Daily Allocation = Remaining Weekly Quota ÷ Days Left` across `GEMINI` and `CLAUDE/GPT` pools.
  - **Upgraded `sync_agy.py`**: Added automatic `plugins/` directory synchronization (sanitizing `{{HOME}}` paths and excluding `.fb_page_secrets.json`) alongside `GEMINI.md`, `skills/`, `mcp_config.template.json`, and `~/knowledge/`.
* **Marketing (`marketing`)**:
  - Completed the **3-Model Controlled Bake-Off** on Concept 2 (`Argon` `9.56/10` vs. `Carbon` `8.80/10` vs. `Hydrogen` `5.45/10`), locked **Official Concept 2** (`concept02_recipe_tweak_4x5.mp4`, `48.2s`), upgraded **Official Concept 1** (`concept01_grain_to_glass_4x5.mp4`, `46.4s`) to the Synced-Screenshot Edition, and seeded [`campaigns/community-page/post_queue.json`](file:///Users/happylife/marketing/campaigns/community-page/post_queue.json).

---

## 2026-11-20 - Onboarded `LogSimv2` (`bsookying/LogSimv2`) & Built OKF v0.2 Knowledge Bundle

* **LogSimv2 (`LogSimv2`)** — Cloned to `/Users/happylife/LogSimv2` (`main` at `7ddd64b`, forked from `phreezone/LogSimv2` at merge base `cec0e22`):
  - Audited the full repository across core engine (`log_simulator.py`, `config.json`), 54 files in `modules/` (25 auto-discovered generators, 23 shared helpers/engines, 6 `xdr_orchestration` purple-team files), 14 files in `integrations/` (6 transports with automatic Cribl fallback, XSIAM Public API & correlation rule lifecycle scripts, OpenAPI/Postman, 20-tool FastMCP server), Flask SPA dashboard (`dashboard/`), Docker/GHCR/CloudFormation/Terraform IaC, and `157` JSON artifacts in `XSIAM imports/`.
  - Authored complete Google OKF v0.2 knowledge bundle at [`/Users/happylife/LogSimv2/knowledge/index.md`](file:///Users/happylife/LogSimv2/knowledge/index.md) (`13` files across `architecture/`, `app/`, `playbooks/`, plus root `index.md` and `log.md`) and registered the project in [`~/knowledge/index.md`](file:///Users/happylife/knowledge/index.md).
  - Documented key fork state: all 6 fork commits add standalone `/opt/logsim` Settings UI patch scripts (`patch_settings_final.py`, `patch_settings_v3.py`, `patch_settings_v4.py`) not yet merged directly into `dashboard/app.py` / `dashboard/templates/index.html`, while `upstream/main` (`3c27a12`, incl. `v2.8`) is 52 commits ahead.

---

## 2026-11-16 - Windows AGY Plugin & MCP Stack Setup, Stitch Deduplication & Cross-Platform Sync Upgrade (`bsookying/agy-workspace`)

* **MCP Server Stack Wired Up (`~/.gemini/config/mcp_config.json` & `gemini-config/mcp_config.template.json`)**:
  - Registered and verified **`dart-flutter`** (`dart mcp-server`), **`supabase`** (`https://mcp.supabase.com/mcp`), **`revenuecat`** (`https://mcp.revenuecat.ai/mcp`), and **`chrome-devtools`** (`npx -y chrome-devtools-mcp@latest`), while preserving **`stitch`**, **`mcp-lambdatest`**, and **`mcp-adb`** across hosts.
* **CLI Plugins Installed & Stitch Deduplicated (`~/.gemini/config/plugins/`)**:
  - Installed **`revenuecat`** (`26` skills) and **`revenuecat-play-billing`** (`20` skills) from [`RevenueCat/ai-toolkit`](https://github.com/RevenueCat/ai-toolkit), deduplicated `Stitch`'s MCP server, added `youtube-manager` skill, and authored [`~/knowledge/playbooks/agy_plugins_and_mcp_setup.md`](./playbooks/agy_plugins_and_mcp_setup.md).

---

## 2026-11-16 - Session Handover: Portable AGY Workspace (`bsookying/agy-workspace`), Dual-Pool Quota Monitor, Branch Separation & Brewfather Batch #1 E2E

* **Portable AGY Global Workspace (`github.com/bsookying/agy-workspace`)**:
  - Authenticated GitHub CLI (`gh`) to **`bsookying`** alongside the existing `beerjudgeben` token and created [`/Users/happylife/knowledge/scripts/sync_agy.py`](file:///Users/happylife/knowledge/scripts/sync_agy.py) to synchronize `~/.gemini/config/` (`GEMINI.md`, `skills/`, sanitized `mcp_config.template.json`) and `~/knowledge/` (`index.md`, `log.md`, `model_usage_log.md`, `scripts/`) with the private repo [`github.com/bsookying/agy-workspace`](https://github.com/bsookying/agy-workspace).
  - Calibrated account quota ceilings (`bensookying@gmail.com`) in [`/Users/happylife/knowledge/scripts/log_model_usage.py`](file:///Users/happylife/knowledge/scripts/log_model_usage.py) and [`/Users/happylife/knowledge/scripts/quota_budget_config.json`](file:///Users/happylife/knowledge/scripts/quota_budget_config.json) (**5-Hour `GEMINI MODELS` Limit = `22.03 cr`**, **Weekly Limit = `634.40 cr`**, plus separate `100%` `CLAUDE AND GPT MODELS` pool) and wired automatic subagent routing (`Argon` `1.00x`, `Carbon` `0.25x`, `Hydrogen` `0.08x`) and GitHub sync into [`/Users/happylife/.gemini/config/GEMINI.md`](file:///Users/happylife/.gemini/config/GEMINI.md).
* **Beer Judge Mobile (`beerjudgemobilev1`)**:
  - Pushed clean production App Code (`0006001`) + [`STEVE_RELEASE_NOTES.md`](file:///Users/happylife/beerjudgemobilev1/STEVE_RELEASE_NOTES.md) + [`supabase/STEVE_SUPABASE_HANDOVER.md`](file:///Users/happylife/beerjudgemobilev1/supabase/STEVE_SUPABASE_HANDOVER.md) + `'BeerSmith'` import button rename + `StyleSelectorCopyWidget` Classic/Free Style confirmation for imported recipes + post-insert `batches.batch_number` preservation + History/Scoresheet navigation ergonomics (`Back to Feedback` / `Back to History` / `Home`) to **`origin/main`**.
  - Separated and pushed QA automation suites under **`origin/Automation-Testing/android-testing`** and **`origin/Automation-Testing/ios-testing`** (`6e28083`), including the BeerSmith sample fixtures (`testing/fixtures/beersmith/`), `seed_beersmith_samples.sh`, `beersmith_e2e_test.dart`, `history_navigation_e2e_test.dart`, `run_ios_suite.sh` / `run_android_suite.sh` updates, and verified E2E execution across both Android (`Pixel_8_API_37`) and iOS (`iPhone 18 Pro`).
* **Marketing (`marketing`)**:
  - Integrated **Google Cloud Text-to-Speech API** (`en-US-Chirp3-HD-Charon`) into `yt_studio.sh`, captured `youtube/raw_assets/bjm_batch1_real.mp4` (`180s` 1080p emulator recording of Batch #1), and committed Video #1 / Video #2 prototypes (`1feb26c` on `origin/main`) for visual refinement next session.

---

## 2026-11-15 - Session Handover: Cross-Platform QA Hub (`testing/`), Master Scenarios Matrix, Dashboard Fix & Live Brewfather Pro Evaluation (`qa-testing` / `ios-testing`)

* **Beer Judge Mobile (`beerjudgemobilev1`)** — Pushed to `origin/qa-testing` and `origin/ios-testing`:
  - Created the Cross-Platform QA Hub (`testing/`) with organized `test/unit/`, `test/widget/`, and `test/live_api/` suites (`57/57` passing), runner scripts (`testing/scripts/`), and platform-split reports (`testing/results/shared/`, `testing/results/ios/`, `testing/results/android/`).
  - Upgraded the QA suite to cover the 2×2 Master Scenarios Matrix (`EZ` vs `Pro` × `Classic Style` vs `Free Style`), Simulated QR Code Scanning (`MethodChannel('flutter_barcode_scanner')`), Pro (`/50`) & EZ (`/5 ★`) PDF generation (`fill_pdf_new`) + email delivery (`send_mail`), and 100% unlocked History (`Requests` tab + Reprint QR + `Feedback list` + `Feedback` tab).
  - Fixed `styleIdFromBrewfatherStyle()` in `lib/custom_code/actions/brewfather_api.dart` to prioritize `categoryNumber` (`"18"`) over `category` (`"Pale American Ale"`), and verified the full live Brewfather Recipe (`"Sample Blonde Ale"` `18A`) -> 5-Step Pro Evaluation (`44/50`, `judgeEvalId: 46896f74-ab61-4510-98b9-e9087322c223`) + PDF/Email Scoresheet + 2-Way Sync cycle.
  - Updated `DashboardWidget`'s `+ Earn (30s Ad)` button to dark espresso text (`#1F140E`) on light warm cream (`#FDF1E6`) with `148px` max-width constraint to eliminate contrast and overlap issues on `360px` phones.
  - **Next Session Resume Point**: Click **"Brew"** on `"Sample Blonde Ale"` in Brewfather to start Batch #1 (with `Edit Batches` API key scope enabled), then run `flutter test test/live_api/live_brewfather_full_cycle_test.dart --dart-define=KEEP_TEST_DATA=true --reporter expanded` to write the `44/50` Pro Evaluation into the Batch's **Tasting Notes** (`tasteNotes` & `tasteRating`) and inspect it live in Brewfather.

---

## 2026-11-08 - 7-Episode YouTube Feature Deep-Dive Playlist & Shorts Series Pushed (`main`)

* **Marketing (`marketing`)** — Built and pushed to `origin/main` ([`github.com/beerjudgemobile/marketing`](https://github.com/beerjudgemobile/marketing)):
  - Authored `scripts/compose_youtube_video.swift`, `scripts/render_youtube_playlist.py`, and `scripts/generate_youtube_guide.py` to render multi-chapter `16:9` (`1920×1080` H.264) YouTube videos with clean Chapter Title Cards, `0.28s` crossfades, chapter-synchronized Timed On-Screen Callout Stages, CTA End Slates, and automatic `00:00` YouTube Chapter timestamp export.
  - Produced all **7 Full `16:9` Feature Deep-Dive Episodes** (`youtube/episodes/ep01..ep07.mp4`), **7 Paired `9:16` (`1080×1920`) YouTube Shorts** (`youtube/shorts/short_ep01..ep07.mp4`), **7 Custom `16:9` (`1920×1080`) High-CTR Thumbnails** (`youtube/thumbnails/thumb_ep01..ep07.png`), animated GIF previews (`youtube/previews/`), and master publishing kit [`YOUTUBE_PLAYLIST_GUIDE.md`](file:///Users/happylife/marketing/YOUTUBE_PLAYLIST_GUIDE.md) (`0` third-party certification trademark strings).
  - Mastered all 14 MP4s (`scripts/produce_youtube_audio_edition.py` + `scripts/mux_audio_mp4.swift`) with `48 kHz` `192 kbps` Stereo AAC audio combining **Studio Neural TTS Narration (`en-US-AndrewMultilingualNeural`)** + **100% Original Content-ID-Safe Acoustic Brewhouse Background Music** with lookahead sidechain ducking and VO-locked chapter timestamps.

---

## 2026-11-07 - Redone 4-Week Facebook Homebrew Group Campaign & Repo Push (`main`)

* **Marketing (`marketing`)** — Reorganized `/Users/happylife/marketing` & pushed to `origin/main` ([`github.com/beerjudgemobile/marketing`](https://github.com/beerjudgemobile/marketing)):
  - Built and rendered all 4 weeks across **iPhone 18 Pro (iOS)** and **Google Pixel 8 (Android)** with zero `"BJCP"` trademark strings and zero `"Test Ad"` banners:
    - **Week 1 (`week-01-meet-beer-judge-mobile`)**: Flagship Re-Introduction (*"Beyond 'Tastes Good, Man!'"*) — `4:5` framed silent-scroll MP4s + GIFs + 2-card `4:5` sets on iOS & Android.
    - **Week 2 (`week-02-recipe-import`)**: Relocated 2-way Brewfather sync & BeerSmith/BeerXML spotlight (`10` `4:5` cards + `6` framed `4:5` MP4s + GIFs).
    - **Week 3 (`week-03-two-phones-one-pour`)**: Synchronized **Dual-Phone Split-Screen `4:5` MP4s** (`compose_dual_framed_mp4.swift`) across `cross_platform/` (`iPhone 18 Pro` Brewer + `Google Pixel 8` Taster), `ios/`, and `android/`.
    - **Week 4 (`week-04-blind-flights-and-modes`)**: Anonymous Blind Flights, EZ vs 50-Point Pro modes, and Off-Flavor Consensus (`Diacetyl (2)`) — `4:5` framed MP4s + GIFs + 2-card `4:5` sets on iOS & Android.
  - Added master [`CALENDAR_AND_COPY_DECK.md`](file:///Users/happylife/marketing/CALENDAR_AND_COPY_DECK.md), visual gallery [`README.md`](file:///Users/happylife/marketing/README.md), and OKF v0.2 documentation (`four_week_reintro_rollout.md`).

---

## 2026-11-07 - Marketing Repository Initialized & Cross-Platform Recipe Import Kit Pushed (`main`)

* **Marketing (`marketing`)** — Registered at `/Users/happylife/marketing` & pushed `7c034bd` to `origin/main` ([`github.com/beerjudgemobile/marketing`](https://github.com/beerjudgemobile/marketing)):
  - Initialized repository with Google OKF v0.2 documentation (`knowledge/`), inline visual preview gallery (`README.md`), and portable iOS/Android capture & video-compositing scripts (`scripts/`).
  - Published `campaigns/2026-11-recipe-import/` across **iPhone 18 Pro (iOS)** and **Google Pixel 8 (Android)**:
    - `10` framed `4:5` (`2160×2700`) Facebook Homebrew Group carousel cards (`ios/facebook_cards/` & `android/facebook_cards/`).
    - `6` framed `4:5` (`1080×1350` H.264) silent-scroll Facebook MP4 videos + GIF previews (`ios/framed_videos/` & `android/framed_videos/`).
    - `12` raw `9:41` lossless screenshots + `6` raw fullscreen MP4 clips + GIFs, plus `copy_and_posting_guide.md` (`0` `"BJCP"` trademark strings).

---

## 2026-11-07 - Full App Hardening (#1–#7), Settings Provider Switcher, & Cross-Platform Push (`ios-testing`)

* **Beer Judge Mobile v1 (`beerjudgemobilev1`)** — Pushed `0020108` to `origin/ios-testing`:
  - **Community-Balanced History Monetization & 16-Modal WCAG Overhaul**: Expanded active History window to `5` unfiltered brews and `5` free reviews/batch, made volunteer judge PDF exports 100% free (`Feedback` tab + `judge_id == currentUserUid`), dropped single unlocks to `1` video ad or `1` Beer Credit (plus 1-Credit whole-batch unlock), removed every-5th-card History banners, and upgraded all 16 modals/sheets to `20–21px w800` titles and solid `48–52dp` `#2B1B12` / `#B54414` buttons.
  - **#1 Security Hardening**: Added `supabase/migrations/20261107_security_rls_and_judge_lookup.sql` (owner-only RLS on `users_data`, `security_invoker = true` on `user_view`, `public_judge_profiles`, and `lookup_judge_by_email` `SECURITY DEFINER` RPC), wired `lookupJudgeByEmail()` across `RequestFeedbackSummaryWidget`, and added `isAuthorizedQaTester()` (`false` in `kReleaseMode`) in `credit_gate.dart`.
  - **#2 2-Way Brewfather Sync Fix**: Added `supabase/functions/sync-brewfather-feedback/index.ts` to resolve the brewer's credentials server-side, fixed `FeedbackSummaryProWidget` passing `totalScore` (`/50`) instead of `overallScore` (`/10`), added `'PRO'` vs `'EZ'` (`1–5 ★`) scale handling in `brewfather_api.dart`, and enforced anonymous judge privacy.
  - **#3 Global WCAG 2.1 AA/AAA Root Theme**: Upgraded `LightModeTheme` (`primary: #BE4B18`, `primaryText: #1C1917`, `secondaryText: #57504A`, `secondary: #3D6155`) and `ThemeTypography` (`14px` `bodyMedium`, `16px` `bodyLarge`, `w500+` labels), preserving `#F49D6B` on `#332211` dark espresso headers.
  - **#4 Cloud-Synced Paid Unlocks**: Added `supabase/migrations/20261107_user_unlocks_sync.sql` (`public.user_unlocks`) and `syncUserUnlocksFromCloud()` + user-scoped local `SharedPreferences` caching in `credit_gate.dart`.
  - **#5 Batch Sensory Consensus Card**: Added `BatchConsensusSummaryCard` (`BatchConsensusStats`) at index `0` of `RequestSummaryWidget` (`Feedback list` tab) showing mean score, quality tier, 5-category sub-scores, and deduplicated off-flavor counts.
  - **#6 Unified Paywall Flows**: Added `Monthly` (`$4.99/mo`) | `Annual · Save 33%` (`$39.99/yr`) toggle + `IgnorePointer` SVG fix to `PaywallWidget`, and replaced cold onboarding paywall with `WelcomeAllowanceSheet` (`0` `"BJCP"` strings).
  - **#7 Parallel Loads, Pull-to-Refresh & Realtime**: Parallelized startup/history queries with `Future.wait`, added `RefreshIndicator` to `HistoryWidget` & `RequestSummaryWidget`, and subscribed `RequestSummaryWidget` to a Supabase Realtime `PostgresChangeFilter` channel on `evaluations` (`batch_id`).
  - **Settings `API Integrations` Provider Switcher**: Replaced stacked Brewfather + BeerSmith cards in `ProfileSettingsCopyWidget` with a segmented `Brewfather` | `BeerSmith / XML` switcher, cached `_userViewFuture`, collapsible Brewfather help accordion, conditional `Disconnect Brewfather` button, and a point-of-use `?` export-help sheet beside `Upload BeerSmith File` on `RequestEvaluationWidget`.
  - **Automated Tests**: `43/43` unit & widget tests passing (`test/`).
* **Testing Setup (`testing-setup`)** — Pushed `a78d35d` to `origin/ios-testing`:
  - Updated `integration_test/examine_scoresheet_test.dart` and `integration_test/e2e_ios_scenarios_test.dart` to cover all new UI/monetization flows and the `Brewfather | BeerSmith / XML` switcher.
  - Updated `scripts/run_all_tests.sh` (multi-file support) and `scripts/run_ios_all_tests.sh` (pre-install `Runner.app` TCC photo permission preservation).
  - Updated `HANDOVER.md` and OKF v0.2 documentation; verified `examine_scoresheet_test.dart` + `e2e_ios_scenarios_test.dart` passing end-to-end on both **iPhone 18 Pro (`iOS 27.2`)** and **Pixel 8 (`API 37`)**.

---

## 2026-11-01 - macOS 27.2 Upgrade, Xcode 27.2 Toolchain, & Full iOS Simulator Test Parity

* **Host & Toolchain Upgrade**:
  - Upgraded host to **macOS 27.2** (`Build 26B123`, Apple M5), installed **Xcode 27.2** (`Build 27B52`) and `mas` (`7.0.0`), and achieved 100% green `flutter doctor -v`.
  - Disabled Flutter 3.47 SwiftPM (`flutter config --no-enable-swift-package-manager`) for `google_mobile_ads` + `webview_flutter_wkwebview` CocoaPods alignment (41 pods installed).
* **Beer Judge Mobile v1 (`beerjudgemobilev1`)** — Pushed `f48222c` to `origin/ios-testing`:
  - Extended `run_app.sh` (`--ios`) and `stop_app.sh` (`--ios` / dual-platform shutdown) for `iPhone 18 Pro` (`iOS 27.2` / `DeviceHub.app`).
  - Fixed two iOS-specific issues uncovered during E2E testing: added `NSPhotoLibraryAddUsageDescription` to `ios/Runner/Info.plist` (preventing TCC `SIGABRT` when saving QR PNGs via `Gal.putImageBytes`) and clamped `QrCodeGenerator` (`lib/custom_code/widgets/qr_code_generator.dart`) via `LayoutBuilder` + `Flexible` (resolving a 36px bottom `RenderFlex` overflow on iPhone safe-area viewports).
  - Added OKF v0.2 playbook `knowledge/playbooks/ios_simulator_setup.md` and synced `integration_test/e2e_ios_scenarios_test.dart`.
* **Testing Setup (`testing-setup`)** — Pushed `9849150` to `origin/ios-testing`:
  - Achieved full iOS parity with Android test scripts: `scripts/setup_ios_simulator.sh`, `scripts/run_ios_smoke_test.sh`, `scripts/run_ios_all_tests.sh`, and `--ios` flags on existing runners, plus automatic `xcrun simctl privacy` photo-library TCC grants.
  - Added `integration_test/e2e_ios_scenarios_test.dart` covering Credit Balance & Settings/API Integrations, BeerXML/BeerSmith multi-recipe import + Anonymous Brewer/Location toggle + Download QR to Photos + Duplicate Batch modal, 4-step EZ Sensory Review submission, and 50-point Pro BJCP 5-tab Scoresheet verification.
  - Verified **4/4 integration suites passing (`ALL iOS TESTS PASSED! (4/4)`)** on iOS 27.2 with 0 analyzer issues.

---

## 2026-10-10 - Portfolio Initialization & OKF Federated Architecture Setup

* **Master Catalog Setup**:
  - Established central Google OKF v0.2 Master Workspace Portfolio Catalog at `~/knowledge/index.md`.
  - Registered primary project: **Beer Judge Mobile v1** (`/Users/happylife/beerjudgemobilev1`).
  - Catalog tracks project location, repository URL, active Git branch (`v1plusAPIs`), tech stack, current status, and direct links to the project's local OKF bundle.
* **Beer Judge Mobile v1 Handover Status**:
  - Pushed commit `6142a13` to `origin/v1plusAPIs`.
  - Implemented Settings Two-Tab layout, live Brewfather REST API health check, Disconnect confirmation modal, and navigation bug fixes.
  - Hardened Tri-Tier credit monetization with persistent Dashboard credit card and adaptive banner ads.
  - Current prioritized next steps: 1) End-to-end recipe import verification, 2) Rewarded ad & credit deduction verification, 3) Brewfather field mapping enhancements.

---

## 2026-10-11 - Testing Setup Project Registration & Toolchain Federation

* **Testing Setup Repository Registered**:
  - Registered [`github.com/beerjudgemobile/testing-setup`](https://github.com/beerjudgemobile/testing-setup) at `/Users/happylife/testing-setup` in the Master Catalog.
  - Designed as the central, turnkey test automation repository enabling Steve and AI coding agents (Cursor, Antigravity, Claude Code) to replicate the complete cross-platform test harness.
  - Houses automated emulator provisioning scripts, Android Studio & ADB MCP server configs, LambdaTest cloud execution specs, and the canonical **Dataset A** reference blueprint (*Uncle Bens Jam* / 64 beers / 132 evaluations / multi-judge scoresheets).
* **Scoresheets, Request Lifecycle, & Portability Documented**:
  - Formalized dual evaluation architectures: Pro BJCP Scoresheets (50-point rubric across 5 tabs: Aroma /12, Appearance /3, Flavor /20, Mouthfeel /5, Overall /10, tier badges, fault tags) and EZ Scoresheets (1–5 star ratings, tasting notes, PDF summaries).
  - Documented complete feedback request creation lifecycle (EZ vs Pro selection, paywall verification via `ensureCreditOrPaywall`, database writes, and dynamic short link generation).
  - Detailed Test Data Portability architecture (version-controlled fixtures in `fixtures/`, offline Supabase Docker execution, and CLI seeders) using *Czech Trail Boss* (18 evaluations from 10 distinct brewers) as the multi-reviewer benchmark.
  - Added dedicated operational playbooks for examining scoresheets and creating feedback requests.
* **Community-First Monetization Economy Finalized**:
  - Established lifetime free allowance: **2 Free EZ Requests** and **1 Free PRO Request** (3 batches total).
  - Finalized the "Review Reveal" mechanic: first 3 reviews on any batch are free & visible; reviews 4+ are completely blurred (mystery), requiring **3 rewarded video ads to permanently unlock 1 review** (or Pro subscription to bypass).
  - Adopted unified **$0.99 Beer Credits** (usable for EZ or PRO), **3-Pack for $2.49**, and **$39.99/yr Pro Subscription**, framed with authentic craft community messaging.
  - Locked in **History Page Rules**: **3 video ads for printable PDF export**; **last 3 beers active in History** (brews #4+ moved to Brewery Archive, Pro access only).
  - Locked in **Recipe Auto-Import Rules**: **2 free lifetime Brewfather imports on us**, then 1 Beer Credit ($0.99) or Pro subscription.
  - Locked in **Ad Placements**: Zero ads on BJCP style guidelines/resources (strict copyright exemption); adaptive banners on Dashboard and History; transition ads (interstitials) on action completion.
  - Flagged for discussion with Steve: Mobile Web Review Form vs. App Store download for casual festival QR code reviewers.

