---
okf_version: "0.2"
type: Playbook
title: "Lean 6-Step Video Production Methodology (Gemini Notebook → OBS → DaVinci Resolve → YouTube)"
description: "End-to-end $0 cross-platform (Windows & macOS) creator workflow combining Gemini Notebook (formerly NotebookLM) grounded research, AI-driven OBS Studio WebSocket v5 capture, 1-click FCPXML/OTIO timeline assembly in DaVinci Resolve Free, and monetization-ready YouTube packaging."
tags: [youtube-os, workflow, gemini-notebook, nlm, obs-websocket, davinci-resolve, human-first, monetization]
status: active
timestamp: 2026-12-05T20:14:00-08:00
---

# Lean 6-Step Video Production Methodology

A repeatable, **`$0` cross-platform (Windows & macOS)** workflow built to turn a raw episode idea into a high-retention, monetization-safe YouTube video in **~2 hours**—without fighting brittle frame-by-frame JSON compositors or risking YPP demonetization with pure AI-slop pipelines.

```mermaid
flowchart LR
    IDEA["1. Raw Idea &<br/>Gemini Notebook (nlm)"] --> PKG["2. Title + 3 Thumbs<br/>+ 6-Beat Sheet"]
    PKG --> OBS["3. Beat Recording<br/>(OBS WebSocket v5)"]
    OBS --> OTIO["4. Auto Timeline<br/>(FCPXML / .otio)"]
    OTIO --> DVR["5. Visual Polish<br/>(DaVinci Resolve Free)"]
    DVR --> PUB["6. AI Studio QA &<br/>YouTube Publish"]
```

---

## Single Ideas Inbox
Capture every new episode idea in **one place** so concepts never scatter:
* Add ideas to [`channel_positioning_and_backlog.md`](./channel_positioning_and_backlog.md) (or your private workspace backlog), **or** drop raw links, repos, and PDFs directly into a **Gemini Notebook *(formerly NotebookLM)*** so your AI agent can query them via `nlm`.

---

## The 6-Step Flow (Idea → Published Video)

### Step 1: Capture & Ground in Gemini Notebook *(10 min — Human + AI via `nlm`)*
* Drop the raw topic plus official documentation, GitHub repos, or lab guides into an episode **Gemini Notebook**.
* **AI Agent:** Queries the notebook headlessly via `nlm` (`notebook_query`) to extract verified facts, exact commands, and real gotchas (zero hallucinated specs, minimal context-window token spend).
* **Optional Brainstorm Boosters:**
  * Generate a **Mind Map** to serve as the visual blueprint for 2–3 clean explainer diagrams.
  * Generate a 5-minute **Audio Overview** to hear what angle and curiosity hook sound most compelling before writing a single line.

### Step 2: Lock Package & 6-Beat Sheet *(10 min — AI + Human)*
Package the video **before** hitting record so every upload competes on CTR and watch time:
* **1 Standalone Title (`<= 60` chars):** Follow `[Concrete Outcome or Threat] + [Specific Tool / Constraint]`. Strip `"Part 1"` / `"EP01"` labels from public titles (keep numbering in playlists/descriptions only).
* **3 Distinct Thumbnail Concepts:** Designed upfront for YouTube Studio’s built-in **Test & Compare** A/B test (`2–4` words max, distinct visual hooks).
* **6-Beat Outline (`8:30–12:00` mid-roll sweet spot):**
  * **Beat 1 (`0:00–0:30` Hook — Verbatim):** `0:00–0:05` live visual payoff/problem (no *"welcome back"*), `0:05–0:15` confirm the click, `0:15–0:30` open a curiosity loop.
  * **Beats 2–5 (Body — Conversational Bullets):** Short bullet prompts so your real voice sounds natural rather than read off a wall of text.
  * **Beat 6 (`10s` Outro — "No-Goodbye" Bridge):** Never say *"thanks for watching"*; transition directly into a 10-second verbal handoff pointing at the End Screen video.
* **Visual Plates & Animated Explainers (Signature Channel Style):** Use the channel’s **Dark-Mode Excalidraw (`#0C0E12` True Matte Obsidian + `Rough.js` hand-drawn illustrations/diagrams) spliced with live dark-mode GitHub & terminal demos**—creative, memorable visual metaphors (e.g., dizzy `MEMORY: 0%` robot, overflowing token bucket, self-sketching arrows) rendered via Playwright + FFmpeg, paired with **per-scene audio synthesis** so every visual matches the exact spoken sentence (zero off-beat percentage splits). Include a persistent `LOCAL 127.0.0.1 SANDBOX ONLY` badge on any cybersecurity demo.

### Step 3: Record Beat-by-Beat *(25 min — You Talk, AI Drives OBS)*
* **OBS Studio (`WebSocket v5` on `localhost:4455`):**
  * Audio routing: **Mic on Track 1**, **Desktop Audio on Track 2** (so voice cleanup never touches system sound).
  * **4 Reusable Scenes:** `01_Webcam_Intro`, `02_Browser_Demo`, `03_Terminal_Demo`, `04_Diagram_Plate`.
* **Recording Loop (60–90 seconds per beat):**
  * The AI agent verifies mic status, switches to the target scene, swaps any live HTML overlay/plate, and hits **Start Recording** (and can trigger live terminal/Playwright demos hands-free).
  * You speak naturally over the screen. If you stumble, pause 2 seconds and re-say the sentence—no need to restart the video.
  * The agent hits **Stop Recording**, auto-names clips (`01_hook.mp4` … `06_outro.mp4`), and logs timestamps for YouTube chapters.
* **Optional Voice-First Variant (TechSmith Audiate):** If you prefer voice-first recording, record and strip filler words/silences in **Audiate**, export `.wav` + `.srt`, and capture OBS demo clips to match *(avoid editing audio-only after recording live video+audio together, which breaks A/V sync)*.

### Step 4: Auto-Build Timeline *(1 min — AI)*
* Generate a standard **FCPXML** or **OpenTimelineIO (`.otio`)** timeline file that arranges all OBS beat clips, diagram plates, and chapter markers in exact sequence.
* Works in **DaVinci Resolve Free (`$0`)** with zero paid license required.

### Step 5: Fast Visual Polish in DaVinci Resolve Free *(25–35 min — Human)*
* Open **DaVinci Resolve Free** (identical on Windows & macOS) → **File → Import → Timeline**.
* Snip out 2-second flubs/dead air, add quick **punch-in zooms every 10–20 seconds** where viewers should look, normalize audio to **`-14 LUFS`**, and export `final.mp4`.
* *(Optional future upgrade: **DaVinci Resolve Studio** `$295` one-time direct Blackmagic Activation Key covers 2 machines Win+Mac and unlocks external `DaVinciResolveScript` Python automation, AI Voice Isolation, and Text-Based Video Editing. Avoid the Mac App Store edition, which is Mac-only and sandboxes external scripting.)*

### Step 6: QA, Chapters & Monetization-Ready Publish *(5 min AI, 2 min Human)*
* **AI Agent:**
  * Runs multimodal chapter extraction (`aistudio_cli.py chapters`) on `final.mp4`.
  * Generates SEO description, verified timestamps, tags, and **1 primary pinned-comment CTA** (free GitHub lab + free Lab Starter Kit email opt-in per [`monetization_system.md`](./monetization_system.md)).
  * Uploads as **`unlisted`** via [`scripts/youtube_cli.py`](../../scripts/youtube_cli.py).
* **Human Launch Check (YouTube Studio):**
  * Upload all **3 Test & Compare thumbnails**, wire the **End Screen** to match Beat 6, confirm spoken + written local-sandbox disclaimers on security demos, flip **Unlisted → Public**, and post the pinned comment.

---

## Visual Craft: Making Interesting Excalidraw Explainers
Reusable rules for our Dark-Mode Excalidraw + AGY pipeline so every video feels hand-crafted and engaging instead of flat slides:
1. **Draw Real Objects, Never Plain Text Boxes:** Replace generic rectangles with recognizable hand-drawn `Rough.js` sketches—desktop monitors + PC towers, open MacBooks, spiral calendars, stopwatches, tabbed IDE windows, puffy GitHub clouds, stacked folders, overflowing buckets, and dizzy robots.
2. **Dark-Mode Matte Obsidian (`#0C0E12`) + Pure White (`#FFFFFF`) Titles:** Soft dark dot-grid canvas prevents eye strain; reserve saturated accents (`#38BDF8` cyan, `#4ADE80` green, `#FBBF24` amber, `#F87171` coral) strictly for focal points and flow arrows.
3. **Word-Ratio Exact Sync (Never Guess Percentages):** Calculate every animation trigger directly from the spoken word position in that scene's script (e.g., `word_index / total_words`), and animate each block in the exact order the narrator names it.
4. **Progressive Focus & Dimming:** When moving to the second half of a multi-part scene, dim the finished top section to `~35%` opacity so the viewer's eye snaps straight to the new sketch, then restore both halves at the end for the complete mental picture.
5. **Calm Live-Demo Splices:** When showing real GitHub pages or terminals, pre-zoom to crisp `1920×1080` captures with calm `0.7s` crossfades (never bouncy rapid-fire cuts) and explain unfamiliar files in plain English (e.g., what `docs/index.md` does for every project).
6. **TTS Pronunciation Polish (Drafts):** Use phonetic spelling in TTS inputs (e.g., `"Yammel"` for `YAML`) while keeping the real spelling on screen, and avoid em-dashes before acronyms like `"AI"` to prevent unnatural pauses.

---

## Built-In Monetization & YPP Guardrails
1. **Human-First Authorship:** Primary narration uses your real voice (+ optional 10–15s webcam intro/outro), keeping YPP "inauthentic / repetitious content" risk low (`18/100` vs. `62/100` for pure TTS templates; see [`channel_risk_audit_pilot.md`](./channel_risk_audit_pilot.md)).
2. **Mid-Roll & Binge Architecture:** `8:30–12:00` runtime unlocks manual mid-roll ads post-YPP; the "No-Goodbye" End Screen bridge boosts session watch time; stitching 4–5 standalone videos into a `45–60 min` Supercut accelerates the 4,000 watch-hour gate.
3. **Day-1 Revenue Rail:** Every video pairs its free GitHub lab with a single pinned-comment email opt-in (*Free Lab Starter Kit*) so audience building starts on Video #1 rather than waiting for 1,000 subscribers.
