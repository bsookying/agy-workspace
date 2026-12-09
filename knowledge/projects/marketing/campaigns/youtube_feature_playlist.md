---
okf_version: "0.2"
type: Concept
title: YouTube 7-Episode Feature Deep-Dive Playlist & Shorts Series
description: Complete architecture, chapter card & timed callout structure, paired 9:16 YouTube Shorts strategy, and trademark-clean copy specifications for Beer Judge Mobile's 7-episode YouTube playlist.
tags: [marketing, youtube, shorts, playlist, brewfather, beersmith, history, consensus, pricing]
status: stable
generated:
  by: antigravity/v1.0
  at: 2026-11-08T00:00:00-08:00
---

# YouTube 7-Episode Feature Deep-Dive Playlist & Shorts Series

## Overview
While the 4-Week Facebook Homebrew Group Campaign (`campaigns/week-01..04/`) uses `4:5` (`1080×1350`) silent-scroll feed clips under 20 seconds, our **YouTube Feature Deep-Dive Series (`youtube/`)** is engineered for high-intent search and browse discovery:

1. **7 Full `16:9` (`1920×1080` H.264 MP4) Feature Episodes (`youtube/episodes/`)**:
   - Built with **clean editorial Chapter Title Cards** (`2.3s` per chapter with live episode roadmap) that smoothly crossfade (`0.28s`) into **chapter-synchronized Timed On-Screen Callout Stages** alongside live `iPhone 18 Pro` and `Google Pixel 8` app recordings.
   - Frame-accurate `00:00` **YouTube Chapter Timestamps** (`youtube/chapters_summary.json` -> `YOUTUBE_PLAYLIST_GUIDE.md`) so YouTube automatically segments the video scrubber timeline.
2. **7 Paired `9:16` (`1080×1920` H.264 MP4, `<45s`) YouTube Shorts (`youtube/shorts/`)**:
   - Vertical discovery teasers distilling each episode's primary hook and funneling viewers to the full `16:9` episode.
3. **7 Custom `16:9` (`1920×1080` PNG) High-CTR Thumbnails (`youtube/thumbnails/`)** + **Animated GIF Previews (`youtube/previews/`)**.

## Playlist Lineup

| Ep | Slug | Focus & Primary App Screens |
| :---: | :--- | :--- |
| **01** | `ep01_ez_vs_pro_requests` | Manual entry vs. 1-tap import, `EZ` Casual (homebrew share) vs. `Pro` Detailed (competition prep) request toggle, `Classic Style` vs. `Free Style` (+ voice mic), `Anonymous` blind mode, and bottle/growler `QR Labels` / direct `Share link` with a fellow homebrewer / `Email invite`. |
| **02** | `ep02_ez_vs_pro_evaluations` | `45s` `EZ` evaluation (`1–5 ★` + SRM swatches) vs. `5-step` `50-pt` `Pro` evaluation, hands-free `MicButtonWidget` speech-to-text, `FaultsModalWidget` off-flavor tagging, and free judge PDF export. |
| **03** | `ep03_history_deep_dive` | `History` keyword search & `Filter` modal, multi-batch recipe iteration (`Batch #1: 36.5/50` -> `Batch #2: 43.5/50`), `Feedback` Judge Portfolio tab, and 5-brew active window vs. `Brewery Archive`. |
| **04** | `ep04_brewfather_beersmith_sync` | `Profile Settings -> API Integrations`, 1-tap Brewfather cloud import (`Batches` & `Recipes`), zero-key `.bsmx` / BeerXML upload, and automatic **2-way score writeback** (`sync-brewfather-feedback`) into Brewfather batch notes. |
| **05** | `ep05_club_night_blind_flights` | Pre-meeting `Anonymous` blind bottle/growler QR label prep, live side-by-side `iPhone` Brewer + `Android` Taster club pour (zero paywalls or ads for tasters), and Realtime `PANEL CONSENSUS` winner reveal. |
| **06** | `ep06_off_flavor_panel_consensus` | Why 1 palate is opinion while 3+ palates are data: deduplicated fault counts (`Diacetyl (2)`, `Oxidation (1)`), 5-category sub-score averages, in-app `Resources` guides, and verifying the fix on `Batch #2`. |
| **07** | `ep07_free_judging_credits_and_pro` | Transparent indie-brewer pricing: zero paywalls for evaluators, first few batches on us (`2 EZ + 1 Pro`), free rewarded or `$0.99` cloud-synced `Beer Credits`, and `Brewer Pro` (`$4.99/mo` or `$39.99/yr` `Annual · Save 33%`). |

## Guardrails, Audio Mastering & Rendering Pipeline
- **Broadcast Audio Mastering (`48 kHz` `192 kbps` Stereo AAC)**:
  - **Studio Neural TTS Narration**: `en-US-AndrewMultilingualNeural` (`+4%` conversational pace, `85 Hz` high-pass, `-2.5 dBFS` soft-limited), timed to begin `0.55s` into each Chapter Title Card and dynamically locking each live stage's duration and `playbackSpeed` so zero spoken words clip and zero phone clips freeze.
  - **Original Content-ID-Safe Acoustic Brewhouse Score**: 100% original `92 BPM` stereo instrumental (`Gmaj9 → Dadd9/F# → Em7 → Cadd9` / `Dmaj9 → Asus4 → Bm7 → Gmaj7`) combining Travis-picked acoustic string harmonics, warm Fender-Rhodes pad, upright bass, and brushed off-beat percussion, mixed via lookahead sidechain ducking (`-14.5 dBFS` on chapter cards/transitions → `-24.5 dBFS` under narration).
- **Zero Certification Trademarks**: Verified zero third-party certification trademark strings across all spoken narration, titles, scripts, HTML plates, thumbnails, and markdown docs.
- **Repeatable Build**: Driven by `scripts/compose_youtube_video.swift`, `scripts/mux_audio_mp4.swift` (lossless H.264 bitstream passthrough + Stereo AAC muxer), `scripts/render_youtube_playlist.py`, `scripts/produce_youtube_audio_edition.py`, and `scripts/generate_youtube_guide.py`.
