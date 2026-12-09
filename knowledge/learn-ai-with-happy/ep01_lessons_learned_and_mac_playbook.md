---
okf_version: "0.2"
type: Playbook
title: "Video #1 Lessons Learned & Cross-OS Mac Replication Playbook (@LearnAIwithHappy)"
description: "Hard-won production lessons, visual craft rules, Playwright/FFmpeg/TTS/YouTube API pitfalls, and step-by-step MacBook setup to replicate the Dark-Mode Excalidraw episode pipeline across Windows and macOS."
tags: [youtube-os, excalidraw, lessons-learned, mac-sync, playwright, ffmpeg, youtube-api, chirp3]
status: active
timestamp: 2026-12-08T18:50:00-08:00
---

# Video #1 Lessons Learned & Mac Replication Playbook

Distilled from building, auditing, and staging **Public Video #1** (`3 Letters That Fixed My AI Memory & Token Problem` — `rYPmduvHs_k` on `@LearnAIwithHappy`, `UC7kfCsqqwIcAUk21EXi4j1w`) so **Windows and macOS** produce future episodes (**Google AI Workflow Masterclass** onward) faster, cleaner, and with zero repeat bugs.

---

## 1. What Worked (Locked Standard for All Future Episodes)
* **Visual Identity:** **Dark-Mode Self-Sketching Excalidraw (`Rough.js` on `#0C0E12` True Matte Obsidian dot-grid)** with pure crisp **WHITE (`#FFFFFF`)** titles and high-contrast accents (`#38BDF8` cyan, `#4ADE80` green, `#FBBF24` amber, `#F87171` coral).
* **Draw Real Objects, Never Plain Text Boxes:** Sketch recognizable metaphors (desktop monitor + PC tower, open MacBook, spiral calendar, stopwatch, tabbed IDE window, puffy GitHub cloud, stacked folders, overflowing bucket, dizzy robot).
* **Per-Scene Exact Audio Sync:** Generate 1 audio file per scene (`s01`…`s14`), calculate every animation cue from exact spoken word-position ratios (`word_index / total_words`), and animate elements in exact spoken order.
* **Progressive Focus:** On two-part scenes, dim the finished top half to `~32%` opacity when shifting to the bottom half, then restore both at the end.
* **Audio Mix & Mastering:** Mix narration with a warm minimal `90 BPM` lo-fi tech pulse (`-22 dB`) + crisp upward pop SFX on intro reveals and every scene cut using `amix=inputs=2:duration=first:dropout_transition=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11`.
* **Viral Retention Mechanics:**
  * Zero dead air at `0:00` (instant visual reveal + pop SFX).
  * Keep any roadmap/agenda slide under `12–15s` so real teaching begins before `0:55`.
  * Plant a spoken + on-screen **mid-roll comment question** around the `40–50%` mark.
  * End with a tight cliffhanger teasing the next episode + Like/Subscribe/Bell CTA.
  * Run a full multimodal watch-through via `aistudio_cli.py` on the finished `.mp4` before staging `unlisted`.
* **Local Review Studio (`scripts/excalidraw_studio.py` on `:8768`):** Instant browser review of the full master, dynamic manifest-driven chapter jump buttons, individual scene cards, and 3 Test & Compare thumbnails.
* **Stack Before Going Public:** Stage 3–4 episodes `unlisted` first so Day-1 viewers can binge via End Screens and launch pressure stays zero.

---

## 2. Hard-Won Pitfalls & Permanent Fixes (Never Hit Twice)

| Area | Pitfall We Hit | Permanent Fix |
| :--- | :--- | :--- |
| **Playwright Chrome** | Default `p.chromium.launch()` fails (no headless shell); reusing one `page.set_content()` across multiple PNGs throws `Identifier 'svg' has already been declared` and silently drops `Rough.js` drawings. | Always launch `p.chromium.launch(channel="chrome", headless=True)` and open a **fresh `browser.new_page()`** per static screenshot/thumbnail. |
| **GitHub Captures** | `wait_until="networkidle"` times out on GitHub; personal handle (`bsookying`) leaked in git commit author and in GitHub's bottom-right `Contributors` sidebar. | Use `wait_until="load"` + `wait_for_timeout(1800)`; author public repo commits as `Learn AI with Happy` (`learnaiwithhappy@users.noreply.github.com`); strip `Contributors` / personal-handle DOM blocks before screenshot; wrap in sleek dark browser bezel with calm `0.7s` FFmpeg `xfade` and **always inspect the PNG via `read_file`**. |
| **FFmpeg Rendering** | Dynamic per-frame `w`/`h` in `crop` fails; overwriting an `.mp4` open in Chrome throws `Permission denied` on Windows; `amix` without `normalize=0` crushes the music bed. | Use `zoompan` (`100% → 106%`) for gentle slow camera pushes; increment master versions (`v10`, `v11`, `v12`); always pass `normalize=0` to `amix` before `loudnorm`. |
| **TTS & Script Polish** | `Chirp 3: HD` mispronounced `YAML`, stuttered on `"A... I"`, read `~/knowledge/index.md` literally (`"tilde slash..."`), and called custom skills `/wrapup` slash commands. | Use phonetic `"Yammel"` in TTS text (keep `YAML` on screen); avoid em-dashes before `"AI"`; use plain English (`"your master knowledge index"`, `"our free OKF starter repository"`, `"wrap up"` skill); switch to **real mic voiceover** starting Video #2 for lowest YPP risk. |
| **YouTube API & Brand Channel** | Passing `prompt="select_account consent"` triggers a Google OAuth bug that drops Brand Account selection back to the personal channel (`UC_gtuQokSMEbLftTsFqXPFw`). Multi-account Chrome caused `youtube.com/verify` to loop `"already verified"`. Raw `<` or `>` characters in descriptions trigger `invalidDescription` (`400`). | Always use `prompt="consent"` (never `select_account`); enforce a hard Channel ID safety guard (`UC7kfCsqqwIcAUk21EXi4j1w`); use single-account Chrome Incognito for Brand Channel phone verification; use Unicode `→` instead of `->` / `<>` in YouTube descriptions. |
| **Thumbnails** | Spelling out `O · K · F` when the title says `"3 Letters"` closes the curiosity gap; flat text boxes look dull. | Test distinct visual hooks in YouTube **Test & Compare** (e.g., mystery `? · ? · ?`, neon `O · K · F` + `ZERO AI AMNESIA` + 3 files, visual `48K → 2K` bucket/folder, dizzy robot). |

---

## 3. MacBook Setup & Cross-OS Replication Checklist

Everything in this pipeline (`Playwright`, `Rough.js`, `imageio-ffmpeg`, `Chirp 3: HD TTS`, `aistudio_cli.py`, `youtube_cli.py`, and `excalidraw_studio.py`) is **100% cross-platform Python** and runs identically on macOS Apple Silicon and Windows.

### Step 1: Pull Your Portable AGY Setup & Knowledge Base
```bash
python3 ~/knowledge/scripts/sync_agy.py pull --with-plugins
```
*(Syncs `GEMINI.md`, `wrapup` & `okf-init` skills, MCP configs, and all of `~/knowledge/`—including this playbook.)*

### Step 2: Pull the Channel Repo (`learn-ai-with-happy`)
```bash
cd ~/source/repos/learn-ai-with-happy && git pull origin main
```
*(Or `git clone https://github.com/bsookying/learn-ai-with-happy.git ~/source/repos/learn-ai-with-happy` if not cloned yet.)*

### Step 3: Copy Local-Only Secrets (Never in Git)
Securely transfer these 5 files from Windows into macOS (via `scp` over local LAN):
* `~/.gemini/youtube_client_secret.json`
* `~/.gemini/youtube_token.json` *(already bound to `@LearnAIwithHappy` `UC7kfCsqqwIcAUk21EXi4j1w`!)*
* `~/.gemini/tts_token.json`
* `~/.gemini/aistudio.env`
* `~/.gemini/config/.mcp_secrets.json` *(then re-run `python3 ~/knowledge/scripts/sync_agy.py pull` to hydrate `mcp_config.json`)*

### Step 4: One-Time Mac Python `.venv` & Browser Dependencies
Ensure **Google Chrome** is installed in `/Applications/Google Chrome.app`, then create a project `.venv` (macOS blocks global `pip3`):
```bash
cd ~/source/repos/learn-ai-with-happy
python3 -m venv .venv
source .venv/bin/activate
pip install playwright imageio-ffmpeg google-api-python-client google-auth-oauthlib google-genai
```
*(No need to run `playwright install chromium` — `scripts/excalidraw_episode_kit.py` uses `channel="chrome"`, which drives your installed Mac Chrome directly!)*

### Step 5: Verify Everything Works on Mac (30-Second Smoke Test)
```bash
python3 ~/source/repos/learn-ai-with-happy/scripts/youtube_cli.py auth
python3 ~/knowledge/scripts/aistudio_cli.py test
```
* Confirm `youtube_cli.py auth` prints **`LearnAIwithHappy (@learnaiwithhappy)` · `UC7kfCsqqwIcAUk21EXi4j1w`**.
* Confirm `aistudio_cli.py test` prints **`GOOGLE AI STUDIO CONNECTED`**.
* Open any episode review studio on Mac with `python3 ~/source/repos/learn-ai-with-happy/scripts/excalidraw_studio.py` → `http://127.0.0.1:8768`.

---

## 4. Fast-Start Prompt on Your MacBook
When you open Antigravity on your MacBook to start **My Killer AI Setup — Part 1**, just say:
> *"Catch me up and read `~/knowledge/learn-ai-with-happy/ep01_lessons_learned_and_mac_playbook.md`. Let's start My Killer AI Setup — Part 1 using our locked Dark-Mode Excalidraw pipeline."*
