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

## 1. Live Quota Utilization Dashboard (Active Model: `Orchestrator (Neon)`)

🚨 **QUOTA ALERT (>=85%)**: Rolling Argon quota is running hot. Automatically route subagents to **`flash` (`Carbon` · 0.25x)** and **`flash_lite` (`Hydrogen` · 0.08x)**, or switch top-level selector to **`Gemini 4 Carbon`** for non-visual tasks.

| Quota Window | Used Credits | Quota Budget | Remaining | Utilization | Status & Auto-Routing Recommendation |
| :--- | :---: | :---: | :---: | :--- | :--- |
| **Rolling 5-Hour Window** *(Burst Quota)* | **`59.09 cr`** (`293` turns · `590,934` tok) | `22 cr` | `0.00 cr` | `[████████████] 268.2%` | 🔴 CRITICAL (Switch to Carbon/Hydrogen) |
| **Rolling 24-Hour Window** *(Daily Quota)* | **`135.55 cr`** (`659` turns · `1,355,526` tok) | `88 cr` | `0.00 cr` | `[████████████] 153.8%` | 🔴 CRITICAL (Switch to Carbon/Hydrogen) |
| **Rolling 7-Day Window** *(Weekly Quota)* | **`218.39 cr`** (`1479` turns · `2,183,886` tok) | `634 cr` | `416.01 cr` | `[████░░░░░░░░] 34.4%` | 🟢 HEALTHY |

---

## 2. Per-Task & Milestone Credit Log

| Timestamp | Task / Milestone | Primary Model | Tier | Turns | Tool Calls | Est. Tokens | Est. Credit Units | Subagents Invoked | Recommended Model |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- | :--- |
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
| `2026-12-08 22:39` | Video #1 OKF Final Polish (V12-V19), Hand-Drawn s06/s14, Full Show Notes, Mac Sync & Reusable Kit | `Gemini 4 Neon (Medium)` | **Argon (Pro)** | `518` | `524` | `480,234` | **`48.02 cr`** | None (Direct) | Claude Sonnet 5.5 or Gemini 4 Carbon for Python/HTML scripting; Gemini 4 Argon strictly for PNG frame visual QA |
| `2026-12-09 20:12` | Ep 1 Final Lock (V20), Mac Replication & Ep 2 Master V1 Build | `Gemini 4 Neon (Medium)` | **Argon (Pro)** | `564` | `594` | `549,312` | **`54.93 cr`** | None (Direct) | Gemini 4 Carbon (0.25x) for scripting/HTML/FFmpeg pipeline; Gemini 4 Argon for visual QA & multimodal video audits |
| `2026-12-10 22:58` | AGY Dashboard v2.1 Coach + git identity + v3 planning backlog | `Claude Opus 5.5 (Medium)` | **Argon (Pro)** | `169` | `206` | `195,877` | **`19.59 cr`** | None (Direct) | Claude Sonnet 5.5 — backlog capture and docs are light; Sonnet on the separate Claude pool is cheaper than Opus |
| `2026-12-10 23:31` | AGY Dashboard v3 /plan & Mac Handover | `Gemini 4 Hydrogen (Medium)` | **Hydrogen (Flash-Lite)** | `226` | `262` | `252,928` | **`2.02 cr`** | None (Direct) | Claude Opus 5.5 — multi-decision planning synthesis |
| `2026-12-11 07:30` | AGY Dashboard v3 /plan + NotebookLM Deep Dive & Wrapup | `Gemini 4 Hydrogen (Medium)` | **Hydrogen (Flash-Lite)** | `243` | `281` | `266,493` | **`2.13 cr`** | None (Direct) | Claude Opus 5.5 (/plan) + Gemini 4 Hydrogen (logging, NotebookLM & wrapup) |
| `2026-12-11 19:53` | AGY Dashboard PRD gap analysis & OKF scope lock | `Gemini 4 Hydrogen (Medium)` | **Hydrogen (Flash-Lite)** | `274` | `316` | `289,730` | **`2.32 cr`** | None (Direct) | Claude Opus 5.5 — multi-doc PRD vs. plan synthesis |
| `2026-12-11 20:35` | AGY Dashboard v3 Phase 1A: Stitch mockups (CVD-safe Focus Cards) & DESIGN.md | `Gemini 4 Carbon (Medium)` | **Carbon (Flash)** | `310` | `378` | `327,248` | **`8.18 cr`** | None (Direct) | Gemini 4 Carbon — 0.25x weight multimodal review + Stitch orchestration |
| `2026-12-11 21:07` | AGY Dashboard v3 Phase 1B Build (meter fix, modular web/ UI, CVD tokens, CSP static server) | `Gemini 4 Carbon (Medium)` | **Carbon (Flash)** | `337` | `448` | `413,917` | **`10.35 cr`** | None (Direct) | Gemini 4 Carbon (0.25x) or Claude Sonnet 5.5 — ideal 4x lighter credit spend for multi-file Python/HTML/CSS/JS build & TDD |
| `2026-12-11 21:34` | AGY Dashboard v3 Phase 1C (Playwright Audit, Polish & Push) | `Gemini 4 Neon (Medium)` | **Argon (Pro)** | `367` | `547` | `460,459` | **`46.05 cr`** | None (Direct) | Gemini 4 Neon / Claude Opus 5.5 — multimodal screenshot review & a11y/UX polish |
| `2026-12-11 21:43` | AGY Dashboard v3.1 security design | `Claude Opus 5.5 (Medium)` | **Argon (Pro)** | `382` | `571` | `484,621` | **`48.46 cr`** | None (Direct) | Claude Opus 5.5 — security threat modelling on the separate Claude pool while Gemini 5h was at 87% |
| `2026-12-11 22:50` | AGY Dashboard v3.1 — Safe Write Backend, Quota Calibration & Tests | `Orchestrator (Neon)` | **Argon (Pro)** | `450` | `716` | `627,955` | **`62.80 cr`** | None (Direct) | Orchestrator (Carbon + Hydrogen) — planner/executor split for spec-driven backend + UI build |
| `2026-12-11 22:56` | AGY Dashboard v3.1 — Ship Commit & Global Neon/Orchestrator Rule Sync | `Orchestrator (Neon)` | **Argon (Pro)** | `470` | `753` | `663,881` | **`66.39 cr`** | None (Direct) | Orchestrator (Carbon + Hydrogen) — ideal low-burn split for final ship, OKF logging, and workspace sync |
| `2026-12-11 23:14` | AGY Dashboard v3.2 — Coach Brain, Tool Habits, Tip of the Day & Swarm Traces | `Gemini 4 Neon (Medium)` | **Argon (Pro)** | `515` | `852` | `763,844` | **`76.38 cr`** | None (Direct) | Gemini 4 Neon / Orchestrator (Carbon) — strong heuristic design + multi-file UI build while protecting Claude weekly reserve |
| `2026-12-12 07:09` | AGY Dashboard v3.3, v3.4 & v3.0.0 Release | `Orchestrator (Neon)` | **Argon (Pro)** | `620` | `1087` | `1,044,096` | **`104.41 cr`** | None (Direct) | Orchestrator (Carbon + Hydrogen) — optimal 0.25x/0.08x split for multi-file Python/JS TDD & UI verification |
| `2026-12-12 07:35` | AGY Dashboard v4 /grill-me & Implementation Plan | `Orchestrator (Neon)` | **Argon (Pro)** | `652` | `1136` | `1,100,740` | **`110.07 cr`** | None (Direct) | Orchestrator (Carbon) — interactive /grill-me & v4 architecture spec while protecting Claude <50% weekly reserve |
| `2026-12-12 08:17` | AGY Dashboard v4 Phase 4A Stitch Mockups & Neon Visual Audit | `Orchestrator (Neon)` | **Argon (Pro)** | `681` | `1186` | `1,160,562` | **`116.06 cr`** | None (Direct) | Orchestrator (Neon + Hydrogen) — frontier visual/A11y review on Stitch mockups with lightweight Hydrogen MCP execution |
| `2026-12-12 08:41` | AGY Dashboard v4.1 PTY + WebSocket Engine & Security Gate | `Claude Opus 5.5 (Medium)` | **Argon (Pro)** | `714` | `1247` | `1,211,797` | **`121.18 cr`** | None (Direct) | Claude Opus 5.5 — first-pass-correct Win32 ctypes ConPTY + RFC 6455 + security gate (Gemini 4 Neon is the next-best on the Gemini pool) |
| `2026-12-12 09:06` | AGY Dashboard v4.2 — Terminal Drawer, Cockpit & Staging UI | `Orchestrator (Neon)` | **Argon (Pro)** | `770` | `1398` | `1,344,941` | **`134.49 cr`** | None (Direct) | Gemini 4 Neon / Orchestrator (Neon) — UI layout + DESIGN.md §6 visual guardrails while preserving Claude weekly reserve |
| `2026-12-12 09:28` | AGY Dashboard v4.3 — Native agy CLI Live Control & SSE Watcher | `Orchestrator (Neon)` | **Argon (Pro)** | `818` | `1528` | `1,479,211` | **`147.92 cr`** | None (Direct) | Orchestrator (Carbon) — multi-file Python/JS build & tests |
| `2026-12-12 10:33` | YouTube MCP Stack (Option A + C) & 7-Stage Production Workflow | `Orchestrator (Neon)` | **Argon (Pro)** | `904` | `1665` | `1,625,539` | **`162.55 cr`** | None (Direct) | Orchestrator (Carbon) — multi-file MCP build, tests, and config wiring |
