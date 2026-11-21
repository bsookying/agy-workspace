---
okf_version: "0.2"
type: Portfolio Catalog
title: Master Workspace Portfolio Catalog
description: Central registry and progressive disclosure index for all software projects and repositories across the workspace.
tags: [master-catalog, okf, portfolio, workspace]
status: stable
generated:
  by: gemini-cli/v1.0
  at: 2026-10-10T22:54:00-07:00
---

# Master Workspace Portfolio Catalog

Welcome to the central **Google OKF (Open Knowledge Format v0.2)** Master Catalog. This catalog indexes all active repositories and projects in this workspace, providing quick discovery, stack details, current branches, and direct links to each project's local knowledge bundle.

---

## Active Projects Registry

### 1. [Beer Judge Mobile v1](file:///Users/happylife/beerjudgemobilev1/knowledge/index.md)
* **Path**: `/Users/happylife/beerjudgemobilev1`
* **Repository**: [`github.com/beerjudgemobile/beerjudgemobilev1`](https://github.com/beerjudgemobile/beerjudgemobilev1)
* **Active Branch**: [`main`](https://github.com/beerjudgemobile/beerjudgemobilev1/tree/main) (App Code + Supabase) & [`Automation-Testing/android-testing`](https://github.com/beerjudgemobile/beerjudgemobilev1/tree/Automation-Testing/android-testing) / [`Automation-Testing/ios-testing`](https://github.com/beerjudgemobile/beerjudgemobilev1/tree/Automation-Testing/ios-testing) (QA Automation Suites)
* **Domain**: Cross-platform mobile sensory evaluation app for BJCP homebrew and commercial beer judging.
* **Tech Stack**: Flutter 3.47, Dart, Riverpod, Supabase (Auth, PostgreSQL, RLS/RPC, Realtime, Edge Functions), RevenueCat (Monthly/Annual Subscriptions & Consumable Credits), Google Mobile Ads (AdMob), Brewfather REST API, BeerSmith / BeerXML.
* **Current Status**: Clean App Code + Supabase handover (`supabase/STEVE_SUPABASE_HANDOVER.md`) pushed to `origin/main` (`b30e120`); full QA automation suites pushed to `origin/Automation-Testing/android-testing` and `origin/Automation-Testing/ios-testing` (`159d8d1`). Completed visible `Batch #` capture + post-insert `batch_number` trigger preservation, `StyleSelectorCopyWidget` Classic/Free Style confirmation for imported recipes, context-aware History & Scoresheet navigation (`Back to Feedback` + `Back to History` + `Home`), BeerSmith sample fixtures + E2E suite (`beersmith_e2e_test.dart`, `history_navigation_e2e_test.dart`), batch-anchored 2-way Brewfather feedback sync (`for **Batch #1**`), 3-judge EZ bottle label E2E scenario (`brewfather_pro_e2e_test.dart`), `BeerSmith` button rename on `RequestEvaluationWidget`, 3-Tab Profile Settings (`Profile | Brewfather API | BeerSmith`), and 100% Unlocked History & Batch Reviews.
* **Next Roadmap**:
  1. Have Steve run `supabase/STEVE_SUPABASE_HANDOVER.md` in Cursor to apply the SQL migrations and deploy `sync-brewfather-feedback`, `consume-beer-credit`, and `admob-ssv-webhook`.
  2. Add Anonymous Request (`Switch` ON) and Anonymous Judge Feedback (`Provide Anonymous Feedback: Yes`) test cases to `brewfather_pro_e2e_test.dart`.
  3. Configure RevenueCat `monthly` (`$4.99/mo`) + `annual` (`$39.99/yr`) packages in App Store Connect & Google Play Console for TestFlight / Internal Track builds.
* **Project Knowledge Bundle**:
  * [Project Root Manifest](file:///Users/happylife/beerjudgemobilev1/knowledge/index.md)
  * [Mobile App Domain Index](file:///Users/happylife/beerjudgemobilev1/knowledge/app/index.md)
  * [Flutter Application & Backend Overview](file:///Users/happylife/beerjudgemobilev1/knowledge/flutter_app.md)
  * [Tri-Tier Monetization Spec](file:///Users/happylife/beerjudgemobilev1/knowledge/app/monetization.md)
  * [Brewfather Integration Spec](file:///Users/happylife/beerjudgemobilev1/knowledge/app/brewfather_integration.md)
  * [Profile Settings & Provider Integrations](file:///Users/happylife/beerjudgemobilev1/knowledge/app/settings.md)
  * [iOS Simulator & Xcode 27 Setup](file:///Users/happylife/beerjudgemobilev1/knowledge/playbooks/ios_simulator_setup.md)
  * [Project Session Log & Handover](file:///Users/happylife/beerjudgemobilev1/knowledge/log.md)

### 2. [Testing Setup](file:///Users/happylife/testing-setup/knowledge/index.md)
* **Path**: `/Users/happylife/testing-setup`
* **Repository**: [`github.com/beerjudgemobile/testing-setup`](https://github.com/beerjudgemobile/testing-setup)
* **Active Branch**: [`ios-testing`](https://github.com/beerjudgemobile/testing-setup/tree/ios-testing) (branched from `main`)
* **Domain**: Unified cross-platform test automation infrastructure, emulator lifecycle toolchain, LambdaTest cloud QA orchestration, and locked-in reference test datasets for Beer Judge Mobile.
* **Tech Stack**: Flutter Integration Test, Xcode 27.2 / iOS 27.2 Simulator (iPhone 18 Pro), Android Studio AVD (Pixel 8 API 37), MCP (`mcp-adb`, `mcp-lambdatest`), Bash, Python 3.13, Cursor Rules (`.cursorrules`).
* **Current Status**: Pushed `a78d35d` to `origin/ios-testing`. 100% pass across all 4 iOS 27.2 (`iPhone 18 Pro`) and Android 17 (`Pixel_8_API_37`) integration suites (`smoke_test`, `examine_scoresheet_test`, `create_request_test`, `e2e_ios_scenarios_test`) including `BatchConsensusSummaryCard`, Pull-to-Refresh, `PaywallWidget` `Annual · Save 33%` ↔ `Monthly` toggle, `WelcomeAllowanceSheet`, Settings `Brewfather | BeerSmith / XML` switcher, and automatic iOS multi-test TCC Photo Library preservation.
* **Project Knowledge Bundle**:
  * [Project Root Manifest](file:///Users/happylife/testing-setup/knowledge/index.md)
  * [Setup & Toolchain Index](file:///Users/happylife/testing-setup/knowledge/setup/index.md)
  * [Pixel 8 Emulator Setup](file:///Users/happylife/testing-setup/knowledge/setup/emulator.md)
  * [iPhone 18 Pro iOS Simulator Setup](file:///Users/happylife/testing-setup/knowledge/setup/ios_simulator.md)
  * [LambdaTest Cloud QA Spec](file:///Users/happylife/testing-setup/knowledge/setup/lambdatest.md)
  * [Android Studio & ADB MCP Spec](file:///Users/happylife/testing-setup/knowledge/setup/mcp_adb.md)
  * [Scoresheet Architecture Spec](file:///Users/happylife/testing-setup/knowledge/architecture/scoresheets.md)
  * [Feedback Request Lifecycle Spec](file:///Users/happylife/testing-setup/knowledge/architecture/request_lifecycle.md)
  * [Monetization Architecture Spec](file:///Users/happylife/testing-setup/knowledge/architecture/monetization.md)
  * [Reference Dataset A Index](file:///Users/happylife/testing-setup/knowledge/dataset/index.md)
  * [Locked-In Dataset A Blueprint](file:///Users/happylife/testing-setup/knowledge/dataset/dataset_a_reference.md)
  * [Test Data Portability Architecture](file:///Users/happylife/testing-setup/knowledge/dataset/data_portability.md)
  * [Smoke Test Runbook](file:///Users/happylife/testing-setup/knowledge/playbooks/smoke_test_runbook.md)
  * [Examine Scoresheets Playbook](file:///Users/happylife/testing-setup/knowledge/playbooks/examine_scoresheets_playbook.md)
  * [Create Request Playbook](file:///Users/happylife/testing-setup/knowledge/playbooks/create_request_playbook.md)
  * [Project Session Log & Handover](file:///Users/happylife/testing-setup/knowledge/log.md)

### 3. [Marketing & Creative Assets](file:///Users/happylife/marketing/knowledge/index.md)
* **Path**: `/Users/happylife/marketing`
* **Repository**: [`github.com/beerjudgemobile/marketing`](https://github.com/beerjudgemobile/marketing)
* **Active Branch**: [`main`](https://github.com/beerjudgemobile/marketing/tree/main)
* **Domain**: Unified **BJM Marketing Studio (Facebook + YouTube)** (`studio.sh` / `studio.bat`, `http://127.0.0.1:8765`), **3 Official `4:5` Grain-to-Glass Boosted Facebook Video Ads** (`Concept 1: 4 Checks`, `Concept 2: Recipe Tweak`, `Concept 3: Built for Brewfather Brewers`), **20-Post Visual `70/30` Facebook Community Page & Homebrew Group Queue** (`campaigns/community-page/post_queue.json` + 14 custom `1080×1350` cards), and **7-Episode YouTube Feature Deep-Dive Playlist & Shorts Series** (`16:9` MP4s, `9:16` Shorts, custom thumbnails).
* **Tech Stack**: Python 3 (`studio.sh` / `yt_studio_server.py` + `fb_page_service.py` + `fb_studio_ui.js`, Meta Graph API `v21.0` server-side scheduler & comment triage, Google Cloud TTS `en-US-Chirp3-HD-Charon` + SciPy lookahead ducking, Headless Chrome `16:9`, `9:16` & `4:5` renderer), Swift (`AVFoundation` / `AVAssetWriter` multi-chapter & `4:5` MP4 compositors), Google OKF v0.2.
* **Current Status**: Connected live to **Beer Judge Mobile Facebook Page (`477952378732661`, `expires: NEVER`)** via `mcp-fb-page` and `fb_page_service.py` with all 7 Page/Business scopes; completed all 3 official `4:5` Grain-to-Glass boosted video ads (`concept01..03.mp4`); rendered 14 custom `4:5` community & brand-free group graphic cards (`render_community_page_cards.py`) so 20/20 queued items have visuals; and enforced **Dual Co-Founder Sign-Off (`Ben ✓ + Steve ✓`)** in Studio before Facebook scheduling unlocks.
* **Project Knowledge Bundle**:
  * [Project Root Manifest](file:///Users/happylife/marketing/knowledge/index.md)
  * [Campaigns Index](file:///Users/happylife/marketing/knowledge/campaigns/index.md)
  * [Grain-to-Glass Facebook Boosted Video Ads (Concepts 1–3)](file:///Users/happylife/marketing/knowledge/campaigns/grain_to_glass_fb_ads.md)
  * [BJM Marketing Studio & Co-Founder Facebook Scheduler Playbook](file:///Users/happylife/marketing/knowledge/playbooks/bjm_marketing_studio_and_fb_scheduler.md)
  * [YouTube 7-Episode Feature Playlist Spec](file:///Users/happylife/marketing/knowledge/campaigns/youtube_feature_playlist.md)
  * [Four-Week Facebook Rollout Spec](file:///Users/happylife/marketing/knowledge/campaigns/four_week_reintro_rollout.md)
  * [Recipe Import Launch Deep-Dive (Week 2)](file:///Users/happylife/marketing/knowledge/campaigns/recipe_import_launch.md)
  * [Asset Capture & Compositing Playbook](file:///Users/happylife/marketing/knowledge/playbooks/asset_capture_pipeline.md)
  * [3-Model Controlled Bake-Off Study](file:///Users/happylife/marketing/knowledge/studies/fb_ad_concept2_3model_bakeoff.md)
  * [Project Session Log](file:///Users/happylife/marketing/knowledge/log.md)

### 4. [Portable AGY Global Workspace](./playbooks/agy_plugins_and_mcp_setup.md)
* **Path**: `~/agy-workspace` (syncs `~/.gemini/config/` & `~/knowledge/` across macOS `/Users/happylife` and Windows `C:\Users\benso`)
* **Repository**: [`github.com/bsookying/agy-workspace`](https://github.com/bsookying/agy-workspace) *(Private)*
* **Active Branch**: [`main`](https://github.com/bsookying/agy-workspace/tree/main)
* **Domain**: Cross-OS synchronization repository (**macOS**, **Windows**, & **Linux/WSL**) for Antigravity (AGY) global rules (`GEMINI.md` with Mandatory Per-Task Model Fitness + 5-Hour & 7-Day Weekly Daily Allocation Gate), custom skills (`okf`, `flutter`, `android-studio`, `mobile-uiux`, `youtube-manager`, `marketing-copy`), custom & vendor plugins (`fb-community-manager`, `revenuecat`, `revenuecat-play-billing`), sanitized 8-server MCP configuration (`dart-flutter`, `supabase`, `revenuecat`, `chrome-devtools`, `stitch`, `mcp-lambdatest`, `mcp-adb`, `mcp-fb-page`), calibrated Dual-Pool Quota & Model Study Logger (`log_model_usage.py`, `model_study.jsonl`), and this Master OKF v0.2 Workspace Portfolio Catalog.
* **Tech Stack**: Python 3 (`sync_agy.py`, `log_model_usage.py`, `audit_ad_copy.py`, `fb_page_cli.py`, `fb_mcp_server.py`), GitHub CLI (`gh` authenticated as `bsookying`), Model Context Protocol (MCP), Google OKF v0.2.
* **Current Status**: Full Windows + macOS parity (`.mcp_secrets.json` & `.fb_page_secrets.json` local `0600` secret isolation, `{{HOME}}` path normalization, automatic host-aware MCP server enable/disable, custom `fb-community-manager` plugin sync, `sync_agy.py plugins` bootstrap, and `Stitch` / `fb-community-manager` MCP deduplication).
* **Global Workspace Playbooks**:
  * [Global Playbooks Index](./playbooks/index.md)
  * [AGY Plugins, MCP Servers & Cross-Platform Setup](./playbooks/agy_plugins_and_mcp_setup.md)

### 5. Beer-IQ YouTube Manager & Beer Judge Mobile v2 (Windows Host)
* **Paths**: `C:\Users\benso\source\repos\Youtube_Manager` & `C:\Users\benso\source\repos\beerjudgemobilev2`
* **Domain**: Local OAuth 2.0 YouTube channel management & zero-quota pre-flight upload pipeline (`yt_manager.py`, `preflight_pipeline.py`, `preview_dashboard.html`) for **Beer-IQ (`@beer-iq`)**, alongside the **Beer Judge Mobile v2** Flutter/Supabase/RevenueCat workspace.
* **Tech Stack**: Python 3 (YouTube Data API v3, YouTube Analytics API v2, Google Cloud TTS), HTML/CSS preview dashboards, Flutter 3 / Dart 3.12 (`dart mcp-server`), Supabase, RevenueCat (`purchases_flutter`).
* **Global Skill**: `~/.gemini/config/skills/youtube-manager/SKILL.md` (synced via `agy-workspace`).

### 6. [LogSimv2](file:///Users/happylife/LogSimv2/knowledge/index.md)
* **Path**: `/Users/happylife/LogSimv2`
* **Repository**: [`github.com/bsookying/LogSimv2`](https://github.com/bsookying/LogSimv2) *(Fork of [`phreezone/LogSimv2`](https://github.com/phreezone/LogSimv2))*
* **Active Branch**: [`main`](https://github.com/bsookying/LogSimv2/tree/main) (`7ddd64b`)
* **Domain**: Modular synthetic security-log generator and purple-team orchestration engine for **Palo Alto Networks Cortex XSIAM** (25 auto-discovered log modules, 954 named threats / 481 on-demand analytics, 23 attack scenarios + 21 identity campaigns + 6 XDR WinRM Atomic Red Team stories).
* **Tech Stack**: Python 3.11, Flask SPA Dashboard (`dashboard/app.py` + `index.html`, `/api/v1/*`, FastMCP server), 6 ingestion transports (Syslog TCP, HTTP Collector, AWS S3, GCP Pub/Sub, Windows WEC mTLS, XSIAM Cribl Receiver with automatic fallback), Docker/Compose, GHCR CI, AWS CloudFormation (`S3LogSim.yaml`), GCP Terraform (`terraform/gcp_pubsub/`), Cortex XSIAM Correlation Rules (`XSIAM imports/`), Google OKF v0.2.
* **Current Status**: Synced with `upstream/main` (`3c27a12`, incl. `v2.8` XDR closed-loop scorecard & syslog port-probe fallback), integrated **Settings UI v4** natively into `dashboard/app.py` and `dashboard/templates/index.html` (41 `.env` keys across 10 integration cards + 5 polish fixes), retired the 3 standalone `patch_settings_*.py` scripts, and documented with a complete OKF v0.2 `knowledge/` bundle.
* **Project Knowledge Bundle**:
  * [Project Root Manifest](file:///Users/happylife/LogSimv2/knowledge/index.md)
  * [Architecture Index](file:///Users/happylife/LogSimv2/knowledge/architecture/index.md)
  * [Core Simulator Engine & Configuration](file:///Users/happylife/LogSimv2/knowledge/architecture/core_engine.md)
  * [Generator Modules & Plugin Catalog](file:///Users/happylife/LogSimv2/knowledge/architecture/modules_catalog.md)
  * [Transports & Integrations](file:///Users/happylife/LogSimv2/knowledge/architecture/transports_and_integrations.md)
  * [Fork Customizations & Upstream Delta](file:///Users/happylife/LogSimv2/knowledge/architecture/fork_customizations.md)
  * [Web Dashboard UI](file:///Users/happylife/LogSimv2/knowledge/app/dashboard_ui.md)
  * [HTTP API & MCP Control Contract](file:///Users/happylife/LogSimv2/knowledge/app/api_contract.md)
  * [Deployment, Docker & Cloud IaC](file:///Users/happylife/LogSimv2/knowledge/playbooks/deployment_and_iac.md)
  * [XSIAM Imports & Operational Maintenance](file:///Users/happylife/LogSimv2/knowledge/playbooks/xsiam_imports_and_ops.md)
  * [Project Session Log](file:///Users/happylife/LogSimv2/knowledge/log.md)

---

## Federated Knowledge Guidelines

* **Project Independence**: Each repository maintains its own git-native `knowledge/` directory conforming to OKF v0.2.
* **Registration**: When starting or cloning a new project in `/Users/happylife/`, add an entry to this Master Catalog and append an event to [`~/knowledge/log.md`](file:///Users/happylife/knowledge/log.md).
* **Catch Me Up**: Asking *"catch me up"* in a new session will inspect this Master Catalog to identify the current or requested project, read that project's `knowledge/log.md`, and resume work seamlessly.
