---
name: yt-production-workflow
description: >-
  Unified 7-stage end-to-end YouTube production workflow combining youtube-studio-mcp
  (research, 0-quota suggestions, transcripts, comments, analytics), mcp-yt-studio
  (series queue, pre-flight linter, render status, multimodal QA, guarded upload),
  nlm-cli, youtube-seo-optimizer, youtube-studio-production, and the Visual Thinker
  + stylized Rough.js stick-figure + smooth zero-zoompan standard for @LearnAIwithHappy
  and @beer-iq.
---

# Unified 7-Stage YouTube Production Workflow

This skill connects **research, Gemini Notebook grounding, script locking, visual storytelling, smooth rendering, multimodal QA, guarded staging, and retention-driven iteration** into one repeatable loop across Windows and macOS.

---

## 1. Channel Profiles & Hard Guardrails

| Profile Key | Channel Handle | Channel ID (Locked) | Default Category | Default Privacy | Channel-Specific Guardrails |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`learnai`** *(default)* | **`@LearnAIwithHappy`** | `UC7kfCsqqwIcAUk21EXi4j1w` | `28` (Science & Tech) | `unlisted` | Strip `bsookying`, `bensookying@`, local home paths, personal GitHub contributors sidebar, and API keys before any capture or publish. |
| **`beeriq`** | **`@beer-iq`** | `UCrTevOZsL_xuQrvEWRaHciw` | `26` (Howto & Style) | `unlisted` | **Strict Zero-Trademark Ban:** Never mention `BJCP` or imply certification endorsement. Use generic phrases (*"50-Point Pro Scoresheet"*, *"Panel Consensus"*). |
| **BLOCKED** | Personal Channel | `UC_gtuQokSMEbLftTsFqXPFw` | — | — | **Never upload or mutate here.** Always abort on channel mismatch. |

---

## 2. MCP & Skill Routing Table

| Capability | Primary Server / Skill | Key Tools / Commands | Safety Rule |
| :--- | :--- | :--- | :--- |
| **Discovery, Search & Comments** | `youtube-studio-mcp` | `youtube_search_suggestions` *(0 quota)*, `youtube_search`, `youtube_trending`, `youtube_list_comments` | Prefer `youtube_search_suggestions` first; `youtube_search` costs `100` quota units/call. |
| **Transcripts & Captions** | `youtube-studio-mcp` | `youtube_get_transcript`, `youtube_list_captions` | Pull competitor/reference transcripts directly; no paid scraper keys required. |
| **Channel Analytics & Retention** | `youtube-studio-mcp` | `youtube_analytics_overview`, `youtube_analytics_retention`, `youtube_analytics_traffic_sources`, `youtube_analytics_top_videos`, `youtube_analytics_top_shorts` | Read-only audit; requires Brand Channel owner OAuth in `~/.youtube-mcp/token.json`. |
| **Series Queue & Safe Staging** | `mcp-yt-studio` | `yt_series_queue`, `yt_episode_preflight`, `yt_render_status`, `yt_multimodal_qa`, `yt_safe_upload`, `yt_safe_metadata` | **Dry-run by default** (`confirm_live=False`), **Brand Channel ID lock**, **`unlisted`-first**. |
| **Notebook Research & Audio Brainstorm** | `nlm-cli` + `gemini-notebook-mcp` | `notebook_query`, `nlm source add`, `audio` / Mind Map | Keep raw docs in Gemini Notebook to save context-window tokens. |
| **SEO Packaging** | `youtube-seo-optimizer` | Keyword-researched title, chapters, description, tags | No Part/EP numbers in public titles; keep `<= 60` chars. |
| **Hand-Drawn Concepts** | `obsidian` MCP | `.excalidraw.md` two-sided concept boards | Sketch visually, export crisp `16:9` assets. |
| **Visual Rules & CDP Capture** | `youtube-studio-production` | Chrome CDP privacy-blur + `visual_engine.py` | Script-first lock; inspect every captured PNG via `read_file`. |

---

## 3. Complete 7-Stage Production Workflow

```text
1. Discover & Validate  ->  2. Research & Outline  ->  3. Script Lock Gate  ->  4. Visuals & Voice
       ^                                                                                |
       |                                                                                v
7. Publish & Feedback Loop  <-  6. Pre-Flight & Safe Stage  <-  5. Render & Multimodal QA
```

### Stage 1 — Discover & Validate
1. Run **0-quota** `youtube_search_suggestions` around the topic, then selective `youtube_search` for top-performing formats.
2. Call `youtube_list_comments` on top competitor videos to mine unanswered questions, confusion points, and exact viewer phrasing.
3. Log the validated pitch in `mcp-yt-studio` via `yt_series_queue(action="add", stage="idea", ...)`.
4. **Human Gate:** Pick the winning hook angle before drafting anything.

### Stage 2 — Research & Outline
1. Pull reference transcripts via `youtube_get_transcript` and push repos/docs into a **Gemini Notebook** (`nlm`).
2. Query facts headlessly (`notebook_query`) and optionally generate a quick **Audio Overview** or **Mind Map** to shape the story arc.
3. Build the **6-Beat Packaging Sheet** upfront:
   - **Standalone Title (`<= 60` chars):** `[Concrete Outcome or Threat] + [Specific Tool / Constraint]`. Never put `Part 1` or `EP01` in public titles (playlists/descriptions only).
   - **3 Distinct Thumbnail Hooks** upfront for YouTube Studio **Test & Compare** (`2–4` words max, preserve the curiosity gap — never spoil the answer in the thumbnail if the title withholds it).
   - **YPP Target Duration:** `8:30–12:00` (`>= 510s`) for long-form monetization, or dedicated `<= 60s` `9:16` Shorts.
   - **6-Beat Outline:**
     - `0:00–0:30` **Hook (Verbatim):** Instant `0:00` visual reveal (zero dead air, no *"welcome back"*), confirm the click (`0:05–0:15`), open a curiosity loop (`0:15–0:30`). Keep roadmap slides `< 12–15s` so real teaching begins before `0:55`.
     - **Body Beats:** Real UI/terminal demos + visual explainers every `5–8s`. Plant 1 spoken + on-screen **mid-roll comment question** around `40–50%`.
     - **Final `10s` Outro ("No-Goodbye" Bridge):** Never say *"thanks for watching"*; bridge directly into an End Screen teaser for the next video.
4. Update queue: `yt_series_queue(action="update", stage="research")`.

### Stage 3 — Script Lock Gate (Hard Human Approval)
1. Draft narration in plain human English + matching shot list, reviewed **one section at a time** (Hook → Beat 1 → ... → Outro).
2. **Dry Builder Humor Pass (`4–5` beats max per 10-min video):** Relatable builder pain, deadpan narration backed by a visual punchline, and honest 1-line asides — ~1 light beat every 2 minutes, never cheesy puns.
3. **TTS & Narration Polish (Dual-Engine: `Chirp 3: HD` Draft + `ElevenLabs eleven_v4` Master):**
   - Prefer **real mic voiceover** when recording live OBS/Resolve beats, or a **cloned host voice on ElevenLabs `eleven_v4`** (`ELEVENLABS_VOICE_ID`) once trained, to minimize YPP synthetic-content risk.
   - For `$0` **Chirp 3: HD** timing drafts (`tts_cli.py`), substitute phonetic `"Yammel"` for `YAML` in spoken text (`tts_text`), expand `~/` paths into plain English, and avoid `— AI` em-dashes before acronyms.
   - For **ElevenLabs `eleven_v4`** (`eleven_v4_text` + `scripts/elevenlabs_tts.py`), **never** use SSML `<break>` or XML `<phoneme>` tags (use restrained auditory `[audio tags]` like `[thoughtful]`, `[deadpan]`, `[short pause]`, ellipses `...`, CAPS emphasis, and inline `"/IPA/"` slashes with stress markers). Always preview character counts via `--dry-run` / `estimate` first and pass `--confirm-credits` only when authorized (`with_raw_response` logs `character-cost` to `output/.elevenlabs_cost_ledger.jsonl`).
4. **Hard Lock:** Zero browser captures, TTS generation, or video renders until the user approves the script and shot list (`stage="script_locked"`).

### Stage 4 — Visuals & Voice (Visual Thinker Standard)
Every scene and slide **must** obey the locked channel craft rules:

1. **Visual Thinker First (Zero Text-Slide Walls):**
   - For every beat, ask *"What picture explains this in 1 second?"* before adding any text.
   - Replace generic labeled boxes with concrete scenes, metaphors, and visual before/after stories.
2. **Stylized `Rough.js` Stick-Figure Dudes + Robot Cast:**
   - Use expressive hand-drawn stick-figure characters (scratching head confused, glaring at tangled wires/red errors, pointing at the clean fix, juggling Windows PC + MacBook, celebrating `"aha!"` moments) alongside recurring props like the dizzy `MEMORY: 0%` robot, overflowing token bucket, cracked laptop, and glowing cloud undo arc.
3. **Recognizable Official Product & Tool Logos:**
   - Embed crisp brand/tool logos (GitHub, Gemini, Claude, Antigravity, Obsidian, YouTube, Podman/Docker, etc.) inside scenes so viewers recognize the ecosystem at a glance instead of reading text labels inside squares.
4. **Matte Obsidian Palette & Sketch Typography:**
   - Canvas: **True Matte Obsidian (`#0C0E12`)** with subtle `#232733` dot-grid (`32px`), pure `#FFFFFF` headlines, and 4 high-contrast accents reserved strictly for focal points & flow arrows: **Cyan `#38BDF8`**, **Green `#4ADE80`**, **Amber `#FBBF24`**, **Coral `#F87171`**.
   - Fonts: `Architects Daughter` (hand-drawn titles/callouts) + `JetBrains Mono` (code/CLI).
5. **Exact Word-Ratio Sync & Progressive Focus:**
   - Generate 1 audio file per scene (`s01`…`sNN`) and compute animation triggers directly from exact spoken word position (`word_index / total_words`) — never guess percentages.
   - Use progressive focus dimming (`~32–35%` opacity on completed halves of multi-part scenes, restoring full opacity at scene wrap).
6. **Canonical Smooth Motion (Zero FFmpeg `zoompan`):**
   - **Never use FFmpeg `zoompan`** (integer pixel truncation causes visible staircase jitter on text/UI).
   - Always use **sub-pixel floating-point Pillow `AFFINE`** (`visual_engine.py` supersampled transforms) or **deterministic Chromium `window.__setProgress(p)` HTML/CSS/SVG** piped as raw RGB24 frames (`broll_explainer`).
   - Run automated DOM preflight (`<= 3 words` overlay badges, zero overflow/`NaN`/overlap, `9:16` Shorts safe zone `y: 140..1536`, `x <= 944`).
   - Frame live UI/GitHub screenshots in a dark browser bezel with calm `0.7s` crossfades; always capture Chrome CDP with automatic CSS privacy-blur (`filter: blur(8px)`) and inspect every PNG via `read_file` for OPSEC leaks and pixel-exact highlight boxes.
7. *(Optional Lean Recording Path)*: For talking/screen-demo episodes, drive **OBS Studio (`WebSocket v5`)** beat-by-beat (Mic Track 1, Desktop Track 2), export `.otio`/FCPXML timeline to **DaVinci Resolve Free**, and apply quick punch-in zooms every `10–20s`.

### Stage 5 — Render & Multimodal QA
1. **Audio Mastering:** Pair narration with a minimal `90 BPM` warm lo-fi pulse (`-22 dB`) and crisp upward pop SFX at `0:00` intro + scene transitions, rendered with `amix=normalize=0, loudnorm=I=-14:TP=-1.5:LRA=11`.
2. **Local Studio Review:** Inspect master playback, dynamic chapter jumps, per-scene cards, and all 3 **Test & Compare** thumbnails in `studio_viewer.py` (`:8767`) or `excalidraw_studio.py` (`:8768`), or run `yt_render_status(episode_dir)`.
3. **Multimodal Watch-Through QA:** Run `yt_multimodal_qa(video_path=..., mode="chapters")` (`aistudio_cli.py`) to extract exact `00:00` chapters, verify audio/visual sync, catch visual clipping/dead air, and identify 3 `25–45s` Shorts moments.
4. Update queue: `yt_series_queue(action="update", stage="qa_passed")`.

### Stage 6 — Pre-Flight & Safe Stage (`unlisted`)
1. Build the final SEO package using `youtube-seo-optimizer` (sanitizing `->` to Unicode `→`, avoiding raw `<` / `>`).
2. Run `yt_episode_preflight` (`mcp-yt-studio`) to verify zero blocking errors (trademarks, OPSEC/PII leaks, `<`/`>`, `> 2 MB` thumbnail, `16:9` PNG dimensions, `>= 510s` YPP target, TTS/motion warnings).
3. Run `yt_safe_upload(..., confirm_live=False)` to preview the exact API payload.
4. **Human Approval Gate:** Present exact title, description, tags, thumbnail, and privacy (`unlisted` default — stack `3–4` episodes `unlisted` before going public) to the user and upload **only** after explicit approval (`confirm_live=True`).
5. Update queue with returned `video_id` and `stage="staged_unlisted"`.

### Stage 7 — Publish & Feedback Loop
1. After human final checks in YouTube Studio (upload 3 Test & Compare thumbnails, wire End Screen matching the Beat 6 verbal bridge, pin CTA comment, verify sandbox disclaimers, flip `Unlisted -> Public`), update queue to `stage="public"`.
2. At **48h / 7d / 28d**, run `youtube_analytics_overview`, `youtube_analytics_retention`, `youtube_analytics_traffic_sources`, and `youtube_list_comments` (`youtube-studio-mcp`).
3. Feed retention drop-off timestamps, CTR winners, and new viewer comment questions directly back into **Stage 1** for the next episode and thumbnail iteration.
