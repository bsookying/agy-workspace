---
name: youtube-release-ops
description: >-
  Channel-agnostic YouTube Showrunner and Release Operations skill. Activate
  whenever managing the video release pipeline, updating episode status,
  running pre-publish QA and OPSEC checklists, preparing YouTube metadata/chapters/
  Shorts/End-Screens, staging unlisted uploads, or running 48-hour post-publish
  CTR and retention reviews for @learnAIwithHappy, @beer-iq, or any channel.
---

# YouTube Release Operations (Showrunner & Conveyor Belt)

Use this skill to move YouTube episodes predictably from **Idea → Packaged → Script Locked → Visuals & Voice → Master QA → Staged Unlisted → Scheduled/Public → 48h Review** with zero dropped details and zero accidental public publishes.

Always read the target channel's pipeline and ops docs first:
* **`@learnAIwithHappy`:** `~/knowledge/learn-ai-with-happy/episode_queue.json` *(machine-readable source of truth)*, `release_pipeline.md`, `brand_bible.md`, `youtube_channel_ops.md`
* **`@beer-iq`:** `~/marketing/YOUTUBE_PLAYLIST_GUIDE.md` + `youtube-manager` skill
* **Production engineering details:** Pair with `youtube-studio-production` skill during `3. rendered` (Visuals & Voice).

---

## 1. Non-Negotiable Operational Guardrails

1. **Strict Human-in-the-Loop Publish Gate:**
   * Staging uploads as **`unlisted`** or **`private`** is safe when requested.
   * **NEVER** switch a video to **`public`**, schedule a public release date, or overwrite live public metadata without presenting the complete Pre-Flight Summary (Title, Channel ID, Thumbnail preview, Description, Chapters, Shorts links, Target Publish Time) and receiving explicit user approval.
2. **Channel ID Verification Guard:**
   * Before any YouTube API upload or metadata update, verify the exact authenticated Channel ID (`UC7kfCsqqwIcAUk21EXi4j1w` for `@learnAIwithHappy`; `UCrTevOZsL_xuQrvEWRaHciw` for `@beer-iq`) so nothing ever uploads to a personal channel.
3. **WIP Limit Enforcement (Max 2 Active Episodes):**
   * Before pulling a new idea from `Parked Backlog`, check `release_pipeline.md`. If 2 episodes are already in stages `1`–`4`, finish or stage one to `5. Staged Unlisted` first.
4. **Stack Before Going Public (New Channel Rule):**
   * Keep at least **2–3 finished episodes staged `unlisted`** ahead of public drops so End Screens always link to a real next video and publishing never becomes a last-minute scramble.

---

## 2. Stage-by-Stage Conveyor Belt

| Stage | Exit Gate Required to Advance |
| :--- | :--- |
| **`0. Backlog`** | Idea logged with 1-line hook and target playlist lane. |
| **`1. Packaged`** | `youtube-brand-strategist` Packaging-First check passed: Title, 3 Thumbnail concepts, CCN Fit, and 0–30s Hook approved by user. |
| **`2. Script Locked`** | Narration reviewed one section at a time, spoken-text pronunciation cleaned, 45% comment question & End-Screen bridge written, and 2–3 Shorts cutpoints marked. |
| **`3. Visuals & Voice`** | Excalidraw sketches + Playwright/CDP captures complete (OPSEC blurred & inspected via `read_file`), voice generated (`Chirp 3: HD` or `ElevenLabs`), and master `.mp4` + 2–3 `9:16` Shorts + 2–3 `1280x720` PNG thumbnails rendered. |
| **`4. Master QA`** | Full multimodal watch-through completed via `aistudio_cli.py`, audio mastered to `-14 LUFS` (music `-22` to `-24 dB`, zero dead air at `0:00`), and OPSEC audit signed off. |
| **`5. Staged Unlisted`** | Uploaded `unlisted` to verified Channel ID with full description, `00:00` chapters, pinned-comment draft, 2–3 thumbnails ready for *Test & Compare*, End Screen target assigned, and Shorts staged. |
| **`6. Scheduled / Public`** | User explicitly approved Pre-Flight Summary; video scheduled or published live; pinned comment posted; companion GitHub/website links verified live. |
| **`7. 48h Review`** | 48-hour CTR, 30s retention, and average % viewed logged in `release_pipeline.md` with 1 concrete action taken. |

---

## 3. Pre-Publish Quality & Metadata Checklist

Run this checklist before moving any episode from `4. Master QA` → `5. Staged Unlisted` → `6. Scheduled / Public`:

* **Video & Audio:**
  * [ ] `0:00` opens immediately with visual reveal + pop SFX (zero dead air).
  * [ ] Audio mastered at `-14 LUFS`, music bed ducked (`-22` to `-24 dB`, `normalize=0`), silence trimmed `<0.3s`.
  * [ ] Visual pacing shifts every `5–15s` with legible text on mobile.
  * [ ] Full watch-through completed via `aistudio_cli.py` with zero desync or audio glitches.
* **OPSEC & Compliance:**
  * [ ] Zero personal emails, avatars, API keys, LAN IPs, or personal GitHub handles leaked on screen.
  * [ ] Public companion repo commits authored under channel identity (`Learn AI with Happy` for `@learnAIwithHappy`).
  * [ ] Altered/synthetic audio disclosure checked if applicable for voice clone / TTS.
  * [ ] For `@beer-iq`: strict zero third-party certification trademark check passed.
* **Packaging & Metadata:**
  * [ ] Title matches locked Package; no raw `<` or `>` characters in YouTube description (use Unicode `→`).
  * [ ] `00:00` chapter timestamps verified against final master timeline.
  * [ ] Companion GitHub repo / website link placed above the fold in description + drafted for Pinned Comment.
  * [ ] `2–3` distinct `<2 MB` `1280×720` PNG thumbnails prepared for YouTube Studio *Test & Compare* (all pass `160px` squint test).
  * [ ] `2–3` vertical `9:16` Shorts (`45–60s`) rendered with burned-in captions and mapped to link back via YouTube **Related Video**.
  * [ ] End Screen wired to the next episode in the binge chain.

---

## 4. 48-Hour Post-Publish Analytics Feedback Loop

At **~48 hours post-publish**, pull YouTube Studio / Analytics metrics and log them in `release_pipeline.md`, then apply these concrete rules:

| Signal at 48 Hours | Diagnosis | Immediate Action |
| :--- | :--- | :--- |
| **CTR < 4.0%** *(impressions coming in, few clicks)* | Packaging / curiosity gap is weak. | Check *Test & Compare* winner; swap to stronger Thumbnail B/C or tighten title to sharper outcome/pain hook. |
| **30-Second Retention < 65%** | Hook didn't confirm thumbnail fast enough or had intro fluff. | Log exact drop second in `release_pipeline.md`; tighten `0:00–0:20` on the next episode before rendering. |
| **Sharp Mid-Video Cliff** | Static screen, pacing stall, or confusing jargon spike. | Inspect that timestamp; shorten static captures or insert an Excalidraw diagram beat in future templates. |
| **High Retention (>45% AVD) + Strong CTR (>5%)** | Winning format & audience fit! | Immediately queue a direct Part 2 / follow-up episode in `release_pipeline.md` and link End Screens both ways. |

---

## 5. Multi-Asset Release Wrap Template (Copy-Ready)

When wrapping an episode for `5. Staged Unlisted`, generate and save in the episode folder:
1. **`youtube_metadata.md`**: Final Title + 2 backup titles, Description (above-the-fold hook + companion link + `00:00` chapters + plain-English summary), Tags, Pinned Comment text, and End-Screen target URL.
2. **`shorts_plan.md`**: Exact start/end timestamps and vertical hook captions for `2–3` Shorts to drip out `Day +1`, `Day +4`, and `Day +8` after the flagship publishes.
3. **Pipeline Update**: Update `release_pipeline.md` with the video ID, stage, and exact next step.
