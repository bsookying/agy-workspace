---
okf_version: "0.2"
type: Playbook
title: "Applied AI Engineering — AI-Assisted Production & Repurposing Workflow"
description: End-to-end two-pass YouTube production SOP for applied-ai-engineering using Studio Chrome CDP capture, HTML/CSS visual plates, produce_track1.py, visual_engine.py (Pillow AFFINE zoom), studio_viewer.py, -14 LUFS mastering, youtube_cli.py, Shorts repurposing, and pre-publish QC.
tags: [youtube, production, workflow, playbook, produce-track1, visual-engine, chirp3-hd, edge-tts, ffmpeg, shorts, youtube-cli, qc]
timestamp: 2026-12-01T04:25:00-08:00
status: active
---

# Applied AI Engineering — Production & Repurposing Playbook

This playbook is the repeatable assembly line for every episode in `applied-ai-engineering/`, grounded strictly in this repository's verified studio scripts, HTML/CSS visual plates, Studio Chrome CDP capture pipeline, and Channel OS QC standards.

---

## 1. Stage-by-Stage Production Pipeline

```mermaid
flowchart LR
  S1["1. Select Rank\nseries_strategy.md"] --> S2["2. Author Pack & Shorts\nepisodes/epXX_pack.md\n+ epXX_shorts.md"]
  S2 --> S3["3. Visual Plates & CDP Capture\nrender_plates.py +\ncapture_builder_setup.py"]
  S3 --> S4["4. Two-Pass Render\nproduce_track1.py +\nvisual_engine.py (Pillow AFFINE)"]
  S4 --> S5["5. Studio Viewer QA\nstudio_viewer.py :8767\n+ -14 LUFS Check"]
  S5 --> S6["6. 3 A/B Thumbnails\n--thumb-only (1280x720)"]
  S6 --> S7["7. Unlisted Upload\nyoutube_cli.py\n+ Pre-Publish QC"]
  S7 --> S8["8. Repurpose & Review\n3x 9:16 Shorts +\n48h/72h CTR Audit"]
```

---

## 2. Exact Commands & Templates by Stage

### Stage 1 — Rank Selection & Technical Grounding
1. Pick the next unfilmed rank from [`./series_strategy.md`](./series_strategy.md).
2. Read the exact repo files before drafting a single line of narration so zero paths or commands are guessed:
   - **EP01 ("Claude Secret Codes" Debunked):** `applied-ai-engineering/labs/01-plan-before-code/README.md`, `applied-ai-engineering/my-killer-ai-setup/skills/adk-agent-bootstrap/SKILL.md`, `applied-ai-engineering/google-adk-starter/my_agent/{agent.py,tools.py}`, `applied-ai-engineering/architecture/README.md`, `docs/design_and_dev_process.md`, `.github/workflows/lab-gate.yml`, plus companion `CLAUDE.md` / `.claude/commands/` references.
   - **Builder Setup & Ecosystem Episodes:** `applied-ai-engineering/my-killer-ai-setup/{builder_setup_google_ai_pro_adk.md,track1_up_your_ai_game_google_ecosystem.md,track1_part2_terminal_mcp_bridge.md,episode_*.json}`.

### Stage 2 — Episode Pack, Standalone Shorts & Teleprompter Export
1. Author `applied-ai-engineering/youtube/episodes/<ep_slug>_pack.md` (`type: EpisodePack`) and `<ep_slug>_shorts.md` (`type: Script`) following Step B of [`../../docs/youtube-os/prompt_runner_kit.md`](../../docs/youtube-os/prompt_runner_kit.md).
2. Enforce the **Mandatory 15-Second Plain-English Jargon Gate** before any technical term, file, code snippet, terminal command, or UI appears.
3. Optional: export clean `.docx` review scripts for offline reading or Google Drive review using:
   ```powershell
   python scripts/export_scripts_docx.py
   ```

### Stage 3 — HTML/CSS Visual Plates & Studio Chrome CDP Capture
1. **Render crisp `1920×1080` HTML/CSS plates** (no blurry screenshots of hand-drawn boxes):
   ```powershell
   # For Part 1 / Part 2 plates
   python applied-ai-engineering/my-killer-ai-setup/plates/render_plates.py

   # For Builder Setup / Workflow architecture plates
   python applied-ai-engineering/my-killer-ai-setup/plates_builder_setup/render_plates.py
   ```
2. **Capture live browser / Antigravity / `adk web` screens cleanly** using the repo's `.bat` shortcuts and CDP capture scripts (which apply CSS privacy-blur masking so personal emails, tokens, or bookmarks never leak):
   ```powershell
   # 1. Launch clean Studio Chrome profile on CDP port (Windows .bat shortcut)
   .\scripts\1_chrome.bat

   # 2. Capture Part 1/2 media OR Builder Setup live screens + adk web (:8000)
   .\scripts\2_capture.bat
   # or:
   .\scripts\4_capture_builder_setup.bat
   ```
   - **Mobile Legibility Rule:** Set browser/terminal zoom to `125%–150%` so `CLAUDE.md`, `docs/index.md`, `SKILL.md`, and terminal outputs remain crisp on a 6-inch phone screen.

### Stage 4 — Two-Pass Voiceover & Visual Engine Render (`Pillow AFFINE`, Never FFmpeg `zoompan`)
Follow the **"Draft Cheap, Polish High-Quality"** rule built into `scripts/produce_track1.py` and `scripts/visual_engine.py`:

> **CRITICAL RENDER RULE — ZERO FFmpeg `zoompan`:**
> Never use FFmpeg's `zoompan` filter for Ken Burns motion (it causes visible integer-pixel jitter on sharp UI text and code). All motion, pan, and spotlight zooms MUST use `scripts/visual_engine.py`'s sub-pixel floating-point **Pillow `AFFINE` supersampling** (`2560×1440` → `1920×1080` @ `30 fps`).

1. **Pass 1 — `$0` Draft Timing & Visual Pacing Check (`edge-tts`, ~30–45s):**
   ```powershell
   # Built-in presets: part1, part2, builder_setup — or pass any custom --spec <path>
   python scripts/produce_track1.py --episode builder_setup --mode draft
   # Custom episode spec:
   python scripts/produce_track1.py --spec path\to\episode_spec.json --mode draft
   ```
   - Verify total runtime hits **`8:30–11:30`** (clearing YouTube's `8:00` mid-roll threshold), opening hook lands cleanly inside `0:00–0:30`, and every visual beat changes at least every **`10–15` seconds**.
2. **Pass 2 — Broadcast Master (`Chirp 3: HD` / Live Mic + `-26.0 dB` Bed + `-14 LUFS`):**
   ```powershell
   # Single-host Chirp 3: HD master (e.g., en-US-Chirp3-HD-Puck) or --two-host (Puck + Aoede)
   python scripts/produce_track1.py --episode part1 --mode master --two-host
   ```
   - Audio defaults in `visual_engine.py:708` / `produce_track1.py`: synthesized `-26.0 dB` ambient bed + subtle beat transition SFX + `FFmpeg` EBU R128 loudness normalization (`loudnorm=I=-14:TP=-1.5:LRA=11`, `aac 192k`, `libx264 -pix_fmt yuv420p -movflags +faststart`).
   - If mastering an externally recorded live voiceover + screen recording, normalize with:
     ```powershell
     ffmpeg -y -i raw_master.mp4 `
       -c:v libx264 -pix_fmt yuv420p -movflags +faststart `
       -af "loudnorm=I=-14:TP=-1.5:LRA=11" -c:a aac -b:a 192k `
       final_16x9_master.mp4
     ```

### Stage 5 — Local Studio Viewer Scrubbing & `9:16` Shorts Safe-Zone Render
1. Preview the rendered `16:9` master, `9:16` Shorts, and `1280×720` thumbnail side-by-side in the local Studio Viewer (`http://127.0.0.1:8767`):
   ```powershell
   python scripts/studio_viewer.py
   # Open http://127.0.0.1:8767/?ep=part1 (or ?ep=part2 / ?ep=builder_setup)
   ```
2. Verify all `9:16` Shorts (`1080×1920`, `30 fps`, `-14 LUFS`) stay strictly inside `produce_track1.py`'s safe-zone box:
   - **Outer Card Box:** `x: 70..1010`, `y: 220..1680`
   - **Inner Text & Bullet Safe Zone:** `x: 140..940`, `y: 220..1600` (clears top `220px` YouTube Shorts header and bottom `320px` caption, handle, and **Related Video** pill).

### Stage 6 — Thumbnail Generation (3 A/B Variants)
- Regenerate thumbnail PNGs (`1280×720`, `< 2 MB`) cleanly without re-rendering video:
  ```powershell
  python scripts/produce_track1.py --episode part1 --thumb-only
  ```
- Produce all **3 distinct A/B concepts** from Section 1 of the Episode Pack (`<= 3` words text overlay, 1 clear focal artifact, high contrast, legible at `168×94` mobile feed size) for YouTube **Test & Compare**.

### Stage 7 — Unlisted Upload via `scripts/youtube_cli.py`
Never upload directly as `public`. Always stage as `unlisted` first so YouTube Chapters (`0:00`), End-Screen cards, Pinned Comment, and 3 A/B thumbnails are verified in YouTube Studio. OAuth credentials live strictly outside git at `~/.gemini/youtube_client_secret.json` and `~/.gemini/youtube_token.json`.

```powershell
# 1. Verify OAuth channel connection
python scripts/youtube_cli.py channel

# 2. Upload mastered 16:9 video as unlisted (Category 27 = Education)
# produce_track1.py writes {episode_id}_{mode}_16x9.mp4 and {episode_id}_thumbnail_1280x720.png
# (or spec["thumbnail"]["filename"] if overridden for A/B variants)
python scripts/youtube_cli.py upload `
  --file "applied-ai-engineering\my-killer-ai-setup\output\ep01_claude_secret_codes_debunked_master_16x9.mp4" `
  --title "Stop Chasing Claude Secret Codes (Use This 4-File Setup)" `
  --description "Clone the 4-file setup & 5-agent team starter..." `
  --privacy unlisted `
  --category 27 `
  --tags "claude code,claude md,ai agents,multi agent,applied ai engineering,learnaiwithhappy" `
  --thumbnail "applied-ai-engineering\my-killer-ai-setup\output\ep01_claude_secret_codes_debunked_thumbnail_1280x720.png"

# 3. Confirm unlisted upload URL & status
python scripts/youtube_cli.py list --limit 10
```

### Stage 8 — 24h / 48h / 72h Analytics Review
- Audit YouTube Studio at **24h**, **48h**, and **72h** against `docs/youtube-os/analytics_review_system.md`:
  - **48-Hour Rescue Rule (`CTR < 3.5%`–`4.5%`):** Swap immediately to Thumbnail/Title Variant B or C from the Episode Pack.
  - **`0:30` Retention (`< 65%`–`70%`):** Inspect the exact drop-off second and tighten the visual proof beat in the next episode.
  - **Average Percentage Viewed (`Target >= 45%`):** Check whether any slide held longer than `15s` without a visual change or open loop.

---

## 3. Multi-Platform Repurposing SOP (1 Flagship → 3 Shorts + Written Assets)

Every flagship `16:9` episode feeds **3 standalone vertical Shorts** plus **written distribution** from the exact same capture assets:

1. **3 Standalone Vertical `9:16` Shorts (`1080×1920`, `25–35s` each):**
   - Scripted in the companion `episodes/<ep_slug>_shorts.md` file with safe-zone `[VISUAL: ...]` cues (`x: 140..940`, `y: 220..1600`).
   - **Staggered Publishing Schedule:**
     - **Day +1:** **Short #1** (Myth-Buster / Hook) — attach the flagship longform episode via YouTube's **Related Video** link.
     - **Day +3:** **Short #2** (4-File Framework / Live Proof) — attach **Related Video** to the flagship.
     - **Day +5:** **Short #3** (5-Agent Team / Scale Proof) — attach **Related Video** to the flagship.
   - **Cross-Posting:** Export the clean, watermark-free `1080×1920` `.mp4` masters natively to **YouTube Shorts**, **TikTok**, and **Instagram Reels**.
2. **GitHub & LinkedIn / X Breakdown (Day 0):**
   - Publish a concise visual thread or 5-slide carousel reusing the HTML/CSS visual plates (`plates_builder_setup/` / `plates/`) summarizing: *"Why Secret Prompts Fail → The 4-File Setup → The 5-Agent Team → Link to the GitHub Repo & Episode."*

---

## 4. Pre-Publish Quality-Control (QC) Checklist

Run every check before flipping an `unlisted` video or Short to `public`:

- [ ] **0:00–0:30 Hook Check:** First `5s` confirm the title/thumbnail promise immediately; live proof appears before `0:20`; zero intro logo jingle, zero generic filler greetings, zero subscribe ask inside the first 60 seconds.
- [ ] **Mandatory 15-Second Plain-English Jargon Gate:** Every acronym or technical term (`CLAUDE.md`, `AGENTS.md`, `OKF`, `YAML`, `Skills`, `Agents`, `Subagent`, `Context Window`, `MCP`, `API`, `.env`, `CLI`, `JSON`, `CI`) is defined in **one plain-English sentence** *before* showing code, files, commands, or UI.
- [ ] **10–15s Visual Cadence:** No static frame lasts longer than `15` seconds without a zoom, plate transition, file highlight, or UI change.
- [ ] **Pillow `AFFINE` Motion (Zero FFmpeg `zoompan`):** All pan/zoom moves rendered via `scripts/visual_engine.py` (`AFFINE`) or Playwright HTML/CSS capture.
- [ ] **Audio Mastering:** Final `16:9` and `9:16` exports measure **`-14 LUFS`** (`-1.0` to `-1.5 dBTP`), ambient bed ducked at **`-26.0 dB`**, zero clipping or robotic TTS runs.
- [ ] **Mobile Legibility & Safe-Zone Check:** `16:9` code/files readable at `168×94` / 6-inch phone; `9:16` Shorts text stays inside `x: 140..940`, `y: 220..1600`.
- [ ] **OPSEC & Secret Scrub:** Zero real API keys, `.env` values, `~/.gemini/` tokens, personal emails, or private browser tabs visible in any frame.
- [ ] **Brand & Product-Truth Check:** Zero ungrounded lifetime-free lock-in claims; verified product names (**Gemini Notebook *(formerly NotebookLM)***, **Gemini Skills *(formerly Gems)***, **Google AI Studio**, **Google Antigravity**, **Google ADK**); every shown file path and command verified in repo.
- [ ] **Chapters, Pinned Comment & End-Screen:** Chapters start at `0:00`; Pinned Comment ready to post within 5 minutes; final 15–20s verbally and visually bridge to the exact next ranked episode in `series_strategy.md`; all 3 A/B thumbnails uploaded to **Test & Compare**.
