---
type: Checklist
title: Part 2 Master Render & Upload Checklist — Wire Google AI Pro Into Your Terminal
description: Pass 1 QA report (aistudio_cli.py chapters + FFmpeg/loudness metrics), nlm login human-only prerequisite, optional OBS clip slots, Pass 2 Chirp 3 HD master render commands, ready-to-copy YouTube metadata, and unlisted youtube_cli.py upload commands.
tags: [youtube, checklist, google-ai-pro, antigravity, nlm, mcp, chirp3-hd, aistudio-qa, youtube-cli, part2]
timestamp: 2026-11-28T00:52:00Z
---

# Part 2 Master Render & Upload Checklist
**Episode:** `episode_part2.json` (`track1_part2_terminal_mcp_bridge`) — *Wire Google AI Pro Into Your Terminal! (Antigravity 2.0 + 55-Tool nlm MCP Bridge)*  
**Channel:** Learn AI with Happy (`@learnaiwithhappy`, `UC7kfCsqqwIcAUk21EXi4j1w`)  
**Canonical Companion:** [`ai_pro_ecosystem_reference.md`](./ai_pro_ecosystem_reference.md) · [`episode_part2.json`](./episode_part2.json) · [`track1_part2_terminal_mcp_bridge.md`](./track1_part2_terminal_mcp_bridge.md)

> **Publishing Safety Gate:** Always upload with `--privacy unlisted` first and inspect in YouTube Studio. **Do NOT publish publicly (`--privacy public`) without explicit user confirmation.**

---

## 1. Pass 1 Draft QA Summary (`output/track1_part2_terminal_mcp_bridge_draft_16x9.mp4`)

### 1.1 Media, Pacing & Loudness Verification
Measured directly on the Pass 1 `edge-tts` draft render:
- **16:9 Main Video:** `track1_part2_terminal_mcp_bridge_draft_16x9.mp4` (`19.07 MB` / `20,001,365` bytes)
  - **Runtime:** `00:10:07.32` (`607.32s` — **Mid-Roll Eligible** `>= 8:00`)
  - **Resolution / FPS:** `1920x1080`, `h264 (High)`, `yuv420p`, `30fps` (`29.99 fps / 30 tbr`)
  - **Audio / Loudness:** `aac (LC)`, `48000 Hz`, `mono`, **`-14.8 LUFS`** (target `-14 LUFS`)
  - **Beat Pacing (28 beats):** `min = 17.00s` (`p2_08_agy_schedule_mcp`), `avg = 21.69s`, `max = 23.80s` (`p2_09_agy_dual_pool_how`), **`0` beats `>= 35s`**
  - **Slide Typography:** Crisp `#0E111A` dark studio deck with Pillar 1–4 top breadcrumb bar; `0` clipping or text-bound overflows.
- **9:16 Draft Shorts (`1080x1920`, `30fps`, `-14 LUFS` normalized):**
  - `p2_short_01_nlm_ai_draft_9x16.mp4` — `00:00:24.10` (`-15.0 LUFS`)
  - `p2_short_02_agy_guide_draft_9x16.mp4` — `00:00:22.20` (`-14.9 LUFS`)
  - `p2_short_03_dual_pool_draft_9x16.mp4` — `00:00:20.60` (`-15.0 LUFS`)
- **Thumbnail (`1280x720`):** `track1_part2_terminal_mcp_bridge_thumbnail_1280x720.png` (`41,738` bytes)

### 1.2 Verbatim `aistudio_cli.py chapters` QA Output (`gemini-3.8-flash`)
Command executed on Pass 1 Draft (requires `~/.gemini/aistudio.env` and unsandboxed network access):
```powershell
& "C:\Users\benso\AppData\Local\Python\bin\python.exe" C:\Users\benso\knowledge\scripts\aistudio_cli.py chapters --file C:\Users\benso\source\repos\learn-ai-with-happy\applied-ai-engineering\my-killer-ai-setup\output\track1_part2_terminal_mcp_bridge_draft_16x9.mp4
```

Verbatim output:
```text
### 1. YouTube Chapters

00:00 - Take the Training Wheels Off: Terminal & MCP Bridge
00:18 - Gemini & Claude Under One $19.99 Subscription
00:39 - The 4-Pillar Terminal Blueprint
01:02 - Pillar 1: Antigravity 2.0 & Slash Commands (/antigravity-guide)
01:43 - Workflows: /grill-me, /plan & /schedule
02:40 - Dual-Pool Quota Strategy (Gemini + Claude Sonnet/Opus)
03:04 - Smart Routing: Matching Model Pools to Tasks
03:25 - Pillar 2: Open Knowledge Format (OKF) & Repo Hygiene
03:48 - Context Optimization: docs/index.md & docs/log.md
04:33 - Global vs. Project Rules & Secret Hygiene
05:17 - Switch Dev Machines in 30 Seconds
05:39 - Pillar 3: Bridge Gemini Notebook via nlm MCP
06:23 - The Secret Flag: `nlm --ai` Agent Manual
06:46 - Converting the 1,000-Line Manual into an Agent Skill
07:08 - Zero-Hallucination Notebook Queries & Deep Research
08:13 - Pillar 4: Google AI Studio 3.8 Flash CLI
08:36 - Offload Free Batch Jobs & Guard Your Antigravity Quota
09:00 - Native Multimodal Video QA & Auto-Chaptering
09:22 - The Complete 2-Part Google AI Pro Architecture
09:46 - Resources & Next Steps

---

### 2. Top 3 YouTube Shorts Hooks

#### Short 1: Google's Hidden Claude Plan
* **Timestamp:** `02:40 – 03:24` (44s)
* **Hook Title:** *Google Gives You Claude Opus & Gemini Under ONE $20 Plan?!*
* **Why it works:** Many developers don't realize Google AI Pro includes independent, dual rate-limit buckets for both native Gemini models and Anthropic Claude (Sonnet 3.5 & Opus) within Google Antigravity. Explaining how to flip between them to never run out of quota during a sprint is high-retention value.

#### Short 2: Stop Prompting Like a Slot Machine
* **Timestamp:** `01:43 – 02:23` (40s)
* **Hook Title:** *Stop Prompting Coding Agents Like a Slot Machine (/grill-me)*
* **Why it works:** Directly attacks the common dev pain point of agents breaking repos by running off on vague prompts. Introduces the interactive `/grill-me` requirement interview followed by `/plan` inspection before any code writes.

#### Short 3: Turn a 1,000-Line CLI Manual into an Agent Skill
* **Timestamp:** `06:23 – 07:07` (44s)
* **Hook Title:** *The Secret AI Flag That Writes Its Own Agent Skill*
* **Why it works:** Reveals the hidden `nlm --ai` flag that prints a structured 1,068-line documentation manual designed for AI ingestion, and shows how dropping it into a skill eliminates hallucinated CLI flags across 55 tools.

---

### 3. QA Audit & Production Notes

* **Visual & Layout:**
  * Clean, consistent dark-mode technical styling with persistent top breadcrumb navigation (Pillars 1–4) keeping the viewer oriented throughout.
  * Legible typography with clear monospaced code blocks and bold highlighted terms. No frame or text clipping detected at slide margins.
* **Audio & Pacing:**
  * Consistent narration cadence, clean speech synthesis, and clear pronunciation of technical terms (`nlm`, `CLI`, `OKF`, `OAuth`, `MP4`).
  * Seamless slide transition timing with zero dead air, overlapping speech, or awkward pauses.
```
*(Note: In Short 1's AI-generated blurb above, Gemini paraphrased "Sonnet 3.5 & Opus" — keep `episode_part2.json`'s canonical **Claude Sonnet & Opus 5.5 inside Antigravity** and `$19.99/mo` framing in all published metadata.)*

### 1.3 Known Pass 1 -> Pass 2 Caveats & User Prerequisites
1. **Re-run `aistudio_cli.py chapters` on Master:** Switching TTS from `edge-tts` (`+4%`) to Google Cloud `Chirp 3: HD` (`speakingRate: 1.02`) will shift beat timestamps slightly. Always re-run `aistudio_cli.py chapters` on `track1_part2_terminal_mcp_bridge_master_16x9.mp4` before final YouTube upload.
2. **Replace `[INSERT PART 1 VIDEO URL]` Before Upload:** `episode_part2.json` retains `[INSERT PART 1 VIDEO URL]` inside both `metadata.description` and `metadata.pinned_comment`. Upload Part 1 first, then substitute the live Part 1 YouTube URL before uploading Part 2.
3. **One-Time Human Auth Prerequisite for Live `nlm` Terminal Demos (`nlm login`):** Before capturing optional live terminal OBS clips or running live `nlm` commands, run `nlm login` once in an interactive terminal to authenticate via browser cookies (never automated by an agent; agents check status with `nlm login --check`).

---

## 2. Optional OBS `media/clip_*.mp4` Drop-In Slots (Pass 2 Master Only)

`episode_part2.json` currently defines **`0` `media_clip` keys** — all 28 beats render crisp Pillow studio slides by default.

If you want to splice silent OBS screen recordings into selected beats before running `--mode master`:
1. Create `applied-ai-engineering/my-killer-ai-setup/media/` (gitignored via `.gitignore`).
2. Record silent `1920x1080`, `30fps` (or `60fps`) `.mp4` clips matching the beat duration (`~18–24s`).
3. Add `"media_clip": "media/clip_<name>.mp4"` to any target beat in `episode_part2.json` (for example `p2_05_agy_guide`, `p2_19_nlm_ai_flag`, or `p2_26_aistudio_qa`).

*Note: `produce_track1.py` strips clip audio, loops shorter clips cleanly, pads to `1920x1080` (`#0e111a`), and applies `0.3s` fade-in/out; if a referenced clip file is missing, it falls back automatically to the generated Pillow studio slide.*

---

## 3. Pass 2 Master Render Commands (`Chirp 3: HD`)

- **Windows Python Path Note:** Bare `python` on Windows can hit the Store App Execution Alias; invoke `"C:\Users\benso\AppData\Local\Python\bin\python.exe"` (or `C:\Users\benso\AppData\Local\Python\pythoncore-3.14-64\python.exe`).
- **TTS Free Tier Budget:** Part 2 totals **`11,107` characters** (`28` beats `9,961` chars + `3` Shorts `1,146` chars), which is **`~1.11%`** of the `1,000,000` chars/month Google Cloud TTS Chirp 3: HD free tier (`~/.gemini/tts_token.json`).

### Option A — Single-Host Master (`en-US-Chirp3-HD-Puck`)
```powershell
cd C:\Users\benso\source\repos\learn-ai-with-happy
& "C:\Users\benso\AppData\Local\Python\bin\python.exe" scripts\produce_track1.py --episode part2 --mode master --voice en-US-Chirp3-HD-Puck
```

### Option B — Two-Host Alternating Master (`Puck` + `Aoede`)
```powershell
cd C:\Users\benso\source\repos\learn-ai-with-happy
& "C:\Users\benso\AppData\Local\Python\bin\python.exe" scripts\produce_track1.py --episode part2 --mode master --two-host
```

### Post-Master QA Commands (Run Before Upload)
```powershell
# 1. Re-extract exact Master timestamps & QA notes
& "C:\Users\benso\AppData\Local\Python\bin\python.exe" C:\Users\benso\knowledge\scripts\aistudio_cli.py chapters --file C:\Users\benso\source\repos\learn-ai-with-happy\applied-ai-engineering\my-killer-ai-setup\output\track1_part2_terminal_mcp_bridge_master_16x9.mp4

# 2. Launch Studio Viewer to visually scrub Part 2 (?ep=part2) 16:9 Master, 3 Shorts & Thumbnail
& "C:\Users\benso\AppData\Local\Python\bin\python.exe" scripts\studio_viewer.py
# Open: http://127.0.0.1:8767/?ep=part2
```

---

## 4. Ready-to-Copy YouTube Metadata

### 4.1 Title (`81` chars)
```text
Wire Google AI Pro Into Your Terminal! (Antigravity 2.0 + 55-Tool nlm MCP Bridge)
```

### 4.2 Description (`3,792` chars — Includes All 7 URLs + Synced Chapters)
> **Reminder:** Replace `[INSERT PART 1 VIDEO URL]` below with the live Part 1 video link before uploading!

```text
In Part 1, we unlocked the zero-code Google AI Pro ecosystem in the browser. Now in Part 2, we take the training wheels off and wire Google Antigravity 2.0 (IDE + agy CLI), Open Knowledge Format (OKF), the community 37+ tool (55 tools in v0.16.9) Gemini Notebook MCP bridge (nlm), and a fast Google AI Studio CLI (gemini-3.8-flash) into one portable engineering system.

Note on Pricing & Scope: Google AI Pro ($19.99/mo) includes both native Gemini models AND Claude Sonnet/Opus 5.5 inside Google Antigravity across two independent quota pools (not standalone Claude Code CLI). The nlm bridge (jacob-bd/gemini-notebook-mcp-cli) is community-maintained and uses browser cookie auth—never upload sensitive company secrets to consumer notebooks.

📺 WATCH PART 1 FIRST (Zero-Code Everyday Tour):
▶ You're Only Using 10% of Google AI (Master Google AI Pro — Part 1, Zero Code!): [INSERT PART 1 VIDEO URL]

🔗 ALL 7 OFFICIAL & COMMUNITY DOCS (Drop into your 'AI Pro Ecosystem Reference' Gemini Notebook!):
1. Gemini Apps Help Center: https://support.google.com/gemini
2. Gemini Daily Brief Guide: https://support.google.com/gemini/answer/17077455
3. Gemini Scheduled Actions Guide: https://support.google.com/gemini/answer/16316416 (Manage: https://gemini.google.com/scheduled)
4. Gemini Notebook Help Center (formerly NotebookLM): https://support.google.com/gemininotebook/ (App: https://notebook.google.com)
5. Google Antigravity (Google Skills Lab): https://www.skills.google/focuses/163036
6. Gemini Notebook CLI & MCP Bridge (nlm, community-maintained): https://github.com/jacob-bd/gemini-notebook-mcp-cli
7. Google AI Studio & Gemini Developer Docs: https://ai.google.dev/gemini-api/docs

⚡ TWO BUILT-IN TERMINAL MANUALS:
• Inside Antigravity CLI (agy): run /antigravity-guide
• Inside nlm CLI (v0.16.9): run nlm --ai (prints the 1,068-line structured agent manual)

📦 STARTER REPO & SANITIZED SCRIPTS:
• Learn AI with Happy GitHub Repo: https://github.com/bsookying/learn-ai-with-happy

⏱️ CHAPTERS (Synced to Pass 1 Draft; re-verify via aistudio_cli.py chapters after Master Render):
00:00 Hook — Take the Training Wheels Off (Browser -> Terminal)
00:18 Google AI Pro ($19.99/mo): Gemini + Claude 5.5 Inside Antigravity
00:38 The 4-Pillar Terminal Blueprint
01:02 Pillar 1: Google Antigravity 2.0 & agy CLI
01:20 /antigravity-guide: Always-Current Terminal Command Map
01:43 /grill-me: Lock Requirements Before Touching Code
02:03 /plan: Review Implementation Artifacts First
02:23 /schedule Timers & MCP Server Integration
02:40 Dual-Pool Quotas: Two Independent Buckets in Antigravity
03:03 When to Use Claude Pool vs. Gemini Pool
03:25 Pillar 2: Clean Repos & Open Knowledge Format (OKF)
03:47 docs/index.md: 20-Line Progressive-Disclosure Map
04:11 docs/log.md: Persistent Reverse-Chronological Memory
04:32 Global Rules (~/.gemini/GEMINI.md) vs. Project Rules (AGENTS.md)
04:56 Security Hygiene: Keep Secrets Outside Git (~/.gemini/)
05:16 Windows <-> Mac Portability in 30 Seconds
05:38 Pillar 3: The nlm MCP Bridge for Gemini Notebook
05:59 Setup & Auth: nlm setup add antigravity + nlm login + nlm usage
06:22 nlm --ai: The 1,068-Line Agent Manual
06:46 Turn nlm --ai Into an Antigravity Skill (SKILL.md)
07:08 Zero-Hallucination Context Queries Without Token Bloat
07:31 Automate Sources, Deep Research, Mind Maps & Podcasts
07:52 Transparency & Safety Gates (--confirm & Data Scope)
08:13 Pillar 4: Google AI Studio CLI (aistudio_cli.py + gemini-3.8-flash)
08:36 Offload Batch Evals & Save Antigravity Quota
08:59 Multimodal MP4 Video QA with aistudio_cli.py chapters
09:22 Complete 2-Part Google AI Pro System Recap
09:45 Next Steps, 7 Official Links & Part 1 / Gemini Agents Bridge

#GoogleAIPro #Antigravity #GeminiNotebook #MCP #AIStudio #OpenKnowledgeFormat #LearnAIWithHappy
```

### 4.3 Tags (`254` chars comma-joined `< 500` YouTube limit)
```text
Google AI Pro,Google Antigravity,agy CLI,antigravity-guide,Gemini Notebook,NotebookLM MCP,nlm MCP,gemini-notebook-mcp-cli,Open Knowledge Format,Google AI Studio,gemini-3.8-flash,Claude Sonnet 5.5,Claude Opus 5.5,Model Context Protocol,Learn AI with Happy
```

### 4.4 Pinned Comment
> **Reminder:** Replace `[INSERT PART 1 VIDEO URL]` before posting!

```text
Quick Starter Checklist from Part 2:
1) Run `agy` -> `/antigravity-guide` to pull your live command map
2) Add `docs/index.md` + `docs/log.md` (OKF) + `~/.gemini/GEMINI.md`
3) Wire Gemini Notebook (`nlm setup add antigravity` -> `nlm login` -> save `nlm --ai` into `~/.gemini/antigravity-cli/skills/nlm-cli/SKILL.md`)
4) Grab a free-tier `GEMINI_API_KEY` at aistudio.google.com/apikey -> save in `~/.gemini/aistudio.env`

Missed the zero-code browser tour? Start with Part 1 here: [INSERT PART 1 VIDEO URL]
Which layer are you wiring up first—OKF, nlm MCP, or AI Studio CLI?
```

### 4.5 End-Screen Bridge (`09:45 – 10:07`)
- **Card 1 (Top Left):** *Part 1 — You're Only Using 10% of Google AI (Zero Code!)*
- **Card 2 (Top Right):** *Mastering Gemini Agents (Python Multimodal Agents Playlist)*
- **Subscribe Element (Bottom Right):** `@learnaiwithhappy`

### 4.6 Vertical Shorts Descriptions (`9:16`)
- **`p2_short_01_nlm_ai`:**
  ```text
  One command—`nlm --ai`—prints a 1,068-line manual for all 37+ Gemini Notebook CLI & MCP tools (55 tools in v0.16.9). Save it into an Antigravity skill (`~/.gemini/antigravity-cli/skills/nlm-cli/SKILL.md`) so your coding agent masters your entire Gemini Notebook library without burning context tokens.

  Repo: https://github.com/jacob-bd/gemini-notebook-mcp-cli
  Watch the full Part 2 Terminal & MCP Guide on @learnaiwithhappy! #GeminiNotebook #MCP #Antigravity #GoogleAIPro
  ```
- **`p2_short_02_agy_guide`:**
  ```text
  Stop guessing Antigravity CLI flags from outdated posts. Open `agy` and run `/antigravity-guide` for an always-current cheat sheet covering `/grill-me`, `/plan`, `/schedule`, and MCP servers right inside your terminal.

  Google Antigravity Skills Lab: https://www.skills.google/focuses/163036
  Watch the full Part 2 walkthrough on @learnaiwithhappy! #GoogleAntigravity #AICoding #Terminal #LearnAIWithHappy
  ```
- **`p2_short_03_dual_pool`:**
  ```text
  Google AI Pro ($19.99/mo) unlocks BOTH native Gemini models AND Claude Sonnet/Opus 5.5 inside Google Antigravity—running on two completely separate 5-hour & weekly quota pools! Flip to Claude for heavy coding sprints and Gemini for multimodal video QA.

  Watch the full Part 2 Terminal & MCP Guide on @learnaiwithhappy! #GoogleAIPro #Antigravity #Claude #Gemini
  ```

---

## 5. YouTube CLI Upload Commands (`--privacy unlisted` Only)

> **Important Notes:**
> - **Do NOT upload publicly without explicit user approval.** Keep `--privacy unlisted` until Ben reviews the rendered video in YouTube Studio.
> - **Update `[INSERT PART 1 VIDEO URL]` first** in `episode_part2.json` (or replace it inline in `$desc`) before running the upload command.
> - **Custom Thumbnail Requirement:** Uploading `--thumbnail` requires phone-verified **Intermediate features** enabled on `@learnaiwithhappy` in YouTube Studio (otherwise `youtube_cli.py` catches the API error and prints `Thumbnail skipped`).

### Upload Main 16:9 Master (`--privacy unlisted`)
```powershell
$meta = (Get-Content -Raw -Encoding UTF8 C:\Users\benso\source\repos\learn-ai-with-happy\applied-ai-engineering\my-killer-ai-setup\episode_part2.json | ConvertFrom-Json).metadata
$part1Url = "https://youtu.be/<PART_1_VIDEO_ID>"
$desc = $meta.description.Replace("[INSERT PART 1 VIDEO URL]", $part1Url)
$tags = $meta.tags -join ","

& "C:\Users\benso\AppData\Local\Python\bin\python.exe" C:\Users\benso\knowledge\scripts\youtube_cli.py upload `
  --file C:\Users\benso\source\repos\learn-ai-with-happy\applied-ai-engineering\my-killer-ai-setup\output\track1_part2_terminal_mcp_bridge_master_16x9.mp4 `
  --title $meta.youtube_title `
  --description $desc `
  --tags $tags `
  --category 27 `
  --privacy unlisted `
  --thumbnail C:\Users\benso\source\repos\learn-ai-with-happy\applied-ai-engineering\my-killer-ai-setup\output\track1_part2_terminal_mcp_bridge_thumbnail_1280x720.png
```

### Upload the 3 Master Vertical Shorts (`--privacy unlisted`)
```powershell
$meta = (Get-Content -Raw -Encoding UTF8 C:\Users\benso\source\repos\learn-ai-with-happy\applied-ai-engineering\my-killer-ai-setup\episode_part2.json | ConvertFrom-Json).metadata

& "C:\Users\benso\AppData\Local\Python\bin\python.exe" C:\Users\benso\knowledge\scripts\youtube_cli.py upload `
  --file C:\Users\benso\source\repos\learn-ai-with-happy\applied-ai-engineering\my-killer-ai-setup\output\p2_short_01_nlm_ai_master_9x16.mp4 `
  --title "1 Command Teaches Your AI 55 Gemini Notebook Tools (nlm --ai) #Shorts" `
  --description $meta.shorts_descriptions.p2_short_01_nlm_ai `
  --tags "Gemini Notebook,nlm MCP,Antigravity,Google AI Pro,Shorts" `
  --category 27 --privacy unlisted

& "C:\Users\benso\AppData\Local\Python\bin\python.exe" C:\Users\benso\knowledge\scripts\youtube_cli.py upload `
  --file C:\Users\benso\source\repos\learn-ai-with-happy\applied-ai-engineering\my-killer-ai-setup\output\p2_short_02_agy_guide_master_9x16.mp4 `
  --title "Stop Guessing Antigravity Flags — Run /antigravity-guide #Shorts" `
  --description $meta.shorts_descriptions.p2_short_02_agy_guide `
  --tags "Google Antigravity,agy CLI,antigravity-guide,AI Coding,Shorts" `
  --category 27 --privacy unlisted

& "C:\Users\benso\AppData\Local\Python\bin\python.exe" C:\Users\benso\knowledge\scripts\youtube_cli.py upload `
  --file C:\Users\benso\source\repos\learn-ai-with-happy\applied-ai-engineering\my-killer-ai-setup\output\p2_short_03_dual_pool_master_9x16.mp4 `
  --title "Gemini + Claude 5.5 in 2 Separate Quota Pools (Google AI Pro) #Shorts" `
  --description $meta.shorts_descriptions.p2_short_03_dual_pool `
  --tags "Google AI Pro,Antigravity,Claude Sonnet 5.5,Gemini,Shorts" `
  --category 27 --privacy unlisted
```
