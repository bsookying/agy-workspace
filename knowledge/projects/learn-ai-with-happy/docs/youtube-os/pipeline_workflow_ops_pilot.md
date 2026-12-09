---
type: Playbook
title: "Episode Production Pipeline Workflow Ops Pilot (Phase 5)"
description: "Complete 6-stage, 24-prompt workflow-ops execution pilot hardening the @LearnAIwithHappy Script -> Capture -> Render -> Upload pipeline across friction audits, SOPs, human-VO workarounds, automation contracts, HITL gates, and SLA metrics."
tags: [youtube-os, workflow-ops, pipeline, pilot, sop, hitl, ffmpeg, metrics]
status: active
timestamp: 2026-12-01T06:50:00-08:00
---

# Episode Production Pipeline Workflow Ops Pilot (`Script -> Capture -> Render -> Upload`)

This pilot applies every prompt (`P1`–`P24`) of the global 6-stage playbook `` `C:\Users\benso\knowledge\playbooks\workflow_ops_24_prompts.md` `` to the **Learn AI with Happy** YouTube episode production pipeline. Every citation, command, flag, and line reference is grounded directly in the current repository scripts, series checklists, and [Channel OS](./index.md) policies—with **zero modifications** to pipeline Python scripts.

## Operational Outputs & Stage Map

| Operational Output | Where Delivered Below | Prompts Executed | Core Deliverable |
| :--- | :--- | :--- | :--- |
| **#1: Friction & Delay Audit** | **Stage 2: Spot the Friction** | `P5`–`P8` | Ranked bottlenecks, silent/false-green failure register, rework loops, and Hybrid policy / portability drift |
| **#2: Hardened SOP, Pre-Flight Checklists & Agent-to-Human Handoffs** | **Stage 3: Document the System** | `P9`–`P12` | Copy-paste SOP + zero-code Option A/B FFmpeg Human-VO & `9:16` Shorts workarounds, binary Go/No-Go gates, handoff packet, `IF -> THEN` triage |
| **#3: Failure Fallbacks & Non-Intrusive Automation Roadmap** | **Stage 4 & Stage 5** | `P13`–`P18` | Human/Script/AI split, `[BACKLOG / UNIMPLEMENTED]` prioritized upgrades + interface contracts + cutover plan, failure fallback matrix, 10-case edge matrix |
| **#4: Human-Review Gates** | **Stage 5: Test & Protect** | `P19`–`P20` | 5 mandatory HITL gates (Packaging, First-6-Min/15s Jargon, CDP Privacy Blur, Studio Viewer/Audio QC, Unlisted Studio QC) + 5-min rollback |
| **#5: Turnaround & Rework Metrics** | **Stage 6: Measure & Maintain** | `P21`–`P24` | 6-metric SLA scorecard (baseline vs. target per stage), 3-min post-run retro logger, monthly drift audit, review & pruning cadence |

---

## Stage 1: Map the Work (Prompts 1–4)

### P1: End-to-End Workflow Inventory & Trigger Map

* **Trigger Event:** An episode rank is selected from [Channel Positioning & Backlog](./channel_positioning_and_backlog.md) or a series strategy doc, and a target spec (`episode_*.json` or `epXX_*_pack.md`) enters production.
* **Done Criteria:** The `16:9` flagship master (voiced by Ben per Hybrid human-first policy), `1280x720` thumbnail, and up to `3` live-screen `9:16` Shorts pass **all 5 Human-Review Gates**, upload cleanly via [youtube_cli.py](../../scripts/youtube_cli.py) as `unlisted`, pass YouTube Studio QC (chapters, thumbnail, disclaimer, manual End Screen), transition to `public` with a pinned comment within 5 minutes, and log a post-run retrospective.
* **Scope Boundary:**
  * **IN Scope:** `Script` (packaging, narration pack, `episode_*.json`, `.docx` export) -> `Capture` (HTML plates, Chrome CDP `:9222`, `adk web :8000`, `capture_ui_walkthrough.py`, `broll_explainer`) -> `Render` (`produce_track1.py`, `visual_engine.py`, FFmpeg Human-VO mastering, `studio_viewer.py` `:8767`, `aistudio_cli.py chapters`, thumbnails, `9:16` Shorts) -> `Upload` (`youtube_cli.py`, YouTube Studio staging, pinned comment, 24h–72h analytics).
  * **OUT of Scope:** Modifying pipeline `.py`/`.bat` files (locked during Phase 5), live OAuth mutations during read-only audits, and automated scraping.

| Step # | Phase | Action | Actor | Tool or Exact Command | Input Artifact | Output Artifact | Exit Check |
| :---: | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | **Script** | Lock Title/Thumb A/B pairs & hook gates | Human + AI | [prompt_runner_kit.md](./prompt_runner_kit.md) (`§2.1`), [outlier_flop_study.md](./outlier_flop_study.md) | Topic rank + lab README | `epXX_*_pack.md` + `epXX_*_shorts.md` | 3 titles `<=60` chars; `15–20s` hook & `1:00/3:00/6:00` payoffs set |
| **2** | **Script** | Author/update episode JSON spec & optional `.docx` | AI + Script | [export_scripts_docx.py](../../scripts/export_scripts_docx.py) (`--check`) | Pack markdown + media paths | `episode_*.json`; `G:\My Drive\Learn AI with Happy\Google_AI_Pro_2Part_Scripts.docx` | Valid JSON `beats[]`/`shots[]`; zero `[TBD]` in narration |
| **3** | **Capture** | Render static HTML/CSS plates & B-roll explainer clips | Script | `python -m scripts.broll_explainer` ([renderer.py](../../scripts/broll_explainer/renderer.py)) or series `render_plates.py` | [scenes.py](../../scripts/broll_explainer/scenes.py) / plate templates | `1920x1080` plates + `broll_explainer/*.png/.mp4` | `DomPreflightError` count = `0`; all expected `media/*.png` exist |
| **4** | **Capture** | Boot Chrome CDP `:9222` & complete interactive logins | Human | [1_chrome.bat](../../scripts/1_chrome.bat) (`--launch-chrome`), `nlm login`, `adk web` (`:8000`) | `~/.gemini/chrome_studio_profile` | Logged-in Google AI Pro + demo Notebook + `:8000` UI | `http://127.0.0.1:9222/json/version` responds; `nlm login --check` passes |
| **5** | **Capture** | Capture live browser/lab UI PNGs & MP4 clips | Script + Human QC | [2_capture.bat](../../scripts/2_capture.bat) ([capture_part1_media.py](../../scripts/capture_part1_media.py)), [4_capture_builder_setup.bat](../../scripts/4_capture_builder_setup.bat) ([capture_builder_setup.py](../../scripts/capture_builder_setup.py)), [capture_ui_walkthrough.py](../../scripts/capture_ui_walkthrough.py) | Open CDP browser / lab container | `media/*.png`, `media/*.mp4`, `screenshots/*.png` | Visual QC confirms blur on PII/keys and zero sign-in/error screens |
| **6** | **Capture** | Calibrate `highlight` `[hx,hy,hw,hh]` & `focus` boxes | Human | Manual JSON edit in [episode_track1.json](../../applied-ai-engineering/my-killer-ai-setup/episode_track1.json) / [episode_builder_setup.json](../../applied-ai-engineering/my-killer-ai-setup/episode_builder_setup.json) | Captured `media/*.png` | Updated `shots[].highlight` & `shots[].focus` | Normalized coordinates `[0..1]` match target UI elements |
| **7** | **Render** | Generate `$0` timing draft & thumbnail PNG | Script | [3_render.bat](../../scripts/3_render.bat) / [5_render_builder_setup.bat](../../scripts/5_render_builder_setup.bat) / [produce_track1.py](../../scripts/produce_track1.py) `--mode draft` & `--thumb-only` | `episode_*.json` + `media/*` | `output/<id>_draft_16x9.mp4`, `work_dir/raw_draft.mp4`, `ambient_bed.wav`, `thumbnail_1280x720.png` | Zero `[PENDING CAPTURE]` frames; thumb `< 2 MB` |
| **8** | **Render** | Record Ben's Human VO & master `-14 LUFS` video + live `9:16` Shorts | Human + FFmpeg | Microphone DAW + `ffmpeg` (`visual_engine.py:682-715` params; Shorts crop `scale=1080:-2,pad=1080:1920`) | `raw_draft.mp4`, `human_vo.wav`, `ambient_bed.wav` | `<id>_human_master_16x9.mp4` + live-cropped `short_01..03_vertical.mp4` | Audio at `-14 LUFS` / `-1.5 dBTP`; human voice primary |
| **9** | **Render** | Preview & QC in Studio Viewer + generate chapters | Human + AI CLI | [studio_viewer.py](../../scripts/studio_viewer.py) (`http://127.0.0.1:8767`) + `` `C:\Users\benso\knowledge\scripts\aistudio_cli.py` `` `chapters --file <master.mp4>` | `<id>_draft_16x9.mp4` / `<id>_human_master_16x9.mp4` | Verified timeline + timestamped YouTube chapters | Beat sync verified; Gemini model/product names checked manually |
| **10** | **Upload** | Stage video as `unlisted`, verify in Studio, publish `public` | Script + Human | [youtube_cli.py](../../scripts/youtube_cli.py) (`channel`, `upload --privacy unlisted`, `list`), YouTube Studio UI | Final MP4 + Thumb + clean `metadata` | Live video ID, End Screen, Test & Compare thumbs, Pinned Comment | Zero `[INSERT ...]` strings; `monetization_system.md §5.3` signed |

* **Explicit `[UNVERIFIED]` / Uncovered Pipeline Gaps:**
  * `[UNVERIFIED — NO SCRIPTED PATH]`: `ep01_claude_secret_codes_debunked_pack.md` (`296` lines) to `episode_*.json` conversion is currently manual (no pack-to-JSON compiler exists).
  * `[UNVERIFIED — API ABSENT]`: YouTube Studio **End Screens**, **Test & Compare** 3-thumbnail upload, **Related Video** linking on Shorts, and **channel avatar/banner** updates are UI-only (`youtube_cli.py` cannot execute them).
  * `[UNVERIFIED — UNTESTED ON NON-WINDOWS]`: Exact `Pillow` text wrapping metrics on macOS/Linux (`load_font()` falls back to `ImageFont.load_default(size=size)` at `visual_engine.py:50-53`).

---

### P2: Actor, Ownership & Handoff Boundary Matrix

| Handoff ID | From Actor | To Actor | Artifact / Payload Passed | Exact Path or Format | Readiness Check (Before Handing Off) | Single Owner |
| :---: | :--- | :--- | :--- | :--- | :--- | :--- |
| **H1** | AI + Human | Script JSON | Locked Title/Thumb pack + narration | `applied-ai-engineering/youtube/episodes/epXX_*_pack.md` | Gate 1 (`<=60` ch) + Gate 2 (`15–20s` hook, `1/3/6m` payoffs) + 15s Jargon Gate passed | **Human (Ben)** |
| **H2** | Human (Browser) | Capture Script | Live Chrome CDP session + demo Notebook + `:8000` | `http://127.0.0.1:9222` (`~/.gemini/chrome_studio_profile`), `http://127.0.0.1:8000` | `curl`/`Invoke-WebRequest` `:9222/json/version` = `200`; demo Notebook open; `nlm login --check` OK | **Human (Ben)** |
| **H3** | Capture Script | Human QC / JSON | Raw UI PNGs & MP4 clips | `applied-ai-engineering/my-killer-ai-setup/media/*.png`, `*.mp4` | Every expected filename present & `> 0` bytes; privacy blur confirmed visually | **Human (Ben)** |
| **H4** | Human QC | Render Script | Calibrated `shots[]` spec | `episode_*.json` (`highlight`, `focus`, `shots[]`) | `0` unresolved `src` paths; `0` `[PENDING CAPTURE]` expected | **Human (Ben)** |
| **H5** | Render (`draft`) | Human VO DAW | Timing reference MP4 + ambient bed + SFX | `output/_work*/raw_draft.mp4`, `ambient_bed.wav`, `transition_sfx.wav` | Draft duration matches target (`8:30–11:30`); beats paced cleanly | **Script -> Ben** |
| **H6** | Human + FFmpeg | `aistudio_cli` / Viewer | Final mastered `16:9` MP4 + `9:16` Shorts | `output/<id>_human_master_16x9.mp4`, `short_01..03_vertical.mp4` | `-14 LUFS` / `-1.5 dBTP`; human voice primary; `1280x720` thumb `< 2 MB` | **Human (Ben)** |
| **H7** | `aistudio_cli` | Upload CLI / Studio | Chapters + verified description/tags | `stdout` -> `episode_*.json metadata` (no `[INSERT ...]`) | Zero `[INSERT ...]` placeholders; product names (`Claude Sonnet & Opus 5.5`, `Gemini Notebook`) verified | **Human (Ben)** |
| **H8** | Upload CLI | YouTube Studio (Public) | `unlisted` video ID | `https://youtu.be/<id>` (`youtube_cli.py upload`) | `HITL-5` Studio QC + `monetization_system.md §5.3` 6-item sign-off complete | **Human (Ben)** |

* **Ambiguous Boundaries & Minimum Viable Fixes:**
  1. **Split Media Ownership (`shots[]` vs `media_clip`):** `studio_viewer.py:395, 418-420` edits legacy `media_clip` while `episode_track1.json` and `episode_builder_setup.json` use `shots[]`. *MVF:* Treat `episode_*.json` as single source of truth for `shots[]`/`highlight`; use Studio Viewer strictly for text/narration inspection and media scrubbing.
  2. **Checklist Script Path Split:** `part1_master_checklist.md:226` calls `` `C:\Users\benso\knowledge\scripts\youtube_cli.py` `` while `production_workflow.md:124` calls repo-local `scripts/youtube_cli.py`. *MVF:* Standardize on repo-local [youtube_cli.py](../../scripts/youtube_cli.py) for uploads and `` `C:\Users\benso\knowledge\scripts\aistudio_cli.py` `` solely for external Gemini chapter generation.

---

### P3: Environment, Secrets & Dependency Surface Map

| Item | Category | Where Used (`File:Line` or Step) | OS / Path Assumption | Failure Mode if Missing/Expired | Safe Storage / Portability Rule |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Python 3.14 Binary** | Binary | `.bat` files (`:1-2`); `part2_master_checklist.md:119` | `C:\Users\benso\AppData\Local\Python\pythoncore-3.14-64\python.exe` (or `Python\bin\python.exe`). Bare `python` hits `WindowsApps\python.exe` store alias! | Launches MS Store or fails (`ModuleNotFoundError`) | Always invoke explicit `AppData\Local\Python\bin\python.exe` or `.bat` path |
| **`imageio_ffmpeg` / FFmpeg** | Package / Binary | `produce_track1.py:38`; `visual_engine.py:66-70`; `capture_*.py:145-158`; `broll_explainer/renderer.py` | Bundled via pip `imageio-ffmpeg` (fallback `shutil.which("ffmpeg")`) | `RuntimeError` in capture/render; `capture_ui_walkthrough.py:46` skips MP4/GIF | Verify `import imageio_ffmpeg; imageio_ffmpeg.get_ffmpeg_exe()` before Stage 3 |
| **Playwright + Chrome CDP** | Package / Binary | `capture_part1_media.py:40-42, 956, 975`; `capture_builder_setup.py:41-43, 1208, 1230`; `capture_ui_walkthrough.py:110`; `broll_explainer` | `C:\Program Files\Google\Chrome\Application\chrome.exe`, port `9222`, profile `C:\Users\benso\.gemini\chrome_studio_profile` | `TimeoutError` (20s) if Chrome holds profile lock without CDP; sign-in page captured if expired | Dedicated `~/.gemini/chrome_studio_profile` outside repo; launch via `1_chrome.bat` |
| **`adk web` Server** | External Tool | `capture_builder_setup.py:44, 986-993` | `http://127.0.0.1:8000` running in `my_agent` parent folder | `[WARN]` only -> captures browser error page (`return 0` false green) | Pre-check `http://127.0.0.1:8000` returns HTTP `200` before `4_capture_builder_setup.bat` |
| **Windows System Fonts** | OS Path | `produce_track1.py:87-98`; `visual_engine.py:41-53` | `C:\Windows\Fonts\segoeuib.ttf`, `segoeui.ttf`, `consolab.ttf`, `arialbd.ttf`, `arial.ttf` | Non-Windows OS falls back to `ImageFont.load_default(size)` (shifted card wrapping) | Render final cards on Windows or bundle cross-OS fonts in future Wave 2 |
| **YouTube OAuth Secret & Token** | Secret / Token | `youtube_cli.py:34-35, 38-51` | `~/.gemini/youtube_client_secret.json`, `~/.gemini/youtube_token.json` | Unhandled `RefreshError` after 7 days if Google Cloud OAuth app is in `Testing` mode; DNS fail inside sandbox | Keep outside git in `~/.gemini/`; run upload from unsandboxed host shell |
| **Google Cloud TTS OAuth Token** | Secret / Token | `` `tts_cli.py:28-30, 36-49` `` (`produce_track1.py:312-317`) | `~/.gemini/youtube_client_secret.json`, `~/.gemini/tts_token.json` (Project `25285982070`) | Browser OAuth prompt or `SystemExit` on `HTTPError`; unnecessary quota spend if `--mode master` misused | Keep in `~/.gemini/`; avoid `--mode master` for primary human-VO episodes |
| **AI Studio API Key** | Secret / Token | `` `aistudio_cli.py:21, 25-40` `` | `GEMINI_API_KEY` env or `~/.gemini/aistudio.env` | `SystemExit` (`Missing key`); hangs indefinitely if polling stalls (`:57-66`) | Store strictly in `~/.gemini/aistudio.env` (never in repo `.env`) |
| **`nlm` Notebook CLI Auth** | Secret / Token | `part2_master_checklist.md:100`; `docs/youtube_channel_setup.md:82` | Local browser cookie session (`nlm login`) | Live `nlm` terminal demo fails mid-clip | Human runs `nlm login` once; agents run `nlm login --check` only |
| **Google Drive (`G:\`) & `python-docx`** | OS Path / Package | `export_scripts_docx.py:21-31, 725-729` | `G:\My Drive\Learn AI with Happy\Google_AI_Pro_2Part_Scripts.docx` | `RuntimeError` if `G:\` unmounted or sandboxed | Confirm `Test-Path "G:\My Drive"` before `.docx` export; treat `.docx` as optional |

* **Security & Operational Safety Flags:**
  1. All OAuth credentials live safely outside the repo under `C:\Users\benso\.gemini\`. Never copy tokens into `scripts/`, `applied-ai-engineering/`, or `docs/`.
  2. `capture_part1_media.py:105-125` blurs emails, avatars, chat sidebar, and password fields, **but** lacks `AIza` regex scanning (`PRIVACY_SCAN_JS`) and personal Gems scanning (`PRIVACY_PERSONAL_GEMS_JS`) present in `capture_builder_setup.py:114-201`.
  3. `capture_ui_walkthrough.py` has **zero** `PRIVACY_MASK_CSS` injection—never run it against browser tabs holding personal emails or cloud keys.
* **Clean-Machine 5-Item Verification Commands (PowerShell, Read-Only):**
  ```powershell
  & "C:\Users\benso\AppData\Local\Python\bin\python.exe" -c "import PIL, playwright, imageio_ffmpeg, edge_tts, googleapiclient; print('deps OK:', imageio_ffmpeg.get_ffmpeg_exe())"
  Test-Path "$env:USERPROFILE\.gemini\youtube_client_secret.json"; Test-Path "$env:USERPROFILE\.gemini\youtube_token.json"; Test-Path "$env:USERPROFILE\.gemini\aistudio.env"
  & "C:\Users\benso\AppData\Local\Python\bin\python.exe" scripts\youtube_cli.py channel
  & "C:\Users\benso\AppData\Local\Python\bin\python.exe" -m scripts.broll_explainer --check-static
  Test-Path "C:\Windows\Fonts\segoeuib.ttf"
  ```

---

### P4: Time, Effort & Cost Baseline Snapshot

Ground-truth metrics verified from [episode_track1.json](../../applied-ai-engineering/my-killer-ai-setup/episode_track1.json), [episode_part2.json](../../applied-ai-engineering/my-killer-ai-setup/episode_part2.json), [episode_builder_setup.json](../../applied-ai-engineering/my-killer-ai-setup/episode_builder_setup.json), [part1_master_checklist.md](../../applied-ai-engineering/my-killer-ai-setup/part1_master_checklist.md), and [part2_master_checklist.md](../../applied-ai-engineering/my-killer-ai-setup/part2_master_checklist.md):

* **Measured Spec Baselines:**
  * **`part1` (`episode_track1.json`):** `25` beats, `58` shots, `23` `highlight` boxes, `3` Shorts, **`9,109` TTS chars** (`8,035` beats + `1,074` Shorts, `~0.91%` of 1M/mo Chirp 3: HD free tier). *Historical pre-refactor `28`-beat Pass 1 draft baseline (`part1_master_checklist.md:22-26, 118`):* `09:20.94` (`560.94s`), `17.67 MB`, `-14.7 LUFS` (`LRA: 2.6 LU`), `10,875` TTS chars (`~1.09%`).
  * **`part2` (`episode_part2.json`):** `28` beats, `0` `shots[]` (legacy card deck), `0` `highlight` boxes, `3` Shorts, `10:07.32` (`607.32s`), `19.07 MB`, `-14.8 LUFS`, `11,107` TTS chars (`~1.11%` of free tier).
  * **`builder_setup` (`episode_builder_setup.json`):** `38` beats, `43` shots, `0` `highlight` boxes (`12/43` live media captures still pending on disk).

| Stage / Step | Active Human Touch Time | Compute / Script Runtime | Idle Wait Time | Direct Cost ($ / API Quota) | Frequency |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Script:** Packaging Gate + Pack + JSON | `45–75 min` `[EST]` | `0` | `0` | `$0` (local + AI Pro) | 1x / episode |
| **Capture:** Chrome CDP login + Notebook + `adk web` + `capture_*.py` | `20–35 min` `[EST]` | `2–4 min` `[EST]` | `5–10 min` `[EST]` (auth/UI) | `$0` | 1x / episode |
| **Capture:** Manual `highlight` `[hx,hy,hw,hh]` JSON calibration | `20–40 min` `[EST]` | `0` | `0` | `$0` | 1x / multishot ep |
| **Render (Draft):** `produce_track1.py --mode draft` + `thumb` | `5 min` `[EST]` | `3–6 min` `[EST]` | `0` | `$0` (`edge-tts` free) | 1–2x / episode |
| **Render (Human VO + Shorts):** Mic recording + FFmpeg Option A/B + 3 live `9:16` crops | `35–60 min` `[EST]` | `1–2 min` `[EST]` | `0` | `$0` (saves `~1.1%` TTS tier) | 1x / episode |
| **Render QA & Chapters:** Studio Viewer `:8767` + `aistudio_cli.py chapters` | `15–20 min` `[EST]` | `1–2 min` `[EST]` | `1–2 min` (upload/poll) | `$0` (Gemini free tier) | 1x / episode |
| **Upload & Studio QC:** `youtube_cli.py upload` + End Screen + Pinned Comment | `15–25 min` `[EST]` | `1–3 min` `[EST]` | `2–5 min` (HD processing) | `$0` (YT Data API quota) | 1x / episode |

* **Summary Rollup:** **Total Active Human Touch Time:** `155–260 min` (`~2.6–4.3 hrs`) per flagship episode `[EST]`. **Total End-to-End Cycle Time:** `3.0–5.0 hrs` (when assets exist) or `multi-day` stall when waiting on CDP captures/calibration (e.g., `builder_setup`). **Direct Cost:** **`$0.00`**.
* **Top 3 Leverage Drivers:**
  1. **Human VO + Manual FFmpeg Mastering + Shorts Cropping (`35–60 min`):** Required because `produce_track1.py` lacks native `--voice-dir` / live `9:16` crop support.
  2. **Manual `highlight` Coordinate Calibration & Re-Renders (`20–40 min`):** Guessing `[hx, hy, hw, hh]` blind in JSON vs. live visual preview in `studio_viewer.py`.
  3. **Pre-Capture Environment Setup & Selector Drift Triage (`20–35 min`):** Starting `:9222`, logging into AI Pro, prepping a clean demo Notebook, starting `adk web :8000`, and visually inspecting silent `capture_*.py` outputs.

---

## Stage 2: Spot the Friction (Prompts 5–8) — Operational Output #1 (Friction & Delay Audit)

### P5: Bottleneck, Wait-Time & Context-Switch Audit

| Rank | Step / Handoff | Friction Type | Verified Evidence (`File:Line` or Observation) | Estimated Delay Added |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **Human VO -> Video Muxing (`Render`)** | Tool Limit / Manual Workaround | `produce_track1.py:418-421, 465-469` unconditionally overwrites `{beat_id}_{mode}.mp3` via `synth_voice()`; zero `.wav` or `--skip-tts` support (`visual_engine.py:610` locks beat duration to TTS MP3). | `+30–45 min` / run |
| **2** | **`highlight` Box Calibration (`Capture -> Render`)** | Manual Calibration | `episode_track1.json:46,108,139,148` uses 23 `[hx,hy,hw,hh]` boxes; `studio_viewer.py:395, 418-420` only shows `media_clip` and cannot inspect/edit `shots[]` or `highlight`, stalling `episode_builder_setup.json` (`0/43` boxes calibrated, `docs/log.md:32`). | `+25–40 min` / run |
| **3** | **Live 9:16 Shorts Creation (`Render`)** | Tool Limit | `render_9x16_card()` (`produce_track1.py:206-241, 463-472`) generates static dark bullet cards + TTS, banned publicly by `channel_risk_audit_pilot.md:89, 111`, forcing manual `ffmpeg` crops from `16:9` clips. | `+20–30 min` / run |
| **4** | **Pre-Capture Auth & App Prep (`Capture`)** | Sequential Lock / Context Switch | Human must manually launch `1_chrome.bat` (`:9222`), log into AI Pro (`capture_part1_media.py:960-965`), create a demo Notebook (`:653-665`), run `nlm login` (`part2_master_checklist.md:100`), and boot `adk web :8000` (`capture_builder_setup.py:986-991`). | `+15–25 min` / run |
| **5** | **Upload Metadata & Resumability (`Upload`)** | Tool Limit / Manual Re-Entry | `produce_track1.py` & `youtube_cli.py` ignore `metadata.*` in `episode_*.json` (`episode_track1.json:936-977`); `youtube_cli.py:108` uses `chunksize=-1` (no resume); `aistudio_cli.py chapters` outputs free-form text needing manual copy-paste & name fact-check. | `+15–20 min` / run |
| **6** | **Windows Python Alias & `.bat` Gaps (`All`)** | Context Switch | `WindowsApps\python.exe` sits ahead of `Python\bin\python.exe` on `PATH`; `.bat` launchers cover only `part1` & `builder_setup` (`scripts/1_chrome.bat`–`5_render_builder_setup.bat`), omitting `part2`, `studio_viewer.py`, and `youtube_cli.py`. | `+5–15 min` / error |

* **Root-Cause Grouping:**
  1. **Schema & Tool Evolution Lag:** `visual_engine.py` evolved to multi-shot `shots[]` and `monetization_system.md §5.1` evolved to Hybrid Human-First, while `produce_track1.py`, `studio_viewer.py`, and `youtube_cli.py` remain coupled to an older single-slide TTS-first prototype.
  2. **Resilience Over Fail-Fast:** Capture and render scripts catch exceptions or substitute fallbacks and still return `0`, shifting detection to slow manual inspection at the end.
* **Top 3 Non-Invasive Fixes (Zero Code Edits):**
  1. Run `produce_track1.py --mode draft` once for timing/visuals, then apply **SOP Option A/B FFmpeg Human-VO mastering** (`P9`) and `16:9->9:16` Shorts crop (`P9`).
  2. Use a **5-command Pipeline Pre-Flight** (`P10`) before launching capture/render so `:9222`, `:8000`, `nlm`, and `AppData\Local\Python\bin\python.exe` never fail mid-session.
  3. Enforce `HITL-1` & `HITL-2` **before** authoring `episode_*.json` so `25–38` beats are never rendered with a disqualified title or hook.

---

### P6: Silent Failure & Error-Swallowing Forensic Scan

| ID | Trigger Condition | Exact Location (`File:Line`) | Silent Default / Swallowed Error Behavior | Downstream Blast Radius | Fast Detection Signal |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **SF-1** | Missing `shots[].src` on disk | `visual_engine.py:346-396, 431-444` (`render_placeholder_frame`) | Renders an amber `[PENDING CAPTURE: <file>]` plate and zoompans it smoothly; exits **`0`** with **zero warning or count**. | Uncaptured placeholder frames render into final `16:9` MP4 (currently `12/43` in `episode_builder_setup.json`). | Check `work_dir/*_placeholder.png` count (`== 0`) after render |
| **SF-2** | Missing `Duration:` or `Duration: N/A` in FFmpeg output | `produce_track1.py:296-303`; `visual_engine.py:73-80` (`get_duration`) | Returns **`6.0`** silently if `"Duration:"` missing; throws unhandled `ValueError` on `Duration: N/A`. | Wrong beat timing / clipped narration or sudden mid-batch crash. | Inspect audio durations via `ffmpeg -i <file>` or `work_dir` beat lengths |
| **SF-3** | FFmpeg exits early on raw RGB pipe | `visual_engine.py:588-589`; `capture_*.py:242-243, 335-336` | `except BrokenPipeError: pass` swallows pipe break; if FFmpeg returns `0` (`-shortest`), truncated video passes silently. | Truncated shot or capture clip with abrupt end. | Compare rendered beat MP4 duration vs `audio_mp3 + 0.45s` |
| **SF-4** | Shot exception or `adk web :8000` offline during capture | `capture_part1_media.py:992-1013`; `capture_builder_setup.py:986-993, 1251-1277` | Logs `[WARN]`, saves fallback viewport PNG (sign-in screen or browser error page), and **returns `0`**. | Caller assumes capture succeeded; bogus error PNGs enter `media/`. | Grep stdout for `[WARN]`/`failures`; open `media/*.png` visually (`HITL-3`) |
| **SF-5** | Running `preflight_check.py` for pipeline checks | `preflight_check.py:185-190, 235-237, 253-257` | Exits **`0`** on stopped Podman/Docker daemon & busy ports; checks zero OAuth, Python package, `[PENDING CAPTURE]`, or VO rules. | False confidence before Capture/Render/Upload. | Never substitute `preflight_check.py` for `P10` Pipeline Pre-Flight |
| **SF-6** | Thumbnail upload fails (`>2 MB` or unverified channel) | `youtube_cli.py:134-135` (`cmd_upload`) | Catches exception, prints `"Thumbnail skipped..."`, and **exits `0`**. | Video stages/publishes with auto-generated frame instead of `1280x720` packaging. | Confirm `youtube_cli.py upload` prints `Thumbnail uploaded` + check thumb `< 2 MB` |
| **SF-7** | Shot `0.5s` floor push or `-shortest` rounding | `visual_engine.py:621-629, 675` (`build_multishot_beat`) | Multiple short shots floored at `0.5s` exceed `beat_dur`, or video rounds shorter and `-shortest` clips end of narration. | Clipped last syllable on beat transitions. | Play beat boundaries in Studio Viewer `:8767` |
| **SF-8** | Screencast receives `0` repaint frames | `capture_part1_media.py:318-328`; `capture_builder_setup.py:411-432` | Logs `[WARN]` and duplicates 1 static JPEG across `min_duration_s`. | Supposed "live animation" clip is completely frozen. | Play `media/clip_*.mp4` to confirm real motion |
| **SF-9** | Resetting locked work dir or editing beat in Studio Viewer | `studio_viewer.py:109, 395, 418-420` | `shutil.rmtree(..., ignore_errors=True)` hides file locks; Viewer edits `media_clip` while leaving `shots[]` untouched. | Stale files persist or Viewer edits have no effect on `shots[]` renders. | Verify `work_dir` removal manually and edit `shots[]` in JSON |

* **"False Green" Risks (`exit 0` Despite Failure):** `SF-1` (`render_placeholder_frame`), `SF-4` (`capture_*.py` `return 0`), `SF-5` (`preflight_check.py` warnings), `SF-6` (`youtube_cli.py` swallowed thumbnail), and `SF-8` (`0`-frame screencast fallback).
* **Immediate Read-Only Post-Step Guard Checks:**
  ```powershell
  # After Render: must return 0 files for placeholder plates
  Get-ChildItem "applied-ai-engineering\my-killer-ai-setup\output\_work*\*\*_placeholder.png" -ErrorAction SilentlyContinue
  # Before Upload: must return 0 matches for [INSERT or [PENDING in metadata JSON/packs
  Select-String -Path "applied-ai-engineering\my-killer-ai-setup\episode_*.json","applied-ai-engineering\youtube\episodes\*.md" -Pattern "\[INSERT|\[PENDING|\[TBD\]"
  ```

---

### P7: Rework Loop & Ping-Pong Waste Diagnosis

| Loop ID | Symptom Caught Late (Stage) | Root Mistake Introduced Earlier (Stage) | Avg Rework Cost | Why Current Gate Missed It |
| :---: | :--- | :--- | :--- | :--- |
| **RL-1** | **Shorts at `-20.3` to `-20.5 LUFS` & clipped text** (`part1_master_checklist.md:27, 29-31, 95-97`) | No pre-render LUFS / line-width assertion (`<=18` ch title, `<=38` ch bullet) | `+1` full Shorts script patch & Pass 2 re-render | `produce_track1.py` had no loudness/overflow check on Shorts |
| **RL-2** | **Stale chapter timestamps + AI model hallucination** (`part2_master_checklist.md:95, 98, 136-137`) | Chapters generated on Pass 1 `edge-tts` (`+4%`) before Human VO / Master (`1.02`) and pasted unverified (`"Sonnet 3.5 & Opus"` instead of `"Claude Sonnet & Opus 5.5 inside Antigravity"`) | `+15–20 min` re-run & manual edit | No rule forcing chapters only on final Master MP4 + human fact-check |
| **RL-3** | **`28` vs `25` Beat ID checklist drift** (`part1_master_checklist.md:26, 107-109`, `README.md:15` vs `episode_track1.json`) | Multi-shot refactor changed `28 -> 25` beats (`13_web_pro_bonus -> 11_web_pro_bonus`) without syncing docs | `+15 min` debugging mismatch | No post-refactor check syncing checklist beat counts |
| **RL-4** | **`highlight` box misalignment** (`episode_track1.json` vs `episode_builder_setup.json` `0/43` calibrated) | `shots[].highlight` authored or deferred without visual coordinate overlay in Viewer | `+25–40 min` trial-and-error re-renders | `studio_viewer.py` lacks `shots[]` & `highlight` inspector |
| **RL-5** | **`[INSERT ...]` placeholder leaks in `metadata`** (`episode_part2.json:476, 524`; `ep01_claude_secret_codes_debunked_pack.md:281`) | Cross-video dependency URLs left unresolved in JSON/packs | Risk of broken public links or post-upload Studio edit | `youtube_cli.py upload` performs zero text/placeholder validation |
| **RL-6** | **Over-long / Jargon-heavy titles** (`episode_track1.json:937` `78` ch `"Part 1"`; `episode_part2.json:475` `81` ch + `nlm`) | Recorded/authored before [prompt_runner_kit.md](./prompt_runner_kit.md) Gate 1 (`<=60` ch) & 15s Jargon Gate | Packaging rewrite across pack, JSON, & thumb | Old packs pre-dated M1 forward-only packaging gates |

* **Shift-Left Interventions:** Run `HITL-1` & `HITL-2` **before** writing `episode_*.json`; run `Select-String` placeholder scan **before** `youtube_cli.py upload`; run `aistudio_cli.py chapters` **only after** final Human-VO Master render completes.
* **Pass-Separation Check:** Strictly separate **Pass 1 (`--mode draft`, `$0` `edge-tts`)** for pacing, capture alignment, and Studio Viewer inspection from **Pass 2 (Ben's Human VO + FFmpeg `-14 LUFS` master + `9:16` live Shorts crop + final `aistudio_cli.py chapters`)**. Never pay TTS Master quota or final chapter time on unverified drafts.

---

### P8: Policy, Platform & Portability Drift Audit

| Policy / Platform Rule | What Current Tooling / Docs Actually Do (Cite `File:Line`) | Severity | Immediate Process Workaround (No Code Edits) | Long-Term Tooling Fix |
| :--- | :--- | :---: | :--- | :--- |
| **Hybrid Human-First Policy** (`monetization_system.md §5.1`, `channel_risk_audit_pilot.md:25` — `62/100` pre-fix risk) | `produce_track1.py:306-318, 418-421` unconditionally overwrites `{beat_id}_{mode}.mp3` with `edge-tts`/`Chirp 3: HD`; `--two-host` (`:392`) creates 100% synthetic banter; `production_workflow.md:83-87` still lists `--two-host` as primary broadcast path. | **Blocker** | Render `--mode draft` for visuals/timing -> record Ben's real voice -> mux via **Option A/B FFmpeg** (`P9`); ban `--two-host` publicly. | Add `--voice-dir` & `--skip-tts` to `produce_track1.py` (`P14`). |
| **No Static-Card-Only Shorts** (`monetization_system.md:93`, `channel_risk_audit_pilot.md:93, 122`) | `render_9x16_card()` (`produce_track1.py:206-241, 463-472`) outputs static dark bullet plates + TTS with zero live screen footage. | **Blocker** | Cut `9:16` Shorts from live `16:9` master/capture clips via `ffmpeg` `scale=1080:-2,pad=1080:1920` (`P9`) with Ben's voice. | Extend `shorts[]` in `produce_track1.py` to support `shots[]` cropped to `1080x1920`. |
| **Dual-Use Security Framing** (`monetization_system.md:97`, `channel_risk_audit_pilot.md §5`) | Security lab scripts (`01`/`03` OWASP, `mastering-caldera`) and Shorts omit Beat-1 local sandbox disclaimer or `LOCAL 127.0.0.1 LAB` badge; series `production_workflow.md` lacks AdSense gate. | **Blocker** | Enforce `HITL-2` (spoken Beat-1 disclaimer + `LOCAL 127.0.0.1` overlay/description) before recording any security episode. | Add AdSense/Authorization checkbox to series QC templates (outside M4 scope). |
| **Resumable Upload & API Ops** (`analytics_review_system.md §6`, `channel_risk_audit_pilot.md:138`) | `youtube_cli.py:108` uses `chunksize=-1` (whole-file upload); lacks `update`, `analytics`, `comments`, `captions`, and `--spec` loader. | **High** | Stage `unlisted` via `youtube_cli.py upload` on stable network; run comments/analytics/updates in YouTube Studio UI. | Set `chunksize=8*1024*1024`; add `--spec`, `--confirm-public`, `update`, `comments`, `analytics`. |
| **Cross-OS Fonts & Python Paths** | `produce_track1.py:87-98` & `visual_engine.py:41-53` hardcode `C:\Windows\Fonts\*`; `.bat` files hardcode `benso\AppData\...\pythoncore-3.14-64\python.exe`; `export_scripts_docx.py:31` hardcodes `G:\`. | **Medium** | Execute all renders on Ben's Windows host via explicit `AppData\Local\Python\bin\python.exe`; pass existing `--out <local_path.docx>` or skip `.docx` if `G:\` unmounted. | Add macOS/Linux font search list + `py -3` / venv launcher. |
| **OKF v0.2 `okf_version` Rule & Privacy Parity** | `capture_ui_walkthrough.py:93` & `generate_walkthrough.py:256` emit `okf_version: "0.2"` (prohibited outside root `knowledge/index.md`); `capture_part1_media.py:105-125` lacks `AIza`/personal-Gem scanners. | **Medium** | Manually strip `okf_version` if regenerating walkthroughs; inspect Part 1 `media/*.png` in `HITL-3` for keys/Gems. | Remove `okf_version` from generators; port `PRIVACY_APIKEY_TABLE_JS` & `PRIVACY_PERSONAL_GEMS_JS` to `capture_part1_media.py`. |

* **Forward-Only vs. Backfill Rule:** All M1/M3/M4 gates (`Hybrid Human-First`, `Package-Before-Recording`, `Win-the-First-6-Minutes`, `15s Jargon Gate`, `live 9:16 Shorts`) apply **immediately forward-only** to every new episode and to existing `#1` Episode Packs during their **1-by-1 pre-recording review** (`prompt_runner_kit.md:59`)—plus to `part1`, `part2`, and `builder_setup` before any of them switch from `unlisted`/local to `public`.

---

## Stage 3: Document the System (Prompts 9–12) — Operational Output #2 (Hardened SOP, Pre-Flight Checklists & Agent-to-Human Handoffs)

### P9: Hardened End-to-End Standard Operating Procedure (SOP)

1. **Purpose, Scope & Non-Goals:**
   * Turn any locked episode concept into a policy-compliant, human-voiced `16:9` YouTube flagship, `1280x720` thumbnail, and up to `3` live-screen `9:16` Shorts staged as `unlisted`—using **only currently verified scripts and zero-code FFmpeg workarounds**.
   * *Non-Goals:* Never publish TTS-only (`--mode master` / `--two-host`) audio or static `render_9x16_card()` cards as public flagship/Shorts uploads.
2. **Pre-Flight Prerequisites (Run from repo root `C:\Users\benso\source\repos\learn-ai-with-happy`):**
   ```powershell
   # 1. Verify real Python (bypass WindowsApps store alias) & bundled FFmpeg
   & "C:\Users\benso\AppData\Local\Python\bin\python.exe" -c "import PIL, playwright, imageio_ffmpeg, edge_tts, googleapiclient; print(imageio_ffmpeg.get_ffmpeg_exe())"
   # 2. Verify YouTube & AI Studio auth files exist outside git
   Test-Path "$env:USERPROFILE\.gemini\youtube_client_secret.json"; Test-Path "$env:USERPROFILE\.gemini\youtube_token.json"; Test-Path "$env:USERPROFILE\.gemini\aistudio.env"
   # 3. Verify YouTube channel token (internet-enabled host shell)
   & "C:\Users\benso\AppData\Local\Python\bin\python.exe" scripts\youtube_cli.py channel
   ```
3. **Stage-by-Stage Execution:**
   * **Phase A — Script & Packaging (`HITL-1` + `HITL-2`):**
     1. Complete Gate 1 (3 Title+Thumb pairs `<=60` chars, zero `"Part 1"`/`"EP"` filler, `120–168px` squint check) and Gate 2 (`15–20s` word-for-word hook, payoffs at `1:00`/`3:00`/`6:00`, 15s Jargon Gate, Beat-1 local sandbox disclaimer for security labs) in [prompt_runner_kit.md](./prompt_runner_kit.md).
     2. Author/update `episode_*.json` (`beats[]`, `shots[]`, `thumbnail`, `metadata`). Optional `.docx` export (requires `G:\` mounted):
        ```powershell
        & "C:\Users\benso\AppData\Local\Python\bin\python.exe" scripts\export_scripts_docx.py --check
        ```
   * **Phase B — Capture & Calibration (`HITL-3`):**
     1. *(If using `broll_explainer`)* Verify DOM/metadata constraints offline, inspect registered scenes, and render clips (`scripts/broll_explainer/__main__.py:47-84`):
        ```powershell
        & "C:\Users\benso\AppData\Local\Python\bin\python.exe" -m scripts.broll_explainer --check-static
        & "C:\Users\benso\AppData\Local\Python\bin\python.exe" -m scripts.broll_explainer --list
        & "C:\Users\benso\AppData\Local\Python\bin\python.exe" -m scripts.broll_explainer --selftest
        & "C:\Users\benso\AppData\Local\Python\bin\python.exe" -m scripts.broll_explainer --scene <scene_id> --aspect both
        ```
     2. *(If using CDP live captures)* Launch Chrome CDP (`:9222`), sign into Google AI Pro, prep clean demo Notebook (`Agent Build Plan` + `adk.dev`), run `nlm login` if needed, and start `adk web` on `:8000` (for `builder_setup`):
        ```bat
        .\scripts\1_chrome.bat
        .\scripts\2_capture.bat
        .\scripts\4_capture_builder_setup.bat
        ```
        *(For local security container UIs, start the lab first and run `capture_ui_walkthrough.py --config <storyboard.json> --record-video`.)*
     3. **Manual Privacy & Box Calibration (`HITL-3`):** Inspect every `media/*.png` and `*.mp4` visually (confirm blur on avatars, emails, `AIza` keys, personal Gems, chat sidebar; confirm zero sign-in/`adk` error pages). Calibrate `highlight: [hx, hy, hw, hh]` and `focus: [fx, fy, zoom]` in `episode_*.json`.
   * **Phase C — Pass 1 Draft & Thumbnail Render:**
     ```powershell
     & "C:\Users\benso\AppData\Local\Python\bin\python.exe" scripts\produce_track1.py --episode part1 --mode draft
     & "C:\Users\benso\AppData\Local\Python\bin\python.exe" scripts\produce_track1.py --episode part1 --thumb-only
     ```
     *(Or pass `--spec <path\to\episode.json> --mode draft`. Verify zero `*_placeholder.png` files exist in `output\_work*`.)*
   * **Phase D — Pass 2 Human-VO Mastering & Live `9:16` Shorts (Zero Script Edits):**
     1. Record Ben's real narration (`human_vo.wav`) against the Pass 1 draft pacing (plus optional `10–20s` webcam intro/outro).
     2. Resolve FFmpeg path (`<FFMPEG_EXE>`):
        ```powershell
        & "C:\Users\benso\AppData\Local\Python\bin\python.exe" -c "import imageio_ffmpeg; print(imageio_ffmpeg.get_ffmpeg_exe())"
        ```
     3. **Option A — Full-Track Human VO Mastering** *(use when `human_vo.wav` matches `raw_draft.mp4` `<TOTAL_DUR>` within `+/-1s`; route larger pacing diffs to Option B. Matches `visual_engine.py:682-715`: `bed_db=-26.0`, `loudnorm=I=-14:TP=-1.5:LRA=11`; compute `<FADE_IN> = min(1.5, TOTAL_DUR*0.25)`, `<FADE_OUT> = min(1.8, TOTAL_DUR*0.25)`, `<FADE_OUT_ST> = max(0.1, TOTAL_DUR - 1.8)`. The `apad,atrim=0:<TOTAL_DUR>` filter on `[1:a]` guarantees audio and ambient bed never truncate before `<TOTAL_DUR>`)*:
        ```bash
        "<FFMPEG_EXE>" -y -i "<work_dir>/raw_draft.mp4" -i "<human_vo.wav>" -stream_loop -1 -i "<work_dir>/ambient_bed.wav" -filter_complex "[1:a]aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=stereo,apad,atrim=0:<TOTAL_DUR>[narr];[2:a]atrim=0:<TOTAL_DUR>,asetpts=PTS-STARTPTS,aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=stereo,volume=-26.0dB,afade=t=in:st=0:d=<FADE_IN>,afade=t=out:st=<FADE_OUT_ST>:d=<FADE_OUT>[bed];[narr][bed]amix=inputs=2:duration=first:dropout_transition=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -ar 48000 -movflags +faststart "<OUT_DIR>/<episode_id>_human_master_16x9.mp4"
        ```
     4. **Option B — Per-Beat Human VO Muxing** *(when beat pacing differs from Draft TTS by `> 1s`)*: For each beat `i`, measure `AUD_DUR` of `<beat_id>_human.wav`, set `DUR = AUD_DUR + 0.45`, and normalize video duration of `<work_dir>/<beat_id>_draft.mp4` (re-encoding `-c:v libx264 -r 30 -preset veryfast -crf 20 -pix_fmt yuv420p`):
        - If `DUR > draft_beat_dur`: hold/pad `[0:v]` via `tpad=stop_mode=clone:stop_duration=<EXTRA>` (where `<EXTRA> = DUR - draft_beat_dur`).
        - If `DUR < draft_beat_dur` *(Ben spoke faster than draft TTS)*: trim `[0:v]` via `trim=0:<DUR>,setpts=PTS-STARTPTS` so the beat video never trails into silence.
        - Mix narration (`apad=pad_dur=0.45,atrim=0:<DUR>`) + `transition_sfx.wav` at `volume=-20dB` (for `i > 0`), concatenate per-beat clips via `-f concat -safe 0 -i concat_human.txt -c copy raw_human.mp4`, measure `<TOTAL_DUR>` of `raw_human.mp4`, compute `<FADE_IN>`, `<FADE_OUT>`, `<FADE_OUT_ST>`, and run the **2-input** final master command (`visual_engine.py:695-715`, referencing `[0:a]` for `raw_human.mp4` and `[1:a]` for `ambient_bed.wav`):
        ```bash
        "<FFMPEG_EXE>" -y -i "<work_dir>/raw_human.mp4" -stream_loop -1 -i "<work_dir>/ambient_bed.wav" -filter_complex "[0:a]aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=stereo[narr];[1:a]atrim=0:<TOTAL_DUR>,asetpts=PTS-STARTPTS,aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=stereo,volume=-26.0dB,afade=t=in:st=0:d=<FADE_IN>,afade=t=out:st=<FADE_OUT_ST>:d=<FADE_OUT>[bed];[narr][bed]amix=inputs=2:duration=first:dropout_transition=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -ar 48000 -movflags +faststart "<OUT_DIR>/<episode_id>_human_master_16x9.mp4"
        ```
     5. **Live `16:9 -> 9:16` Shorts Cut** *(verified in [security-tools/youtube/production_workflow.md](../../security-tools/youtube/production_workflow.md)`:121-125`, replacing banned static `render_9x16_card()`)*:
        ```powershell
        "<FFMPEG_EXE>" -y -ss 00:02:10 -t 40 -i "<OUT_DIR>\<episode_id>_human_master_16x9.mp4" -vf "scale=1080:-2:flags=lanczos,pad=1080:1920:(ow-iw)/2:(oh-ih)/2:color=#0D1117" -c:v libx264 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "<OUT_DIR>\short_01_vertical.mp4"
        ```
   * **Phase E — Studio Viewer QC & Final Chapters (`HITL-4`):**
     ```powershell
     & "C:\Users\benso\AppData\Local\Python\bin\python.exe" scripts\studio_viewer.py
     & "C:\Users\benso\AppData\Local\Python\bin\python.exe" "C:\Users\benso\knowledge\scripts\aistudio_cli.py" chapters --file "applied-ai-engineering\my-killer-ai-setup\output\<episode_id>_human_master_16x9.mp4"
     ```
     *Open `http://127.0.0.1:8767`, verify beat transitions & audio levels, and manually fact-check Gemini chapter text for exact product names before pasting into description.*
   * **Phase F — Unlisted Upload, Studio QC & Public Release (`HITL-5`):**
     ```powershell
     & "C:\Users\benso\AppData\Local\Python\bin\python.exe" scripts\youtube_cli.py upload --file "<OUT_DIR>\<episode_id>_human_master_16x9.mp4" --title "<VERIFIED_TITLE_LE_60>" --description "<FINAL_DESCRIPTION_WITH_CHAPTERS>" --privacy unlisted --category 27 --tags "<COMMA_TAGS>" --thumbnail "<OUT_DIR>\<thumb>.png"
     & "C:\Users\benso\AppData\Local\Python\bin\python.exe" scripts\youtube_cli.py list --limit 10
     ```
4. **Definition of Done:** `unlisted` upload passes `HITL-5` in YouTube Studio, switches to `public` with End Screen + Test & Compare thumbnails + Pinned Comment posted within `5 min`, and a `P22` retrospective entry is logged.

---

### P10: Binary Go/No-Go Pre-Flight & Pre-Release Gate Checklists

> **Critical Tool Distinction:** [scripts/preflight_check.py](../../scripts/preflight_check.py) checks **student Docker/Podman lab host specs** (RAM, disk, Podman/Docker daemon, WSL2, ports) and exits `0` on warnings. It does **NOT** validate YouTube pipeline readiness. Run the two binary checklists below instead.

#### Checklist A: Pipeline Pre-Flight (Before Running Capture or Render)
* **Environment & Inputs:**
  * `[ ]` Python resolves to `C:\Users\benso\AppData\Local\Python\bin\python.exe` (NOT `WindowsApps\python.exe`). *If fail: `STOP -> Use full path or scripts\*.bat`.*
  * `[ ]` `PIL`, `playwright`, `imageio_ffmpeg`, `edge_tts`, `googleapiclient` import cleanly. *If fail: `STOP -> pip install missing pkg into Python 3.14`.*
  * `[ ]` Chrome CDP `:9222` responds, Google AI Pro is signed in, demo Notebook exists, and `adk web :8000` returns `200` (if capturing `builder_setup`). *If fail: `STOP -> Run 1_chrome.bat / launch adk web`.*
* **Spec & Quality Thresholds:**
  * `[ ]` Target title is `<= 60` chars, zero `"Part 1"`/`"EP-X"` filler, passes `120–168px` mobile squint test (`HITL-1`). *If fail: `STOP -> Rewrite title/thumb before recording`.*
  * `[ ]` First `15–20s` scripted word-for-word + payoffs at `1:00`, `3:00`, `6:00` + 15s Jargon Gate + Beat-1 local sandbox disclaimer (`HITL-2`). *If fail: `STOP -> Fix hook/disclaimer in pack & JSON`.*
* **Security, Privacy & Policy Compliance:**
  * `[ ]` `Select-String` finds `0` `[INSERT`, `[PENDING`, or `[TBD]` strings in narration/metadata (or marked `unlisted` placeholder-only). *If fail: `STOP -> Resolve placeholder before final render`.*

#### Checklist B: Pre-Release Staging Check (Before `unlisted` -> `public`)
* **Spec & Quality Thresholds:**
  * `[ ]` `0` `*_placeholder.png` files in `work_dir` and `0` `[PENDING CAPTURE` frames in video. *If fail: `STOP -> Capture missing shot & re-render`.*
  * `[ ]` Audio mastered with **Ben's real human voice** (`-14 LUFS`, `-1.5 dBTP`); Shorts cut from live `16:9` footage (zero static `render_9x16_card()` TTS Shorts). *If fail: `STOP -> Run SOP Option A/B FFmpeg master`.*
  * `[ ]` Thumbnail `< 2 MB` (`1280x720`) and `youtube_cli.py upload` printed `Thumbnail uploaded` (not `Thumbnail skipped`). *If fail: `Fallback -> Compress PNG < 2 MB or upload manually in Studio`.*
* **Security, Privacy & Policy Compliance:**
  * `[ ]` Visual QC (`HITL-3`) verified zero unblurred emails, avatars, `AIza` keys, personal Gems, or chat history. *If fail: `STOP -> Re-capture with manual blur or crop`.*
  * `[ ]` Chapters generated on **final** Master MP4 (`aistudio_cli.py chapters`) and verified for zero hallucinated model names. *If fail: `STOP -> Correct chapter timestamps/names`.*
* **Release / Publish Staging Check:**
  * `[ ]` Video uploaded as `--privacy unlisted`, watched in YouTube Studio, 6-item [monetization_system.md §5.3](./monetization_system.md) Risk Sign-Off complete, End Screen + Pinned Comment staged. *If fail: `STOP -> Hold in unlisted`.*

```markdown
Gate Sign-Off: Run ID: [EP_ID-YYYYMMDD] | Date: [YYYY-MM-DD] | Operator: [Ben / Agent] | Exceptions Approved: [None / Specify]
```

---

### P11: Standardized Handoff Packet & Artifact Contract (`Capture/Render -> Human Final QC -> Upload`)

```markdown
### Pipeline Handoff Packet
- **Run / Item ID & Timestamp:** `<episode_id>_<YYYYMMDD_HHMM>`
- **Verified Artifact Paths:**
  - Spec JSON: `<relative_path_to_episode.json>`
  - Draft / Master MP4: `applied-ai-engineering/my-killer-ai-setup/output/<file>.mp4`
  - Shorts (Live 9:16): `applied-ai-engineering/my-killer-ai-setup/output/<short_01..03>.mp4`
  - Thumbnail (`<2 MB`): `applied-ai-engineering/my-killer-ai-setup/output/<thumb>.png`
- **Gate Checks Completed:**
  - `[PASS/FAIL]` Placeholder scan (`*_placeholder.png == 0`, `[INSERT` == `0`)
  - `[PASS/FAIL]` Privacy blur QC (`media/*.png/.mp4` inspected)
  - `[PASS/FAIL]` Human VO & `-14 LUFS` mastering applied
  - `[PASS/FAIL]` `aistudio_cli.py chapters` run on final Master MP4 & fact-checked
- **Known Caveats / Manual Overrides Applied:** `<e.g., Option B per-beat tpad on beat 14; G:\ .docx skipped>`
- **Explicit Next Action for Receiver:** `<e.g., Inspect in Studio Viewer :8767 -> upload unlisted -> run HITL-5 Studio QC>`
```

* **3 Objective Rejection Rules (Receiver MUST Reject Back to Sender):**
  1. **Placeholder / Draft Contamination:** Any `*_placeholder.png` exists, any `[INSERT ...]` / `[TBD]` string remains in `metadata`, or filename is `_draft_` when targeting public release.
  2. **Policy / Audio Violation:** Primary narration is synthetic TTS (`edge-tts` / `--mode master` / `--two-host`) or any public Short uses static `render_9x16_card()`.
  3. **Unverified Privacy or Chapter Drift:** `media/` captures were not visually checked for PII/`AIza`/personal-Gem blurring, OR chapters were generated before final Human-VO mastering.

---

### P12: Exception & Triage Decision Tree

| Signal / Symptom | Severity | Immediate Action (`IF -> THEN`) | Safe Fallback Path | Escalation / Abort Trigger |
| :--- | :---: | :--- | :--- | :--- |
| **Unblurred email / `AIza` key / personal Gem in video** | **P0 Stop** | `IF` PII visible in `media/` or `output/*.mp4` -> `THEN` **Abort upload immediately**; mask/re-capture affected shot (`blur_personal_gems=True`) & re-render beat. | Crop/blur frame via `ffmpeg` `boxblur` filter before re-muxing. | If already `public` -> switch to `private` in `<60s` (`P20`). |
| **`*_placeholder.png` found in `work_dir`** | **P0 Stop** | `IF` `[PENDING CAPTURE]` exists -> `THEN` **Do not master or upload**; capture missing asset in `media/` and re-run draft render. | Replace missing shot in `episode_*.json` with existing verified screenshot/plate. | Abort release cycle until `0` placeholders remain. |
| **YouTube OAuth `RefreshError` (`invalid_grant`)** | **P1 Degrade** | `IF` `youtube_cli.py` fails refresh -> `THEN` delete `~/.gemini/youtube_token.json` and run `youtube_cli.py auth` in host browser. | Upload `master.mp4` + `thumb.png` directly via YouTube Studio web UI (`unlisted`). | Verify Google Cloud OAuth consent screen publishing status (`P17`). |
| **`aistudio_cli.py chapters` stalls / hallucinates** | **P1 Degrade** | `IF` `upload_and_wait()` hangs `> 5 min` or invents model names -> `THEN` `Ctrl+C`; check beat durations in `episode_*.json` / `raw_master` logs. | Author chapters manually from `work_dir/concat_*.txt` beat timestamps. | Never paste unverified AI chapter blurbs into YouTube. |
| **`youtube_cli.py upload` drops mid-transfer (`chunksize=-1`)** | **P1 Degrade** | `IF` large MP4 times out on single-shot upload -> `THEN` retry once on wired/stable network. | Upload via YouTube Studio web uploader (native browser chunked resume). | Move `chunksize=8*1024*1024` to Wave 1 (`P14`). |
| **`adk web :8000` down during capture** | **P1 Degrade** | `IF` `[WARN] ADK Web UI is not reachable` appears -> `THEN` discard `s5` clip, start `adk web` in `my_agent` parent dir, re-run `--shot s5_adk_web_trace`. | Record manual OBS/Screen clip of `127.0.0.1:8000` trace. | Do not merge error-page `clip_s5_*.mp4` into draft. |
| **48h Browse CTR `< 3.5%` with AVD `> 40%`** | **P2 Log** | `IF` CTR Red at 48h -> `THEN` execute **48-Hour Packaging Rescue Rule** (`growth_and_algorithm_system.md:61`): swap Title+Thumb Variant #2. | Test 3rd thumb variant in Studio Test & Compare. | Run `analytics_review_system.md §4` Weak-Video SOP if still `<3.5%` at Day 7. |

---

## Stage 4: Plan Automation (Prompts 13–16) — Operational Output #3 (Non-Intrusive Automation Roadmap)

### P13: Human vs. Deterministic Script vs. AI Split Matrix

| Step | Current Mode | Recommended Mode | Rationale | Risk if Over-Automated | Required Guardrail |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Title/Thumb A/B & 6-Min Hook (`P1`)** | Human + AI | **Hybrid (AI drafts, Human locks)** | High-CTR packaging requires editorial taste & `120–168px` mobile squint judgment. | Generic AI slop titles trigger CTR collapse & clickbait risk. | `HITL-1` & `HITL-2` sign-off before JSON build |
| **CDP Logins (`1_chrome.bat`, `nlm login`)** | Human | **Human-Only** | Interactive OAuth, 2FA, & Google AI Pro cookies cannot/must not be hardcoded. | Account lockout or credential exposure. | `nlm login --check` & `:9222` probe only |
| **Live Browser & Lab Capture (`capture_*.py`)** | Deterministic Script + Human QC | **Deterministic Script + Human QC** | Playwright/CDP captures reproducible `1920x1080` frames & injects `PRIVACY_MASK_CSS`. | Selector drift silently captures unblurred PII or sign-in pages. | Non-zero exit on failures + `HITL-3` visual QC |
| **Audio Narration (`Human VO`)** | Script TTS (`synth_voice`) | **Human-Only (Primary)** + Script Draft | Hybrid policy mandates Ben's real voice (`channel_risk_audit_pilot.md:25`). | `62/100` Demonetization projection for TTS-only flagships. | Ban `--two-host` / TTS-master on public flagships |
| **Video Muxing, `-14 LUFS`, `9:16` Crop** | Script + Manual FFmpeg | **Deterministic Script** | Loudness, fades, H.264 profiles, & `1080x1920` padding are pure math. | Manual FFmpeg copy-paste typos clip speech or miscalculate fades. | Wave 1 `--voice-dir` + `--skip-tts` contract (`P15`) |
| **Chapters & Comment Mining** | AI CLI (`aistudio_cli.py`) | **AI-Assisted + Human Verify** | Fast timestamp/theme extraction across 10m video or comment threads. | Model hallucinations (`Sonnet 3.5` vs `5.5`) or comment prompt injection. | `<<<UNTRUSTED_COMMENT_DATA>>>` + human fact-check |
| **YouTube Upload & Release** | Script (`unlisted`) + Human (`public`) | **Deterministic Stage -> Human Release** | API reliably stages `unlisted` metadata/thumb; humans must judge Studio QC. | Unfinished draft or PII leak goes `public` instantly. | `--privacy unlisted` default + `--confirm-public` |

* **Non-Negotiable Human Boundaries (Never Automate):**
  1. Primary voiceover recording & optional `10–20s` webcam intro/outro (`monetization_system.md §5.1`).
  2. Interactive auth (`nlm login`, Google AI Pro Chrome login, YouTube OAuth consent).
  3. Final visual privacy sign-off on captured `media/*.png/.mp4` (`HITL-3`).
  4. `HITL-1` / `HITL-2` creative hook & dual-use cybersecurity educational framing approval.
  5. Promoting a video from `unlisted` to `public` (`HITL-5` + `monetization_system.md §5.3`).

---

### P14: High-ROI Automation Backlog & Sequencing Plan (`[BACKLOG / UNIMPLEMENTED]`)

> **Implementation Notice:** Every item in the table below is **`[BACKLOG / UNIMPLEMENTED]`** in the current repository. Do **NOT** assume these flags exist today; use the paired **Immediate Zero-Code Workaround** until Wave 1–3 upgrades are scheduled and built.

| Priority | Status | Candidate Improvement | Friction Addressed | Est. Time Saved / Run | Effort | Coupling Risk | Immediate Zero-Code Workaround |
| :---: | :--- | :--- | :--- | :---: | :---: | :---: | :--- |
| **P1** | `[BACKLOG / UNIMPLEMENTED]` | `produce_track1.py`: Add `--voice-dir <dir>` & `--skip-tts` (`--human-vo` alias) | Unconditional TTS overwrite vs. Hybrid Human-First (`P5 #1`, `P8`) | `30–45 min` | **S** | Low | Run `--mode draft` + **Option A/B FFmpeg** (`P9`) |
| **P1** | `[BACKLOG / UNIMPLEMENTED]` | `produce_track1.py`: Add `--fail-on-placeholder` & missing-media summary | Silent `[PENDING CAPTURE]` `exit 0` (`SF-1`) | `15–30 min` (prevents bad renders) | **S** | Low | Check `Get-ChildItem *_placeholder.png` (`P6`) |
| **P1** | `[BACKLOG / UNIMPLEMENTED]` | `youtube_cli.py`: `chunksize=8*1024*1024` + `--spec <json>` + `--confirm-public` + placeholder/size/draft pre-flight | `chunksize=-1` drop, manual metadata copy, `[INSERT ...]` leaks (`RL-5`, `P8`) | `15–20 min` | **S** | Low | Run `Select-String` pre-check (`P6`); pass CLI flags; Studio fallback on drop |
| **P1** | `[BACKLOG / UNIMPLEMENTED]` | `capture_part1_media.py` & `capture_builder_setup.py`: Non-zero exit on `failures > 0` / `:8000` down + port `AIza`/personal-Gem scan to Part 1 | False-green `return 0` (`SF-4`) & Part 1 privacy gap (`P3`) | `15–20 min` | **S** | Low | Check `:8000` first; manually grep `[WARN]` & run `HITL-3` visual QC |
| **P2** | `[BACKLOG / UNIMPLEMENTED]` | `youtube_cli.py`: Add `update`, `comments` (`commentThreads.list` 1-vid), & `analytics` subcommands | Manual Studio edits & manual comment mining (`analytics_review_system.md:87`) | `15–25 min` / wk | **M** | Low | Use YouTube Studio UI + `youtube_cli.py list` |
| **P2** | `[BACKLOG / UNIMPLEMENTED]` | `studio_viewer.py`: Add `shots[]`/`highlight` box overlay editor, Human-VO attachment, & clickable beat timestamps | Manual `highlight` calibration (`P5 #2`, `RL-4`) & `media_clip` drift | `25–40 min` | **M** | Medium | Edit `shots[]`/`highlight` in JSON; scrub `:8767` manually |
| **P2** | `[BACKLOG / UNIMPLEMENTED]` | `produce_track1.py` + `visual_engine.py`: Live `shorts[].shots` (`1080x1920`), `get_duration()` fail-fast, & cross-OS font paths | Static `render_9x16_card()` ban (`P8`), `6.0s` silent fallback (`SF-2`), Windows-only fonts | `20–30 min` | **M** | Medium | Run `ffmpeg` `16:9->9:16` crop (`P9`); render on Windows |
| **P3** | `[BACKLOG / UNIMPLEMENTED]` | `aistudio_cli.py`: Add `--timeout 300` ceiling on `upload_and_wait()` & `--json` structured chapters | Infinite `PROCESSING` poll (`:57-66`) & free-form stdout (`RL-2`) | `5–10 min` | **S** | Low | Watch terminal & `Ctrl+C` at 5 min; manually verify names |
| **P3** | `[BACKLOG / UNIMPLEMENTED]` | `capture_ui_walkthrough.py` & `generate_walkthrough.py`: Remove `okf_version: "0.2"` output & add optional `PRIVACY_MASK_CSS` | OKF v0.2 drift (`capture_ui_walkthrough.py:93`, `generate_walkthrough.py:256`) | `5 min` | **S** | Low | Strip `okf_version` line if regenerating lab walkthroughs |

* **Sequenced Rollout:** **Wave 1 (Quick Wins, S-effort, zero breaking changes):** `produce_track1.py` `--voice-dir`/`--skip-tts`/`--fail-on-placeholder`, `youtube_cli.py` `8 MB` chunksize/`--spec`/`--confirm-public`, `capture_*.py` non-zero exit + privacy parity -> **Wave 2 (Core Upgrades, M-effort):** `studio_viewer.py` `shots[]`/`highlight` UI, `youtube_cli.py` `update`/`comments`/`analytics`, `shorts[].shots` -> **Wave 3 (Polish):** Cross-OS fonts, `aistudio_cli.py --timeout`, walkthrough `okf_version` cleanup. Live episodes never stall waiting on Wave 1–3 because `P9` covers every step today.

---

### P15: Script/Tool Interface & Contract Specs (`[BACKLOG / UNIMPLEMENTED]` — Spec Only)

#### Contract 1: `produce_track1.py` Human-VO & Strict Asset Flags
1. **CLI Signature Additions (Additive, Backward-Compatible):**
   * `--voice-dir <Path|None>` (`default=None`): Directory containing `<beat_id>.wav` or `<beat_id>.mp3` (and optional `<short_id>.wav|.mp3`).
   * `--skip-tts` (`action="store_true"`): Forbids calling `edge_tts` or `tts_cli.synthesize_to_mp3()`.
   * `--fail-on-placeholder` (`action="store_true"`): Exits `2` if `render_placeholder_frame()` is triggered for any shot.
2. **Input Validation & Fail-Fast Checks (Before Rendering Starts):**
   * If `--skip-tts` is set without `--voice-dir` (or if any `beat['id']` lacks `.wav`/`.mp3` in `--voice-dir`), print missing beat IDs and exit `2` immediately—zero partial video renders or OAuth calls.
   * Reject `--two-host` combined with `--skip-tts` (`exit 2`, conflicting intent).
3. **Output Contract:**
   * Convert `.wav` -> `work_dir/{beat_id}_human.mp3` (48 kHz stereo) or copy `.mp3` into `work_dir`; output filename `OUT_DIR / f"{episode_id}_human_master_16x9.mp4"` when `--voice-dir` is active.
   * Print summary line: `Missing media placeholders: <N>` (`exit 2` if `N > 0` and `--fail-on-placeholder`).
4. **Idempotency & Overwrite Guard:**
   * **NEVER write, rename, or delete any file inside `--voice-dir`.** Ben's source recordings are strictly read-only inputs.
5. **Acceptance Test Cases:**
   * `AT-1`: `--voice-dir ./vo --skip-tts` with all 25 beat `.wav`s present -> produces `_human_master_16x9.mp4` with `0` network calls to `edge_tts` or `texttospeech.googleapis.com`.
   * `AT-2`: `--voice-dir ./vo --skip-tts` missing `05_demo.wav` -> fails fast in `<1s` with `exit 2` and leaves `./vo` untouched.
   * `AT-3`: `--fail-on-placeholder` on `episode_builder_setup.json` (`12` missing captures) -> prints all 12 missing filenames and exits `2`.
   * `AT-4`: Legacy invocation `--episode part1 --mode draft` (no new flags) -> behaves identically to baseline.

#### Contract 2: `youtube_cli.py` Resumable Safe Upload & `--spec` Contract
1. **CLI Signature Additions (`upload` & new `update`):**
   * `upload`: Add `--spec <Path|None>`, `--confirm-public` (`action="store_true"`), and `--allow-draft` (`action="store_true"`). Change `chunksize=-1` -> `chunksize=8 * 1024 * 1024` (`8 MB`).
   * `update`: `--video-id <str>` (required), `[--spec <Path>]`, `[--title]`, `[--description]`, `[--tags]`, `[--privacy]`, `[--confirm-public]`.
2. **Input Validation & Fail-Fast Checks:**
   * Reject `video_path.stat().st_size == 0` (`exit 2`).
   * Reject `_draft_` in filename unless `--allow-draft` is passed (`exit 2`).
   * Reject `--privacy public` unless `--confirm-public` is passed (`exit 2`).
   * Scan resolved `metadata.youtube_title` (fallback top-level `title`, `len <= 100`, warn if `> 60`; matching `episode_track1.json:937`, `episode_part2.json:475`, `episode_builder_setup.json:974`) and `metadata.description` for `[INSERT`, `[PENDING`, `[TBD]` (`exit 2` if found).
   * If `--thumbnail` is passed, assert file exists and `st_size <= 2 * 1024 * 1024` (`2 MB`), and return non-zero `exit 3` (never exit `0`) if `thumbnails().set()` fails.
3. **Output Contract:** Deterministic JSON/line log of `video_id`, `privacyStatus`, `chunksize=8MB`, and `thumbnail_status`; `exit 0` only when video + thumbnail (if provided) succeed.
4. **Idempotency & Overwrite Guard:** `upload` never mutates source `--spec` JSON; `update` reads current snippet before patching so unspecified fields are preserved (not wiped to empty string).
5. **Acceptance Test Cases:**
   * `AT-1`: `upload --file ep_draft_16x9.mp4` without `--allow-draft` -> exits `2` before opening network socket.
   * `AT-2`: `upload --spec episode_part2.json` containing `[INSERT PART 1 VIDEO URL]` -> fails fast with `exit 2`.
   * `AT-3`: `upload --privacy public` without `--confirm-public` -> fails fast with `exit 2`.
   * `AT-4`: `upload --thumbnail big_3mb.png` -> fails fast with `exit 2` before uploading video bytes.

---

### P16: Safe Migration & Shadow-Run Cutover Plan

When Wave 1 upgrades (`P14`–`P15`) are ready to implement, roll them out without disrupting active episode production:
* **Phase A — Shadow / Parallel Run:** Run upgraded `produce_track1.py --voice-dir ... --skip-tts` writing to a separate `_human_master_16x9.mp4` target alongside existing Option A/B FFmpeg output for 1 episode; compare total duration, `-14 LUFS` / `-1.5 dBTP` loudness, and beat sync in `studio_viewer.py`.
* **Phase B — Single-Item Canary:** Use the new flags end-to-end on 1 live `unlisted` upload (`--spec`, `8 MB` chunksize, `--fail-on-placeholder`). Pass Criteria: `exit 0`, zero placeholder plates, valid thumbnail upload, Studio playback passes `HITL-5`.
* **Phase C — Forward-Only Default Switch:** Update series `production_workflow.md` SOPs to call `--voice-dir` + `--skip-tts` + `--fail-on-placeholder`; keep any in-flight `draft` episodes finishing cleanly on their current `work_dir`.
* **Phase D — Old Path Deprecation:** Once `2` consecutive episodes pass Phase C with `0` rework defects, archive manual Option A/B FFmpeg command to an appendix fallback.
* **1-Minute Instant Revert Rule:** If Canary fails (audio glitch, mux error, or API failure), do **not** debug under deadline: keep existing `work_dir/raw_draft.mp4` and execute **SOP Phase D Option A/B FFmpeg** (`P9`) + standard `youtube_cli.py upload --privacy unlisted` (or Studio Web UI) within `60` seconds.

---

## Stage 5: Test & Protect (Prompts 17–20) — Operational Outputs #3 & #4 (Failure Fallbacks & Human-Review Gates)

### P17: Failure Mode & Fallback Playbook

| Step | Failure Mode | Root Cause | Detection Signal | Immediate Safe Fallback (Step-by-Step) | Work Preservation Rule | Max Recovery |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| **Upload / TTS** | OAuth `RefreshError` / 7-day Testing expiry | Google Cloud OAuth consent in `Testing` mode expires refresh tokens weekly (`channel_risk_audit_pilot.md:131`) | `google.auth.exceptions.RefreshError` in `youtube_cli.py:44` or `tts_cli.py:42` | 1. Delete `~/.gemini/youtube_token.json` (or `tts_token.json`).<br>2. Run `youtube_cli.py auth` in host browser.<br>3. If urgent, upload MP4+thumb directly in YouTube Studio UI (`unlisted`). | Rendered MP4 & JSON untouched on disk; zero re-rendering. | `3–5 min` |
| **Render** | `[PENDING CAPTURE: <file>]` in video | `resolve_media_path()` returns `None` (`visual_engine.py:431`) | Amber `[PENDING CAPTURE]` frame in `HITL-4` or `*_placeholder.png` in `work_dir` | 1. Capture missing asset or drop verified screenshot into `ep_dir/media/`.<br>2. Re-run `produce_track1.py --mode draft` (cached `ambient_bed.wav` reused). | Only re-run missing media step; reuse existing human VO. | `5–10 min` |
| **Render / Capture** | `BrokenPipeError` / truncated shot clip | FFmpeg closes stdin early (`visual_engine.py:588`, `capture_*.py:242`) | Short beat duration vs `audio_mp3 + 0.45s` or non-zero `proc.wait()` | 1. Inspect failing shot's `src` dimensions/codec.<br>2. Re-encode offending `media/*.mp4` to `1920x1080 30fps yuv420p` and re-run beat. | Keep other rendered shots/beats in `work_dir` intact. | `5 min` |
| **Render / Chapters** | Offline / `edge-tts`, `tts_cli`, or `aistudio_cli` down | No internet, API `429`, or sandbox DNS block (`channel_risk_audit_pilot.md:137`) | `HTTPError` / `TimeoutError` / `socket` error | 1. **For VO:** Skip `--mode draft` TTS and record Ben's human VO directly over `shots[]` + FFmpeg Option B (`P9`).<br>2. **For Chapters:** Derive chapter timestamps directly from `work_dir/concat_*.txt` beat durations. | Zero reliance on cloud TTS or Gemini API for final Human-VO release. | `5–10 min` |
| **Capture** | Chrome CDP `:9222` timeout or profile lock | Another Chrome window already holds `~/.gemini/chrome_studio_profile` without `--remote-debugging-port=9222` | `TimeoutError` after 20s (`capture_part1_media.py:388-421`) | 1. Close all Chrome windows using Studio profile (`taskkill` or close UI).<br>2. Re-run `.\scripts\1_chrome.bat`. | Previously saved `media/*.png` stay on disk; re-run single `--shot <name>`. | `2 min` |
| **Capture** | `adk web :8000` unreachable | `adk web` not launched in `my_agent` parent dir (`capture_builder_setup.py:986-993`) | `[WARN] ADK Web UI is not reachable` or error page in `clip_s5_*.mp4` | 1. Launch `adk web` in `my_agent` parent terminal.<br>2. Confirm `127.0.0.1:8000` loads.<br>3. Re-run `--shot s5_adk_web_trace` only. | Other `9` `builder_setup` shots preserved; only re-capture `s5`. | `3 min` |
| **Script Export** | `G:\` Drive unmounted (`export_scripts_docx.py`) | Google Drive Desktop closed or sandboxed (`export_scripts_docx.py:725-729`) | `RuntimeError` writing `G:\My Drive\...` | Pass `--out <local_repo_or_desktop_path.docx>` or skip `.docx` export (`.md` + `.json` are canonical). | Markdown packs & JSONs unaffected. | `1 min` |
| **Capture (`broll`)** | Windows sandbox `socket.socketpair()` block | Restricted OS sandbox blocks Python Playwright async IPC (`broll_explainer/renderer.py:75-104`) | Auto-detected by `check_playwright_ipc_available()` | Handled automatically by `_NodePlaywrightSession` + `_node_bridge.js`; if `driver/node.exe` missing, run from unsandboxed host shell. | No storyboard work lost. | `1 min` |

* **Single-Point-of-Failure Summary:** Today, **Google AI Pro live Chrome session** (for Gemini Web / Notebook captures) and **YouTube Studio UI** (for End Screens / Test & Compare / `unlisted -> public` switch) are human-interactive single points; mitigate by keeping `~/.gemini/chrome_studio_profile` persistent and staging `unlisted` early (`>= 24h` before scheduled launch).

---

### P18: Edge-Case & Adversarial Input Test Matrix

| Test ID | Scenario & Exact Input | Expected Safe Behavior | How to Verify (Command or Inspection) | Current Status |
| :---: | :--- | :--- | :--- | :---: |
| **EC-1** | **Missing media file:** `shots[].src = "media/nonexistent.png"` | Should fail fast or emit non-zero exit when strict/master | Run `produce_track1.py --mode draft`; check `work_dir/*_placeholder.png` | **Exposed** (`SF-1`: renders `[PENDING CAPTURE]` & exits `0`) |
| **EC-2** | **Expired OAuth token:** Revoked/7-day expired `~/.gemini/youtube_token.json` | Catch `RefreshError`, clear stale token, prompt re-auth cleanly | Delete/corrupt `expiry` in test copy or run `youtube_cli.py channel` | **Exposed** (`youtube_cli.py:44` throws unhandled `RefreshError`) |
| **EC-3** | **Network drop mid-render/upload:** Offline during `--mode draft` or upload | Clean error message + resumable `8 MB` upload chunks | Disconnect network -> `youtube_cli.py upload` | **Exposed** (`edge-tts` fails; `youtube_cli.py:108` uses `chunksize=-1`) |
| **EC-4** | **Oversized payload / text:** Thumbnail `> 2 MB` or `shorts[]` line `> 38` chars | Reject thumbnail before video upload; wrap/shrink Short text | `Test-Path` + `(Get-Item thumb.png).Length -le 2MB` | **Exposed** (`youtube_cli.py:134` swallows thumb err; `render_9x16_card` has manual cap) |
| **EC-5** | **Placeholder string leak:** `[INSERT PART 1 VIDEO URL]` in `episode_part2.json:476, 524` | Block `upload` (`exit 2`) before sending metadata to YouTube | `Select-String -Path episode_*.json -Pattern "\[INSERT|\[PENDING|\[TBD\]"` | **Exposed** (`youtube_cli.py` performs zero text scan) |
| **EC-6** | **Cross-OS font difference:** Running `produce_track1.py` on macOS/Linux (no `C:\Windows\Fonts`) | Bundle/resolve cross-OS sans/mono fonts with identical wrapping | Inspect `load_font()` (`visual_engine.py:41-53`) | **Exposed** (falls back to `ImageFont.load_default(size)` with shifted metrics) |
| **EC-7** | **Spaces / Unicode / Apostrophes in paths:** `--spec "my dir\ep 1 — draft.json"` or `Ben's Demo/clip.mp4` | Safe quoting across `ffmpeg` filtergraph & `concat` list | Inspect `concat_txt` formatting (`visual_engine.py:649-653`) | **Exposed** (`visual_engine.py:651` writes `file '{p.resolve().as_posix()}'` with **no apostrophe escaping**; keep all media/working paths apostrophe-free and quote Windows paths in `.bat`/shell) |
| **EC-8** | **Zero-byte / `N/A` duration input:** `0`-byte `.mp3` or headerless media | Raise `ValueError`/fail fast with exact corrupt filename | Inspect `get_duration()` (`produce_track1.py:296-303`, `visual_engine.py:73-80`) | **Exposed** (`SF-2`: returns `6.0s` silently if `"Duration:"` missing; crashes on `N/A`) |
| **EC-9** | **`adk web :8000` stopped during capture:** `4_capture_builder_setup.bat` with `:8000` closed | Abort `s5` capture with non-zero exit code before saving clip | Run `Invoke-WebRequest http://127.0.0.1:8000 -UseBasicParsing` before capture | **Exposed** (`SF-4`: logs `[WARN]` and returns `0` with error-page MP4) |
| **EC-10** | **Part 1 PII leak:** Visible `AIza...` key or personal Gem on `capture_part1_media.py` | `PRIVACY_SCAN_JS` blurs `AIza` keys, personal Gems, & API tables | Compare `capture_part1_media.py:103-125` vs `capture_builder_setup.py:114-201` | **Exposed** (Part 1 lacks `AIza`, table, and personal-Gem JS scanners) |

* **Top 3 Exposed Gaps:** (1) `EC-1` Silent `[PENDING CAPTURE]` exit `0`, (2) `EC-5` `[INSERT ...]` placeholder leaks in `episode_part2.json`, (3) `EC-10` / `EC-9` False-green capture exit `0` + Part 1 privacy scan gap.

---

### P19: Human-in-the-Loop (HITL) Approval Gate Design — Operational Output #4 (Human-Review Gates)

| Gate ID | Trigger Point | What Prep/Automation Prepares (Staged Only) | Exact Artifact(s) Human Inspects | Approval Mechanism | Hard Block Behavior if Unapproved |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **HITL-1** | **Before Scripting / JSON** (*Package-Before-Recording Gate*, `prompt_runner_kit.md:61-70`) | AI/Human drafts 3 Title + Thumbnail A/B pairs & concept | `epXX_*_pack.md` + `thumbnail_1280x720.png` scaled to `120–168px` | Explicit Human check: `<=60` chars, zero `"Part 1"`/`"EP"` filler, `1` step past literal truth, `<=3` focal elements, squint-legible | **BLOCK:** Do not author `episode_*.json` or record audio/captures |
| **HITL-2** | **Before Recording / Capture** (*Win-the-First-6-Minutes & 15s Jargon Gate*, `prompt_runner_kit.md:72-83`, `monetization_system.md:97`) | AI/Human scripts Beat 1–8 narration & lab disclaimer | Word-for-word `0:00–0:20` hook + `1:00`/`3:00`/`6:00` payoffs + Beat-1 `LOCAL 127.0.0.1` disclaimer | Explicit Human read-aloud check: acronyms defined in 1 plain-English sentence *before* commands; no slow outro recap | **BLOCK:** Revise narration before running `produce_track1.py` or mic recording |
| **HITL-3** | **After CDP/UI Capture** (*Privacy-Blur & Capture QC*) | `capture_*.py` saves raw PNGs/MP4s with `PRIVACY_MASK_CSS` | Every file in `applied-ai-engineering/my-killer-ai-setup/media/*.png` & `*.mp4` | Visual inspection of thumbnails/frames at 100% zoom for blurred avatars, emails, `AIza` keys, personal Gems, chat sidebar, & no sign-in/`adk` error pages | **BLOCK:** Re-capture offending `--shot` or apply FFmpeg `boxblur`; never feed raw PII into Render |
| **HITL-4** | **After Master Audio Mux** (*Studio Viewer `:8767` Beat-Sync & Audio QC*) | `produce_track1.py --mode draft` + Option A/B FFmpeg + `9:16` Shorts + `aistudio_cli.py chapters` | `http://127.0.0.1:8767`, `_human_master_16x9.mp4`, `short_01..03_vertical.mp4`, `chapters` stdout | Human listens & scrubs: Ben's real voice primary (`-14 LUFS`), `0` `[PENDING CAPTURE]`, `highlight` boxes aligned, live `9:16` Shorts safe zone clean, chapter product names exact | **BLOCK:** Fix beat timing/boxes/chapters locally; never invoke `youtube_cli.py upload` |
| **HITL-5** | **Before `unlisted -> public`** (*Unlisted YouTube Studio QC*, `monetization_system.md §5.3`) | `youtube_cli.py upload --privacy unlisted` stages video + thumb | Private YouTube Studio watch page + Details + Checks + End Screen tab | Complete 6-item `monetization_system.md §5.3` Risk Sign-Off; verify chapters clickable, custom thumb active, `0` `[INSERT ...]` strings, End Screen + Related Video linked, pinned comment ready (`<=5 min` post-publish) | **HOLD IN `unlisted`:** Never flip visibility to `public` until every check passes |

* **Anti-Rubber-Stamp Rules:**
  1. **Evidence Over Checkboxes:** Every gate requires inspecting a concrete artifact (a `120–168px` scaled thumbnail, a read-aloud stopwatch check of the `20s` hook, actual opened `media/*.png` files, scrubbed audio in `:8767`, or live `unlisted` playback in Studio)—never a blind `"looks good"` confirmation.
  2. **Separation of Prep & Sign-Off:** When an AI agent prepares titles, JSON specs, or Gemini chapter blurbs (`aistudio_cli.py`), Ben personally validates product names (`Gemini Notebook (formerly NotebookLM)`, `Claude Sonnet & Opus 5.5`), privacy blur, and `unlisted -> public` switching.

---

### P20: Guardrails, Secret Hygiene & Rollback Runbook

1. **Secret & Privacy Guardrails:**
   * **Outside-Git Token Storage:** `youtube_client_secret.json`, `youtube_token.json`, `tts_token.json`, `aistudio.env`, and `chrome_studio_profile/` MUST remain in `C:\Users\benso\.gemini\`. Never commit or copy them into `learn-ai-with-happy/`.
   * **Pre-Capture & Pre-Upload Hygiene:** Always use dedicated `chrome_studio_profile` (never Ben's daily personal Chrome profile), confirm `PRIVACY_MASK_CSS` applied (`HITL-3`), and run `Select-String` for `[INSERT|\[PENDING|\[TBD\]|AIza` across metadata before upload.
2. **Staging Isolation Rule:**
   * `youtube_cli.py upload` MUST always run with `--privacy unlisted` (the script's default at `:152`). Publishing to `public` happens **only** in YouTube Studio UI after `HITL-5` passes.
3. **5-Minute Rollback Runbook:**
   * **(a) Bad Local State / Overwrite (`episode_*.json` or `output/`):**
     1. Run `git status` and `git diff applied-ai-engineering/my-killer-ai-setup/episode_*.json` to inspect unwanted JSON edits; run `git checkout -- <file>` ONLY on the broken JSON if confirmed.
     2. Human VO source `.wav` files are kept in a separate folder outside `work_dir` so `studio_viewer.py`'s `/api/reset` (`shutil.rmtree(work_dir)`) can never delete Ben's voice recordings.
   * **(b) Broken Live Release (Bad Audio, Wrong Chapters, Broken Link, or Missing Disclaimer After `public`):**
     1. **In `< 60s`:** Open YouTube Studio -> Video Visibility -> switch `public` back to **`unlisted`** (or `private` if severe) immediately to halt public views/algorithm damage.
     2. If metadata/chapters/description-only defect: fix in Studio Details + save -> re-verify -> restore `public`.
     3. If audio/video defect (placeholder frame, TTS-only upload, audio desync): keep broken upload `private`/`deleted`, fix locally (`HITL-4`), upload clean replacement as `unlisted`, pass `HITL-5`, and update any README/pinned-comment embeds.
   * **(c) Suspected Secret / PII Leak (Unblurred Email, `AIza` Key, or Personal Gem):**
     1. **Immediately (`< 60s`):** Set YouTube video visibility to **`private`** (NOT `unlisted`—anyone with link could still view).
     2. **Rotate exposed credential** immediately (Google AI Studio API key revoke/regenerate, or OAuth token revoke) if any live key/token appeared on screen.
     3. Delete or re-render the affected video segment (`HITL-3` + `HITL-4`), verify clean capture, and re-upload fresh.

---

## Stage 6: Measure & Maintain (Prompts 21–24) — Operational Output #5 (Turnaround & Rework Metrics)

### P21: Turnaround, Rework & Quality KPI Scorecard

| Metric | Category | Exact Formula / Measurement | Baseline (`part1`/`part2`/`builder_setup`) | Target SLA | Green / Yellow / Red Threshold | Triggered Action on Red |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1. End-to-End Human Touch Time** | Turnaround | Sum of active human minutes across `Script + Capture + Render + Upload` (per retro log `P22`) | `~155–260 min` `[EST]` (`multi-day` stall on `builder_setup`) | **`<= 135 min`** (`Script <=45m`, `Capture <=25m`, `Render <=45m`, `Upload <=20m`) | **G:** `<=135m` / **Y:** `136–195m` / **R:** `>195m` | Audit top time sink via `P5`; prioritize Wave 1 item saving most minutes |
| **2. Rework Rate (Re-Capture / Re-Render)** | Rework | `(Runs needing >=1 repeat capture, re-render, or post-upload fix) / Total runs` | `~67%` (`part1` LUFS/beat-ID rework; `part2` placeholder/chapters; `builder_setup` `12/43` uncaptured) | **`<= 15%`** | **G:** `<=15%` / **Y:** `16–30%` / **R:** `>30%` | Tighten shift-left gate (`HITL-1`–`4`) where defect escaped |
| **3. Silent Failure Escape Rate** | Reliability | Count of placeholder plates, `[INSERT ...]` leaks, missing thumbs, or PII misses reaching Stage 4/Upload | `3` observed defects (`12` placeholders `builder_setup`, `2` `[INSERT]` `part2`, `SF-6` risk) | **`0` escapes** | **G:** `0` / **Y:** `1` (caught in `unlisted`) / **R:** `>=1` (reached `public`) | Execute `P20` 5-min rollback; run `P6` forensic check on escaping stage |
| **4. Hybrid Policy & Risk Compliance** | Reliability | `%` of public uploads with Ben's real VO + live `9:16` Shorts + security sandbox framing (`monetization_system.md §5.3`) | `0` public yet (`62/100` pre-fix risk if current defaults shipped) | **`100%`** (`<=18/100` risk) | **G:** `100%` / **R:** `<100%` | **Hard Block:** Keep `unlisted` (`HITL-5`); apply Option A/B FFmpeg master |
| **5. Browse CTR & `0:30` Intro Retention** | Outcome | Studio Analytics at `48h` & `7d` ([analytics_review_system.md §1](./analytics_review_system.md)) | Pre-launch (`0` public) | **CTR `> 6.0%`**, **`0:30` Ret `> 70%`** | **G:** `>6%` & `>70%` / **Y:** `3.5–5.5%` & `55–68%` / **R:** `<3.5%` or `<55%` | Trigger 48h Packaging Rescue (`swap Thumb+Title #2`) or `analytics_review_system.md §4` |
| **6. Weekly Shipping Cadence** | Turnaround | Published Flagships + live Shorts / week ([growth_and_algorithm_system.md:53](./growth_and_algorithm_system.md)) | `0` public / wk | **`1` Flagship + `2–3` Shorts / wk** | **G:** `1F + 2–3S` / **Y:** `1F + 0–1S` / **R:** `0F` for `>10d` | Switch to 45-min Friction Triage (`P5`) & trim beat count (`25` max) |

* **Low-Overhead Instrumentation (`< 2 minutes` per run):** Copy the `P22` 6-line retro block directly into `docs/log.md` (or local episode notes) immediately after `HITL-5` signs off—no spreadsheets or dashboards required.

---

### P22: 3-Minute Post-Run Retrospective & Rework Logger Template

```markdown
### Post-Run Retro — <EPISODE_ID> (<YYYY-MM-DD>)
- **Run ID / Operator / Final Status:** `<ep_id>_<YYYYMMDD>` | Ben | `Public` / `Staged Unlisted`
- **Stage Cycle Times (Active Human Min — Planned SLA vs Actual):**
  - Script (`<=45m`): `__m` | Capture (`<=25m`): `__m` | Render (`<=45m`): `__m` | Upload (`<=20m`): `__m` | **Total (`<=135m`):** `__m`
- **Rework Events:** `<None | Stage caught, root cause (e.g., LUFS / placeholder / highlight box), minutes lost>`
- **Fallbacks or Manual Overrides Used:** `<e.g., FFmpeg Option A, manual Studio chapter fix, Studio Web UI upload>`
- **KPI Snapshot (`48h` follow-up):** Browse CTR: `__%` | `0:30` Retention: `__%` | APV: `__%` | `HITL-1..5` Violations: `0`
- **1 Concrete Fix for Next Run:** `<Owner + Target File/Step — e.g., Add blur_personal_gems=True to Part 1 s1 shot>`
```

---

### P23: Monthly Workflow Drift, Staleness & SLA Audit

Run this 5-dimension audit on the **1st of each month** (alongside [analytics_review_system.md §3](./analytics_review_system.md) Monthly Deep Dive):

| Audit Dimension | Baseline Status (Dec 2026) | Exact Evidence (`File:Line` or Log) | Repair Action |
| :--- | :---: | :--- | :--- |
| **1. Docs vs. Scripts** | **Minor Drift** | `part1_master_checklist.md:26, 226` cites `28` beats & external `youtube_cli.py`; `production_workflow.md:83-87` lists `--two-host` as primary; `capture_ui_walkthrough.py:93` & `generate_walkthrough.py:256` emit `okf_version: "0.2"`. | Update series checklists forward-only to match `25` beats, repo `scripts/youtube_cli.py`, and Hybrid human-VO rule; remove `okf_version` from generators in Wave 3. |
| **2. Auth & Token Expiry** | **Minor Drift** | `youtube_cli.py:44` & `tts_cli.py:42` lack `RefreshError` handling; `channel_risk_audit_pilot.md:131` warns of 7-day OAuth expiry in Testing mode; `I31WPpWabV8` missing from `youtube_channel_ops.md`. | Confirm OAuth app status in Google Cloud Console; verify `youtube_cli.py channel` & `nlm login --check` on 1st of month. |
| **3. OS & Dependency Drift** | **Minor Drift** | `WindowsApps\python.exe` store alias ahead of `Python\bin\python.exe`; `.bat` files hardcode `pythoncore-3.14-64`; `C:\Windows\Fonts\*` hardcoded; `G:\` required for `.docx`. | Keep `.bat` files updated on Python minor upgrades; run `P3` 5-item clean-machine check monthly. |
| **4. Bypassed Gates** | **Clean (New Gate)** | `episode_part2.json:476, 524` retains `[INSERT PART 1 VIDEO URL]`; `episode_builder_setup.json` retains `12/43` missing captures & `0/43` calibrated boxes. | Enforce `HITL-1`–`HITL-5` strictly before switching any existing pack/episode from `unlisted`/local to `public`. |
| **5. Timeline Breaches** | **Baseline Established** | `builder_setup` stalled mid-capture awaiting manual Notebook + `adk web` + 3 `highlight` boxes (`docs/log.md:32`). | Cap active in-flight episodes at `1` flagship at a time; complete Capture -> Calibration in one focused `45m` block. |

* **Cleanup Decisions:** Retire `--two-host` from public flagship checklists immediately; deprecate static `render_9x16_card()` for public Shorts immediately; delete `[INSERT PART 1 VIDEO URL]` from `episode_part2.json` as soon as Part 1 obtains its final public video ID.

---

### P24: Continuous Review Cadence & Playbook Pruning Plan

| Cadence | Time Budget | Exact Review Checklist | Knowledge / Log Update Target |
| :--- | :---: | :--- | :--- |
| **Per-Run** *(after `HITL-5`)* | `3 min` | 1. Log `P22` stage times & rework minutes.<br>2. Record fallbacks triggered.<br>3. Name 1 fix for next episode. | [docs/log.md](../log.md) (or episode checklist) |
| **Weekly** *(Sunday)* | `15 min` | 1. Run `youtube_cli.py list --limit 10` + Studio Analytics (`analytics_review_system.md §3`).<br>2. Check Browse CTR (`48h` Rescue Rule) & `0:30` retention.<br>3. Verify active episode cleared `HITL-1..2` before Monday capture. | [docs/log.md](../log.md) weekly metrics block |
| **Monthly** *(1st of Month)* | `20 min` | 1. Execute `P23` 5-dimension Drift Audit.<br>2. Test `youtube_cli.py channel`, `nlm login --check`, & `broll_explainer --check-static`.<br>3. Run `analytics_review_system.md §6` Comment Mining on top video. | [docs/log.md](../log.md) & `this pilot doc` (`P23` table) |
| **Quarterly** | `30 min` | 1. Review `P21` 90-day SLA trend & rework rate.<br>2. Promote repeated manual workarounds into Wave 2/3 script tasks.<br>3. Prune resolved workarounds & verify OKF v0.2 zero broken links. | [docs/youtube-os/index.md](./index.md) & [docs/log.md](../log.md) |

* **Pruning & Promotion Triggers:**
  * **Promote to Script (`Wave 1–3`):** Any manual workaround used on **`>= 3` consecutive episodes** (e.g., FFmpeg Option A/B Human-VO mastering or `16:9 -> 9:16` Shorts cropping) MUST be promoted into `produce_track1.py` following its `P15` interface contract.
  * **Archive / Delete Workaround:** Within `1` week of a `P16` Phase D cutover completing `2` clean Canary/Default runs, delete the manual workaround commands from the active `P9` SOP (moving them to historical notes if needed) so this playbook stays lean and shelfware-free.

---

## Related Repository & Global References

* **Channel OS Siblings:** [YouTube OS Index](./index.md) · [Monetization System](./monetization_system.md) · [Prompt Runner Kit](./prompt_runner_kit.md) · [Channel Positioning & Backlog](./channel_positioning_and_backlog.md) · [Analytics Review System](./analytics_review_system.md) · [Growth & Algorithm System](./growth_and_algorithm_system.md) · [Channel Risk Audit Pilot](./channel_risk_audit_pilot.md) · [Outlier & Flop Study](./outlier_flop_study.md)
* **Docs & Channel Setup:** [Docs Index](../index.md) · [Repo Changelog](../log.md) · [YouTube Channel Setup](../youtube_channel_setup.md) · [Skill Security Audit](../skill_security_audit.md) · [B-Roll Explainer Prototype](../broll_explainer_prototype.md)
* **Pipeline Scripts & Launchers:** [produce_track1.py](../../scripts/produce_track1.py) · [visual_engine.py](../../scripts/visual_engine.py) · [youtube_cli.py](../../scripts/youtube_cli.py) · [studio_viewer.py](../../scripts/studio_viewer.py) · [capture_part1_media.py](../../scripts/capture_part1_media.py) · [capture_builder_setup.py](../../scripts/capture_builder_setup.py) · [capture_ui_walkthrough.py](../../scripts/capture_ui_walkthrough.py) · [generate_walkthrough.py](../../scripts/generate_walkthrough.py) · [generate_setup_scenes.py](../../scripts/generate_setup_scenes.py) · [preflight_check.py](../../scripts/preflight_check.py) · [export_scripts_docx.py](../../scripts/export_scripts_docx.py) · [1_chrome.bat](../../scripts/1_chrome.bat) · [2_capture.bat](../../scripts/2_capture.bat) · [3_render.bat](../../scripts/3_render.bat) · [4_capture_builder_setup.bat](../../scripts/4_capture_builder_setup.bat) · [5_render_builder_setup.bat](../../scripts/5_render_builder_setup.bat)
* **Series Workflows & Episode Specs:** [Applied AI Production Workflow](../../applied-ai-engineering/youtube/production_workflow.md) · [Agentic Security Production Workflow](../../agentic-ai-security-labs/youtube/production_workflow.md) · [Security Tools Production Workflow](../../security-tools/youtube/production_workflow.md) · [Part 1 Checklist](../../applied-ai-engineering/my-killer-ai-setup/part1_master_checklist.md) · [Part 2 Checklist](../../applied-ai-engineering/my-killer-ai-setup/part2_master_checklist.md) · [Capture Guide](../../applied-ai-engineering/my-killer-ai-setup/media/CAPTURE_GUIDE.md) · [Track 1 README](../../applied-ai-engineering/my-killer-ai-setup/README.md) · [episode_track1.json](../../applied-ai-engineering/my-killer-ai-setup/episode_track1.json) · [episode_part2.json](../../applied-ai-engineering/my-killer-ai-setup/episode_part2.json) · [episode_builder_setup.json](../../applied-ai-engineering/my-killer-ai-setup/episode_builder_setup.json) · [EP01 Claude Pack](../../applied-ai-engineering/youtube/episodes/ep01_claude_secret_codes_debunked_pack.md) · [EP01 Claude Shorts](../../applied-ai-engineering/youtube/episodes/ep01_claude_secret_codes_debunked_shorts.md)
* **External Global Utilities (outside repo, inline only):** `` `C:\Users\benso\knowledge\playbooks\workflow_ops_24_prompts.md` `` · `` `C:\Users\benso\knowledge\scripts\aistudio_cli.py` `` · `` `C:\Users\benso\knowledge\scripts\tts_cli.py` `` · `` `C:\Users\benso\knowledge\scripts\youtube_cli.py` `` · `` `C:\Users\benso\knowledge\learn-ai-with-happy\youtube_channel_ops.md` ``
