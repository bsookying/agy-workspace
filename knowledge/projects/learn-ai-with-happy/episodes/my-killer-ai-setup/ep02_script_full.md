---
type: Full Script
title: Ep 02 Full Script — My Killer Setup for Content Creation (Automated 1-Person YouTube Studio)
description: Word-for-word teleprompter & voiceover script (~9:45 @ ~150 WPM) with [VISUAL] and [DEMO] cues plus 3 complete Shorts scripts for Layer 2 of My Killer AI Setup.
tags: [youtube, full-script, teleprompter, content-creation, obs, playwright, ffmpeg, ai-studio, youtube-api, podman]
timestamp: 2026-11-27T11:34:30-08:00
---

# Episode 2 Full Script — My Killer Setup for Content Creation
**Estimated Runtime:** `~9:45` (`~1,450 spoken words` @ `150 WPM`)
**Format:** Faceless / Screen-Driven Studio Breakdown · Mid-Roll Eligible · 100% Grounded in Live Tools

---

## Beat 1 — The Hook (`0:00 – 0:45`)

**[VISUAL: Rapid 3-second montage — clicking `● Record OBS` in Happy Studio Cockpit → Playwright driving a live cyber lab → FFmpeg exporting 16:9 + 9:16 Shorts → terminal printing `UPLOAD COMPLETE! https://youtu.be/...`]**

Recording and editing a single ten-minute technical tutorial the traditional way easily takes ten to twelve hours—fighting bloated virtual machines, re-recording typos, scrubbing timelines for chapter timestamps, and wrestling with upload forms.

In Part 1, I showed you my 5-tool daily AI stack. Today is **Layer 2**: how I bolted **Podman**, **OBS WebSocket**, **Playwright**, **FFmpeg**, **Google AI Studio**, and the **YouTube Data API** onto that exact setup to build a **1-person automated YouTube studio**.

**[VISUAL: Clean callout banner — "Human-in-the-Loop Studio ≠ Push-Button AI Slop".]**

And let me be clear upfront: this is **not** push-button AI slop. Every stage runs real live labs and has a **human quality checkpoint**—so the videos stay genuinely educational, original, and YouTube-monetization safe.

Let's walk through all five stages of the studio pipeline.

---

## Beat 2 — The 5-Stage Assembly Line (`0:45 – 1:45`)

**[VISUAL: Animated 5-stage horizontal pipeline: `1. Podman Lab → 2. OBS & Playwright Capture → 3. FFmpeg Render → 4. AI Studio Video QA → 5. YouTube CLI Publish`, with a gold human-review checkmark between each stage.]**

Before I wired a single script, I actually asked my connected **NotebookLM** research notebook what separates sustainable faceless tech channels from channels that get demonetized.

The answer came down to two rules:
1. **Decouple production into a clean 5-stage assembly line** instead of doing everything manually in one messy timeline.
2. **Keep real, original human demonstrations and visual pacing every few seconds**—never raw unedited AI output.

So every tool in Layer 2 owns *one* specific job in that assembly line.

---

## Beat 3 — Stage 1: Lightweight Live Labs With Podman (`1:45 – 3:15`)

**[VISUAL: LIVE DEMO of Split-Screen Happy Studio Cockpit (`:8766/cockpit`) — MITRE Caldera UI on left, live `ttyd` victim bash terminal on right, zoom in on glowing `System Utilization: 120 MB RAM | 0.2% CPU` overlay.]**

Stage one is the live demo environment.

If you've ever tried to record a cybersecurity or container tutorial using VirtualBox or VMware, you know the pain: your laptop fans sound like a jet engine, 8 gigabytes of RAM vanish, and your screen recording drops frames.

Instead, I run my entire 2-container lab—both the **MITRE Caldera** server and a live Linux victim container—inside **Podman**.

Look at that live **System Utilization** card in the bottom-left corner of my Split-Screen Cockpit: **~120 megabytes of RAM and 0.2% CPU** for the *entire* cyber range.

It runs identically on Windows WSL2 and Apple Silicon Macs, leaving ninety-nine percent of my machine free for silky-smooth 1080p capture.

---

## Beat 4 — Stage 2: OBS WebSocket v5 + Playwright Capture (`3:15 – 5:15`)

**[VISUAL: LIVE DEMO — clicking `● Record OBS` inside Happy Studio Cockpit → stopping it → terminal showing `obs_capture.py` auto-remuxing `.mkv → .mp4` directly into `episodes/ep02/media/`.]**

Stage two is **capture**—and I use two different tools depending on the shot.

For **live, ad-hoc demos**, I connected **OBS Studio** via **WebSocket v5** (`obs_capture.py`) directly into my Happy Studio Cockpit UI.

I pick the episode folder from a dropdown, hit **`● Record OBS`**, run my live demo, and hit **`■ Stop OBS`**. Behind the scenes, Python automatically grabs the finished `.mkv` recording, remuxes it into a clean `.mp4`, and drops it straight into that episode's `media/` folder. Zero file hunting.

**[VISUAL: Cut to Playwright (`capture_cockpit_walkthrough.py`) automatically clicking through Caldera UI tabs and typing commands into the right-hand terminal at `1920×1080`.]**

And for **repeatable UI walkthroughs**, I use **Playwright** driven by a simple JSON storyboard. It logs in automatically, clicks exact UI selectors, types commands cleanly with zero typos, and slices out crisp 30-fps H.264 clips every single time.

---

## Beat 5 — Stage 3: Automated Assembly & Broadcast Audio With FFmpeg (`5:15 – 6:45`)

**[VISUAL: Side-by-side before/after — raw screen clip transforming into finished beat with animated HTML/SVG explainer (`network_flow` / `zoom_spotlight`), subtle `-24 dB` ambient bed, `-14 LUFS` audio meter, and 9:16 vertical Short preview.]**

Stage three is **rendering**.

Remember our retention rule: without an on-camera host, **visual pacing** carries the video. You can't sit on one static screen for two minutes.

So my producer script (`produce_episode.py`) breaks every episode into **15-to-20-second micro-beats**, weaves in reusable **animated HTML/SVG explainers** (`explainer_templates.py`), mixes in a subtle `-24 dB` ambient bed, normalizes the final audio to YouTube's **`-14 LUFS`** broadcast standard, and automatically outputs:
* One `16:9` full episode (`~9:30`),
* Three vertical `9:16` Shorts,
* And clean thumbnails—all from one command.

And here's my favorite cost-saving rule across the entire studio: **"Draft cheap, polish high-quality."** For Pass 1, I render a fast, zero-dollar draft using free `edge-tts` and simple slides in twenty-five seconds to verify pacing and timing. Only *after* the script is locked do I swap in studio-grade voiceover and full motion graphics for the final master.

---

## Beat 6 — Stage 4: Google AI Studio Multimodal Video QA (`6:45 – 8:00`)

**[VISUAL: LIVE DEMO — terminal running `python aistudio_cli.py chapters --file episode.mp4` (`gemini-3.8-flash`) → streaming out exact `00:00` YouTube Chapters, top 3 Shorts timestamps, and QA catches.]**

Stage four is my favorite time-saver in the entire pipeline: **Google AI Studio Multimodal Video QA**.

Normally, after rendering a ten-minute video, you have to scrub through the whole timeline to write YouTube Chapters, hunt for the best 30-second Shorts clips, and double-check for visual bugs.

Instead, I run one command: `aistudio_cli.py chapters --file episode.mp4`.

It uploads the `.mp4` to **`gemini-3.8-flash`** via the Gemini Files API. Gemini actually **watches and listens** to the rendered video and hands back:
1. Exact timestamped **YouTube Chapters** ready to paste into the description.
2. The **top three 30-second Shorts timestamps** with hook titles.
3. And **QA notes** flagging any clipped text or awkward pauses—all without burning a single credit of my Antigravity coding quota!

---

## Beat 7 — Stage 5: YouTube Data API v3 CLI (`youtube_cli.py`) & Outro (`8:00 – 9:45`)

**[VISUAL: LIVE DEMO — terminal running `youtube_cli.py upload` → printing `UPLOAD COMPLETE! https://youtu.be/...` → quick flash of `@learnaiwithhappy` channel page with the API-uploaded `2560×1440` warm-amber banner!]**

Stage five is **publishing**—powered by our own **YouTube Data API v3 CLI** (`youtube_cli.py`).

Right from the terminal, I can upload a finished `.mp4` as an Unlisted draft with its title, description, chapters, and tags already populated—and I even generated and pushed my entire **`2560×1440` channel banner**, channel bio, and SEO keywords straight through the API.

**[VISUAL: Quick OPSEC reminder graphic — Public GitHub repo (`scripts/youtube_cli.py`) vs. Strictly Local Secrets (`~/.gemini/youtube_token.json`, `~/.gemini/aistudio.env`).]**

And notice the golden security rule across this entire studio: all the **scripts and blueprints** live cleanly in GitHub so they're portable between Windows and Mac—while every **API key and OAuth token** stays strictly local in `~/.gemini/` or a gitignored `.env` file.

Every architecture doc and sanitized script from this two-part series is linked in the **`learn-ai-with-happy`** repo below. Subscribe—because next we're putting this entire studio to work on **Mastering Caldera Season 1** and our **AI Agent Builder Bootcamp**. Grab a drink, and let's build!

---

## 3 Complete YouTube Shorts Scripts (`25 – 35s` Each)

### Short 1 — The 120 MB Cyber Range (`~28s`)
> **[VISUAL: Zoom in on Cockpit `System Utilization: 120 MB RAM | 0.2% CPU`.]**
> Everyone thinks you need a 32-gig gaming rig to run and record cybersecurity labs. Look at my live meter right here: **120 megabytes of RAM and 0.2% CPU** for an entire 2-container **MITRE Caldera** red-team range running in Podman. No VirtualBox, no jet-engine laptop fans, and plenty of power left for crisp 1080p OBS recording. Full automated studio breakdown on the channel.

### Short 2 — AI Watches My Video Before I Publish (`~30s`)
> **[VISUAL: Terminal running `aistudio_cli.py chapters --file episode.mp4`.]**
> Before I publish any YouTube video, I make **Gemini 3.8 Flash** watch the finished `.mp4` straight from my terminal. One command uploads the video to Google AI Studio and spits back exact **YouTube Chapters**, my **top 3 Shorts clip timestamps**, and any visual or audio bugs I missed—in thirty seconds flat. Full content-creation pipeline linked below.

### Short 3 — Terminal-to-YouTube Channel Branding (`~28s`)
> **[VISUAL: Terminal running `apply_youtube_branding.py` → refreshing `@learnaiwithhappy` banner live.]**
> I just generated a `2560×1440` YouTube channel banner in Python, updated my channel description and SEO keywords, and uploaded my first video—**without clicking a single upload button in YouTube Studio**. That's the **YouTube Data API v3** wired straight into my local AI setup. Full walkthrough in Part 2 of *My Killer AI Setup*.
