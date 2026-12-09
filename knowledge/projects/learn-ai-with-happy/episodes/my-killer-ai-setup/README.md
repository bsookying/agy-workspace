---
type: Architecture
title: My Killer AI Setup — 2-Layer Portable Ecosystem & Google AI Pro Series
description: Public blueprint of the @learnaiwithhappy 2-layer AI operating system, the 2-part Google AI Pro YouTube mini-series, and the "Draft Cheap, Polish High-Quality" two-pass studio pipeline.
tags: [killer-setup, ecosystem, antigravity, google-ai-pro, gemini-notebook, nlm, mcp, chirp3-hd, claude, ai-studio, obs, youtube-api, okf, workflow]
timestamp: 2026-11-27T16:53:00-08:00
---

# My Killer AI Setup — 2-Layer Portable Ecosystem Blueprint

This folder houses the architecture, episode specs, master checklists, and production scripts for the **`@learnaiwithhappy`** 2-part Google AI Pro mini-series and original 2-layer blueprint:

### 2-Part Google AI Pro Mini-Series (Active)
* **Canonical Reference:** [`ai_pro_ecosystem_reference.md`](./ai_pro_ecosystem_reference.md) — All 7 official Google Help Center, Skills Lab, Developer Docs & community `nlm` links + `/antigravity-guide` & `nlm --ai` CLI manuals.
* **Part 1 (Zero-Code Everyday Power User):** [`track1_up_your_ai_game_google_ecosystem.md`](./track1_up_your_ai_game_google_ecosystem.md) · [`episode_track1.json`](./episode_track1.json) *(28 beats + 3 Shorts + metadata)* · [`part1_master_checklist.md`](./part1_master_checklist.md) *(Pass 1 QA + Chirp 3: HD Master & `youtube_cli.py` checklist)*
* **Part 2 (Antigravity 2.0 + `nlm` MCP Bridge):** [`track1_part2_terminal_mcp_bridge.md`](./track1_part2_terminal_mcp_bridge.md) · [`episode_part2.json`](./episode_part2.json) *(28 beats + 3 Shorts + metadata)* · [`part2_master_checklist.md`](./part2_master_checklist.md) *(Pass 1 QA + `nlm login` gate + Chirp 3: HD Master & `youtube_cli.py` checklist)*

### Original 2-Layer Blueprint Series (`ep01`–`ep03`)
* **Episode 1 (Layer 1 — Core Daily AI & Builder Stack):** [Outline](./ep01_my_killer_ai_setup.md) · [Full Script + 3 Shorts](./ep01_script_full.md)
* **Episode 2 (Layer 2 — Content Creation Studio):** [Outline](./ep02_my_killer_content_creation_setup.md) · [Full Script + 3 Shorts](./ep02_script_full.md)
* **Episode 3 (Google Gemini Ecosystem Deep Dive):** [Full Script + 3 Shorts](./ep03_immersed_in_google_gemini_ecosystem.md) *(Gemini Web App · Gemini Notebook (formerly NotebookLM) · Google AI Studio `$0` API · Antigravity)*

### Production Tooling (Repo Root `../../scripts/`)
* [`produce_track1.py`](../../scripts/produce_track1.py) — Parameterized two-pass producer (`--episode {part1,part2} --mode {draft,master} --two-host --thumb-only`)
* [`studio_viewer.py`](../../scripts/studio_viewer.py) — Local dual-episode preview & render UI (`127.0.0.1:8767`, `?ep=part1|part2`)
* [`export_scripts_docx.py`](../../scripts/export_scripts_docx.py) — Markdown-to-DOCX exporter (`Google_AI_Pro_2Part_Scripts.docx`)
* [`youtube_cli.py`](../../scripts/youtube_cli.py) — Sanitized YouTube Data API v3 uploader (`--privacy unlisted` safety gate)

---

## Layer 1: Core Daily AI & Builder Stack
1. **GitHub (`gh` CLI) + OKF (`docs/`):** Portable memory (`index.md` + `log.md`) and Global (`~/.gemini/GEMINI.md`) vs. Project (`AGENTS.md`) Rules across Windows & Mac.
2. **Antigravity 2.0 (`agy` CLI + MCP Plugins):** Primary visual workspace & multi-agent orchestrator (`/antigravity-guide`, `/grill-me`, `/plan`, `/schedule`) wired into live databases, browsers, and tools.
3. **Dual-Pool Models inside Antigravity (`$19.99/mo` Google AI Pro):** Unlocks native Gemini models + **Claude Sonnet / Opus 5.5 inside Antigravity** (not standalone Claude Code CLI) on separate independent 5-hour & weekly quota pools.
4. **Gemini Notebook *(formerly NotebookLM)* + `nlm` MCP Bridge:** Source-grounded research brain, Mind Maps, Audio/Video Overviews, Connected Apps, plus community `nlm` (`jacob-bd/gemini-notebook-mcp-cli`, `37+` / `55` MCP tools across `16` groups in `v0.16.9`, `1,068`-line `nlm --ai` manual, `nlm-cli` Antigravity skill).
5. **Gemini Web App + Google AI Studio:** `Canvas`, `Deep Research`, `Gems`, `Connected Apps`, `Daily Brief`, up to `10` active `Scheduled Actions` (`gemini.google.com/scheduled`), `Gemini Live`, plus `aistudio_cli.py` (`gemini-3.8-flash` via free-tier `GEMINI_API_KEY`).

## Layer 2: Content Creation & Studio Tooling
1. **Podman Containers:** Lightweight `~120 MB RAM` live cyber & AI security ranges.
2. **Two-Pass Producer & Studio Viewer (`../../scripts/produce_track1.py`, `../../scripts/studio_viewer.py`):** Programmatic Pillow `16:9` / `9:16` / thumbnail slides, `-14 LUFS` `imageio-ffmpeg` loudness normalization, optional OBS `media/clip_*.mp4` drop-in slots, and `:8767` browser scrubbing.
3. **Google AI Studio Multimodal Video QA (`aistudio_cli.py chapters`):** Auto-generated YouTube Chapters, top 3 Shorts timestamps, and visual/audio QA catches from finished `.mp4`s.
4. **YouTube Data API v3 (`../../scripts/youtube_cli.py`):** Direct CLI uploads (`--privacy unlisted`), banners, SEO keywords, and channel ops.

---

## Core Operating Principle: "Draft Cheap, Polish High-Quality"

Never spend premium AI quota, paid voice credits, or manual recording time on an unverified draft:

1. **Pass 1 — Cheap & Fast Draft (`$0`):**
   * Use `produce_track1.py --episode part1|part2 --mode draft` (`$0` `edge-tts` + Pillow slides + `-14 LUFS` `imageio-ffmpeg`) to lock in **script pacing (`< 35s`/beat), word count, visual timing, and slide layout** before spending paid TTS quota.
2. **Pass 2 — Final Studio Master (High Quality):**
   * Once timing and narrative are locked, run `produce_track1.py --mode master` (`Chirp 3: HD` single-host `Puck` or `--two-host` `Puck + Aoede` + optional OBS `media/clip_*.mp4` captures), verify in `studio_viewer.py` (`:8767`) + `aistudio_cli.py chapters`, and stage via `youtube_cli.py --privacy unlisted`.
