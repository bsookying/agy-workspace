---
type: Architecture
title: My Killer AI Setup — Master Ecosystem Map
description: Two-layer inventory of the @learnAIwithHappy portable AI operating system: (1) Core Daily AI & Builder Stack and (2) Content Creation & Studio Tooling.
tags: [ecosystem, killer-setup, antigravity, claude-code, notebooklm, gemini, ai-studio, youtube, obs, okf, mcp]
timestamp: 2026-11-27T11:25:30-08:00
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
        CC["Claude / Claude Code<br/>Terminal-Native Second Agent"]
        NLM["Google NotebookLM<br/>Grounded Research Brain + Podcasts"]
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
| **2** | **Antigravity (+ MCP Plugins)** | `~/.gemini/GEMINI.md` + repo `AGENTS.md` | Central orchestrator wired to GitHub, NotebookLM, AI Studio, and live MCPs (`supabase`, `chrome-devtools`, `dart-flutter`, `revenuecat`, `stitch`, `mcp-fb-page`). | Architecture planning (`/plan`), multi-agent swarms (`/teamwork`), full-stack coding, and step-by-step coaching. |
| **3** | **Claude / Claude Code** | Repo `CLAUDE.md` | Shares the exact same Git repo + OKF `docs/log.md` as Antigravity (**Two-Tool Handoff**). | Fast terminal-native coding, second engineering perspective, and a separate independent quota pool. |
| **4** | **Google NotebookLM** | `notebooklm` skill (`data/browser_state/state.json`) | Queried headlessly by Antigravity (`ask_question.py`) for source-grounded answers without burning context tokens. | Free grounded RAG brain for huge PDFs/reports, visual Mind Maps, commute Audio Overviews, zero-hallucination fact-checking. |
| **5** | **Gemini Web App + Google AI Studio** | Web App (Google account) + `aistudio_cli.py` (`~/.gemini/aistudio.env`, `gemini-3.8-flash`) | Gemini Web handles daily recurring habits; AI Studio CLI connects straight into Python agents & evals. | **Gemini Web:** Scheduled recurring tasks (AI Job Scout, Morning Learning Recap). **AI Studio:** `$0` starter API key for `ai-bootcamp`, local agents, LLM-as-a-judge evals, and Stream Realtime screen-share tutoring. |

---

## Layer 2: Content Creation & Studio Tooling (`@learnaiwithhappy`)

| # | Tool | Auth / Config Location | How It Connects | What You Can Do With It |
| :-: | :--- | :--- | :--- | :--- |
| **1** | **Podman Containers** | Rootful WSL2 (Win) / Apple Silicon (Mac) | Boots isolated cyber ranges (`caldera` + `caldera-victim` on `~120 MB RAM`) straight into Happy Studio Cockpit (`:8766/cockpit`). | Free, zero-VM, reproducible red/blue-team & AI security demos on any laptop. |
| **2** | **OBS WebSocket v5 + Playwright + FFmpeg** | `obs_capture.py` (gitignored `.env`), `capture_cockpit_walkthrough.py`, `produce_episode.py` | Captures live Podman labs & Cockpit splits → remuxes `.mkv → .mp4` → renders final episodes & Shorts. | 1-click Cockpit recording, automated storyboarded walkthrough clips, and `-14 LUFS` 16:9 + 9:16 renders. |
| **3** | **Google Cloud TTS (`Chirp 3: HD`) + `edge-tts`** | `tts_cli.py` (`~/.gemini/tts_token.json` via `yt-manager` OAuth; `1M chars/mo` free tier) | `edge-tts` for `$0` Pass-1 timing drafts → `Chirp 3: HD` (`en-US-Chirp3-HD-Charon`, swappable) for verbatim Pass-2 voiceovers. | Verbatim word-for-word script narration at `$0/mo` within the 1M-char free tier (`~110` 10-min episodes/mo). |
| **4** | **AI Studio Multimodal Video QA** | `aistudio_cli.py chapters --file <mp4>` | Takes finished `.mp4` renders from OBS/FFmpeg and outputs structured metadata for YouTube. | Auto-generate exact YouTube Chapters, top 3 Shorts clip timestamps + hooks, and visual/audio QA notes without burning Antigravity quota. |
| **5** | **YouTube Data API v3** | `youtube_cli.py` (`~/.gemini/youtube_client_secret.json` + `youtube_token.json`) | Connected live to **`@learnaiwithhappy`** (`UC7kfCsqqwIcAUk21EXi4j1w`). | Direct CLI video uploads, titles/descriptions/tags, `2560×1440` banner updates, SEO keywords, and channel listing. |
| **6** | **Design & Social MCPs (`stitch`, `mcp-fb-page`)** | Configured in Antigravity MCP | Extends content creation into UI screens & community distribution. | UI/screen design generation (`stitch`) and human-in-the-loop Facebook Page staging (`mcp-fb-page`). |

---

## Core Operating Principle: "Draft Cheap, Polish High-Quality"
Never spend premium quota, voice credits, or recording time on an unverified draft:
1. **Pass 1 — Cheap/Fast Draft (`$0`):** Use `edge-tts` + Pillow slides + `gemini-3.8-flash` / `Hydrogen` / `Carbon` to validate script pacing, visual timing, slide layout, and structure in ~25 seconds for **$0**.
2. **Pass 2 — Final Studio Master:** Once the script and timing are 100% locked, swap in studio-grade voiceover (**Google NotebookLM**, **your own mic**, or **ElevenLabs/Gemini TTS**) + Playwright motion graphics + `-14 LUFS` FFmpeg master + `aistudio_cli.py chapters` QA before publishing via `youtube_cli.py`.

---

## Security & Portability Rule
* **In Git (Portable):** Code, `AGENTS.md`, `CLAUDE.md`, OKF `docs/`, `.env.example`, and secret-free CLI scripts (`youtube_cli.py`, `aistudio_cli.py`, `tts_cli.py`, `obs_capture.py`).
* **Strictly Local (NEVER in Git):** `~/.gemini/youtube_client_secret.json`, `~/.gemini/youtube_token.json`, `~/.gemini/tts_token.json`, `~/.gemini/aistudio.env`, `notebooklm/data/browser_state/state.json`, and repo-local `.env` files.
