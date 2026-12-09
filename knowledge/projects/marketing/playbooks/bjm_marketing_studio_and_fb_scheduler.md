---
type: Playbook
title: BJM Marketing Studio & Co-Founder Facebook Page Scheduler
description: Operational guide for running the unified BJM Marketing Studio (Facebook + YouTube), dual Ben & Steve approval gate, 4:5 card rendering, and Meta Graph API v21.0 scheduling.
resource: scripts/yt_studio_server.py
tags: [studio, facebook, youtube, scheduler, co-founder-workflow, meta-graph-api]
status: stable
generated:
  by: antigravity/v1.0
  at: 2026-11-20T23:48:00-08:00
---

# BJM Marketing Studio & Co-Founder Facebook Scheduler

Unified local browser cockpit (`http://127.0.0.1:8765`, **zero AI tokens**) for reviewing, approving, rendering, and scheduling **Beer Judge Mobile** Facebook Page posts, `4:5` video ads, external Homebrew Group discussions, and YouTube episodes across macOS and Windows.

---

## 1. Launching Studio (Mac & Windows)

```bash
# macOS / Linux
cd ~/marketing
./studio.sh          # Opens http://127.0.0.1:8765 (./yt_studio.sh also works as an alias)
```

```bat
:: Windows (Command Prompt / PowerShell)
cd C:\Users\benso\source\repos\marketing
studio.bat
```

---

## 2. Sidebar Architecture (`http://127.0.0.1:8765`)

### `📘 FACEBOOK`
1. **`📣 Ad Video Builder (4:5)`**: Edit scripts, preview TTS voiceovers (`Charon`) and `1080×1350` plates, re-render Concepts 1–3, or click **`➕ Stage in FB Queue`**.
2. **`📅 Page Queue & Scheduler`** (Default View — backed by [`campaigns/community-page/post_queue.json`](/campaigns/community-page/post_queue.json)):
   - **Left Column**: 4-Week `70/30` Post Playlist (`16` Page posts: `11` Brewer Community polls/tips/weekend pours + `5` Product feature drops) with live sign-off pills (`⚪ 0/2`, `🟡 1/2`, `🟢 2/2`, `📅 Sched`).
   - **Center Column**: **Realistic Facebook Mobile Feed Preview** displaying the exact 3-line mobile fold (clickable `…See more`), playable `4:5` video or interactive `◀ Prev / Next ▶` multi-card carousel, and auto-queued **First Comment** store-link bubble.
   - **Right Column**: Guardrail audit badge, **Dual Co-Founder Sign-Off (`Ben ✓ + Steve ✓`)**, date/time picker, **`📅 Schedule on Facebook…`** button, and collapsible **`✏️ Edit Post Text...`** drawer.
   - **Top Toggle (`📆 4-Week Calendar Overview`)**: Visual week-by-week calendar board.
3. **`🍻 Homebrew Group Deck`**:
   - Dedicated track for **external Facebook Homebrew Groups** (`category: "group_adaptation"`), where Meta blocks API bots and group admins ban promotional links.
   - Includes **brand-free `4:5` discussion graphics** (`⬇️ Download 4:5 Graphic`), **`📋 Copy Group-Safe Post`**, and a **`Log Group Where Shared`** tracker (`group_name`, `posted_by`, `posted_at`) so Ben and Steve never double-post in the same group.
4. **`💬 Live Page & Comments`**:
   - Connects live to **Beer Judge Mobile (`477952378732661`)** via Meta Graph API `v21.0` to view 28-day Page insights, triage & reply to unanswered comments, inspect Meta's server-side scheduled queue, and reconcile `scheduled → published` status in `post_queue.json`.

### `▶️ YOUTUBE` & `⚙️ STUDIO SETTINGS`
- **`⭐ Flagship Videos (#1 & #2)`** & **`Ep 01–07`**: Full `16:9` YouTube episode & `9:16` Shorts studio.
- **`🎨 Theme, Colors & Contrast`** & **`🔑 Voice & API Keys`**: Local-only credential setup for Google Cloud TTS and the Facebook Page Access Token.

---

## 3. Co-Founder Git Approval & Scheduling Workflow (Ben + Steve)

```mermaid
flowchart LR
  A["1. Review Post in Studio\ncampaigns/community-page/post_queue.json"] --> B["2. Ben Clicks\n👍 Approve as Ben (1/2)"]
  B -->|"git commit & push"| C["3. Steve Pulls & Clicks\n👍 Approve as Steve (2/2)"]
  C -->|"Schedule Unlocks 🔓"| D["4. Click Schedule on Facebook\n(10 min – 30 days ahead)"]
  D --> E["5. Meta Holds & Auto-Publishes\n(Mac/PC can sleep)"]
```

1. **Both Sign-Offs Required**: Both the UI and [`scripts/fb_page_service.py`](/scripts/fb_page_service.py) enforce `"approved_by": "Ben & Steve"` before **`📅 Schedule on Facebook…`** or **`🚀 Publish Right Now…`** unlocks.
2. **Meta Server-Side Scheduling**: When scheduled (`10 minutes` to `30 days` in the future), Studio uploads the `.mp4` video, single `4:5` PNG, or multi-photo `4:5` carousel (`attached_media`) directly to Facebook with `published=false` and `scheduled_publish_time`. Neither founder's computer needs to stay on when the post goes live.
3. **First-Comment Store Links**: Keeping external URLs out of the main post body avoids Facebook feed reach throttling. Immediate publishes auto-post `first_comment`; scheduled posts surface a 1-click **`💬 Post First Comment Live`** button in **`💬 Live Page & Comments`** once published.

---

## 4. Setting Up Live Facebook Access on Steve's Machine (One-Time, 15 Seconds)

Secrets are **never** committed to Git:
- On Ben's Mac, Studio automatically reads `~/.gemini/config/.fb_page_secrets.json` (`0600`, shared with Antigravity's `mcp-fb-page` MCP server).
- On Steve's machine (or a new Windows/Mac setup):
  1. Launch `./studio.sh` (or `studio.bat`) and click **`🔑 Voice & API Keys`** in the left sidebar.
  2. Confirm **Facebook Page ID** is `477952378732661`, paste the shared never-expiring **Page Access Token**, and click **`🔑 Save FB Token Locally`**.
  3. Studio saves it to `.studio_cache/fb_page_secrets.json` (`0600`, gitignored in `.gitignore`).

---

## 5. Re-Rendering the 14 Community & Group `4:5` Graphic Cards

Every community poll, sensory troubleshooting tip, weekend check-in, and group thread has a custom `1080×1350` (`4:5`) graphic card in [`campaigns/community-page/cards/`](/campaigns/community-page/cards) (backed by clean text-free brewhouse photography in [`campaigns/community-page/photos/`](/campaigns/community-page/photos)).

To modify or batch re-render all 14 cards via Headless Chrome:
```bash
python3 scripts/render_community_page_cards.py
```

---

## 6. Cross-System Google Drive Auto-Sync (macOS & Windows)

All creative deliverables (`campaigns/`, `youtube/`, `knowledge/`, copy decks, and Studio JSON configs) mirror automatically to the shared **BeerJudgeMobile** Google Drive folder at **`My Drive/BJM Marketing/2026 Studio & Campaigns/`**, while strictly excluding `.git/`, `.venv/`, `.bin/`, `.studio_cache/`, and all API keys / secrets:

- **Automatic inside Studio**: Launching `./studio.sh` / `studio.bat` automatically pulls any newer Drive files on startup, and saving any queue item, sign-off, config, or video render pushes the updated files to Google Drive in the background (or click **`☁️ Sync Drive`** in the top toolbar anytime).
- **Manual CLI (macOS & Windows)**:
  ```bash
  # macOS / Linux
  ./sync_drive.sh status
  ./sync_drive.sh push
  ./sync_drive.sh pull
  ```
  ```bat
  :: Windows
  sync_drive.bat status
  sync_drive.bat push
  sync_drive.bat pull
  ```
