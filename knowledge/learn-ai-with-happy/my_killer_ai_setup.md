---
type: Architecture
title: My Killer AI Setup — Master Ecosystem Map
description: Two-layer inventory of the @learnAIwithHappy portable AI operating system: (1) Core Daily AI & Builder Stack and (2) Content Creation & Studio Tooling.
tags: [ecosystem, killer-setup, antigravity, claude, google-ai-pro, gemini-notebook, nlm, chirp3-hd, gemini, ai-studio, youtube, obs, davinci-resolve, okf, mcp]
timestamp: 2026-12-05T18:19:00-08:00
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
        OBS["OBS Studio (WebSocket v5 :4455)<br/>AGY-Driven Capture + Live Overlays"]
        DVR["DaVinci Resolve (Win & Mac)<br/>Visual Polish + OTIO/FCPXML or Python API"]
        QA["AI Studio Multimodal QA<br/>Chapters + Shorts Timestamps"]
        YT["YouTube Data API v3 (youtube_cli.py)<br/>Uploads, Banners & Channel Ops"]

        POD --> OBS --> DVR --> QA --> YT
    end

    AGY --> POD
    AGY --> OBS
    AGY -.->|"OTIO / FCPXML / Studio API"| DVR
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
| **2** | **OBS Studio (WebSocket v5) + Playwright / HTML Plates** | `localhost:4455` (`obsws-python`) · `obs_capture.py` · `scripts/broll_explainer/` | AGY launches OBS (`--profile`, `--collection`), verifies mic/tracks, switches 4 standard scenes, swaps HTML overlays/sandbox badges, and records beat-by-beat clips (`01_hook.mp4`…). | Hands-free live demo capture with real voice on Track 1 + desktop audio on Track 2, zero JSON coordinate guessing, and auto-logged chapter timestamps. |
| **3** | **DaVinci Resolve (Windows & Mac NLE)** | Free (`$0`, FCPXML/OTIO import) or Studio (`$295` one-time, external `DaVinciResolveScript` Python API) | Imports AGY/OBS beat clips + Python diagram plates identically on Windows & Mac; Studio adds external Python timeline scripting, AI Voice Isolation & Text-Based Editing. | Fast visual trimming, punch-in zooms every 10–20s, `-14 LUFS` audio polish, and 1-click vertical Shorts cuts—portable across Windows ↔ Mac. |
| **4** | **Human-First Voiceover + TTS Draft Engine** | Primary: Ben's real mic (Track 1) · Drafts: `edge-tts` / `Chirp 3: HD` (`~/.gemini/tts_token.json`) | Hybrid Human-First Policy: real voice primary on all public flagships (drops YPP demonetization risk `62/100 → 18/100`); `edge-tts` / `Chirp 3: HD` reserved strictly for `$0` pacing drafts or labeled supplemental B-roll. | Authentic delivery that sails through YPP review while keeping `$0` fast timing drafts available when needed. |
| **5** | **AI Studio Multimodal Video QA** | `aistudio_cli.py chapters --file <mp4>` | Takes finished `.mp4` renders from Resolve/FFmpeg and outputs structured metadata for YouTube. | Auto-generate exact YouTube Chapters, top 3 Shorts clip timestamps + hooks, and visual/audio QA notes without burning Antigravity quota. |
| **6** | **YouTube Data API v3** | `youtube_cli.py` (`~/.gemini/youtube_client_secret.json` + `youtube_token.json`) | Connected live to **`@learnaiwithhappy`** (`UC7kfCsqqwIcAUk21EXi4j1w`). | Direct CLI video uploads (`--privacy unlisted`), titles/descriptions/tags, `2560×1440` banner updates, SEO keywords, and channel listing. |
| **7** | **Design & Social MCPs (`stitch`, `mcp-fb-page`)** | Configured in Antigravity MCP | Extends content creation into UI screens & community distribution. | UI/screen design generation (`stitch`) and human-in-the-loop Facebook Page staging (`mcp-fb-page`). |

---

## Lean 6-Step Production Methodology (`Idea → Gemini Notebook → OBS → DaVinci Resolve Free → YouTube`)

Designed to turn a raw episode idea into a published, monetization-ready video in **~2 hours** across **Windows & Mac (`$0` stack)** while maximizing CTR, watch time, and YPP safety:

* **Single Ideas Inbox:** Capture new ideas directly in chat (logged to [`~/knowledge/learn-ai-with-happy/index.md`](./index.md) or `docs/youtube-os/channel_positioning_and_backlog.md`) or drop raw links/PDFs straight into a **Gemini Notebook *(formerly NotebookLM)*** so AGY can query them via `nlm`.

1. **Capture & Ground in Gemini Notebook *(10 min — You + AGY via `nlm`)*:** Push official docs, repos, and notes into an episode **Gemini Notebook** via `nlm`. AGY queries it headlessly (`notebook_query`) for verified facts, exact commands, and gotchas (zero hallucinations, minimal tokens). Optionally generate a **Mind Map** (diagram blueprint) or 5-min **Audio Overview** to test the sharpest angle.
2. **Lock Package & 6-Beat Sheet *(10 min — AGY + You)*:** Lock 1 standalone Title (`<=60` chars, zero `"Part 1"`/`"EP01"`), **3 Test & Compare Thumbnail concepts**, a **verbatim `0:00–0:30` hook**, short conversational bullet points for the body (`8:30–12:00` mid-roll sweet spot), and a **10-second "No-Goodbye" End Screen bridge**. AGY renders **2–3 clean `1920×1080` diagram plates** (+ `LOCAL 127.0.0.1 SANDBOX` badge for security labs) and loads them into OBS.
3. **Record Beat-by-Beat *(25 min — You Talk, AGY Drives OBS on `:4455`)*:** One beat at a time (60–90s each): AGY verifies mic on Track 1 / desktop audio on Track 2, switches scenes (`01_Webcam_Intro`, `02_Browser_Demo`, `03_Terminal_Demo`, `04_Diagram_Plate`), triggers live terminal/Playwright demos if needed, hits Start/Stop, auto-names clips (`01_hook.mp4`…`06_outro.mp4`), and logs timestamps. *(Optional voice-first path: record & de-"um" voiceover in **TechSmith Audiate**, export `.wav` + `.srt`, then capture OBS visuals to match.)*
4. **Auto-Build Timeline *(1 min — AGY)*:** AGY generates a standard **FCPXML / `.otio` timeline** placing all OBS beat clips, diagram plates, and chapter markers in exact order (works in **DaVinci Resolve Free `$0`** with zero paid license required).
5. **Fast Visual Polish in DaVinci Resolve Free *(25–35 min — You)*:** Click **File → Import → Timeline** on Windows or Mac. Snip flubs/pauses, add quick punch-in zooms every 10–20s, normalize audio (`-14 LUFS`), and export `final.mp4`. *(Note: DaVinci Resolve Studio `$295` one-time covers 2 machines Win+Mac and adds external `DaVinciResolveScript` Python API, AI Voice Isolation, and Text-Based Editing whenever desired—always buy the direct Blackmagic Activation Key, never the Mac App Store version.)*
6. **QA, Chapters & Publish *(5 min AGY, 2 min You)*:** AGY runs `aistudio_cli.py chapters` on `final.mp4`, writes SEO description/chapters/tags/pinned comment (free GitHub lab + free Lab Starter Kit email opt-in), and uploads as **`unlisted`** via `youtube_cli.py`. You drop the **3 Test & Compare thumbnails** in YouTube Studio, wire the **End Screen** to match Beat 6, flip to **Public**, and pin the comment.

* **Visual Identity & Excalidraw Craft Rules (Locked 2026-12-06):**
  * **Canvas & Palette:** **Dark-Mode Excalidraw (`#0C0E12` True Matte Obsidian dot-grid + `Rough.js` hand-drawn illustrations)** with pure white (`#FFFFFF`) top titles and high-contrast accents (`#38BDF8` cyan, `#4ADE80` green, `#FBBF24` amber, `#F87171` coral).
  * **Draw Real Objects, Not Plain Text Boxes:** Sketch recognizable metaphors—Windows desktop monitor + PC tower, open MacBook, spiral calendar, stopwatch, tabbed IDE windows, puffy GitHub clouds, stacked OKF folders, overflowing buckets, and dizzy robots.
  * **Word-Ratio Exact Sync & Progressive Focus:** Compute animation trigger fractions from exact spoken word indices (`word_index / total_words`) in exact spoken order; dim finished upper blocks to `~35%` opacity when shifting focus to the lower half, then restore both at the end.
  * **Calm Live-Demo Splices & Phonetic TTS:** Pre-zoom live GitHub/terminal captures with smooth `0.7s` crossfades (never rapid bouncy cuts), explain unfamiliar files in plain English, use phonetic `"Yammel"` in TTS drafts while showing `YAML` on screen, and avoid em-dashes before `"AI"`.

> **OBS Automation Split (~90% Automated / ~10% One-Time Setup — Live Verified on Windows `OBS 33.0.3` + `obs-websocket 5.7.6` + `GTX 1650` CUDA `621.47`):**
> * **AGY Automates:** Launching OBS with profile/collection, creating/managing scenes & sources, live scene switching, beat-by-beat recording + file naming, live HTML/text overlays, audio pre-flight checks, and chapter timestamp logging.
> * **One-Time Human Setup:** Enabling WebSocket Server once in OBS (*Tools → WebSocket Server Settings*, port `4455`), choosing physical mic/webcam/monitor once, and approving macOS Screen Recording/Mic permissions once.

---

## Live AGY CLI Connected Tools & Automations Inventory *(Future Video Seed)*

Living inventory of every external tool, MCP server, and CLI currently wired into **Antigravity CLI (`agy`)**—ready to turn into a flagship *"Everything Connected to My AI CLI"* showcase video:

| Category | Connected Tool / Server | Connection Type | What AGY Automates With It |
| :--- | :--- | :--- | :--- |
| **Knowledge & Sync** | `GitHub` (`gh` CLI) + `sync_agy.py` | CLI / Git | Cross-OS Windows ↔ Mac sync of rules, skills, OKF `~/knowledge/`, PRs, issues, and Actions. |
| **Grounded RAG Brain** | `Gemini Notebook` (`nlm` CLI + `gemini-notebook-mcp`) | MCP (`55` tools) + CLI | Headless notebook queries, source uploads, Mind Maps, and Audio/Video Overviews without bloating context. |
| **Browser & Web QA** | `chrome-devtools` + `playwright` | MCP | Live DOM/CSS inspection, console/network debugging, `@2x` Retina walkthrough captures, and E2E testing. |
| **Mobile & Backend** | `dart-flutter`, `mcp-adb`, `supabase`, `revenuecat` | MCP | Live Dart Analyzer/hot reload, Android emulator UI testing, PostgreSQL/RLS/Edge Functions, and subscription/paywall ops. |
| **UI Design & Social** | `stitch`, `mcp-fb-page` | MCP | AI UI screen generation (`stitch`) and human-in-the-loop Facebook Page staging/analytics (`mcp-fb-page`). |
| **Video Capture & Studio** | `OBS Studio` (`:4455`), `DaVinci Resolve` (OTIO/FCPXML/API), `broll_explainer`, `ffmpeg` | WebSocket v5 + Python CLI | Launch/drive OBS scenes & beat recording, generate `1920×1080` HTML diagram plates, assemble timelines, normalize `-14 LUFS`. |
| **Video QA & Publishing** | `Google AI Studio` (`aistudio_cli.py`) + `YouTube Data API v3` (`youtube_cli.py`) | REST API / CLI | Multimodal `.mp4` chapter & Shorts extraction, unlisted uploads, channel banners, and metadata updates. |
| **Security Ranges** | `Podman` (`caldera`, `OWASP` labs, `DVMCP`) | CLI / Containers | Spin up isolated `~120 MB` local cyber ranges on `127.0.0.1` for live exploit + defense demos. |

---

## Core Operating Principle: "Lean Human-First, Draft Cheap"
Never spend hours polishing an unverified script or fighting brittle render coordinates:
1. **Validate Fast (`$0`):** Lock Title + 3 Thumbnails + 30-second hook + beat sheet first (use `edge-tts` draft renders *only* when you want a quick timing sanity check).
2. **Record Real & Polish Visually:** Capture live demos with **OBS (driven by AGY) + your real voice**, polish pacing/zooms visually in **DaVinci Resolve**, run `aistudio_cli.py chapters` QA, and stage via `youtube_cli.py --privacy unlisted`.

---

## Security & Portability Rule
* **In Git (Portable):** Code, `AGENTS.md`, `CLAUDE.md`, OKF `docs/`, `.env.example`, and secret-free CLI scripts (`youtube_cli.py`, `aistudio_cli.py`, `tts_cli.py`, `obs_capture.py`).
* **Strictly Local (NEVER in Git):** `~/.gemini/youtube_client_secret.json`, `~/.gemini/youtube_token.json`, `~/.gemini/tts_token.json`, `~/.gemini/aistudio.env`, `~/.gemini/obs_websocket.env`, `notebooklm/data/browser_state/state.json`, and repo-local `.env` files.
