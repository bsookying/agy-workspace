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
| **Rolling 5-Hour Window** *(Burst Quota)* | **`5.04 cr`** (`54` turns · `50,400` tok) | `22 cr` | `16.99 cr` | `[███░░░░░░░░░] 22.9%` | 🟢 HEALTHY |
| **Rolling 24-Hour Window** *(Daily Quota)* | **`10.41 cr`** (`106` turns · `104,066` tok) | `88 cr` | `77.71 cr` | `[█░░░░░░░░░░░] 11.8%` | 🟢 HEALTHY |
| **Rolling 7-Day Window** *(Weekly Quota)* | **`119.55 cr`** (`695` turns · `1,195,495` tok) | `634 cr` | `514.85 cr` | `[██░░░░░░░░░░] 18.8%` | 🟢 HEALTHY |

---

## 2. Per-Task & Milestone Credit Log

| Timestamp | Task / Milestone | Primary Model | Tier | Turns | Tool Calls | Est. Tokens | Est. Credit Units | Subagents Invoked |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| `2026-11-16 19:08` | Brewfather Batch #1 3-Judge E2E, Branch Split & Marketing Video #1/#2 Prototypes | `Gemini 4 Argon (Medium)` | **Argon (Pro)** | `233` | `300` | `373,146` | **`37.31 cr`** | Homebrew Scene Image Generator (image-generator:inherit) |
| `2026-11-16 19:52` | Portable AGY GitHub Sync (bsookying/agy-workspace) | `Gemini 4 Argon (Medium)` | **Argon (Pro)** | `34` | `37` | `25,473` | **`2.55 cr`** | None (Direct) |
