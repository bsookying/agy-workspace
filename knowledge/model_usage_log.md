---
okf_version: "0.2"
type: Telemetry & Quota Monitor
title: Antigravity Model, Credit & Quota Monitor
description: Live rolling quota monitor (5-Hour, 24-Hour, 7-Day) and per-task credit log across Argon, Carbon, and Hydrogen.
tags: [telemetry, quota, models, credits, argon, carbon, hydrogen]
status: active
---

# Antigravity Model, Credit & Quota Monitor

Tracks real-time rolling quota utilization and per-task credit spend across **Argon (`Pro` · `1.00x`)**, **Carbon (`Flash` · `0.25x`)**, and **Hydrogen (`Flash-Lite` · `0.08x`)**.

> **Quick Commands**:
> - Check quota & log task: `python3 ~/knowledge/scripts/log_model_usage.py --task "Task name" --start-step <N>`
> - Adjust quota budgets: `python3 ~/knowledge/scripts/log_model_usage.py --set-5h-budget 60 --set-daily-budget 150 --set-weekly-budget 750`

---

## 1. Live Quota Utilization Dashboard (Active Model: `gemini-4-carbon-medium`)

🟢 **GUARD RAIL <25% (CRUISE)**: Plenty of headroom — use the best model for the task.

| Quota Window | Used Credits | Quota Budget | Remaining | Utilization | Status & Auto-Routing Recommendation |
| :--- | :---: | :---: | :---: | :--- | :--- |
| **Rolling 5-Hour Window** *(Burst Quota)* | **`0.63 cr`** (`26` turns · `25,066` tok) | `22 cr` | `21.40 cr` | `[░░░░░░░░░░░░] 2.9%` | 🟢 <25% CRUISE |
| **Rolling 24-Hour Window** *(Daily Quota)* | **`11.93 cr`** (`359` turns · `485,339` tok) | `88 cr` | `76.19 cr` | `[██░░░░░░░░░░] 13.5%` | 🟢 <25% CRUISE |
| **Rolling 7-Day Window** *(Weekly Quota)* | **`108.09 cr`** (`2309` turns · `4,157,571` tok) | `634 cr` | `526.31 cr` | `[██░░░░░░░░░░] 17.0%` | 🟢 <25% CRUISE |

### 1B. 7-Day Weekly Cycle & Recommended Daily Allocation (Per Pool)

| Quota Pool | Week Start (Local) | Week End / Reset (Local) | Days Left | Weekly Used / Rem | Avg Burn / Day | Baseline / Day | **Recommended Safe / Day** | Weekly Pacing Status |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **`GEMINI MODELS`** | `Rolling 7d (awaiting >6h idle check)` | `Rolling 7d` | `7.0d` | `17.0%` used / **`83.0%` rem** | `2.4%/d` | `14.3%/d` (`90.6 cr/d`) | **`14.3%/d` (`90.7 cr/d`)** | 🟢 ON / UNDER PACE — Healthy daily runway |
| **`CLAUDE & GPT`** | `Fri Nov 20 11:41 AM` | `Fri Nov 27 11:41 AM` | `4.7d` | `82.0%` used / **`18.0%` rem** | `35.7%/d` | `14.3%/d` | **`3.8%/d`** | 🔴 OVER WEEKLY PACE — Park 1.00x models / swap pool |

---

## 2. Per-Task & Milestone Credit Log

| Timestamp | Task / Milestone | Primary Model | Tier | Turns | Tool Calls | Est. Tokens | Est. Credit Units | Subagents Invoked |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| `2026-11-16 19:08` | Brewfather Batch #1 3-Judge E2E, Branch Split & Marketing Video #1/#2 Prototypes | `Gemini 4 Argon (Medium)` | **Argon (Pro)** | `233` | `300` | `373,146` | **`37.31 cr`** | Homebrew Scene Image Generator (image-generator:inherit) |
| `2026-11-16 19:52` | Portable AGY GitHub Sync (bsookying/agy-workspace) | `Gemini 4 Argon (Medium)` | **Argon (Pro)** | `34` | `37` | `25,473` | **`2.55 cr`** | None (Direct) |
| `2026-11-16 21:59` | BeerSmith E2E, StyleSelector Flow & History Navigation Fix | `Gemini 4 Argon (Medium)` | **Argon (Pro)** | `108` | `132` | `173,243` | **`17.32 cr`** | Flutter UI & E2E Engineer (Carbon/Flash) (self:flash) |
| `2026-11-16 22:19` | iOS E2E Verification, Steve Release Notes & Final Session Wrapup | `Gemini 4 Argon (Medium)` | **Argon (Pro)** | `29` | `33` | `39,129` | **`3.91 cr`** | None (Direct) |
| `2026-11-20 14:22` | [marketing] Grain-to-Glass FB Ad Concept 1 (4:5 MP4 + Local Studio) (`minor-fix`) | `Gemini 4 Carbon (Medium)` | **Carbon (Flash)** (GEMINI) | `195` | `249` | `264,509` (1,356/t) | **`6.61 cr`** | App Feature Auditor (research:flash), Backend and Integration Auditor (research:flash), Existing Test Suite Auditor (research:flash) |
| `2026-11-20 18:18` | [marketing] Lock Concept 2, upgrade Concept 1, build fb-community-manager plugin & sync AGY/marketing (`1-shot`) | `gemini-4-carbon-medium` | **Carbon (Flash)** (GEMINI) | `151` | `281` | `230,935` (1,529/t) | **`5.77 cr`** | None (Direct) |
| `2026-11-20 21:17` | [marketing] [marketing] Grain-to-Glass FB Ad Concept 3 for Brewfather Brewers (4:5 MP4) (`1-shot`) | `gemini-4-carbon-medium` | **Carbon (Flash)** (GEMINI) | `36` | `73` | `77,706` (2,158/t) | **`1.94 cr`** | None (Direct) |
| `2026-11-20 22:38` | [marketing] [marketing] Connect Facebook Page & verify mcp-fb-page plugin (`1-shot`) | `gemini-4-carbon-medium` | **Carbon (Flash)** (GEMINI) | `71` | `76` | `66,370` (934/t) | **`1.66 cr`** | None (Direct) |
| `2026-11-20 23:26` | [feature] [marketing] Unified BJM Marketing Studio (FB + YT) & 4-Week 70/30 Scheduler (`1-shot`) | `gemini-4-carbon-medium` | **Carbon (Flash)** (GEMINI) | `42` | `56` | `67,935` (1,617/t) | **`1.70 cr`** | None (Direct) |
| `2026-11-20 23:45` | [multimodal] [marketing] Render 14 4:5 visual cards & dual co-founder sign-off UI (`1-shot`) | `gemini-4-carbon-medium` | **Carbon (Flash)** (GEMINI) | `25` | `43` | `39,466` (1,578/t) | **`0.99 cr`** | Brewhouse Lifestyle Photographer (image-generator:inherit) |
| `2026-11-20 23:48` | [docs] [marketing+agy] OKF v0.2 documentation for BJM Marketing Studio, FB Ads & Page Scheduler (`1-shot`) | `gemini-4-carbon-medium` | **Carbon (Flash)** (GEMINI) | `19` | `42` | `23,749` (1,249/t) | **`0.59 cr`** | None (Direct) |
| `2026-11-21 08:24` | [e2e-test] [testing-setup+bjm] Reconcile canonical QA repo, scrub secrets, build & pass P0 Suites #1-#6, fix 4 app bugs (`1-shot`) | `gemini-4-carbon-medium` | **Carbon (Flash)** (GEMINI) | `774` | `1210` | `1,231,491` (1,591/t) | **`30.79 cr`** | Bakeoff Model B (Carbon Flash) (research:flash), Bakeoff Model C (Hydrogen Lite) (research:flash_lite), Brewhouse Lifestyle Photographer (image-generator:inherit), QA Suite & Harness Inspector (research:flash_lite), App & Supabase API Surface Inspector (research:flash_lite) |
| `2026-11-21 08:59` | LogSimv2 Catch-Up & Living Portfolio Blueprint | `Gemini 4 Carbon (Medium)` | **Carbon (Flash)** | `33` | `71` | `74,244` | **`1.86 cr`** | None (Direct) |
| `2026-11-21 09:11` | [e2e-test] [testing-setup+bjm] Build & verify P1 E2E Suites #7-#10 and fix 4 production UI/lifecycle bugs (`minor-fix`) | `gemini-4-carbon-medium` | **Carbon (Flash)** (GEMINI) | `848` | `1343` | `1,387,765` (1,636/t) | **`34.69 cr`** | Bakeoff Model C (Hydrogen Lite) (research:flash_lite), Brewhouse Lifestyle Photographer (image-generator:inherit), QA Suite & Harness Inspector (research:flash_lite), App & Supabase API Surface Inspector (research:flash_lite), P1 UI & Widget Surface Inspector (research:flash_lite) |
| `2026-11-21 10:08` | Living Portfolio & Resume Engine v1 Build | `Gemini 4 Neon (Medium)` | **Argon (Pro)** | `69` | `138` | `139,446` | **`13.94 cr`** | None (Direct) |
| `2026-11-21 15:53` | QA Consolidation (automation-testing), learn-ai-with-happy Foundation & Global Sync | `Gemini 4 Neon (Medium)` | **Argon (Pro)** | `207` | `283` | `256,795` | **`25.68 cr`** | None (Direct) |
| `2026-11-21 17:24` | Learn AI with Happy — 10/10 OWASP x MITRE ATLAS Suite & Swarm | `Gemini 4 Neon (Medium)` | **Argon (Pro)** | `269` | `384` | `354,320` | **`35.43 cr`** | None (Direct) |
| `2026-11-21 17:34` | [docs] [website+agy] Register website (#9) in Master OKF Catalog, update workstream tracker & sync agy-workspace (`1-shot`) | `gemini-4-carbon-medium` | **Carbon (Flash)** (GEMINI) | `18` | `45` | `44,836` (2,490/t) | **`1.12 cr`** | None (Direct) |
| `2026-11-21 19:04` | Learn AI with Happy — 3-Pillar Restructure, DVMCP Guide, Episode 00 Setup & Windows Podman Benchmark | `Gemini 4 Neon (Medium)` | **Argon (Pro)** | `346` | `472` | `433,938` | **`43.39 cr`** | None (Direct) |
| `2026-11-21 19:43` | [feature] [learn-ai-with-happy] macOS Apple M5 Podman 6.2 benchmark & 10/10 Retina WALKTHROUGH.md rollout (`1-shot`) | `gemini-4-carbon-medium` | **Carbon (Flash)** (GEMINI) | `1538` | `2461` | `2,315,643` (1,505/t) | **`57.89 cr`** | QA Suite & Harness Inspector (research:flash_lite), App & Supabase API Surface Inspector (research:flash_lite), P1 UI & Widget Surface Inspector (research:flash_lite), Tier 2B Interactive Browser QA (browser:inherit), OWASP Labs 01-10 UI & Pipeline Inspector (research:flash_lite) |
| `2026-11-21 21:24` | [e2e-test] [website] Build & pass 4/4 Playwright Chromium + Safari WebKit click-through, video & trace E2E suite (`1-shot`) | `gemini-4-carbon-medium` | **Carbon (Flash)** (GEMINI) | `1586` | `2554` | `2,377,178` (1,498/t) | **`59.43 cr`** | QA Suite & Harness Inspector (research:flash_lite), App & Supabase API Surface Inspector (research:flash_lite), P1 UI & Widget Surface Inspector (research:flash_lite), Tier 2B Interactive Browser QA (browser:inherit), OWASP Labs 01-10 UI & Pipeline Inspector (research:flash_lite) |
| `2026-11-22 18:53` | [marketing] [marketing] Brewfather 4:5 Sneak Peek (Option B + live Brewfather Notes + Studio UI declutter) (`1-shot`) | `gemini-4-carbon-medium` | **Carbon (Flash)** (GEMINI) | `199` | `274` | `246,603` (1,239/t) | **`6.17 cr`** | None (Direct) |
| `2026-11-16 22:36` | AGY Plugins, MCP Stack & Cross-Platform Sync Setup | `Gemini 4 Carbon (Medium)` | **Carbon (Flash)** | `50` | `66` | `74,087` | **`1.85 cr`** | None (Direct) |
| `2026-11-16 22:47` | Session Wrapup: AGY Plugins & Cross-Platform Sync | `Gemini 4 Carbon (Medium)` | **Carbon (Flash)** | `55` | `72` | `78,074` | **`1.95 cr`** | None (Direct) |
| `2026-11-22 08:01` | Playwright Walkthroughs: Microsoft AI Red Teaming Playground & DVMCP v2.0 | `Gemini 4 Neon (Medium)` | **Argon (Pro)** | `640` | `780` | `682,800` | **`68.28 cr`** | None (Direct) |
| `2026-11-22 09:02` | Mastering Caldera Tier-1 Podman Lab, Video Capture & Guides | `Gemini 4 Neon (Medium)` | **Argon (Pro)** | `716` | `884` | `749,717` | **`74.97 cr`** | None (Direct) |
| `2026-11-22 10:37` | Happy Studio (:8766) & Finalized Episode 00 Faceless Video Kit | `Gemini 4 Neon (Medium)` | **Argon (Pro)** | `780` | `953` | `813,975` | **`81.40 cr`** | None (Direct) |
| `2026-11-22 14:49` | Mastering Caldera EP04-EP07 Drafts, 22-Flag Spec & 9-Episode Plan | `Gemini 4 Neon (Medium)` | **Argon (Pro)** | `883` | `1063` | `911,366` | **`91.14 cr`** | None (Direct) |
