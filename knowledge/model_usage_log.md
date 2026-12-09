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

## 1. Live Quota Utilization Dashboard (Active Model: `Gemini 4 Neon (Medium)`)

⚠️ **QUOTA NOTICE (>=70%)**: Rolling usage is above 70%. Prefer **`flash` (`Carbon`)** and **`flash_lite` (`Hydrogen`)** for file searches, test runs, and UI edits.

| Quota Window | Used Credits | Quota Budget | Remaining | Utilization | Status & Auto-Routing Recommendation |
| :--- | :---: | :---: | :---: | :--- | :--- |
| **Rolling 5-Hour Window** *(Burst Quota)* | **`18.55 cr`** (`184` turns · `185,494` tok) | `22 cr` | `3.48 cr` | `[██████████░░] 84.2%` | 🟡 HIGH (Delegate via Carbon/Hydrogen) |
| **Rolling 24-Hour Window** *(Daily Quota)* | **`23.25 cr`** (`242` turns · `232,535` tok) | `88 cr` | `64.87 cr` | `[███░░░░░░░░░] 26.4%` | 🟢 HEALTHY |
| **Rolling 7-Day Window** *(Weekly Quota)* | **`58.94 cr`** (`593` turns · `589,393` tok) | `634 cr` | `575.46 cr` | `[█░░░░░░░░░░░] 9.3%` | 🟢 HEALTHY |

---

## 2. Per-Task & Milestone Credit Log

| Timestamp | Task / Milestone | Primary Model | Tier | Turns | Tool Calls | Est. Tokens | Est. Credit Units | Subagents Invoked | Recommended Model |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| `2026-11-16 19:08` | Brewfather Batch #1 3-Judge E2E, Branch Split & Marketing Video #1/#2 Prototypes | `Gemini 4 Argon (Medium)` | **Argon (Pro)** | `233` | `300` | `373,146` | **`37.31 cr`** | Homebrew Scene Image Generator (image-generator:inherit) | — |
| `2026-11-16 19:52` | Portable AGY GitHub Sync (bsookying/agy-workspace) | `Gemini 4 Argon (Medium)` | **Argon (Pro)** | `34` | `37` | `25,473` | **`2.55 cr`** | None (Direct) | — |
| `2026-11-16 21:59` | BeerSmith E2E, StyleSelector Flow & History Navigation Fix | `Gemini 4 Argon (Medium)` | **Argon (Pro)** | `108` | `132` | `173,243` | **`17.32 cr`** | Flutter UI & E2E Engineer (Carbon/Flash) (self:flash) | — |
| `2026-11-16 22:19` | iOS E2E Verification, Steve Release Notes & Final Session Wrapup | `Gemini 4 Argon (Medium)` | **Argon (Pro)** | `29` | `33` | `39,129` | **`3.91 cr`** | None (Direct) | — |
| `2026-11-16 22:36` | AGY Plugins, MCP Stack & Cross-Platform Sync Setup | `Gemini 4 Carbon (Medium)` | **Carbon (Flash)** | `50` | `66` | `74,087` | **`1.85 cr`** | None (Direct) | — |
| `2026-11-16 22:47` | Session Wrapup: AGY Plugins & Cross-Platform Sync | `Gemini 4 Carbon (Medium)` | **Carbon (Flash)** | `55` | `72` | `78,074` | **`1.95 cr`** | None (Direct) | — |
| `2026-11-21 08:59` | LogSimv2 Catch-Up & Living Portfolio Blueprint | `Gemini 4 Carbon (Medium)` | **Carbon (Flash)** | `33` | `71` | `74,244` | **`1.86 cr`** | None (Direct) | — |
| `2026-11-21 10:08` | Living Portfolio & Resume Engine v1 Build | `Gemini 4 Neon (Medium)` | **Argon (Pro)** | `69` | `138` | `139,446` | **`13.94 cr`** | None (Direct) | — |
| `2026-11-21 15:53` | QA Consolidation (automation-testing), learn-ai-with-happy Foundation & Global Sync | `Gemini 4 Neon (Medium)` | **Argon (Pro)** | `207` | `283` | `256,795` | **`25.68 cr`** | None (Direct) | — |
| `2026-11-21 17:24` | Learn AI with Happy — 10/10 OWASP x MITRE ATLAS Suite & Swarm | `Gemini 4 Neon (Medium)` | **Argon (Pro)** | `269` | `384` | `354,320` | **`35.43 cr`** | None (Direct) | — |
| `2026-11-21 19:04` | Learn AI with Happy — 3-Pillar Restructure, DVMCP Guide, Episode 00 Setup & Windows Podman Benchmark | `Gemini 4 Neon (Medium)` | **Argon (Pro)** | `346` | `472` | `433,938` | **`43.39 cr`** | None (Direct) | — |
| `2026-11-22 08:01` | Playwright Walkthroughs: Microsoft AI Red Teaming Playground & DVMCP v2.0 | `Gemini 4 Neon (Medium)` | **Argon (Pro)** | `640` | `780` | `682,800` | **`68.28 cr`** | None (Direct) | — |
| `2026-11-22 09:02` | Mastering Caldera Tier-1 Podman Lab, Video Capture & Guides | `Gemini 4 Neon (Medium)` | **Argon (Pro)** | `716` | `884` | `749,717` | **`74.97 cr`** | None (Direct) | — |
| `2026-11-22 10:37` | Happy Studio (:8766) & Finalized Episode 00 Faceless Video Kit | `Gemini 4 Neon (Medium)` | **Argon (Pro)** | `780` | `953` | `813,975` | **`81.40 cr`** | None (Direct) | — |
| `2026-11-22 14:49` | Mastering Caldera EP04-EP07 Drafts, 22-Flag Spec & 9-Episode Plan | `Gemini 4 Neon (Medium)` | **Argon (Pro)** | `883` | `1063` | `911,366` | **`91.14 cr`** | None (Direct) | — |
| `2026-11-23 22:03` | Mastering Caldera Sprint B + Cockpit Telemetry & Capture Factory | `Gemini 4 Neon (Medium)` | **Argon (Pro)** | `1007` | `1201` | `1,037,233` | **`103.72 cr`** | None (Direct) | — |
| `2026-11-24 23:26` | Mastering Caldera Content-Sharpening Sprint (EP01/EP02) + OBS WebSocket + Google Docs Export | `Gemini 4 Neon (Medium)` | **Argon (Pro)** | `1118` | `1291` | `1,100,064` | **`110.01 cr`** | Content-Sharpening Swarm Team (teamwork:inherit) | — |
| `2026-11-27 11:27` | AI Bootcamp + YouTube API + NotebookLM + AI Studio Ecosystem | `Gemini 4 Neon (Medium)` | **Argon (Pro)** | `1321` | `1524` | `1,258,696` | **`125.87 cr`** | Content-Sharpening Swarm Team (teamwork:inherit) | — |
| `2026-11-27 13:21` | Bootcamp Interactive Loop + Ep 01-03 Scripts + Chirp 3 HD TTS | `Gemini 4 Neon (Medium)` | **Argon (Pro)** | `1401` | `1597` | `1,325,497` | **`132.55 cr`** | Content-Sharpening Swarm Team (teamwork:inherit) | — |
| `2026-11-27 23:49` | Builder Setup Episode Overhaul, Visual Engine & ADK Starter | `Gemini 4 Neon (Medium)` | **Argon (Pro)** | `1693` | `1869` | `1,619,832` | **`161.98 cr`** | Content-Sharpening Swarm Team (teamwork:inherit), 2-Part Google AI Pro Production Swarm (teamwork:inherit), Hook Iceberg Illustrator (image-generator:inherit), Gemini Live Interview Illustrator (image-generator:inherit), Gemini Live Camera Illustrator (image-generator:inherit) | — |
| `2026-11-28 22:12` | Obsidian Local Vault Migration, Sync, OKF Templates & Excalidraw Setup | `Gemini 4 Neon (Medium)` | **Argon (Pro)** | `1784` | `1949` | `1,693,526` | **`169.35 cr`** | Content-Sharpening Swarm Team (teamwork:inherit), 2-Part Google AI Pro Production Swarm (teamwork:inherit), Hook Iceberg Illustrator (image-generator:inherit), Gemini Live Interview Illustrator (image-generator:inherit), Gemini Live Camera Illustrator (image-generator:inherit) | — |
| `2026-11-29 21:42` | Beer Judge Mobile v1 Pre-Release Review, P0/P1 Fixes, Release Merge & BJCP Compliance | `Gemini 4 Neon (Medium)` | **Argon (Pro)** | `186` | `295` | `228,892` | **`22.89 cr`** | Monetization & Release Config Reviewer (research:flash), Security & Supabase Backend Reviewer (research:flash), Core Flows & Integrations Reviewer (research:flash) | — |
| `2026-11-29 22:11` | v1.0.23 Resources Hub + In-App Feedback Prototype, QA Suite & macOS E2E Handover | `Gemini 4 Neon (Medium)` | **Argon (Pro)** | `218` | `344` | `277,350` | **`27.73 cr`** | Monetization & Release Config Reviewer (research:flash), Security & Supabase Backend Reviewer (research:flash), Core Flows & Integrations Reviewer (research:flash) | — |
| `2026-11-30 21:56` | YouTube OS Layer 1/2 + 3-Track Teamwork Run (Skill Audit, Secret Hooks, Ep01 Pack, B-Roll & EP05 Capstone) | `Gemini 4 Neon (Medium)` | **Argon (Pro)** | `119` | `166` | `157,996` | **`15.80 cr`** | Multi-Agent Teamwork Lead (teamwork:inherit) | — |
| `2026-12-03 16:38` | 5-Phase YouTube OS Upgrade, TubeLab Audit, Live Pilots, 24-Prompt Playbook & Repo Push | `Gemini 4 Neon (Medium)` | **Argon (Pro)** | `207` | `210` | `220,757` | **`22.08 cr`** | Multi-Agent Teamwork Lead (teamwork:inherit), Multi-Agent Teamwork Lead (YouTube OS & Workflow Ops) (teamwork:inherit) | — |
| `2026-12-03 20:16` | Claude Corps Sprint + ai-bootcamp Consolidation + Ep 0 Video | `Gemini 4 Neon (Medium)` | **Argon (Pro)** | `123` | `154` | `138,300` | **`13.83 cr`** | None (Direct) | Gemini 4 Carbon (4x lighter for docs/HTML/scripts; Argon/Neon for visual checks) |
| `2026-12-05 23:14` | LearnAIwithHappy Lean Workflow, OBS/Resolve Setup & Video #1 Animated Explainer Prototype | `Gemini 4 Neon (Medium)` | **Argon (Pro)** | `174` | `102` | `127,831` | **`12.78 cr`** | None (Direct) | Gemini 4 Neon / Carbon — fast iterative HTML/SVG animation, OBS WebSocket & DaVinci FCPXML scripting |
| `2026-12-06 15:06` | Video #1 OKF Master V10-V11 Viral Polish, Thumbnails, YouTube Staging & wrapup/okf-init Skills | `Gemini 4 Neon (Medium)` | **Argon (Pro)** | `373` | `360` | `350,264` | **`35.03 cr`** | None (Direct) | Gemini 4 Argon (multimodal frame/thumbnail QA) + Gemini 4 Carbon or Claude Sonnet 5.5 for pure Python/FFmpeg render scripts |
| `2026-12-08 20:53` | BJM v1.0.25+143 QA, FB Video Hold, Obsidian Native MCP & Season 1 Map | `Gemini 4 Neon (Medium)` | **Argon (Pro)** | `537` | `564` | `533,356` | **`53.34 cr`** | Cartoon Keyframe Illustrator (image-generator:inherit) | Gemini 4 Carbon (0.25x) — primarily CLI, docs & planning; Argon only needed for visual icon/screenshot QA |
| `2026-12-08 22:04` | Google Ecosystem MCPs + agy-google-pro-setup Starter Kit | `Gemini 4 Neon (Medium)` | **Argon (Pro)** | `589` | `624` | `587,184` | **`58.72 cr`** | Cartoon Keyframe Illustrator (image-generator:inherit) | Gemini 4 Carbon (0.25x) — config, docs, and beginner starter kit authoring |
