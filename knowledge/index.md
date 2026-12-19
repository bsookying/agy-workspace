---
okf_version: "0.2"
type: Portfolio Catalog
title: Master Workspace Portfolio Catalog
description: Central registry and progressive disclosure index for all software projects and repositories across the workspace.
tags: [master-catalog, okf, portfolio, workspace]
status: stable
generated:
  by: antigravity-cli
  at: 2026-12-19T12:05:00-08:00
---

# Master Workspace Portfolio Catalog

Welcome to the central **Google OKF (Open Knowledge Format v0.2)** Master Catalog. This catalog indexes all active repositories and projects in this workspace, providing quick discovery, stack details, current branches, and direct links to each project's local knowledge bundle.

---

## Active Projects Registry

### 1. [Beer Judge Mobile v1](file:///Users/happylife/beerjudgemobilev1/knowledge/index.md)
* **Path**: `/Users/happylife/beerjudgemobilev1`
* **Repository**: [`github.com/beerjudgemobile/beerjudgemobilev1`](https://github.com/beerjudgemobile/beerjudgemobilev1)
* **Active Branch**: [`main`](https://github.com/beerjudgemobile/beerjudgemobilev1/tree/main) & [`release/v1.0.22-build-137`](https://github.com/beerjudgemobile/beerjudgemobilev1/tree/release/v1.0.22-build-137) (`ae5d3e9`, `1.0.22+137`); [`feat/v1.0.23-resources-feedback`](https://github.com/beerjudgemobile/beerjudgemobilev1/tree/feat/v1.0.23-resources-feedback) (`77fa9b6`, v1.0.23 Resources Hub + In-App Feedback); QA repo [`beerjudgemobile/automation-testing`](https://github.com/beerjudgemobile/automation-testing) (`421c4b7`)
* **Domain**: Cross-platform mobile sensory evaluation app for BJCP homebrew and commercial beer judging.
* **Tech Stack**: Flutter 3.47, Dart, Riverpod, Supabase (Auth, PostgreSQL, RLS/RPC, Realtime, Edge Functions), RevenueCat (Monthly/Annual Subscriptions & Consumable Credits), Google Mobile Ads (AdMob), Brewfather REST API, BeerSmith / BeerXML.
* **Current Status**: Completed full 4-track pre-release code review, merged `release/v1.0.22-build-137` (`1.0.22+137`, `enable-swift-package-manager: false`, hardened `InlineBannerAdWidget`), shipped all app-side P0/P1 fixes, iOS `PrivacyInfo.xcprivacy` & `NSUserTrackingUsageDescription`, strict zero-ad BJCP safe-zone compliance, reactive `isProNotifier`, and BJCP 2021 attribution card on `main` & `release/v1.0.22-build-137` (`ae5d3e9`). Also prototyped v1.0.23 restyled Resources Hub (Master Homebrewer Program featured at top, non-affiliation disclaimers, bottom banner ad) + `AppFeedbackSheet` (`app_feedback` SQL + `submit-app-feedback` Edge Function) on `feat/v1.0.23-resources-feedback` (`77fa9b6`) with `85/85` offline unit/widget tests (`421c4b7`) and `4/4` live API master scenarios passing.
* **Next Roadmap (Tomorrow on macOS)**:
  1. Pull latest `beerjudgemobilev1`, `automation-testing`, and `agy-workspace` on Mac, then run `cd ios && pod update PurchasesHybridCommon PurchasesHybridCommonUI RevenueCat` to sync `ios/Podfile.lock`.
  2. Run the full cross-platform E2E suite on **both Android and iOS** (`./scripts/run_full_cross_platform_qa.sh` in `~/automation-testing`) to verify `1.0.22+137` (and preview `feat/v1.0.23-resources-feedback`).
  3. Confirm Steve applied `batches.brewfather_batch_id` + `20261107_security_rls_and_judge_lookup.sql` (and `/functions/v1/reset_password` OTP check) and re-run `live_rls_and_edge_security_test.dart` for `6/6` green; ship Universal Links / App Links & native Supabase Auth password recovery in `v1.0.23`.
* **Project Knowledge Bundle**:
  * [Project Root Manifest](file:///Users/happylife/beerjudgemobilev1/knowledge/index.md)
  * [Mobile App Domain Index](file:///Users/happylife/beerjudgemobilev1/knowledge/app/index.md)
  * [Flutter Application & Backend Overview](file:///Users/happylife/beerjudgemobilev1/knowledge/flutter_app.md)
  * [Tri-Tier Monetization Spec](file:///Users/happylife/beerjudgemobilev1/knowledge/app/monetization.md)
  * [Brewfather Integration Spec](file:///Users/happylife/beerjudgemobilev1/knowledge/app/brewfather_integration.md)
  * [Profile Settings & Provider Integrations](file:///Users/happylife/beerjudgemobilev1/knowledge/app/settings.md)
  * [iOS Simulator & Xcode 27 Setup](file:///Users/happylife/beerjudgemobilev1/knowledge/playbooks/ios_simulator_setup.md)
  * [Project Session Log & Handover](file:///Users/happylife/beerjudgemobilev1/knowledge/log.md)

### 2. [Automation Testing (Canonical QA Repo)](file:///C:/Users/benso/source/repos/automation-testing/knowledge/index.md)
* **Path**: `C:\Users\benso\source\repos\automation-testing` (macOS: `~/automation-testing`)
* **Repository**: [`github.com/beerjudgemobile/automation-testing`](https://github.com/beerjudgemobile/automation-testing) *(Migrated from `testing-setup`)*
* **Active Branch**: [`main`](https://github.com/beerjudgemobile/automation-testing/tree/main) (`50c4f31`)
* **Domain**: Single canonical cross-platform test automation repository (`27` secret-scrubbed QA suites: `7` unit, `5` widget, `3` live API/RLS security, `12` on-device E2E), BeerSmith & Dataset A fixtures, cross-platform `sync_to_app.sh` staging into `beerjudgemobilev1`, and Mac User Setup docs (`docs/mac-user-setup/`).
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
* **Path**: `/Users/happylife/marketing` (`C:\Users\benso\source\repos\marketing` on Windows)
* **Repository**: [`github.com/beerjudgemobile/marketing`](https://github.com/beerjudgemobile/marketing)
* **Active Branch**: [`main`](https://github.com/beerjudgemobile/marketing/tree/main)
* **Domain**: Cross-platform video & social campaigns — including the **7-Episode YouTube Feature Deep-Dive Playlist & Shorts Series** (`16:9` chaptered MP4s, `9:16` Shorts, custom `16:9` thumbnails, `YOUTUBE_PLAYLIST_GUIDE.md`) and **4-Week Facebook Homebrew Group Rollout** (`4:5` single- & dual-phone split-screen reels, `@2x` cards, `CALENDAR_AND_COPY_DECK.md`) — plus automated iOS/Android asset production tooling for Beer Judge Mobile.
* **Tech Stack**: Python 3 (`yt_studio.sh` Local Browser Studio on `127.0.0.1:8765`, `edge-tts` neural narration + SciPy acoustic background ducking, `xcrun simctl` & `adb` HTTP capture coordinators, Headless Chrome HTML/CSS `16:9`, `9:16` & `4:5` plate renderer), Swift (`AVFoundation` / `AVAssetWriter` manifest-driven multi-chapter crossfade compositor `compose_youtube_video.swift`, `mux_audio_mp4.swift`, single/dual-phone `4:5` compositors & `ImageIO` GIF encoder), Google OKF v0.2.
* **Current Status**: Synced additively on top of Mac's `b8bdf30` without overriding any Mac schedule items, upgraded `scripts/build_founder_pulse.py` to dynamically read `post_queue.json` + `youtube/playlist_config.json` and reconcile `Next 3 Up` directly against live `fb.scheduled_posts` (`5` live scheduled drops), unstuck Meta Ad Set `52537699580006` (`$35` Campaign `52537699297606`) from `LANDING_PAGE_VIEWS` to `LINK_CLICKS`, fixed 4 PM PST WordPress UTC rollover, and layered the `9:16` Holiday Short-Form Pack + Outreach Kit into the `draft` bank.
* **Project Knowledge Bundle**:
  * [Project Root Manifest](file:///Users/happylife/marketing/knowledge/index.md)
  * [Campaigns Index](file:///Users/happylife/marketing/knowledge/campaigns/index.md)
  * [90-Day Master Marketing Plan](file:///C:/Users/benso/source/repos/marketing/knowledge/campaigns/master_marketing_plan.md)
  * [Meta Account, Page & Ads API Reference](file:///C:/Users/benso/source/repos/marketing/knowledge/campaigns/meta_account_and_ads_reference.md)
  * [Club, Creator, Forum & Store ASO Outreach Kit](file:///C:/Users/benso/source/repos/marketing/campaigns/outreach/club_and_creator_templates.md)
  * [YouTube 7-Episode Feature Playlist Spec](file:///Users/happylife/marketing/knowledge/campaigns/youtube_feature_playlist.md)
  * [Four-Week Facebook Homebrew Group Re-Introduction Rollout](file:///Users/happylife/marketing/knowledge/campaigns/four_week_reintro_rollout.md)
  * [Recipe Import Launch Deep-Dive (Week 2)](file:///Users/happylife/marketing/knowledge/campaigns/recipe_import_launch.md)
  * [Asset Capture & Compositing Playbook](file:///Users/happylife/marketing/knowledge/playbooks/asset_capture_pipeline.md)
  * [Project Session Log](file:///Users/happylife/marketing/knowledge/log.md)

### 4. [Portable AGY Global Workspace](./playbooks/agy_plugins_and_mcp_setup.md)
* **Path**: `~/agy-workspace` (syncs `~/.gemini/config/` & `~/knowledge/` across macOS `/Users/happylife` and Windows `C:\Users\benso`)
* **Repository**: [`github.com/bsookying/agy-workspace`](https://github.com/bsookying/agy-workspace) *(Private)*
* **Active Branch**: [`main`](https://github.com/bsookying/agy-workspace/tree/main)
* **Domain**: Cross-OS synchronization repository (**macOS**, **Windows**, & **Linux/WSL**) for Antigravity (AGY) global rules (`GEMINI.md`), custom skills (`okf`, `flutter`, `android-studio`, `mobile-uiux`, `youtube-manager`), RevenueCat AI Toolkit plugins (`revenuecat` + `revenuecat-play-billing` — `46` skills), sanitized 7-server MCP configuration (`dart-flutter`, `supabase`, `revenuecat`, `chrome-devtools`, `stitch`, `mcp-lambdatest`, `mcp-adb`), calibrated Dual-Pool Quota & Credit Logger (`log_model_usage.py`), and this Master OKF v0.2 Workspace Portfolio Catalog.
* **Tech Stack**: Python 3 (`sync_agy.py`, `log_model_usage.py`), GitHub CLI (`gh` authenticated as `bsookying`), Model Context Protocol (MCP), Google OKF v0.2.
* **Current Status**: Upgraded `sync_agy.py` for full Windows + macOS parity (header/env secret vaulting in `.mcp_secrets.json`, `{{HOME}}` path normalization, automatic host-aware MCP server enable/disable, `sync_agy.py plugins` bootstrap, and `Stitch` MCP deduplication).
* **Global Workspace Playbooks**:
  * [Global Playbooks Index](./playbooks/index.md)
  * [AGY Plugins, MCP Servers & Cross-Platform Setup](./playbooks/agy_plugins_and_mcp_setup.md)
  * [Workflow Ops 24-Prompt Lifecycle Playbook](./playbooks/workflow_ops_24_prompts.md)

### 5. Beer-IQ YouTube Manager & Beer Judge Mobile v2 (Windows Host)
* **Paths**: `C:\Users\benso\source\repos\Youtube_Manager` & `C:\Users\benso\source\repos\beerjudgemobilev2`
* **Domain**: Local OAuth 2.0 YouTube channel management & zero-quota pre-flight upload pipeline (`yt_manager.py`, `preflight_pipeline.py`, `preview_dashboard.html`) for **Beer-IQ (`@beer-iq`)**, alongside the **Beer Judge Mobile v2** Flutter/Supabase/RevenueCat workspace.
* **Tech Stack**: Python 3 (YouTube Data API v3, YouTube Analytics API v2, Google Cloud TTS), HTML/CSS preview dashboards, Flutter 3 / Dart 3.12 (`dart mcp-server`), Supabase, RevenueCat (`purchases_flutter`).
* **Global Skill**: `~/.gemini/config/skills/youtube-manager/SKILL.md` (synced via `agy-workspace`).

### 6. [Living Portfolio & Resume Engine](file:///C:/Users/benso/source/repos/living-portfolio/knowledge/index.md)
* **Path**: `C:\Users\benso\source\repos\living-portfolio`
* **Repository**: `github.com/bsookying/living-portfolio` *(Ready to publish)*
* **Domain**: Single-source **Executive Living Resume & Engineering Portfolio** unifying 20+ years of cybersecurity & SOC transformation leadership (Palo Alto Networks, Trellix/McAfee, Ciphent, CISSP, MITRE MAD) with 2025–2026 AI purple-team labs (`agentic-sec-lab`), multi-gen telemetry simulation (`Gambit -> LogWeaver -> LogSimv2`), OKF/MCP swarms, and commercial mobile SaaS (`Beer Judge Mobile`).
* **Tech Stack**: React 19, TypeScript, Vite 8 ("Executive Telemetry Bento" Dark/Light + `@media print`), Python 3 (`scripts/sync_living_resume.py` OKF/GCP/OPSEC compiler), ATS Markdown, LaTeX, GitHub Actions Pages.
* **Project Knowledge Bundle**:
  * [Project Root Manifest](file:///C:/Users/benso/source/repos/living-portfolio/knowledge/index.md)
  * [System Architecture & Data Pipeline](file:///C:/Users/benso/source/repos/living-portfolio/knowledge/architecture.md)
  * [OPSEC, PII Hygiene & Sanitization Guardrails](file:///C:/Users/benso/source/repos/living-portfolio/knowledge/opsec_and_sanitization.md)
  * [Project Session Log](file:///C:/Users/benso/source/repos/living-portfolio/knowledge/log.md)

### 7. [Learn AI with Happy (`@learnAIwithHappy`)](file:///C:/Users/benso/source/repos/learn-ai-with-happy/docs/index.md)
* **Path**: `C:\Users\benso\source\repos\learn-ai-with-happy`
* **Repository**: [`github.com/bsookying/learn-ai-with-happy`](https://github.com/bsookying/learn-ai-with-happy) *(Public)*
* **Active Branch**: [`main`](https://github.com/bsookying/learn-ai-with-happy/tree/main)
* **Domain**: Public hands-on Applied AI Engineering & Agentic AI Security Labs companion repo for the **`@learnAIwithHappy`** YouTube channel — viewers clone or point Antigravity CLI / Cursor / Claude Code at `AGENTS.md` + labs to follow along live.
* **Current Status**: Upgraded 2026–2027 YouTube OS playbooks (`docs/youtube-os/`) + locked Fast-Track `60/40` 4-Video Launch Buffer ([`launch_buffer_plan.md`](file:///C:/Users/benso/source/repos/learn-ai-with-happy/docs/youtube-os/launch_buffer_plan.md)); published 5 standalone brand-clean public companion repos under `github.com/learnaiwithhappy/*` (`3-letters-okf-ai-memory`, `github-for-ai-beginners` `a0b3093`, `okf-v02-memory-defense` `214c52d` `8/8 VERIFIED`, `colab-mcp-starter` `becfc4f`, and `learn-with-antigravity` `62d03e9` `6/6` tests); **all 4 Launch Buffer `.mp4` masters staged `unlisted` on `@LearnAIwithHappy` (`UC7kfCsqqwIcAUk21EXi4j1w`)** with primary CTV thumbnails (`#1` `09:59` `jDKuS53OJro`, `#2` `11:09` `vt28NFUxF9I`, `#3` `11:41` `6Fm_77oAZZk`, `#4` `09:54` `rKfKGE_VGEg`); crawled all `15` live `antigravity.google/docs/learn/*` guides to lock the 7-episode **Learn with Antigravity** series ([`learn_with_antigravity_series.md`](file:///C:/Users/benso/source/repos/learn-ai-with-happy/applied-ai-engineering/youtube/learn_with_antigravity_series.md)) and passed multimodal QA (`VERDICT: PASS` via `aistudio_cli.py`, `qa_passed` in `episode_queue.json`, `:8772` Studio live) on **LWA Ep 1 Master V1** (`ep07_lwa_foundations_master_v1.mp4`, `39.19 MB`, `11:41`); expanded [`episode_queue.json`](file:///C:/Users/benso/knowledge/learn-ai-with-happy/episode_queue.json) to `13` episodes; mirrored `11` repos to Google Drive (`C:\Users\benso\source\repos\sync_docs_to_drive.ps1`); and wired cost-guarded **ElevenLabs `eleven_v4` Dual-Engine TTS** (`scripts/elevenlabs_tts.py`, [`elevenlabs_v4_voice_clone_playbook.md`](file:///C:/Users/benso/source/repos/learn-ai-with-happy/docs/youtube-os/elevenlabs_v4_voice_clone_playbook.md), `0` credits spent).
* **Private Planning Hub**: [~/knowledge/learn-ai-with-happy/index.md](file:///C:/Users/benso/knowledge/learn-ai-with-happy/index.md) · [`episode_queue.json`](file:///C:/Users/benso/knowledge/learn-ai-with-happy/episode_queue.json)

### 8. [Mastering Caldera](file:///C:/Users/benso/source/repos/mastering-caldera/docs/index.md)
* **Path**: `C:\Users\benso\source\repos\mastering-caldera`
* **Repository**: [`github.com/bsookying/mastering-caldera`](https://github.com/bsookying/mastering-caldera) *(Private)*
* **Companion Publication Path**: `C:\Users\benso\source\repos\learn-ai-with-happy\security-tools\mastering-caldera`
* **Active Branch**: [`main`](https://github.com/bsookying/mastering-caldera/tree/main) (`051acb5`)
* **Domain**: Reproducible Tier-1 **MITRE Caldera** 2-container Podman adversary emulation lab (`caldera` `:8888` w/ `training` plugin + disposable Linux `caldera-victim` running Sandcat on `caldera-net`), with verified install instructions, automated Playwright `@2x` Retina screenshots & `.mp4`/`.gif` clips, and Tier-2 Windows Eval VM + Sysmon roadmap.
* **Tech Stack**: MITRE Caldera, Podman (`caldera-net`), Sandcat agent, Python 3.14 + Playwright (`capture_ui_walkthrough.py` + `imageio-ffmpeg`), Google OKF v0.2.
* **Project Knowledge Bundle**:
  * [Project Root Manifest](file:///C:/Users/benso/source/repos/mastering-caldera/docs/index.md)
  * [Architecture & 2-Container Topology](file:///C:/Users/benso/source/repos/mastering-caldera/docs/architecture.md)
  * [Lab Setup & Capture Specification](file:///C:/Users/benso/source/repos/mastering-caldera/docs/lab_setup_spec.md)
  * [Project Session Log](file:///C:/Users/benso/source/repos/mastering-caldera/docs/log.md)

### 9. [AI Agent Builder Bootcamp + Claude Corps Sprint](file:///C:/Users/benso/source/repos/ai-bootcamp/docs/index.md)
* **Path**: `C:\Users\benso\source\repos\ai-bootcamp`
* **Repository**: [`github.com/bsookying/ai-bootcamp`](https://github.com/bsookying/ai-bootcamp) *(Public Template Repository)*
* **Active Branch**: [`main`](https://github.com/bsookying/ai-bootcamp/tree/main) (`1260a30`)
* **Domain**: Flagship AI-coached beginner bootcamp (`AGENTS.md` + `CLAUDE.md`, NotebookLM loop, Day-0 Glossary, OKF docs, `scripts/check_progress.py`) now consolidated with the **4-Week Claude Corps Fellowship Sprint** (`tracks/claude-corps/` — 6 nonprofit hands-on labs on *Harborlight Community Pantry*, `AGY_COACH_PROMPT.md`, `MENTOR_GUIDE.md`, `.github/ISSUE_TEMPLATE/4-week-progress-tracker.md`, `submissions/` `PROOF_OF_WORK.md`, and Cohort 3 Application/Interview Kit).
* **Tech Stack**: Free-tier tools (Antigravity, Claude Free, Anthropic Academy, Google NotebookLM, SQLite / `sqliteonline.com`, Python 3 / Google Colab, HTML/CSS/JS + GitHub Pages, Google Forms/Sheets + Apps Script, GitHub Issues Template), Google OKF v0.2.
* **Project Knowledge Bundle**:
  * [Bootcamp Root Manifest](file:///C:/Users/benso/source/repos/ai-bootcamp/docs/index.md)
  * [4-Week Claude Corps Curriculum](file:///C:/Users/benso/source/repos/ai-bootcamp/tracks/claude-corps/CURRICULUM.md)
  * [AGY Coach Prompt](file:///C:/Users/benso/source/repos/ai-bootcamp/tracks/claude-corps/AGY_COACH_PROMPT.md)
  * [Mentor Guide](file:///C:/Users/benso/source/repos/ai-bootcamp/tracks/claude-corps/MENTOR_GUIDE.md)
  * [Bootcamp Session Log](file:///C:/Users/benso/source/repos/ai-bootcamp/docs/log.md)

### 10. [AGY Dashboard](file:///C:/Users/benso/source/repos/agy-dashboard/docs/index.md)
* **Path**: `C:\Users\benso\source\repos\agy-dashboard`
* **Repository**: [`github.com/learnaiwithhappy/agy-dashboard`](https://github.com/learnaiwithhappy/agy-dashboard) *(Public)*
* **Active Branch**: [`main`](https://github.com/learnaiwithhappy/agy-dashboard/tree/main) (`3636da3`) · Tag `v3.0.0` (`4c5bb91`)
* **Domain**: Zero-dependency local (loopback-only) Antigravity "habit coach" & command center: *Obsidian Focus* CVD-safe modular UI (**Home · Usage · Coach · Skills** + Pro Mode **Repos · MCP & Plugins**), resizable Split-Pane AGY Terminal & 3-Column Cockpit Mode, Co-Pilot bar, `▶ Send to Terminal` safe staging, live `/compact` `CHECKPOINT` meter, dual-pool quota calibration + cached `agy usage --json` sync, MCP/Plugin toggles, Idle Conversation Compactor, and real-time `GET /api/events` SSE watcher. Run: `launch.bat` → `http://127.0.0.1:8765/`.
* **Tech Stack**: Python 3.14 stdlib (`agy_dashboard.py`, `actions.py`, `agy_cli.py`, `audio_briefing.py`, `collectors.py`, `coach.py`, `pty_bridge.py`, `sse_watcher.py`, `ws_stdlib.py`), zero-bundler `web/` (`index.html`, `css/`, `js/`, vendored MIT `xterm.js`), `unittest` (`91/91` tests), Playwright verification.
* **Private Planning Hub**: [~/knowledge/agy-dashboard/index.md](./agy-dashboard/index.md) · [v3 Implementation Plan](./agy-dashboard/v3_implementation_plan.md) · [v4 Implementation Plan](./agy-dashboard/v4_implementation_plan.md) · [Session Log](./agy-dashboard/log.md)
* **Status**: **`v3.0.0` Shipped (`4c5bb91`)**; **`v4` Phase 4A + v4.1 (`bde698a`) + v4.2 (`8f5067a`) + v4.3 (`51609b0`) + v4 docs (`3636da3`) Pushed to `origin/main`** (`91/91` tests passing) — remaining: **Release `v4.0.0`** polish (Playwright screenshots, a11y sweep, annotated `v4.0.0` tag). See [v4_implementation_plan.md](./agy-dashboard/v4_implementation_plan.md).

### 11. [MentorMimo](file:///C:/Users/benso/source/repos/MentorMimo/knowledge/index.md)
* **Path**: `C:\Users\benso\source\repos\MentorMimo`
* **Repository**: `github.com/bsookying/MentorMimo` *(Local mentoring hub; upstream project clones in gitignored `repos/`)*
* **Active Branch**: `main` (`f2457a9`)
* **Domain**: Collaborative AI mentoring & project review hub for jamming with nephew Miles (`OKAYMIMOT`) — teaching the **Mindful AI Builder Framework** (NotebookLM discovery, `/grill-me` + 1-page `PRD.md`, Google Stitch MCP, brain-vs-shell modularity, Playwright verification, OKF `knowledge/` hygiene).
* **Current Status**: Pushed private repo (`f2457a9`), invited `OKAYMIMOT`, cloned all 4 of Miles's repos (`filmbrain`, `harborlight`, `movingon`, `envior`) into gitignored `repos/`, completed full discovery/security/architecture reviews (`reviews/`), synced 7 sources into Gemini Notebook `2a8f63b6-02a4-4499-ac2b-2751023db8c7`, and saved email handoff docs to `G:\My Drive\MentorMimo\`.
* **Project Knowledge Bundle**:
  * [MentorMimo Root Manifest](file:///C:/Users/benso/source/repos/MentorMimo/knowledge/index.md)
  * [Mindful AI Builder Framework](file:///C:/Users/benso/source/repos/MentorMimo/knowledge/framework/mindful_ai_builder.md)
  * [Discovery & 1-Page PRD Template](file:///C:/Users/benso/source/repos/MentorMimo/knowledge/framework/prd_and_discovery_template.md)
  * [Reviewed Projects Portfolio](file:///C:/Users/benso/source/repos/MentorMimo/knowledge/projects/index.md) (`FilmBrain`, `Harborlight`, `MovingOn`, `Envior`)
  * [Session & Review Log](file:///C:/Users/benso/source/repos/MentorMimo/knowledge/log.md)

---

## Federated Knowledge Guidelines

* **Project Independence**: Each repository maintains its own git-native `knowledge/` directory conforming to OKF v0.2.
* **Registration**: When starting or cloning a new project in `/Users/happylife/`, add an entry to this Master Catalog and append an event to [`~/knowledge/log.md`](file:///Users/happylife/knowledge/log.md).
* **Catch Me Up**: Asking *"catch me up"* in a new session will inspect this Master Catalog to identify the current or requested project, read that project's `knowledge/log.md`, and resume work seamlessly.
