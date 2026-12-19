---
type: Playbook
title: YouTube Channel Private Ops & Mac Replication (@learnaiwithhappy)
description: Private channel IDs, Google Cloud OAuth project details, uploaded video registry, and Mac setup steps for @learnaiwithhappy.
tags: [youtube, ops, oauth, mac-sync, learnaiwithhappy]
timestamp: 2026-11-27T10:26:00-08:00
---

# YouTube Channel Private Ops (`@learnaiwithhappy`)

*Public brand assets & sanitized CLI live in [`learn-ai-with-happy/docs/youtube_channel_setup.md`](file:///C:/Users/benso/source/repos/learn-ai-with-happy/docs/youtube_channel_setup.md).*

## Account & API Identifiers (Private)
* **Active Channel:** `LearnAIwithHappy` (`@learnaiwithhappy`)
* **Channel ID:** `UC7kfCsqqwIcAUk21EXi4j1w`
* **Studio URL:** `https://studio.youtube.com/channel/UC7kfCsqqwIcAUk21EXi4j1w`
* **Personal Channel (separate, unused for brand):** `Learning AI with Happy` (`UC_gtuQokSMEbLftTsFqXPFw`)
* **Google Cloud OAuth Project:** `yt-manager` (Project Number `25285982070`, Desktop OAuth client, `bensookying@gmail.com` added under *Audience → Test users*, `$10/mo` billing budget set)
* **Enabled APIs on `yt-manager`:** `YouTube Data API v3` + `YouTube Analytics API` + `YouTube Reporting API` + `Cloud Text-to-Speech API` (`Chirp 3: HD` — `1M chars/mo` free tier; requires OAuth, not plain API keys)
* **TTS CLI (`~/knowledge/scripts/tts_cli.py`):** Default voice `en-US-Chirp3-HD-Charon` (swappable via `tts_cli.py voices` / `--voice <name>` when ready to audition other voices)
* **Local Secret Paths (NEVER commit to Git):**
  * Windows: `C:\Users\benso\.gemini\youtube_client_secret.json`, `youtube_token.json`, `tts_token.json`, `aistudio.env`, `C:\Users\benso\.youtube-mcp\client_secret.json`, `C:\Users\benso\.youtube-mcp\token.json`
  * macOS: `~/.gemini/youtube_client_secret.json`, `youtube_token.json`, `tts_token.json`, `aistudio.env`, `~/.youtube-mcp/client_secret.json`, `~/.youtube-mcp/token.json`

## YouTube MCP Stack & OAuth Recovery
* **MCP Servers:**
  * **`youtube-studio-mcp` (`~/.gemini/mcp-venvs/youtube-studio`):** `43` tools for research, `0`-quota autocomplete suggestions, transcripts, comments & YouTube Analytics/Reporting APIs.
  * **`mcp-yt-studio` (`~/knowledge/scripts/yt_studio_mcp.py`):** Multi-channel (`@LearnAIwithHappy` default + `@beer-iq`) series queue (`~/knowledge/learn-ai-with-happy/episode_queue.json`), zero-quota pre-flight linter (`<>` / `->` sanitizer, `BJCP` ban on `@beer-iq`, OPSEC leak scan, YPP `8:30`, TTS traps, zero-`zoompan`), render status, `aistudio_cli.py` multimodal QA, and Brand-Channel-locked `unlisted` uploads (`confirm_live=False` dry-run default).
* **Unified Workflow & Safety Plugin:** Skill `~/.gemini/config/skills/yt-production-workflow/SKILL.md` + plugin `~/.gemini/config/plugins/yt-production-studio/rules/AGENTS.md` (synced via `sync_agy.py`).
* **OAuth Recovery (`NO CHANNEL` / `403 Forbidden` / Expired Token):** `youtube-studio-mcp`'s built-in `youtube_auth` omits `prompt="consent"`, which can skip the Brand Account selector and bind `token.json` to an account with no channel. If that ever happens or the token expires, run `.\knowledge\scripts\auth_youtube_mcp.bat` — it deletes stale `~/.youtube-mcp/token.json`, forces `prompt="consent"`, asserts `UC7kfCsqqwIcAUk21EXi4j1w` (`@LearnAIwithHappy`), and verifies the Analytics API.

## Uploaded Videos Registry
| Video | ID | URL | Studio Edit | Notes |
| :--- | :--- | :--- | :--- | :--- |
| AI Agent Builder Bootcamp — 2-Minute Start Here Overview | `lAUQLlpouUo` | `https://youtu.be/lAUQLlpouUo` | `https://studio.youtube.com/video/lAUQLlpouUo/edit` | Embedded in `bsookying/ai-bootcamp` `README.md` |
| 3 Letters That Fixed My AI Memory & Token Problem (OKF Video #1 / Buffer #1) | `jDKuS53OJro` | `https://youtu.be/jDKuS53OJro` | `https://studio.youtube.com/video/jDKuS53OJro/edit` | Staged `unlisted` on `@LearnAIwithHappy` (`UC7kfCsqqwIcAUk21EXi4j1w`); V20 metadata & `thumb_D_neon_okf.jpg` synced (`09:59`) |
| GitHub for AI Beginners: Save, Undo & Sync Any Project (Buffer #2) | `vt28NFUxF9I` | `https://youtu.be/vt28NFUxF9I` | `https://studio.youtube.com/video/vt28NFUxF9I/edit` | Staged `unlisted` on `@LearnAIwithHappy` (`UC7kfCsqqwIcAUk21EXi4j1w`); `ep02_github_draft_v1.mp4` (`11:09`) + `thumb_A_win_mac_git.png` |
| How Prompt Injection Poisons AI Memory (& 3 Guardrails) (Buffer #3) | `6Fm_77oAZZk` | `https://youtu.be/6Fm_77oAZZk` | `https://studio.youtube.com/video/6Fm_77oAZZk/edit` | Staged `unlisted` on `@LearnAIwithHappy` (`UC7kfCsqqwIcAUk21EXi4j1w`); `ep03_memory_defense_master_v1.mp4` (`11:41`) + `thumb_A_hidden_pdf_trap.png` |
| Connect Your AI Agent to Free Cloud Python (Colab MCP) (Buffer #4) | `rKfKGE_VGEg` | `https://youtu.be/rKfKGE_VGEg` | `https://studio.youtube.com/video/rKfKGE_VGEg/edit` | Staged `unlisted` on `@LearnAIwithHappy` (`UC7kfCsqqwIcAUk21EXi4j1w`); `ep01_colab_draft_v3.mp4` (`09:54`) + `thumb_A_free_cloud_python.png` |

## Replicating on macOS
1. Copy secret/token files securely via `scp` over LAN (copying `token.json` and `youtube_token.json` carries over the `@LearnAIwithHappy` Brand Account grant with **zero browser re-auth** needed):
   - `~/.youtube-mcp/client_secret.json` & `~/.youtube-mcp/token.json`
   - `~/.gemini/youtube_client_secret.json` & `~/.gemini/youtube_token.json`
2. Run `uv venv --python 3.12 ~/.gemini/mcp-venvs/youtube-studio && uv pip install --python ~/.gemini/mcp-venvs/youtube-studio/bin/python youtube-studio-mcp` (also ensure `google-api-python-client` & `google-auth-oauthlib` are available for `python3`).
3. Run `python3 ~/knowledge/scripts/sync_agy.py pull` to hydrate `GEMINI.md`, the `yt-production-workflow` skill, the `yt-production-studio` plugin rules, and POSIX `mcp_config.json` automatically.
