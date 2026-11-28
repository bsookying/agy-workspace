---
type: Architecture
title: My Killer AI Setup — Master Ecosystem Map
description: Two-layer inventory of the @learnAIwithHappy portable AI operating system: (1) Core Daily AI & Builder Stack and (2) Content Creation & Studio Tooling.
tags: [ecosystem, killer-setup, antigravity, claude, google-ai-pro, gemini-notebook, nlm, chirp3-hd, gemini, ai-studio, youtube, obs, okf, mcp]
timestamp: 2026-11-27T16:54:00-08:00
---

# My Killer AI Setup — Master Ecosystem Map

This document organizes every live, verified tool in the **`@learnAIwithHappy`** portable AI operating system into **two clean layers**—so beginners can master **Layer 1 (Core Daily AI & Builder Stack)** first, and creators can bolt on **Layer 2 (Content Creation & Studio Tooling)** whenever ready.

---

## How the Two Layers Connect

```mermaid
flowchart TD
    subgraph L1["Layer 1: Core Daily AI & Builder Stack"]
        GH["GitHub + OKF (docs/ & ~/knowledge/)<br/>Portable Memory & Sync"]
        AGY["Antigravity + MCP Plugins<br/>Primary Workspace Orchestrator"]
        CC["Claude Sonnet/Opus 5.5<br/>Dual-Pool inside Antigravity"]
        NLM["Gemini Notebook (ex-NotebookLM)<br/>Grounded Brain + nlm MCP (55 Tools)"]
        GEM["Gemini Web App + Google AI Studio<br/>Daily Recurring Habits + Free API / Evals"]

        GH <--> AGY
        GH <--> CC
        AGY <--> NLM
        AGY <--> GEM
    end

    subgraph L2["Layer 2: Content Creation & Studio Tooling"]
        POD["Podman Labs (~120 MB RAM)<br/>Caldera & AI Security Ranges"]
        OBS["OBS WebSocket v5 + Playwright + FFmpeg<br/>1080p Capture & -14 LUFS Renders"]
        QA["AI Studio Multimodal QA<br/>Chapters + Shorts Timestamps"]
        YT["YouTube Data API v3 (youtube_cli.py)<br/>Uploads, Banners & Channel Ops"]

        POD --> OBS --> QA --> YT
    end

    AGY --> POD
    AGY --> OBS
    GEM --> QA
    AGY --> YT
```

---

## Layer 1: Core Daily AI & Builder Stack

| # | Tool | Auth / Config Location | How It Connects | What You Can Do With It |
| :-: | :--- | :--- | :--- | :--- |
| **1** | **GitHub (`gh` CLI) + OKF** | `gh` CLI (`bsookying`) · `sync_agy.py` | Portable hub for all repos, `AGENTS.md` / `CLAUDE.md`, and OKF `docs/index.md` + `docs/log.md`. | Switch Windows ↔ Mac in 3 commands; give every AI agent instant, low-token project memory. |
| **2** | **Antigravity 2.0 (`agy` CLI + MCP Plugins)** | `~/.gemini/GEMINI.md` + repo `AGENTS.md` + `~/.gemini/antigravity-cli/skills/nlm-cli/SKILL.md` | Central orchestrator (`agy` CLI, `/antigravity-guide`, `/grill-me`, `/plan`, `/schedule`) wired to GitHub, Gemini Notebook, AI Studio, and live MCPs (`supabase`, `chrome-devtools`, `dart-flutter`, `revenuecat`, `stitch`, `mcp-fb-page`). | Structured planning (`/grill-me` → `/plan`), recurring `/schedule` checks, multi-agent `/teamwork` swarms, and full-stack coaching. |
| **3** | **Dual-Pool Claude 5.5 (inside Antigravity)** | `$19.99/mo` Google AI Pro top-level picker | Unlocks native Gemini models + **Claude Sonnet & Opus 5.5 inside Antigravity** (not standalone Claude Code CLI) on two separate quota pools. | Route pure coding/SQL sprints to Claude 5.5 and multimodal `.mp4`/audio QA to Gemini Argon across independent 5h & weekly limits. |
| **4** | **Gemini Notebook *(ex-NotebookLM)* + `nlm` MCP Bridge** | `nlm-cli` skill (`SKILL.md` + `1,068`-line `nlm --ai` manual) + `notebooklm-mcp-cli` (`v0.16.9`, `55` MCP tools across `16` groups) + human-only `nlm login` | Queried headlessly by Antigravity (`notebook_query` / `cross_notebook_query`) + `37+` (`55` in `v0.16.9`) CLI/MCP tools for sources, research & Studio artifacts. | Grounded RAG brain for huge PDFs/docs (saves tokens!), Mind Maps, commute Audio/Video Overviews, and "AI Pro Ecosystem Reference" troubleshooting notebook. |
| **5** | **Gemini Web App + Google AI Studio** | Web App (Google account) + `aistudio_cli.py` (`~/.gemini/aistudio.env`, `gemini-3.8-flash`, free-tier `GEMINI_API_KEY`) | Gemini Web handles daily recurring habits; AI Studio CLI connects straight into Python agents & evals. | **Gemini Web:** `Canvas`, `Deep Research`, `Gems`, `Connected Apps`, `Daily Brief`, up to `10` active `Scheduled Actions` (`gemini.google.com/scheduled`), `Gemini Live`. **AI Studio:** free-tier `GEMINI_API_KEY` for batch evals & video QA. |

---

## Layer 2: Content Creation & Studio Tooling (`@learnaiwithhappy`)

| # | Tool | Auth / Config Location | How It Connects | What You Can Do With It |
| :-: | :--- | :--- | :--- | :--- |
| **1** | **Podman Containers** | Rootful WSL2 (Win) / Apple Silicon (Mac) | Boots isolated cyber ranges (`caldera` + `caldera-victim` on `~120 MB RAM`) straight into Happy Studio Cockpit (`:8766/cockpit`). | Free, zero-VM, reproducible red/blue-team & AI security demos on any laptop. |
| **2** | **Two-Pass Studio Pipeline + Viewer + OBS/Playwright** | `scripts/produce_track1.py`, `scripts/studio_viewer.py` (`:8767`), `scripts/export_scripts_docx.py` (`Google_AI_Pro_2Part_Scripts.docx`), `obs_capture.py` (`.env`) | Renders Pillow/Playwright `16:9` + `9:16` + thumbnails (`--episode part1\|part2`), previews via `?ep=` UI, exports clean Drive `.docx`. | 1-click Cockpit capture, automated walkthroughs, isolated episode resets, and `-14 LUFS` `16:9` + `9:16` Shorts renders. |
| **3** | **Google Cloud TTS (`Chirp 3: HD`) + `edge-tts`** | `tts_cli.py` / `produce_track1.py` (`~/.gemini/tts_token.json`; `1M chars/mo` free tier) | `edge-tts` for `$0` Pass-1 timing drafts → `Chirp 3: HD` single-host (`Puck`) or `--two-host` (`Puck + Aoede`) + `-14 LUFS` loudnorm on `16:9` & `9:16` Shorts. | Verbatim word-for-word script narration at `$0/mo` within the 1M-char free tier (`~10.9K` chars Part 1 / `~11.1K` chars Part 2). |
| **4** | **AI Studio Multimodal Video QA** | `aistudio_cli.py chapters --file <mp4>` | Takes finished `.mp4` renders from OBS/FFmpeg and outputs structured metadata for YouTube. | Auto-generate exact YouTube Chapters, top 3 Shorts clip timestamps + hooks, and visual/audio QA notes without burning Antigravity quota. |
| **5** | **YouTube Data API v3** | `youtube_cli.py` (`~/.gemini/youtube_client_secret.json` + `youtube_token.json`) | Connected live to **`@learnaiwithhappy`** (`UC7kfCsqqwIcAUk21EXi4j1w`). | Direct CLI video uploads, titles/descriptions/tags, `2560×1440` banner updates, SEO keywords, and channel listing. |
| **6** | **Design & Social MCPs (`stitch`, `mcp-fb-page`)** | Configured in Antigravity MCP | Extends content creation into UI screens & community distribution. | UI/screen design generation (`stitch`) and human-in-the-loop Facebook Page staging (`mcp-fb-page`). |

---

## Core Operating Principle: "Draft Cheap, Polish High-Quality"
Never spend premium quota, voice credits, or recording time on an unverified draft:
1. **Pass 1 — Cheap/Fast Draft (`$0`):** Use `edge-tts` + Pillow slides + `gemini-3.8-flash` / `Hydrogen` / `Carbon` to validate script pacing, visual timing, slide layout, and structure in ~25 seconds for **$0**.
2. **Pass 2 — Final Studio Master:** Once the script and timing are 100% locked, swap in studio-grade voiceover (**Chirp 3: HD** single-host `Puck` or `--two-host` `Puck + Aoede`, **Gemini Notebook**, **your own mic**, or **ElevenLabs/Gemini TTS**) + Playwright motion graphics + `-14 LUFS` FFmpeg master (`16:9` & `9:16`) + `aistudio_cli.py chapters` QA before publishing via `youtube_cli.py --privacy unlisted`.

---

## Security & Portability Rule
* **In Git (Portable):** Code, `AGENTS.md`, `CLAUDE.md`, OKF `docs/`, `.env.example`, and secret-free CLI scripts (`youtube_cli.py`, `aistudio_cli.py`, `tts_cli.py`, `obs_capture.py`).
* **Strictly Local (NEVER in Git):** `~/.gemini/youtube_client_secret.json`, `~/.gemini/youtube_token.json`, `~/.gemini/tts_token.json`, `~/.gemini/aistudio.env`, `notebooklm/data/browser_state/state.json`, and repo-local `.env` files.
