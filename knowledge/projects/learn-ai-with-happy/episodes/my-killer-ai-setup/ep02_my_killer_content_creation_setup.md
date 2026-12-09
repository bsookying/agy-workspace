---
type: Script Outline
title: Ep 02 — My Killer Setup for Content Creation (Automated 1-Person YouTube Studio)
description: Faceless/hybrid YouTube outline script (~9:30–10:30) showing how Podman, Happy Studio Cockpit, OBS WebSocket v5, Playwright, FFmpeg, Google AI Studio Video QA, and YouTube Data API v3 power @learnaiwithhappy.
tags: [youtube, script-outline, content-creation, obs, playwright, ffmpeg, ai-studio, youtube-api, podman]
timestamp: 2026-11-27T11:31:30-08:00
---

# Episode 2 Outline — My Killer Setup for Content Creation
**Target Length:** `9:30 – 10:30` *(mid-roll eligible · 3–5s visual pacing rhythm)*
**Series:** *My Killer AI Setup* (Part 2 of 2 — **Content Creation & Studio Tooling**)

---

## Title & Thumbnail Packaging
* **Title Options (A/B Test):**
  1. **My Killer Setup for Content Creation: A 1-Person Automated YouTube Studio**
  2. **How I Connected OBS, AI Studio & the YouTube API to Run My Channel From Terminal**
  3. **Stop Editing Tech Videos for 12 Hours (My AI Content Creation Pipeline)**
* **Thumbnail Concept:** Split dark studio UI: left shows live Split-Screen Cockpit + OBS record pill + `120 MB RAM` meter; right shows terminal printing `UPLOAD COMPLETE! https://youtu.be/...` with bold amber text: **`AUTOMATED YT STUDIO`**.

---

## Beat-by-Beat Outline

### Beat 1 — The Hook (`0:00 – 0:45`)
* **Visual:** Rapid montage: 1-click `● Record OBS` in Cockpit → Playwright auto-driving a live cyber lab → FFmpeg rendering 16:9 + 9:16 Shorts → terminal updating a live YouTube channel banner in 5 seconds!
* **Talking Points:**
  * In Part 1, I showed you my 5-tool daily AI stack. Today is **Layer 2**: how I turned that exact stack into a **1-person YouTube production studio** for tech tutorials and hands-on labs.
  * And upfront—this is **NOT** push-button AI slop. Every stage has a **Human-in-the-Loop quality gate** so the content is genuinely useful, original, and YouTube-monetization safe.

### Beat 2 — The 5-Stage Assembly Line (Human-in-the-Loop First) (`0:45 – 1:45`)
* **Visual:** Clean animated 5-stage pipeline graphic (`Live Lab → Capture → Render → AI Studio QA → YouTube CLI`), highlighting human review checkpoints at each handoff.
* **Talking Points:**
  * Cite the real lesson from our NotebookLM research: sustainable faceless/tech channels decouple production into modular stages and keep **human curation + real live demos** at the center.

### Beat 3 — Stage 1: Lightweight Live Labs With Podman (`1:45 – 3:15`)
* **Visual:** Live Split-Screen Cockpit (`:8766/cockpit`) showing MITRE Caldera on the left, live victim terminal on the right, and the glowing **`System Utilization: 120 MB RAM | 0.2% CPU`** overlay!
* **Talking Points:**
  * Traditional tech demos choke laptops with 8 GB VirtualBox VMs.
  * With **Podman** (rootful WSL2 on Windows, Apple Silicon on Mac), the entire 2-container lab runs on **`~120 MB RAM`**—leaving 99% of your CPU free for crisp 1080p recording.

### Beat 4 — Stage 2: OBS WebSocket v5 + Playwright Walkthrough Capture (`3:15 – 5:15`)
* **Visual:** Clicking **`● Record OBS`** inside Happy Studio Cockpit (`obs_capture.py` auto-remuxing `.mkv → .mp4` into `episodes/epXX/media/`), followed by Playwright (`capture_cockpit_walkthrough.py`) driving a storyboarded sequence cleanly at `1920×1080`.
* **Talking Points:**
  * **When to use OBS WebSocket:** Live ad-hoc demos—1 click in the Cockpit UI starts/stops OBS and automatically drops the `.mp4` into the exact episode folder.
  * **When to use Playwright:** Repeatable, pixel-perfect UI walkthrough clips with zero mouse-wobble or typos.

### Beat 5 — Stage 3: Automated Assembly & Broadcast Audio With FFmpeg (`5:15 – 6:45`)
* **Visual:** Before/after clip showing a raw screen capture transformed with animated HTML/SVG explainer cards (`explainer_templates.py`), `-24 dB` ambient bed, `-14 LUFS` loudness normalization, and auto-sliced 9:16 Shorts!
* **Talking Points:**
  * Visual pacing every 15–20 seconds (micro-beats + motion explainers) keeps viewers hooked without needing a face on camera.
  * One command renders the full `16:9` episode + `3` vertical `9:16` Shorts + thumbnails.

### Beat 6 — Stage 4: Google AI Studio Multimodal Video QA (`6:45 – 8:00`)
* **Visual:** Terminal running `python aistudio_cli.py chapters --file episode.mp4` (`gemini-3.8-flash`) → outputs exact timestamped YouTube Chapters, top 3 Shorts hooks, and QA catches!
* **Talking Points:**
  * Instead of manually scrubbing a 10-minute video to write chapter timestamps and hunt for Shorts clips, **Google AI Studio watches and listens to the finished `.mp4`** and drafts them in 30 seconds—using zero Antigravity quota.

### Beat 7 — Stage 5: YouTube Data API v3 CLI (`youtube_cli.py`) & Outro (`8:00 – 9:45`)
* **Visual:** Live terminal demo: uploading a video as Unlisted (`https://youtu.be/...`) + pushing a freshly generated `2560×1440` channel banner live to `@learnaiwithhappy`!
* **Talking Points:**
  * Show the real OPSEC rule: scripts live in GitHub (`learn-ai-with-happy/scripts/youtube_cli.py`), while OAuth tokens stay strictly local in `~/.gemini/`.
  * **CTA:** *"Every blueprint and sanitized script is linked in the repo below. Subscribe—because next we're putting this entire studio to work on **Mastering Caldera Season 1** and **AI Agent Builder Bootcamp**!"*

---

## 3 Built-In YouTube Shorts Hooks (`25 – 40s`)
1. **Short 1 (120 MB Cyber Lab):** *"Everyone thinks you need a 32 GB PC to record cybersecurity tutorials—my entire 2-container Caldera lab runs on 120 MB of RAM."*
2. **Short 2 (AI Watches My Video):** *"Before I publish any YouTube video, I have Gemini 3.8 Flash watch the `.mp4` from my terminal to write chapters and catch editing mistakes."*
3. **Short 3 (Terminal-to-YouTube Banner):** *"I updated my entire YouTube channel banner, bio, and SEO keywords with one Python script—here's how the YouTube Data API works."*
