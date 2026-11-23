---
okf_version: "0.2"
type: Portfolio Catalog
title: Master Workspace Portfolio Catalog
description: Central registry and progressive disclosure index for all software projects and repositories across the workspace.
tags: [master-catalog, okf, portfolio, workspace]
status: stable
generated:
  by: antigravity/v1.0
  at: 2026-11-21T19:12:00-08:00
---

# Master Workspace Portfolio Catalog

Welcome to the central **Google OKF (Open Knowledge Format v0.2)** Master Catalog. This catalog indexes all active repositories and projects in this workspace, providing quick discovery, stack details, current branches, and direct links to each project's local knowledge bundle.

---

## Active Projects Registry

### 1. [Beer Judge Mobile v1](file:///Users/happylife/beerjudgemobilev1/knowledge/index.md)
* **Path**: `/Users/happylife/beerjudgemobilev1`
* **Repository**: [`github.com/beerjudgemobile/beerjudgemobilev1`](https://github.com/beerjudgemobile/beerjudgemobilev1)
* **Active Branch**: [`main`](https://github.com/beerjudgemobile/beerjudgemobilev1/tree/main) (Clean Production App Code + Supabase; all QA suites consolidated in `testing-setup`)
* **Domain**: Cross-platform mobile sensory evaluation app for homebrew and commercial beer judging.
* **Tech Stack**: Flutter 3.47, Dart, Riverpod, Supabase (Auth, PostgreSQL, RLS/RPC, Realtime, Edge Functions), RevenueCat (Monthly/Annual Subscriptions & Consumable Credits), Google Mobile Ads (AdMob), Brewfather REST API, BeerSmith / BeerXML.
* **Current Status**: Completed P0/P1 pre-release security & Recipe Import hardening (`20261120_secure_credit_ledger.sql`, ECDSA-verified `admob-ssv-webhook`, `grant-purchased-credits`, release-safe `ad_unit_ids.dart`, non-consuming cancelled-import guard, Brewfather pagination, BeerSmith parser hardening), plus 4 UI/resiliency fixes caught by the canonical `testing-setup` P0 suites (`Brewfather Not Connected` `AlertDialog` layout fix, EZ/Pro Email Invite judge anonymity & list reset fix, pre-migration `batches.brewfather_batch_id` resiliency, and safe `restorePurchases()` guard).
* **Next Roadmap**:
  1. Have Steve run `supabase/STEVE_SUPABASE_HANDOVER.md` (§2–§6) to apply the SQL migrations (`users_data` RLS lockdown, `user_unlocks`, `20261120_secure_credit_ledger.sql`) and deploy `sync-brewfather-feedback`, `consume-beer-credit`, `grant-purchased-credits`, and `admob-ssv-webhook`, then re-run `live_rls_and_edge_security_test.dart`.
  2. Configure RevenueCat `monthly` (`$4.99/mo`) + `annual` (`$39.99/yr`) packages and production AdMob unit IDs (`admob.release.json`) for TestFlight / Google Play Internal Track builds.
  3. Complete the 8-item Physical-Device Manual Release Sign-Off Checklist (real camera QR, OS FilePicker, StoreKit/Play Billing sandboxes, Apple/Google OAuth, Universal Links, Release QA-bypass lockout).
* **Project Knowledge Bundle**:
  * [Project Root Manifest](file:///Users/happylife/beerjudgemobilev1/knowledge/index.md)
  * [Mobile App Domain Index](file:///Users/happylife/beerjudgemobilev1/knowledge/app/index.md)
  * [Flutter Application & Backend Overview](file:///Users/happylife/beerjudgemobilev1/knowledge/flutter_app.md)
  * [Tri-Tier Monetization Spec](file:///Users/happylife/beerjudgemobilev1/knowledge/app/monetization.md)
  * [Brewfather Integration Spec](file:///Users/happylife/beerjudgemobilev1/knowledge/app/brewfather_integration.md)
  * [Profile Settings & Provider Integrations](file:///Users/happylife/beerjudgemobilev1/knowledge/app/settings.md)
  * [iOS Simulator & Xcode 27 Setup](file:///Users/happylife/beerjudgemobilev1/knowledge/playbooks/ios_simulator_setup.md)
  * [Project Session Log & Handover](file:///Users/happylife/beerjudgemobilev1/knowledge/log.md)

### 2. [Automation Testing (Canonical QA Repo)](file:///Users/happylife/testing-setup/knowledge/index.md)
* **Path**: `/Users/happylife/automation-testing` (macOS: `~/automation-testing` · migrated from `/Users/happylife/testing-setup`)
* **Repository**: [`github.com/beerjudgemobile/automation-testing`](https://github.com/beerjudgemobile/automation-testing) *(Migrated from `testing-setup`)*
* **Active Branch**: [`main`](https://github.com/beerjudgemobile/automation-testing/tree/main) (`069a1e3` — Canonical Single Source of Truth for All `27` QA Suites)
* **Domain**: Canonical cross-platform QA repository (`27` secret-scrubbed suite files: `7` unit, `5` widget, `3` live API/RLS, `12` on-device E2E), BeerSmith & Dataset A fixtures, cross-platform `sync_to_app.sh` staging into `beerjudgemobilev1`, Mac User Setup docs (`docs/mac-user-setup/`), and live Supabase release-blocker gates for Beer Judge Mobile.
* **Tech Stack**: Flutter Test & Integration Test, Xcode 27.2 / iOS 27.2 Simulator (`iPhone 18 Pro`), Android Studio AVD (`Pixel_8_API_37`, `-gpu auto`), MCP (`dart-flutter`, `mcp-adb`, `mcp-lambdatest`), Bash (`sync_to_app.sh`, `run_unit_and_api_tests.sh`, `run_all_tests.sh`, `run_ios_all_tests.sh`).
* **Current Status**: Consolidated all 27 canonical test suites onto `main` with 100% hardcoded-secret removal (`.qa_secrets.json` `0600` local injection), self-seeding E2E suites, and complete P0 + P1 pre-release coverage (`#1`–`#10`: RLS/Edge security gate, Brewfather & BeerSmith parser edge/stress suites, Credit Gate & Ad-ID invariants, Comprehensive Recipe Import E2E, Cross-User/Anonymous Brewfather E2E, Auth/Onboarding/3-Tab Settings Lifecycle E2E, Complete Evaluations/Faults/Bounds E2E, History Independent Filters + Live Realtime Push + Resources E2E, and Monetization/Paywall/PDF Unlock E2E).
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
* **Active Branch**: [`feat/studio-and-drive-sync`](https://github.com/beerjudgemobile/marketing/tree/feat/studio-and-drive-sync) (`main` untouched)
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
* **Domain**: Cross-OS synchronization repository (**macOS**, **Windows**, & **Linux/WSL**) for Antigravity (AGY) global rules (`GEMINI.md` with Mandatory Branch-First, Steve Co-Founder Summary, and Per-Task Model Fitness + 5-Hour & 7-Day Weekly Daily Allocation Gates), custom skills (`okf`, `flutter`, `android-studio`, `mobile-uiux`, `youtube-manager`, `marketing-copy`), custom & vendor plugins (`fb-community-manager`, `wp-site-manager`, `revenuecat`, `revenuecat-play-billing`), sanitized 9-server MCP configuration (`dart-flutter`, `supabase`, `revenuecat`, `chrome-devtools`, `stitch`, `mcp-lambdatest`, `mcp-adb`, `mcp-fb-page`, `mcp-wordpress`), calibrated Dual-Pool Quota & Model Study Logger (`log_model_usage.py`, `model_study.jsonl`), and this Master OKF v0.2 Workspace Portfolio Catalog.
* **Tech Stack**: Python 3 (`sync_agy.py`, `log_model_usage.py`, `audit_ad_copy.py`, `fb_page_cli.py`, `fb_mcp_server.py`, `wp_mcp_server.py`), GitHub CLI (`gh` authenticated as `bsookying`), Model Context Protocol (MCP), Google OKF v0.2.
* **Current Status**: Full Windows + macOS parity (`.mcp_secrets.json`, `.fb_page_secrets.json`, & `.wp_site_secrets.json` local `0600` secret isolation, `{{HOME}}` path normalization, automatic host-aware MCP server enable/disable & macOS Homebrew `npx` hydration, custom `fb-community-manager` + `wp-site-manager` plugin sync, `sync_agy.py plugins` bootstrap, and `Stitch` MCP deduplication).
* **Global Workspace Playbooks**:
  * [Global Playbooks Index](./playbooks/index.md)
  * [AGY Plugins, MCP Servers & Cross-Platform Setup](./playbooks/agy_plugins_and_mcp_setup.md)
  * [Ben's Top Slash Commands & Skills Cheat Sheet](./playbooks/my_top_skills.md)

### 5. Beer-IQ YouTube Manager & Beer Judge Mobile v2 (Windows Host)
* **Paths**: `/Users/happylife/Youtube_Manager` & `/Users/happylife/beerjudgemobilev2`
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

### 7. [Living Portfolio & Resume Engine](file:////Users/happylife/living-portfolio/knowledge/index.md)
* **Path**: `/Users/happylife/living-portfolio`
* **Repository**: `github.com/bsookying/living-portfolio` *(Ready to publish)*
* **Domain**: Single-source **Executive Living Resume & Engineering Portfolio** unifying 20+ years of cybersecurity & SOC transformation leadership (Palo Alto Networks, Trellix/McAfee, Ciphent, CISSP, MITRE MAD) with 2025–2026 AI purple-team labs (`agentic-sec-lab`), multi-gen telemetry simulation (`Gambit -> LogWeaver -> LogSimv2`), OKF/MCP swarms, and commercial mobile SaaS (`Beer Judge Mobile`).
* **Tech Stack**: React 19, TypeScript, Vite 8 ("Executive Telemetry Bento" Dark/Light + `@media print`), Python 3 (`scripts/sync_living_resume.py` OKF/GCP/OPSEC compiler), ATS Markdown, LaTeX, GitHub Actions Pages.
* **Project Knowledge Bundle**:
  * [Project Root Manifest](file:////Users/happylife/living-portfolio/knowledge/index.md)
  * [System Architecture & Data Pipeline](file:////Users/happylife/living-portfolio/knowledge/architecture.md)
  * [OPSEC, PII Hygiene & Sanitization Guardrails](file:////Users/happylife/living-portfolio/knowledge/opsec_and_sanitization.md)
  * [Project Session Log](file:////Users/happylife/living-portfolio/knowledge/log.md)

### 8. [Learn AI with Happy (`@learnAIwithHappy`)](file:///Users/happylife/learn-ai-with-happy/docs/index.md)
* **Path**: `/Users/happylife/learn-ai-with-happy` (macOS) · `/Users/happylife/learn-ai-with-happy` (Windows)
* **Repository**: [`github.com/bsookying/learn-ai-with-happy`](https://github.com/bsookying/learn-ai-with-happy) *(Public — 3-Pillar Layout, `10/10` OWASP × ATLAS Labs + `10/10` Illustrated `WALKTHROUGH.md`s, DVMCP Guide, Episode 00 Setup, Windows 11 & macOS Apple M5 Podman Benchmarks)*
* **Active Branches**: [`feat/macos-podman-and-walkthroughs`](https://github.com/bsookying/learn-ai-with-happy/tree/feat/macos-podman-and-walkthroughs) (macOS Podman `6.2.0` + `libkrun` benchmark & `10/10` Retina `WALKTHROUGH.md` rollout — ready for PR/merge) · [`main`](https://github.com/bsookying/learn-ai-with-happy/tree/main)
* **Domain**: Public hands-on Applied AI Engineering & AI Security Labs companion repo (`applied-ai-engineering/`, `agentic-ai-security-labs/`, `security-tools/`) for the **`@learnAIwithHappy`** YouTube channel — viewers clone or point Antigravity CLI / Cursor / Claude Code at `AGENTS.md` + `WALKTHROUGH.md` to follow along live (designed for rootless **Podman / Podman AI Lab (`RamaLama`)** + Docker/OrbStack parity).
* **Private Planning Hub**: [~/knowledge/learn-ai-with-happy/index.md](./learn-ai-with-happy/index.md)

### 9. [Beer Judge Mobile Website (`beerjudgemobile.com`)](file:///Users/happylife/website/knowledge/index.md)
* **Path**: `/Users/happylife/website`
* **Repository**: [`github.com/beerjudgemobile/website`](https://github.com/beerjudgemobile/website)
* **Active Branches**: [`fix/website-v1-updates`](https://github.com/beerjudgemobile/website/tree/fix/website-v1-updates) (Active site overhaul & QA branch) · [`main`](https://github.com/beerjudgemobile/website/tree/main) (Protected live baseline — merge via PR only)
* **Domain**: Git-backed WordPress + Elementor Pro website management, Craft Malt & Hop brand system, mobile-app deep-link route contracts (`8` locked URLs including `/app-download/` QR bottle router), and automated 3-Tier Website QA & Draft Preview pipeline for **`https://beerjudgemobile.com`**.
* **Tech Stack**: WordPress 7.1.5 (`Hello Elementor`), Elementor Pro 4.2.3, All in One SEO (AIOSEO 5.0.1.1), Python 3 (`scripts/wp_sync.py` Git ↔ WP REST/MCP sync & `[DRAFT PREVIEW]` engine, `testing/run_tests.py` + `_MiniCDP` Headless Chrome 3-viewport screenshot harness, `mcp-wordpress` / `wp-site-manager` plugin), Google OKF v0.2.
* **Current Status**: Pulled full live baseline (`20` pages, `4` posts, `20` Elementor templates, `106` media assets); built 3-Tier QA suite (`./test_site.sh` / `test_site.bat`, currently **`11/17` checks passing ✅**); staged **Workstream 1 (`/app-download/` `#1008` → WP Draft `#1164`)** + authored co-founder QR/Universal Links audit for Steve; and built, verified, & staged **Workstream 2 (`Homepage #858` → WP Draft `#1170`)** ready for Ben's visual review (`main` and live site untouched).
* **Next Roadmap**:
  1. Complete Ben's visual review of **Workstream 2 (`Homepage #858` / Draft `#1170`)** via on-demand `localhost:8788` preview server.
  2. **Workstream 3**: Lift `#858`'s top navbar into **Global Header (`#9`)** site-wide (removing inline duplicate on `#858`) and refresh **Global Footer (`#110`)** (`© 2026`, `/faq/`, `Privacy`, `Terms`, `Contact`, `mailto:info@beerjudgemobile.com`, `@beer-iq` socials → `12/17` ✅).
  3. **Workstream 4 & 5**: Refresh inner pages (`FAQ #53`, `Contact #59`, `Beer Evaluation Resources #889`, `Legal #532`, `Resources`, `Confirmed`, `Privacy`, `Terms` → `16/17` ✅), draft stray test pages (`#929`, `#545`, `#534`, `#15` → `17/17` ✅), finalize `#1008` with Steve, and run `--confirm-live` + Tier 3 live smoke check.
* **Project Knowledge Bundle**:
  * [Project Root Manifest](file:///Users/happylife/website/knowledge/index.md)
  * [Design System Index](file:///Users/happylife/website/knowledge/design/index.md)
  * [Color Palette, Global Tokens & Cross-Platform Alignment](file:///Users/happylife/website/knowledge/design/color_palette_and_tokens.md)
  * [Typography, Responsive Grid & UI Component System](file:///Users/happylife/website/knowledge/design/typography_and_components.md)
  * [WordPress Theme, Header/Footer Templates & Media Library](file:///Users/happylife/website/knowledge/design/theme_templates_and_media.md)
  * [Architecture & Sync Index](file:///Users/happylife/website/knowledge/architecture/index.md)
  * [Marketing-to-Website Pipeline & Workstream 2 Blueprint](file:///Users/happylife/website/knowledge/architecture/marketing_to_website_pipeline.md)
  * [Git ↔ WordPress Sync, Drift Guard & Draft Workflow](file:///Users/happylife/website/knowledge/architecture/git_wp_sync_workflow.md)
  * [Mobile-App Critical Route Registry](file:///Users/happylife/website/knowledge/architecture/app_linked_routes.md)
  * [QR Bottle Scan Flow, Universal Links Audit & Co-Founder Summary for Steve](file:///Users/happylife/website/knowledge/architecture/qr_deep_links_and_steve_summary.md)
  * [Website Issues, Plain-English Context & Fixes Roadmap](file:///Users/happylife/website/knowledge/pages/issues_and_fixes_roadmap.md)
  * [Complete Site Inventory & Baseline Audit Findings](file:///Users/happylife/website/knowledge/pages/site_inventory_and_audit.md)
  * [Website 3-Tier Testing, Preview & Verification Workflow](file:///Users/happylife/website/knowledge/playbooks/website_testing_workflow.md)
  * [Project Session Log & Changelog](file:///Users/happylife/website/knowledge/log.md)

### 10. [Mastering Caldera](file:///Users/happylife/mastering-caldera/docs/index.md)
* **Path**: `/Users/happylife/mastering-caldera` (Windows: `C:\Users\benso\source\repos\mastering-caldera`)
* **Repository**: [`github.com/bsookying/mastering-caldera`](https://github.com/bsookying/mastering-caldera) *(Private)*
* **Companion Publication Path**: `/Users/happylife/learn-ai-with-happy/security-tools/mastering-caldera`
* **Active Branches**: [`feat/cockpit-and-engine`](https://github.com/bsookying/mastering-caldera/tree/feat/cockpit-and-engine) (`7bff5b5` — Sprint A Split-Screen Lab Cockpit & Video/Audio Engine, cut from [`feat/macos-parity`](https://github.com/bsookying/mastering-caldera/tree/feat/macos-parity) @ `d9a0e6b`) · [`main`](https://github.com/bsookying/mastering-caldera/tree/main) (`eb9c8ce`, untouched)
* **Domain**: Cross-OS (Windows 11 + macOS Apple Silicon) Tier-1 **MITRE Caldera `5.2.0`** 2-container Podman adversary emulation lab (`caldera` `:8888` w/ `training` & `emu` `541`-ability plugins + disposable Linux `caldera-victim` running native `arm64`/`amd64` Sandcat + loopback `ttyd` v1.7.7 dual-pane `tmux` terminal on `127.0.0.1:7681`), **Happy Studio (`:8766`)** w/ **Split-Screen Lab Cockpit (`/cockpit`, `?clean=1` Recording Mode, `/caldera-proxy/`)**, upgraded `produce_episode.py` (embedded `"video"`/`"video_fullscreen"` beats w/ Smart Duration Sync, `-24 dB` procedural ambient bed + `-14 LUFS` `loudnorm`, `"shorts": [...]` multi-shorts), and the locked **6-Episode (`8:30–11:00`) + `2–3` Shorts/ep + `~55 min` Supercut** Season 1 YouTube Blueprint.
* **Tech Stack**: MITRE Caldera `5.2.0`, Podman (`libkrun` `--rootful --memory 4096` on Apple M5 / WSL2 on Windows), native `linux/arm64` Go `1.24` Sandcat stage, `ttyd` + `tmux`, Python 3 + Playwright + Edge TTS + `imageio-ffmpeg`, Google OKF v0.2.
* **Project Knowledge Bundle**:
  * [Project Root Manifest](file:///Users/happylife/mastering-caldera/docs/index.md)
  * [Architecture & 2-Container Topology](file:///Users/happylife/mastering-caldera/docs/architecture.md)
  * [Lab Setup & Capture Specification](file:///Users/happylife/mastering-caldera/docs/lab_setup_spec.md)
  * [EMU Plugin Setup (`541` Abilities)](file:///Users/happylife/mastering-caldera/docs/emu_plugin_setup.md)
  * [YouTube Production Playbook (Locked Season 1 Blueprint)](file:///Users/happylife/mastering-caldera/docs/youtube_production_playbook.md)
  * [Project Session Log](file:///Users/happylife/mastering-caldera/docs/log.md)

---

## Federated Knowledge Guidelines

* **Project Independence**: Each repository maintains its own git-native `knowledge/` directory conforming to OKF v0.2.
* **Registration**: When starting or cloning a new project in `/Users/happylife/`, add an entry to this Master Catalog and append an event to [`~/knowledge/log.md`](file:///Users/happylife/knowledge/log.md).
* **Catch Me Up**: Asking *"catch me up"* in a new session will inspect this Master Catalog to identify the current or requested project, read that project's `knowledge/log.md`, and resume work seamlessly.
