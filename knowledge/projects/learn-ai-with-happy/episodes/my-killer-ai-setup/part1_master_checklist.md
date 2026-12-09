---
type: Checklist
title: Part 1 Master Render & Upload Checklist — You're Only Using 10% of Google AI
description: Pass 1 QA report (aistudio_cli.py chapters + FFmpeg/loudness metrics), ready-to-copy YouTube metadata, Pass 2 Chirp 3 HD master render commands, optional OBS clip slots, and unlisted youtube_cli.py upload commands.
tags: [youtube, checklist, google-ai-pro, chirp3-hd, aistudio-qa, obs, youtube-cli, part1]
timestamp: 2026-11-27T23:45:00Z
---

# Part 1 Master Render & Upload Checklist
**Episode:** `episode_track1.json` (`track1_google_ai_ecosystem`) — *You're Only Using 10% of Google AI (Master Google AI Pro — Part 1, Zero Code!)*  
**Channel:** Learn AI with Happy (`@learnaiwithhappy`, `UC7kfCsqqwIcAUk21EXi4j1w`)  
**Canonical Companion:** [`ai_pro_ecosystem_reference.md`](./ai_pro_ecosystem_reference.md) · [`episode_track1.json`](./episode_track1.json)

> **Publishing Safety Gate:** Always upload with `--privacy unlisted` first and inspect in YouTube Studio. **Do NOT publish publicly (`--privacy public`) without explicit user confirmation.**

---

## 1. Pass 1 Draft QA Summary (`output/track1_google_ai_ecosystem_draft_16x9.mp4`)

### 1.1 Media, Pacing & Loudness Verification
Measured directly on the Pass 1 `edge-tts` draft render:
- **16:9 Main Video:** `track1_google_ai_ecosystem_draft_16x9.mp4` (`17.67 MB`)
  - **Runtime:** `00:09:20.94` (`560.94s` — **Mid-Roll Eligible** `>= 8:00`)
  - **Resolution / FPS:** `1920x1080`, `h264 (High)`, `yuv420p`, `30fps` (`29.99 fps / 30 tbr`)
  - **Audio / Loudness:** `aac (LC)`, `48000 Hz`, `mono`, **`-14.7 LUFS`** (`LRA: 2.6 LU`, target `-14 LUFS`)
  - **Beat Pacing (28 beats):** `avg = 20.03s`, `max = 24.64s` (`02_hook_whats_inside`), **`0` beats `>= 35s`**
  - **Slide Typography:** Crisp Segoe UI Bold/Regular on `#0E111A` canvas; `0` 16:9 text-bound overflows; all 3 Shorts (`short_01_10_percent`, `short_02_10_schedules`, `short_03_reference_notebook`) tightened in `episode_track1.json` to `<= 18` chars/line title and `<= 38` chars/bullet.
- **9:16 Draft Shorts:**
  - `short_01_10_percent_draft_9x16.mp4` — `00:00:21.03` (`1080x1920`, `30fps`, `-20.5 LUFS`)
  - `short_02_10_schedules_draft_9x16.mp4` — `00:00:18.23` (`1080x1920`, `30fps`, `-20.4 LUFS`)
  - `short_03_reference_notebook_draft_9x16.mp4` — `00:00:23.03` (`1080x1920`, `30fps`, `-20.3 LUFS`)

### 1.2 Verbatim `aistudio_cli.py chapters` QA Output (`gemini-3.8-flash`)
Command executed on Pass 1 Draft:
```powershell
& "C:\Users\benso\AppData\Local\Python\bin\python.exe" C:\Users\benso\knowledge\scripts\aistudio_cli.py chapters --file C:\Users\benso\source\repos\learn-ai-with-happy\applied-ai-engineering\my-killer-ai-setup\output\track1_google_ai_ecosystem_draft_16x9.mp4
```

Verbatim output:
```text
### 1. YouTube Chapters

00:00 The 10% Google AI Trap
00:43 Overview: The Four Pillars (Zero Code)
00:59 Pillar 1: Gemini Web App as Your Daily OS
01:14 The 3-Part Prompt Formula
01:35 Deep Research: Ditch 30 Open Tabs
01:57 Canvas: In-Line Drafting & Editing
02:18 Connected Apps (Drive, Gmail & Docs)
02:38 Reusable Gems & The Rule of Three
02:57 Gemini Daily Brief Setup
03:19 Scheduled Prompts on Autopilot
03:58 Google Antigravity Bonus Access
04:15 Pillar 2: Gemini Notebook (NotebookLM)
04:54 The 3-Minute Mind Map Trick
05:16 Audio & Video Overviews On the Go
05:35 Build an AI Pro Reference Notebook
06:00 Pillar 3: Google AI Studio Workbench
06:17 Processing Full Videos & 200-Page PDFs
06:38 System Instructions & Free API Keys
06:58 Pillar 4: Gemini Live (Voice, Camera & Screen)
07:16 Turn Gemini Live into a Mock Interview Coach
07:34 Walking Brainstorms & Real-Time Troubleshooting
07:54 How All 4 Pillars Work Together
08:16 The 4-Day Action Challenge
08:59 What's Coming in Part 2

### 2. Top 3 Shorts Clip Candidates

#### Clip 1: Reusable AI Gems (The Rule of Three)
* Timestamp: 02:38 - 03:19 (41s)
* Shorts Title Hook: Stop Typing the Same Prompt 3x a Week (Rule of Three)
* Why it works: Clear, actionable productivity advice with immediate applicability for anyone repeatedly asking AI for formatting or editing.

#### Clip 2: Master Any Subject in 3 Minutes
* Timestamp: 04:54 - 05:35 (41s)
* Shorts Title Hook: How to Learn Any 50-Page PDF in 3 Minutes
* Why it works: Highlights the Notebook visual mind map + conversational podcast audio overview workflow, which is visually and functionally mind-blowing to standard chat users.

#### Clip 3: Free Pocket Interview Coach
* Timestamp: 07:16 - 07:54 (38s)
* Shorts Title Hook: The Best Gemini Live Hack: Hands-Free Mock Interviews
* Why it works: Relatable use case (job interview preparation) with concrete, memorable phrasing ("10 minutes of speaking out loud beats 2 hours of staring at notes").

### 3. Production QA Notes

* Audio Quality & Cadence: Pristine, consistent studio narration without audible floor noise, breaths, or awkward pauses. Slide transitions align cleanly with topic changes.
* Visual Framing & Legibility: Slide hierarchy, monospace subheadings, and bullet contrast are sharp and legible on both mobile and desktop viewports. All text elements sit well within safe zones without edge-clipping.
* Flow & Pacing: The presentation maintains steady forward momentum, structuring a 9-minute overview logically from entry-level habits to power-user workflows.
```

### 1.3 Known Pass 1 -> Pass 2 Caveats
1. **Re-run `aistudio_cli.py chapters` on Master:** Switching TTS from `edge-tts` (`+4%`) to Google Cloud `Chirp 3: HD` (`speakingRate: 1.02`) and updating Beat 13 (`13_web_pro_bonus`) narration will shift chapter timestamps slightly. Always re-run `aistudio_cli.py chapters` on `track1_google_ai_ecosystem_master_16x9.mp4` before final YouTube upload.
2. **Completed `scripts/produce_track1.py` Updates (Pass 1 Draft vs. Pass 2 Master):**
   - `scripts/produce_track1.py` has now been updated to read `episode_track1.json["thumbnail"]` (with `cw=268` and `fit_font()`) and apply `-af loudnorm=I=-14:TP=-1.5:LRA=11` to `9:16` Shorts.
   - `output/thumbnail_1280x720.png` was **already regenerated** via `--episode part1 --thumb-only` with **`Gemini Web` + `Gemini Notebook`** cards.
   - Existing Pass 1 draft Shorts on disk still measure `-20.3` to `-20.5 LUFS` from the pre-update draft render and will hit `-14 LUFS` automatically on the Pass 2 Master render.

---

## 2. Optional OBS `media/clip_*.mp4` Drop-In Slots (Pass 2 Master Only)

Create `applied-ai-engineering/my-killer-ai-setup/media/` and place any subset of these optional silent screen recordings before running `--mode master`. If any file is absent, `produce_track1.py` automatically falls back to the generated Pillow studio slide.

| Beat ID | Approx. Beat Duration (Draft) | Exact Drop-In File Path | Recommended Recording Specs | What to Capture |
| :--- | :--- | :--- | :--- | :--- |
| `16_nb_mindmap` | `~21.17s` | `media/clip_gemini_notebook_mindmap.mp4` | `1920x1080`, `30fps` (or `60fps`), `~22–25s`, silent `.mp4` | Opening Gemini Notebook Studio panel, clicking **Mind Map**, zooming into a branch to chat |
| `20_studio_multimodal` | `~20.49s` | `media/clip_ai_studio_upload.mp4` | `1920x1080`, `30fps` (or `60fps`), `~21–25s`, silent `.mp4` | Dragging a long video/PDF into `aistudio.google.com` + System Instructions box |
| `22_live_intro` | `~18.17s` | `media/clip_gemini_live.mp4` | `1920x1080`, `30fps` (or `60fps`), `~19–23s`, silent `.mp4` | Gemini Live voice waveform + camera/screen-share toggle |

*Note: `produce_track1.py` strips clip audio, loops shorter clips cleanly, pads to `1920x1080` (`#0e111a`), and applies `0.3s` fade-in/out.*

---

## 3. Pass 2 Master Render Commands (`Chirp 3: HD`)

- **Windows Python Path Note:** Bare `python` on Windows can hit the Store App Execution Alias; invoke `"C:\Users\benso\AppData\Local\Python\bin\python.exe"` (or `C:\Users\benso\AppData\Local\Python\pythoncore-3.14-64\python.exe`).
- **TTS Free Tier Budget:** Part 1 totals **`10,875` characters** (`28` beats `9,801` chars + `3` Shorts `1,074` chars), which is **`~1.09%`** of the `1,000,000` chars/month Google Cloud TTS Chirp 3: HD free tier (`~/.gemini/tts_token.json`).

### Option A — Single-Host Master (`en-US-Chirp3-HD-Puck`)
```powershell
cd C:\Users\benso\source\repos\learn-ai-with-happy
& "C:\Users\benso\AppData\Local\Python\bin\python.exe" scripts\produce_track1.py --episode part1 --mode master --voice en-US-Chirp3-HD-Puck
```

### Option B — Two-Host Alternating Master (`Puck` + `Aoede`)
```powershell
cd C:\Users\benso\source\repos\learn-ai-with-happy
& "C:\Users\benso\AppData\Local\Python\bin\python.exe" scripts\produce_track1.py --episode part1 --mode master --two-host
```

### Post-Master QA Commands (Run Before Upload)
```powershell
# 1. Re-extract exact Master timestamps & QA notes
& "C:\Users\benso\AppData\Local\Python\bin\python.exe" C:\Users\benso\knowledge\scripts\aistudio_cli.py chapters --file C:\Users\benso\source\repos\learn-ai-with-happy\applied-ai-engineering\my-killer-ai-setup\output\track1_google_ai_ecosystem_master_16x9.mp4

# 2. Launch Studio Viewer to visually scrub 16:9 Master, 3 Shorts & Thumbnail
& "C:\Users\benso\AppData\Local\Python\bin\python.exe" scripts\studio_viewer.py
```

---

## 4. Ready-to-Copy YouTube Metadata

### 4.1 Title (`78` chars)
```text
You're Only Using 10% of Google AI (Master Google AI Pro — Part 1, Zero Code!)
```

### 4.2 Description (Includes All 7 Official Doc URLs + Chapters)
```text
Most people treat Gemini like a slightly smarter Google Search—leaving 90% of Google AI untouched.

In Part 1 of our 2-Part Master Google AI Pro mini-series (ZERO code required), we walk step-by-step through all 4 everyday pillars:
1. Gemini Web Hub (3-Part Prompt Formula, Deep Research, Canvas, Connected Apps, Gems, Daily Brief, and 10 Scheduled Actions)
2. Gemini Notebook (formerly NotebookLM — source-grounded Mind Maps, Audio & Video Overviews, Connected Apps, and the Meta Reference Notebook trick)
3. Google AI Studio (heavy video/audio/PDF workbench, System Instructions & free starter API key preview)
4. Gemini Live (real-time voice mock interviews, walking brainstorms, and live camera/screen help)

Note: Google AI Pro ($19.99/mo) also unlocks Google Antigravity with both Gemini and Claude Sonnet/Opus 5.5 inside Antigravity (not standalone Claude Code CLI)—which we wire into the terminal in Part 2!

--- ALL 7 OFFICIAL DOCS (Drop into your 'AI Pro Ecosystem Reference' Gemini Notebook) ---
1. Gemini Apps Help Center: https://support.google.com/gemini
2. Gemini Daily Brief: https://support.google.com/gemini/answer/17077455
3. Gemini Scheduled Actions: https://support.google.com/gemini/answer/16316416 (Manage at https://gemini.google.com/scheduled)
4. Gemini Notebook Help Center: https://support.google.com/gemininotebook/
5. Google Antigravity Skills Lab: https://www.skills.google/focuses/163036
6. Community nlm CLI & MCP Bridge (37+ tools): https://github.com/jacob-bd/gemini-notebook-mcp-cli
7. Google AI Studio & Gemini Developer Docs: https://ai.google.dev/gemini-api/docs

Starter Repo & Scripts (Learn AI with Happy): https://github.com/bsookying/learn-ai-with-happy

--- CHAPTERS (Verify against final Master render) ---
00:00 You're Only Using 10% of Google AI
00:59 Pillar 1: Gemini Web App Core Hub & 3-Part Prompt Formula
01:35 Deep Research & Side-by-Side Canvas
02:17 Connected Apps & Reusable Gems (Rule of Three)
02:56 Gemini Daily Brief (Executive Morning Briefing)
03:18 10 Recurring Scheduled Actions on Autopilot
03:58 Google AI Pro Bonus ($19.99/mo + Antigravity)
04:14 Pillar 2: Gemini Notebook (Mind Maps & Audio Overviews)
05:34 The Meta 'AI Pro Ecosystem Reference' Notebook Trick
05:59 Pillar 3: Google AI Studio (Massive Videos & PDFs)
06:57 Pillar 4: Gemini Live (Voice, Camera & Screen Help)
07:54 4-Day Action Challenge (5 Minutes a Day)
08:58 Next Up: Part 2 — Antigravity 2.0 + nlm MCP Bridge

Grab a drink, and let's level up!
```

### 4.3 Tags (`216` chars comma-joined `< 500` YouTube limit)
```text
Google AI Pro,Gemini,Gemini Notebook,NotebookLM,Gemini Daily Brief,Gemini Scheduled Actions,Google AI Studio,Gemini Live,Deep Research,Gemini Canvas,Google Antigravity,Learn AI with Happy,AI productivity,zero code AI
```

### 4.4 Pinned Comment
```text
Try the 4-Day Challenge starting today! Drop all 7 official doc URLs from the description into one Gemini Notebook called 'AI Pro Ecosystem Reference' and click Mind Map—it becomes your instant zero-hallucination AI tech support. Which of the 4 pillars are you turning on first? Drop it below! (And click Part 2 on screen when you're ready to wire this into Antigravity 2.0 + the terminal.)
```

### 4.5 End-Screen Bridge (`08:58 – 09:20`)
- **Primary End-Screen Video Card:** *Part 2: Wire Google AI Pro Into Your Terminal (Antigravity 2.0 + nlm MCP Bridge)*
- **Secondary End-Screen Card:** *My Killer Setup for Content Creation (`ep02_script_full.md`)*

### 4.6 Vertical Shorts Descriptions (`9:16`)
- **`short_01_10_percent`:**
  `Stop using Gemini like a search box. Turn on Daily Brief, 10 Scheduled Actions, Gemini Notebook Mind Maps, AI Studio video QA, and Gemini Live—zero code required. Watch the full Part 1 guide on @learnaiwithhappy! #GoogleAI #Gemini #GeminiNotebook #AIStudio #LearnAIwithHappy`
- **`short_02_10_schedules`:**
  `Google AI Pro lets you run up to 10 recurring Scheduled Actions at gemini.google.com/scheduled. Set up an automated AI Job Scout and 2-min Morning Learning Quiz once! Full Part 1 guide on @learnaiwithhappy. #Gemini #ScheduledActions #AIProductivity #LearnAIwithHappy`
- **`short_03_reference_notebook`:**
  `Meta AI Pro tip: drop all 7 official Google Help Center URLs into 1 Gemini Notebook ('AI Pro Ecosystem Reference') and click Mind Map for instant zero-hallucination troubleshooting. Full Part 1 guide on @learnaiwithhappy! #GeminiNotebook #NotebookLM #GoogleAI #LearnAIwithHappy`

---

## 5. YouTube CLI Upload Commands (`--privacy unlisted` Only)

> **Important Notes:**
> - **Do NOT upload publicly without explicit user approval.** Keep `--privacy unlisted` until Ben reviews the rendered video in YouTube Studio.
> - **Custom Thumbnail Requirement:** Uploading `--thumbnail` requires phone-verified **Intermediate features** enabled on `@learnaiwithhappy` in YouTube Studio (otherwise `youtube_cli.py` catches the API error and prints `Thumbnail skipped`).

### Upload Main 16:9 Master (`--privacy unlisted`)
```powershell
$desc = (Get-Content -Raw -Encoding UTF8 C:\Users\benso\source\repos\learn-ai-with-happy\applied-ai-engineering\my-killer-ai-setup\episode_track1.json | ConvertFrom-Json).metadata.description
$tags = ((Get-Content -Raw -Encoding UTF8 C:\Users\benso\source\repos\learn-ai-with-happy\applied-ai-engineering\my-killer-ai-setup\episode_track1.json | ConvertFrom-Json).metadata.tags) -join ","

& "C:\Users\benso\AppData\Local\Python\bin\python.exe" C:\Users\benso\knowledge\scripts\youtube_cli.py upload `
  --file C:\Users\benso\source\repos\learn-ai-with-happy\applied-ai-engineering\my-killer-ai-setup\output\track1_google_ai_ecosystem_master_16x9.mp4 `
  --title "You're Only Using 10% of Google AI (Master Google AI Pro — Part 1, Zero Code!)" `
  --description $desc `
  --tags $tags `
  --category 27 `
  --privacy unlisted `
  --thumbnail C:\Users\benso\source\repos\learn-ai-with-happy\applied-ai-engineering\my-killer-ai-setup\output\thumbnail_1280x720.png
```
*(Note: `output/thumbnail_1280x720.png` is already regenerated with `Gemini Web` + `Gemini Notebook` cards.)*

### Upload the 3 Master Vertical Shorts (`--privacy unlisted`)
```powershell
$meta = (Get-Content -Raw -Encoding UTF8 C:\Users\benso\source\repos\learn-ai-with-happy\applied-ai-engineering\my-killer-ai-setup\episode_track1.json | ConvertFrom-Json).metadata

& "C:\Users\benso\AppData\Local\Python\bin\python.exe" C:\Users\benso\knowledge\scripts\youtube_cli.py upload `
  --file C:\Users\benso\source\repos\learn-ai-with-happy\applied-ai-engineering\my-killer-ai-setup\output\short_01_10_percent_master_9x16.mp4 `
  --title "You're Only Using 10% of Google AI #Shorts" `
  --description $meta.shorts_descriptions.short_01_10_percent `
  --tags "Google AI Pro,Gemini,Gemini Notebook,AI Studio,Gemini Live,Shorts" `
  --category 27 --privacy unlisted

& "C:\Users\benso\AppData\Local\Python\bin\python.exe" C:\Users\benso\knowledge\scripts\youtube_cli.py upload `
  --file C:\Users\benso\source\repos\learn-ai-with-happy\applied-ai-engineering\my-killer-ai-setup\output\short_02_10_schedules_master_9x16.mp4 `
  --title "10 AI Prompts Running on Autopilot (Gemini Scheduled Actions) #Shorts" `
  --description $meta.shorts_descriptions.short_02_10_schedules `
  --tags "Gemini,Gemini Scheduled Actions,Google AI Pro,AI Productivity,Shorts" `
  --category 27 --privacy unlisted

& "C:\Users\benso\AppData\Local\Python\bin\python.exe" C:\Users\benso\knowledge\scripts\youtube_cli.py upload `
  --file C:\Users\benso\source\repos\learn-ai-with-happy\applied-ai-engineering\my-killer-ai-setup\output\short_03_reference_notebook_master_9x16.mp4 `
  --title "The Meta Gemini Notebook Reference Trick #Shorts" `
  --description $meta.shorts_descriptions.short_03_reference_notebook `
  --tags "Gemini Notebook,NotebookLM,Google AI Pro,Zero Hallucination,Shorts" `
  --category 27 --privacy unlisted
```
