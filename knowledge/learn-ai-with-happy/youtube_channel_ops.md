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
* **Enabled APIs on `yt-manager`:** `YouTube Data API v3` + `Cloud Text-to-Speech API` (`Chirp 3: HD` — `1M chars/mo` free tier; requires OAuth, not plain API keys)
* **TTS CLI (`~/knowledge/scripts/tts_cli.py`):** Default voice `en-US-Chirp3-HD-Charon` (swappable via `tts_cli.py voices` / `--voice <name>` when ready to audition other voices)
* **Local Secret Paths (NEVER commit to Git):**
  * Windows: `C:\Users\benso\.gemini\youtube_client_secret.json`, `youtube_token.json`, `tts_token.json`, `aistudio.env`
  * macOS: `~/.gemini/youtube_client_secret.json`, `youtube_token.json`, `tts_token.json`, `aistudio.env`

## Uploaded Videos Registry
| Video | ID | URL | Studio Edit | Notes |
| :--- | :--- | :--- | :--- | :--- |
| AI Agent Builder Bootcamp — 2-Minute Start Here Overview | `lAUQLlpouUo` | `https://youtu.be/lAUQLlpouUo` | `https://studio.youtube.com/video/lAUQLlpouUo/edit` | Embedded in `bsookying/ai-bootcamp` `README.md` |
| 3 Letters That Fixed My AI Memory & Token Problem (OKF Video #1) | `jDKuS53OJro` | `https://youtu.be/jDKuS53OJro` | `https://studio.youtube.com/video/jDKuS53OJro/edit` | Staged `unlisted` on `@LearnAIwithHappy` (`UC7kfCsqqwIcAUk21EXi4j1w`); Final Locked Master V20 (`09:59`, Ep 2 GitHub outro) + full Show Notes + neon OKF thumbnail |

## Replicating on macOS
1. Copy `youtube_client_secret.json` securely to `~/.gemini/youtube_client_secret.json`.
2. Run `pip3 install google-api-python-client google-auth-oauthlib`.
3. Run `python3 ~/knowledge/scripts/youtube_cli.py auth` once to generate `~/.gemini/youtube_token.json`.
