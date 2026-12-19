---
okf_version: "0.2"
type: Release Pipeline
title: "Learn AI with Happy (@learnAIwithHappy) — Release Pipeline & Launch Slate"
description: "Human-readable release board synced with canonical episode_queue.json, tracking every @learnAIwithHappy video from Idea to 48-Hour Analytics Review."
tags: [learn-ai-with-happy, youtube, release-pipeline, kanban, launch-slate, ops]
status: active
updated: 2026-12-19T13:09:00-08:00
---

# `@learnAIwithHappy` — Release Pipeline Board

**Channel:** `LearnAIwithHappy` (`UC7kfCsqqwIcAUk21EXi4j1w`)  
**Machine-Readable Queue (Source of Truth):** [episode_queue.json](./episode_queue.json)  
**Brand Contract:** [brand_bible.md](./brand_bible.md)  
**Target Cadence (Editable):** You already have **5 episodes built (`staged_unlisted`, `qa_passed`, or `rendered`)**—more than enough to launch! Recommended rhythm: **1 flagship every 2 weeks + 2 Shorts/week** *(adjust anytime once Episode #1 goes live)*.  
**WIP Limit:** Maximum **2 active episodes** in production (`1`–`4`) at once.

---

## Pipeline Stage Legend

`0. idea` → `1. packaged` *(Title + Thumbnail + Hook locked)* → `2. script_locked` → `3. rendered` *(Visuals & Voice)* → `4. qa_passed` *(Multimodal AI Studio watch-through + OPSEC)* → `5. staged_unlisted` *(Uploaded + Chapters + 2–3 Test Thumbnails + Shorts)* → `6. scheduled / public` → `7. 48h_review`

---

## Ready-to-Launch Stack (Synced With `episode_queue.json`)

| ID | Series / Lane | Working Title | Stage | Length | Video ID / Companion Repo | Next Concrete Action |
| :--- | :--- | :--- | :---: | :---: | :--- | :--- |
| **`ep01_okf`** | Series A: Builder #1 | **Every AI Project Needs This! (Step-by-Step Setup)** *(V2 Re-Architected)* | `script_locked` *(V2)* / `staged_unlisted` *(V20 `jDKuS53OJro`)* | `8:35` | `ep01_okf_v2_script_and_shotlist.md` · `learnaiwithhappy/3-letters-okf-ai-memory` | Generate 4 Nano Banana visual gags + 3 live terminal/GitHub clips, voice with ElevenLabs clone, render 6-layer V2 master, run AI Studio QA, and upload `unlisted` to replace V20 (`jDKuS53OJro`). |
| **`ep02_github`** | Series A: Builder #2 | **GitHub for AI Beginners: Save, Undo & Sync Any Project** | `qa_passed` | `11:10` | `learnaiwithhappy/github-for-ai-beginners` | Run Pre-Publish Checklist, upload `unlisted` to `UC7kfCsqqwIcAUk21EXi4j1w`, attach 2–3 thumbnails & End Screen → `ep01_colab`. |
| **`ep01_colab`** | Series A: Builder #3 | **Connect Your AI Agent to Free Cloud Python (Colab MCP)** | `qa_passed` | `9:54` | `learnaiwithhappy/colab-mcp-starter` | Upload `unlisted`, attach 2–3 thumbnails & 2 Shorts, link End Screen → `ep07_lwa_foundations`. |
| **`ep07_lwa_foundations`** | Learn with Antigravity #1 | **4 Habits That Stop AI Coding Chaos (Antigravity)** | `rendered` | `11:30` | `learnaiwithhappy/learn-with-antigravity` | Run `aistudio_cli.py` multimodal QA + OPSEC audit → advance to `qa_passed` → upload `unlisted`. |
| **`ep03_memory_defense`** | Series B: Security #1 | **How Prompt Injection Poisons AI Memory (& 3 Guardrails)** | `qa_passed` | `11:54` | `learnaiwithhappy/okf-v02-memory-defense` | Stage `unlisted` in **Series B: AI Security** playlist (pairs directly after `ep01_okf` for security-curious viewers). |
| **`ep05_mcp_rugpull`** | Series B: Security #2 | **How Silent MCP Updates Hijack AI Agents (& 3 Fixes)** | `script_locked` | `11:30` | `learnaiwithhappy/mcp-tool-poisoning-lab` | Hold production until `ep02_github` & `ep01_colab` are staged `unlisted` (respect WIP limit). |

### Already Uploaded Utility Videos
| Video | ID | Status | Purpose |
| :--- | :--- | :--- | :--- |
| AI Agent Builder Bootcamp — 2-Minute Start Here Overview | `lAUQLlpouUo` | Embedded (`README.md`) | Companion onboarding video for `bsookying/ai-bootcamp` |

---

## Upcoming Queue (`idea` / Drafted — Pull Only After Staged Stack Launches)

* **Series A (Builder):** `ep06_gemini_notebook` (*Turn Any GitHub Repo Into an AI Study Lab*)
* **Learn with Antigravity (`#2`–`#7` in `episode_queue.json`):** `ep08_lwa_knowledge_work`, `ep09_lwa_workflows`, `ep10_lwa_3d_world`, `ep11_lwa_bounce_odds`, `ep12_lwa_3d_poster`, `ep13_lwa_remote_auto`
* **New CLI Tips Seed:** [agy_context_management_and_cli_tips.md](./agy_context_management_and_cli_tips.md) *(can fold into `Learn with Antigravity` or run as standalone episode + 3 Shorts)*
* **Google AI Pro 2-Part Mini-Series (Pass 1 Drafted):** `episode_track1.json` (`9:20`) & `episode_part2.json` (`10:07`)
* **Parked Playlists:** [Everyday Gemini 8-Part On-Ramp](./everyday_gemini_automation_series.md), *Mastering Caldera*, *GoCortex Broken Bank*

---

## Voice Upgrade Milestone (Parallel Prep)

- [x] Wire **ElevenLabs `eleven_v4` Dual-Engine CLI & Cost Ledger** (`learn-ai-with-happy/scripts/elevenlabs_client.py` + `scripts/elevenlabs_tts.py`, `--provider chirp|elevenlabs` in episode audio builders, `eleven_v4_text` preflight checks in `yt_studio_mcp.py`, and [`elevenlabs_v4_voice_clone_playbook.md`](file:///C:/Users/benso/source/repos/learn-ai-with-happy/docs/youtube-os/elevenlabs_v4_voice_clone_playbook.md)).
- [x] Configure `ELEVENLABS_API_KEY` outside Git (`learn-ai-with-happy/.env` for CLI scripts + `~/.gemini/config/.mcp_secrets.json` `MCP_ENV_ELEVENLABS_ELEVENLABS_API_KEY` for the `elevenlabs` MCP server).
- [ ] Record clean continuous voice sample (`2–3 min` IVC or `30+ min` PVC), create cloned voice (`scripts/elevenlabs_tts.py clone-ivc --confirm` or ElevenLabs UI), and set `ELEVENLABS_VOICE_ID` in gitignored `learn-ai-with-happy/.env`.

---

## 48-Hour Post-Publish Review Log

| Video | Published Date | 48h Views | 48h CTR | 30s Retention | Avg % Viewed | Action Taken (Swap Thumb / Hook Lesson) |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| *First public release pending* | — | — | — | — | — | — |
