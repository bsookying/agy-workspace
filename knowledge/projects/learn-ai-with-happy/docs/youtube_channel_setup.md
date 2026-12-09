---
type: Guide
title: Learn AI with Happy — YouTube Channel Setup & Branding
description: Brand kit, visual assets, channel copy, SEO keywords, and sanitized YouTube Data API v3 CLI setup for @learnaiwithhappy.
tags: [youtube, branding, channel-setup, api, automation]
timestamp: 2026-11-27T16:53:00-08:00
---

# Learn AI with Happy — YouTube Channel Setup & Branding

Canonical reference for the **`@learnaiwithhappy`** YouTube channel branding, visual assets, and local API uploader workflow.

---

## 1. Channel Identity & Copy

* **Channel Name:** `Learn AI with Happy`
* **Handle:** `@learnaiwithhappy` (`https://www.youtube.com/@learnaiwithhappy`)
* **Banner Tagline:** `Easy-to-follow labs. Build real AI skills. Build your Portfolio.`
* **Banner Topic Pills:** `AI Agents` · `Antigravity + Claude Code` · `Applied Learning` *(rendered on current `youtube_banner.png`; Part 2 covers Gemini + Claude 5.5 inside Antigravity)*
* **Channel Description:**
  > Learn AI the practical, hands-on way—no computer science degree required.
  >
  > On Learn AI with Happy, we build real AI agents, explore tools like Antigravity, Claude Code, MCP, and Gemini Notebook (formerly NotebookLM), and run lightweight hands-on cybersecurity & container labs—all explained in plain English so you can level up your skills, build a real portfolio, and break into tech.
  >
  > New walkthroughs, GitHub templates, and step-by-step labs—grab a drink and let's build.
  *(Note: if live YouTube Studio copy has not yet been re-pushed via `youtube_cli.py`, update it after your next upload review.)*
* **Channel SEO Keywords:** `"learn AI" "AI agents" Antigravity "Claude Code" NotebookLM "Gemini Notebook" "Google AI Pro" nlm MCP "AI bootcamp" "MITRE Caldera" "cybersecurity lab" Podman "AI career"`

---

## 2. Visual Brand Assets (`docs/brand/`)

| Asset | File | Dimensions & Spec |
| :--- | :--- | :--- |
| **Channel Banner** | [`docs/brand/youtube_banner.png`](./brand/youtube_banner.png) | `2560×1440` PNG, warm amber + charcoal palette, all text & mascot centered inside YouTube's `1546×423` mobile/desktop safe zone |
| **Profile Picture** | [`docs/brand/avatar_circle_safe.png`](./brand/avatar_circle_safe.png) | `800×800` PNG with seamless charcoal padding so zero artwork clips inside YouTube's circular crop |
| **Video Watermark** | [`docs/brand/watermark_150.png`](./brand/watermark_150.png) | `150×150` PNG (exact YouTube recommended watermark size, set to *Entire video*) |

---

## 3. YouTube Data API v3 CLI (`scripts/youtube_cli.py`)

We use [`scripts/youtube_cli.py`](../scripts/youtube_cli.py) to authenticate locally, inspect channel status, list uploads, and upload videos/banners without storing any secrets inside Git.

### Local Secret Paths (Never Committed to Git)
* `~/.gemini/youtube_client_secret.json` — OAuth 2.0 Desktop App client JSON downloaded from Google Cloud Console (*YouTube Data API v3* enabled, personal Gmail added under *Test users*).
* `~/.gemini/youtube_token.json` — Cached OAuth refresh token created on first login.

### Quick Commands
```bash
# Install dependencies (once per machine)
pip install google-api-python-client google-auth-oauthlib

# Authenticate via browser & verify channel
python scripts/youtube_cli.py auth

# List uploaded videos
python scripts/youtube_cli.py list

# Upload a video (with optional thumbnail if channel is phone-verified)
python scripts/youtube_cli.py upload \
  --file path/to/video.mp4 \
  --title "Your Video Title" \
  --description "Your description" \
  --privacy unlisted
```

### API Notes
* **Profile Picture & Homepage Shelves:** YouTube Data API v3 intentionally does not expose endpoints for channel avatars or homepage layout shelves—update those directly in **YouTube Studio → Customization → Profile / Home tab**.
* **Custom Thumbnails via API:** Requires one-time phone verification under **YouTube Studio → Settings → Channel → Feature eligibility → Intermediate features**.
* **Unverified App Visibility:** While the Google Cloud OAuth app is in *Testing* mode, verify uploaded video visibility in YouTube Studio before sharing links publicly.

---

## 4. Gemini Notebook CLI & MCP Bridge (`nlm` / `notebooklm-mcp-cli`)

For our 2-Part Google AI Pro mini-series ([`applied-ai-engineering/my-killer-ai-setup/README.md`](../applied-ai-engineering/my-killer-ai-setup/README.md)), we bridge **Gemini Notebook (formerly NotebookLM)** into Antigravity using the community-maintained **`notebooklm-mcp-cli`** package (`v0.16.9`, [`jacob-bd/gemini-notebook-mcp-cli`](https://github.com/jacob-bd/gemini-notebook-mcp-cli)):

* **CLI + MCP Server:** `nlm` CLI + `gemini-notebook-mcp` exposing **55 MCP tools across 16 groups** (expanded from 37 in earlier releases).
* **Self-Documenting Agent Skill:** `nlm --ai` outputs a 1,068-line structured agent manual, distilled into `~/.gemini/antigravity-cli/skills/nlm-cli/SKILL.md` (`references/nlm_ai_manual.md`), and `nlm setup add antigravity` registers the MCP server automatically.
* **Human-Only Auth Gate (`nlm login`):** Authentication uses local Chromium browser cookies stored outside Git. A human operator runs `nlm login` once in an interactive terminal; coding agents **never** invoke `nlm login` and only verify status via `nlm login --check`.
* **Production Pipeline Cross-Reference:** Video drafts, thumbnails, and scripts for the series are rendered via [`scripts/produce_track1.py`](../scripts/produce_track1.py), previewed in [`scripts/studio_viewer.py`](../scripts/studio_viewer.py) (`127.0.0.1:8767`), and exported to Google Drive via [`scripts/export_scripts_docx.py`](../scripts/export_scripts_docx.py).
