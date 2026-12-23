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

## 1. Live Quota Utilization Dashboard (Active Model: `Gemini 4 Argon (Medium)`)

✅ **QUOTA HEALTHY (<70%)**: Safe to keep top-level model on **`Gemini 4 Argon (Medium/High)`** while delegating searches/edits to **`Carbon`** and **`Hydrogen`** subagents.

| Quota Window | Used Credits | Quota Budget | Remaining | Utilization | Status & Auto-Routing Recommendation |
| :--- | :---: | :---: | :---: | :--- | :--- |
| **Rolling 5-Hour Window** *(Burst Quota)* | **`2.71 cr`** (`7` turns · `27,058` tok) | `22 cr` | `19.32 cr` | `[█░░░░░░░░░░░] 12.3%` | 🟢 HEALTHY |
| **Rolling 24-Hour Window** *(Daily Quota)* | **`2.71 cr`** (`7` turns · `27,058` tok) | `88 cr` | `85.41 cr` | `[░░░░░░░░░░░░] 3.1%` | 🟢 HEALTHY |
| **Rolling 7-Day Window** *(Weekly Quota)* | **`31.34 cr`** (`183` turns · `313,419` tok) | `634 cr` | `603.06 cr` | `[█░░░░░░░░░░░] 4.9%` | 🟢 HEALTHY |

---

## 2. Per-Task & Milestone Credit Log

| Timestamp | Task / Milestone | Primary Model | Tier | Turns | Tool Calls | Est. Tokens | Est. Credit Units | Subagents Invoked | Recommended Model |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- | :--- |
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
| `2026-12-12 19:39` | Beer Judge Mobile Meta System User Setup, IG Audit & Ad Automation | `Gemini 4 Argon (Medium)` | **Argon (Pro)** | `225` | `272` | `258,551` | **`25.86 cr`** | None (Direct) | Orchestrator (Carbon) — fast API/config scripting & OKF logging (Neon for screenshot troubleshooting) |
| `2026-12-12 21:12` | Meta Business Audit, /grill-me Holiday Ad Plan, Guardrails, Pixel & Steve Handoff | `Gemini 4 Argon (Medium)` | **Argon (Pro)** | `296` | `359` | `352,514` | **`35.25 cr`** | None (Direct) | Orchestrator (Carbon) — ideal Planner + Hydrogen Executor split for API setup and planning |
| `2026-12-12 21:15` | Session Wrap-Up: Meta Business Setup, Holiday Ad Plan & OKF Sync | `Gemini 4 Argon (Medium)` | **Argon (Pro)** | `306` | `374` | `364,716` | **`36.47 cr`** | None (Direct) | Orchestrator (Carbon) — efficient Carbon Planner + Hydrogen Executor split |
| `2026-12-12 21:50` | 4-Week Short-Form Stories & Reels Plan + 9:16 Asset Pack + CLI Story/Reel Support | `Gemini 4 Argon (Medium)` | **Argon (Pro)** | `352` | `470` | `476,596` | **`47.66 cr`** | None (Direct) | Orchestrator (Neon -> Hydrogen) — Neon planned 28-item calendar & guardrails while Hydrogen rendered assets & CLI upgrades at 0.08x cost |
| `2026-12-13 19:16` | BJM Founder Pulse Sync, Meta Ad LINK_CLICKS Fix & Next 3 Up Reconciliation | `Gemini 4 Argon (Medium)` | **Argon (Pro)** | `744` | `1196` | `1,287,485` | **`128.75 cr`** | None (Direct) | Orchestrator (Carbon) — multi-file Python dashboard, JSON queue reconciliation & git sync |
| `2026-12-16 21:48` | YouTube OS 2027 Strategy Distillation & 4-Video Launch Buffer Plan | `Gemini 4 Argon (Medium)` | **Argon (Pro)** | `63` | `124` | `146,848` | **`14.68 cr`** | None (Direct) | Orchestrator (Carbon) — fast multi-doc OKF synthesis with Hydrogen executor |
| `2026-12-16 22:18` | OKF Competitive Audit Integration, Master V20 Script Export & Expanded Drive Sync | `Gemini 4 Argon (Medium)` | **Argon (Pro)** | `96` | `187` | `233,646` | **`23.36 cr`** | None (Direct) | Claude Sonnet 5.5 or Orchestrator (Carbon) — multi-doc OKF synthesis & PowerShell sync update while balancing Gemini 5h pool |
| `2026-12-16 22:56` | Phase 1 Complete: /grill-me Lock, OKF Audit & YouTube OS 2027 Commit | `Gemini 4 Argon (Medium)` | **Argon (Pro)** | `0` | `0` | `0` | **`0.00 cr`** | None (Direct) | Claude Sonnet 5.5 — Phase 2 multi-file repo & outro render prep while Gemini 5h pool resets |
| `2026-12-17 00:04` | Phase 2 Complete: Buffers #1/#2/#4 Rendered, Thumbnails & Companion Repos Live | `Gemini 4 Argon (Medium)` | **Argon (Pro)** | `206` | `397` | `428,845` | **`42.88 cr`** | None (Direct) | Claude Opus 5.5 (1-turn Buffer #3 script before weekly reset) + Orchestrator (Carbon) (code & render) |
| `2026-12-17 15:48` | Phase 3 Complete: Buffer #3 Hybrid OKF v0.2 + RAG Lab Live & Master MP4 Rendered | `Gemini 4 Argon (Medium)` | **Argon (Pro)** | `267` | `531` | `558,007` | **`55.80 cr`** | None (Direct) | Gemini 4 Neon — Phase 4 native multimodal MP4/CTV QA & guarded mcp-yt-studio unlisted staging |
| `2026-12-17 16:44` | Phase 4 Part A: Multimodal MP4 QA, Buffer #3 TTS Phonetic Repair & 4/4 Guarded Preflight Dry-Runs | `Gemini 4 Argon (Medium)` | **Argon (Pro)** | `298` | `597` | `616,995` | **`61.70 cr`** | None (Direct) | Gemini 4 Neon — completed multimodal MP4/CTV inspection; light execution follow-up only after OAuth approval |
| `2026-12-17 21:12` | Session Wrap-Up: Log @LearnAIwithHappy 4-Video Launch Buffer, Master OKF Catalog & Verified OAuth Handover | `Gemini 4 Argon (Medium)` | **Argon (Pro)** | `321` | `635` | `660,413` | **`66.04 cr`** | None (Direct) | Orchestrator (Carbon) — lightweight OKF handover logging, 10-repo Drive sync, and AGY workspace push |
| `2026-12-18 18:21` | mdBook YouTube Companion Prototype (@LearnAIwithHappy) | `Gemini 4 Argon (Medium)` | **Argon (Pro)** | `47` | `72` | `66,941` | **`6.69 cr`** | None (Direct) | Orchestrator (Carbon) — efficient Planner + Hydrogen Executor fit for doc/web prototyping |
| `2026-12-19 09:26` | Learn with Antigravity Ep 1 (ep07_lwa_foundations) Repo Publish & Master V1 Render | `Orchestrator (Neon)` | **Argon (Pro)** | `97` | `181` | `163,807` | **`16.38 cr`** | Antigravity Docs Browser Researcher (browser:inherit), Antigravity Learn Docs Crawler (browser:inherit), Antigravity Learn Docs Crawler (browser:inherit) | Orchestrator (Carbon) — fast multi-file pipeline + Hydrogen execution |
| `2026-12-19 12:12` | Session Wrap-Up: Learn with Antigravity Ep 1, ElevenLabs v4 Dual-Engine Wiring & OKF Sync | `Orchestrator (Neon)` | **Argon (Pro)** | `7` | `16` | `26,651` | **`2.67 cr`** | None (Direct) | Orchestrator (Carbon) — efficient Carbon Planner + Hydrogen Executor split |
| `2026-12-19 12:56` | Stage Launch Buffer 1-4 unlisted & LWA Ep 1 multimodal QA | `Orchestrator (Neon)` | **Argon (Pro)** | `7` | `16` | `26,651` | **`2.67 cr`** | None (Direct) | Orchestrator (Carbon) + Gemini 3.8 Flash via aistudio_cli.py - Hydrogen executed API uploads/doc sync lightly while AI Studio handled MP4 QA |
| `2026-12-19 14:01` | OKF index refresh & complete session handover wrapup | `Orchestrator (Neon)` | **Argon (Pro)** | `7` | `16` | `26,651` | **`2.67 cr`** | None (Direct) | Orchestrator (Carbon) / Gemini 4 Hydrogen - lightweight doc and git sync |
| `2026-12-21 17:07` | ElevenLabs Account/PVC Audit, ep01_okf_v2 Scene 1 Voice Preview & Windows Audiate/Fifine Studio Fixes | `Gemini 4 Argon (Medium)` | **Argon (Pro)** | `183` | `274` | `313,611` | **`31.36 cr`** | Farm Ram Gag Artist (image-generator:inherit), Diner Menu Gag Artist (image-generator:inherit), Squished Robot Gag Artist (image-generator:inherit), Brain USB Gag Artist (image-generator:inherit) | Orchestrator (Carbon) or Claude Sonnet 5.5 — lightweight CLI diagnostics, 1-scene TTS preview, and OKF handover logging |
