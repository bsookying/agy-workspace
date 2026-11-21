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
| **Rolling 5-Hour Window** *(Burst Quota)* | **`1.94 cr`** (`55` turns · `77,531` tok) | `22 cr` | `20.09 cr` | `[█░░░░░░░░░░░] 8.8%` | 🟢 <25% CRUISE |
| **Rolling 24-Hour Window** *(Daily Quota)* | **`16.58 cr`** (`318` turns · `533,327` tok) | `88 cr` | `71.54 cr` | `[██░░░░░░░░░░] 18.8%` | 🟢 <25% CRUISE |
| **Rolling 7-Day Window** *(Weekly Quota)* | **`67.70 cr`** (`318` turns · `533,327` tok) | `634 cr` | `566.70 cr` | `[█░░░░░░░░░░░] 10.7%` | 🟢 <25% CRUISE |

### 1B. 7-Day Weekly Cycle & Recommended Daily Allocation (Per Pool)

| Quota Pool | Week Start (Local) | Week End / Reset (Local) | Days Left | Weekly Used / Rem | Avg Burn / Day | Baseline / Day | **Recommended Safe / Day** | Weekly Pacing Status |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **`GEMINI MODELS`** | `Rolling 7d (awaiting >6h idle check)` | `Rolling 7d` | `7.0d` | `10.7%` used / **`89.3%` rem** | `1.5%/d` | `14.3%/d` (`90.6 cr/d`) | **`14.3%/d` (`90.7 cr/d`)** | 🟢 ON / UNDER PACE — Healthy daily runway |
| **`CLAUDE & GPT`** | `Fri Nov 20 11:41 AM` | `Fri Nov 27 11:41 AM` | `6.77d` | `51.0%` used / **`49.0%` rem** | `51.0%/d` | `14.3%/d` | **`7.2%/d`** | 🔴 OVER WEEKLY PACE — Park 1.00x models / swap pool |

---

## 2. Per-Task & Milestone Credit Log

| Timestamp | Task / Milestone | Primary Model | Tier | Turns | Tool Calls | Est. Tokens | Est. Credit Units | Subagents Invoked |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| `2026-11-16 19:08` | Brewfather Batch #1 3-Judge E2E, Branch Split & Marketing Video #1/#2 Prototypes | `Gemini 4 Argon (Medium)` | **Argon (Pro)** | `233` | `300` | `373,146` | **`37.31 cr`** | Homebrew Scene Image Generator (image-generator:inherit) |
| `2026-11-16 19:52` | Portable AGY GitHub Sync (bsookying/agy-workspace) | `Gemini 4 Argon (Medium)` | **Argon (Pro)** | `34` | `37` | `25,473` | **`2.55 cr`** | None (Direct) |
| `2026-11-16 21:59` | BeerSmith E2E, StyleSelector Flow & History Navigation Fix | `Gemini 4 Argon (Medium)` | **Argon (Pro)** | `108` | `132` | `173,243` | **`17.32 cr`** | Flutter UI & E2E Engineer (Carbon/Flash) (self:flash) |
| `2026-11-16 22:19` | iOS E2E Verification, Steve Release Notes & Final Session Wrapup | `Gemini 4 Argon (Medium)` | **Argon (Pro)** | `29` | `33` | `39,129` | **`3.91 cr`** | None (Direct) |
| `2026-11-20 14:22` | [marketing] Grain-to-Glass FB Ad Concept 1 (4:5 MP4 + Local Studio) (`minor-fix`) | `Gemini 4 Carbon (Medium)` | **Carbon (Flash)** (GEMINI) | `195` | `249` | `264,509` (1,356/t) | **`6.61 cr`** | App Feature Auditor (research:flash), Backend and Integration Auditor (research:flash), Existing Test Suite Auditor (research:flash) |
