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

✅ **QUOTA HEALTHY (<70%)**: Safe to keep top-level model on **`Gemini 4 Argon (Medium/High)`** while delegating searches/edits to **`Carbon`** and **`Hydrogen`** subagents.

| Quota Window | Used Credits | Quota Budget | Remaining | Utilization | Status & Auto-Routing Recommendation |
| :--- | :---: | :---: | :---: | :--- | :--- |
| **Rolling 5-Hour Window** *(Burst Quota)* | **`9.24 cr`** (`103` turns · `92,361` tok) | `22 cr` | `12.79 cr` | `[█████░░░░░░░] 41.9%` | 🟢 HEALTHY |
| **Rolling 24-Hour Window** *(Daily Quota)* | **`22.30 cr`** (`196` turns · `223,031` tok) | `88 cr` | `65.82 cr` | `[███░░░░░░░░░] 25.3%` | 🟢 HEALTHY |
| **Rolling 7-Day Window** *(Weekly Quota)* | **`267.31 cr`** (`1505` turns · `2,673,094` tok) | `634 cr` | `367.09 cr` | `[█████░░░░░░░] 42.1%` | 🟢 HEALTHY |

---

## 2. Per-Task & Milestone Credit Log

| Timestamp | Task / Milestone | Primary Model | Tier | Turns | Tool Calls | Est. Tokens | Est. Credit Units | Subagents Invoked |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| `2026-11-16 19:08` | Brewfather Batch #1 3-Judge E2E, Branch Split & Marketing Video #1/#2 Prototypes | `Gemini 4 Argon (Medium)` | **Argon (Pro)** | `233` | `300` | `373,146` | **`37.31 cr`** | Homebrew Scene Image Generator (image-generator:inherit) |
| `2026-11-16 19:52` | Portable AGY GitHub Sync (bsookying/agy-workspace) | `Gemini 4 Argon (Medium)` | **Argon (Pro)** | `34` | `37` | `25,473` | **`2.55 cr`** | None (Direct) |
| `2026-11-16 21:59` | BeerSmith E2E, StyleSelector Flow & History Navigation Fix | `Gemini 4 Argon (Medium)` | **Argon (Pro)** | `108` | `132` | `173,243` | **`17.32 cr`** | Flutter UI & E2E Engineer (Carbon/Flash) (self:flash) |
| `2026-11-16 22:19` | iOS E2E Verification, Steve Release Notes & Final Session Wrapup | `Gemini 4 Argon (Medium)` | **Argon (Pro)** | `29` | `33` | `39,129` | **`3.91 cr`** | None (Direct) |
| `2026-11-16 22:36` | AGY Plugins, MCP Stack & Cross-Platform Sync Setup | `Gemini 4 Carbon (Medium)` | **Carbon (Flash)** | `50` | `66` | `74,087` | **`1.85 cr`** | None (Direct) |
| `2026-11-16 22:47` | Session Wrapup: AGY Plugins & Cross-Platform Sync | `Gemini 4 Carbon (Medium)` | **Carbon (Flash)** | `55` | `72` | `78,074` | **`1.95 cr`** | None (Direct) |
| `2026-11-21 08:59` | LogSimv2 Catch-Up & Living Portfolio Blueprint | `Gemini 4 Carbon (Medium)` | **Carbon (Flash)** | `33` | `71` | `74,244` | **`1.86 cr`** | None (Direct) |
| `2026-11-21 10:08` | Living Portfolio & Resume Engine v1 Build | `Gemini 4 Neon (Medium)` | **Argon (Pro)** | `69` | `138` | `139,446` | **`13.94 cr`** | None (Direct) |
| `2026-11-21 15:53` | QA Consolidation (automation-testing), learn-ai-with-happy Foundation & Global Sync | `Gemini 4 Neon (Medium)` | **Argon (Pro)** | `207` | `283` | `256,795` | **`25.68 cr`** | None (Direct) |
