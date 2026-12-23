---
okf_version: "0.2"
type: Release Pipeline
title: "Learn AI with Happy (@learnAIwithHappy) — Release Pipeline & Launch Slate"
description: "Human-readable release board synced with canonical episode_queue.json, tracking every @learnAIwithHappy video from Idea to 48-Hour Analytics Review."
tags: [learn-ai-with-happy, youtube, release-pipeline, kanban, launch-slate, ops]
status: active
updated: 2026-12-21T17:05:00-08:00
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
| **`ep01_okf`** | Series A: Builder #1 | **Every AI Project Needs This! (Step-by-Step Setup)** *(V2 Re-Architected)* | `qa_passed` *(V2 `:8773`, `s01` `eleven_v4` live)* / `staged_unlisted` *(V20 `jDKuS53OJro`)* | `8:55` | `ep01_okf_v2_script_and_shotlist.md` · `learnaiwithhappy/3-letters-okf-ai-memory` | Audition `s01` in `http://127.0.0.1:8773` (`My own voice 1`, `217` credits), optionally A/B test `Pro clone test` (`sOX1pyTxJnU7KoPm20Vm`), voice `s02`–`s13` (`7,757` input chars / `~3,103` credits), re-render master, commit V2 files, and upload `unlisted` to replace V20 (`jDKuS53OJro`). |
| **`ep02_github`** | Series A: Builder #2 | **GitHub for AI Beginners: Save, Undo & Sync Any Project** | `staged_unlisted` | `11:09` | `vt28NFUxF9I` · `learnaiwithhappy/github-for-ai-beginners` | Manual Studio polish: upload Test & Compare thumbnails `B` & `C` + wire End Screen → `ep03_memory_defense` (`6Fm_77oAZZk`). |
| **`ep01_colab`** | Series A: Builder #3 | **Connect Your AI Agent to Free Cloud Python (Colab MCP)** | `staged_unlisted` | `9:54` | `rKfKGE_VGEg` · `learnaiwithhappy/colab-mcp-starter` | Manual Studio polish: upload Test & Compare thumbnails `B` & `C`, attach 2 Shorts & link End Screen → `ep05_mcp_rugpull` / `ep07_lwa_foundations`. |
| **`ep07_lwa_foundations`** | Learn with Antigravity #1 | **4 Habits That Stop AI Coding Chaos (Antigravity)** | `qa_passed` | `11:41` | `:8772` Studio · `learnaiwithhappy/learn-with-antigravity` | Upload `unlisted` as-is (`Chirp 3: HD`) or swap in ElevenLabs voice clone (`10,787` chars ready; Shorts `03:02-04:04`, `07:06-08:02`, `09:28-10:25`). |
| **`ep03_memory_defense`** | Series B: Security #1 | **How Prompt Injection Poisons AI Memory (& 3 Guardrails)** | `staged_unlisted` | `11:41` | `6Fm_77oAZZk` · `learnaiwithhappy/okf-v02-memory-defense` | Manual Studio polish: upload Test & Compare thumbnails `B` & `C` + wire End Screen → `ep01_colab` (`rKfKGE_VGEg`). |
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
- [x] Configure `ELEVENLABS_VOICE_ID=LBmZZcVURlCUOick5RMV` (`My own voice 1`, 9-sample `42.9 MB` IVC) in gitignored `learn-ai-with-happy/.env` & verify on `ep01_okf_v2` Scene 1 (`mp3_44100_128`, `217` credits on paid Annual Starter `40,000` rollover pool; `37,770` remaining, resets `2027-01-19`; grandfathered 15-sample `227.16 MB` PVC `Pro clone test` `sOX1pyTxJnU7KoPm20Vm` preserved for optional A/B test; Windows `Audiate 2027.0.3` + `fifine Genie 2` fixed at `48 kHz / 24-bit` for fresh un-denoised samples anytime).

---

## 48-Hour Post-Publish Review Log

| Video | Published Date | 48h Views | 48h CTR | 30s Retention | Avg % Viewed | Action Taken (Swap Thumb / Hook Lesson) |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| *First public release pending* | — | — | — | — | — | — |
