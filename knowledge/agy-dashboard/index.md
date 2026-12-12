---
okf_version: "0.2"
type: Knowledge Index
title: AGY Dashboard — Private Planning Hub
description: Progressive disclosure index for AGY Dashboard v3 planning backlog, implementation plan, and session log.
tags: [agy-dashboard, okf, planning, v3]
status: active
---

# AGY Dashboard — Private Planning Hub

Local private planning & session continuity bundle for [`github.com/learnaiwithhappy/agy-dashboard`](https://github.com/learnaiwithhappy/agy-dashboard) (synced across Windows & macOS via `agy-workspace`).

## Contents

- [Planning Backlog & `/grill-me` Decisions](./planning_backlog.md) — North Star, 15 `/grill-me` decisions (Q1–Q15), and backlog items.
- [v3 Implementation Plan](./v3_implementation_plan.md) — Phased execution plan (✅ `v3.0.0` Shipped `4c5bb91`: Phase 1 `dafa2c0` → v3.1 Safe Write Backend `c818d31` → v3.2 Coach Brain `3969b8c` → v3.3–v3.4 milestones) with model routing and verification steps.
- [v4 Implementation Plan](./v4_implementation_plan.md) — Locked 9-decision `/grill-me` architecture for Embedded AGY Terminal (Split-Pane + Cockpit), zero-dep ConPTY/WebSocket engine, Stream-Safe PTY scrubbing, and native `agy` CLI live controls (**Phase 4A ✅ · v4.1 ✅ `bde698a` · v4.2 ✅ `8f5067a` · v4.3 ✅ `51609b0`** → Release `v4.0.0`).
- [v3 & v4 Design System (`DESIGN.md`)](./DESIGN.md) — Locked *Obsidian Focus (CVD-Safe)* tokens, typography, component specs, WCAG 1.4.1 guardrails, and Section 6 (`v4 Split-Pane Terminal & 3-Column Cockpit`, Stitch project `6512477605481222129`).
- [v3.1 Safe Write Backend — Security Design](./v3_1_safe_write_design.md) — Threat model, request gate (Host/Origin/token), typed action allowlist, preview→apply→`.bak`→undo, quota calibration schema, UI wiring, and test matrix (✅ shipped `c818d31`).
- [PRD vs. v3 Gap Analysis](./prd_gap_analysis.md) — Reconciles the Dec 11 PRD against v2/v3, locking what lands in v3.2/v3.4 vs. v4+.
- [Deep Dive Audio Overview Source](./audio-overview/agy_dashboard_deep_dive.md) — Plain-English summary (problems, why, v2 vs. v3 benefits) uploaded to Gemini Notebook (`ce0a9452-e221-455a-9ae2-b523c3797894`).
- [Session Log & Handover](./log.md) — Chronological handover log for resuming seamlessly on Windows or macOS.
