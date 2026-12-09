---
type: Playbook
title: Beer Judge Mobile Unified Marketing, Content & Multi-Channel Automation Engine
description: Master end-to-end architecture connecting marketing ideation, automated app capture & video/card production, copy/visual QA gates, API/MCP publishing across YouTube, Facebook, and WordPress, and analytics feedback loops.
tags: [architecture, marketing, automation, youtube, facebook, wordpress, mcp, studio, flywheel]
status: stable
generated:
  by: antigravity/v1.0
  at: 2026-11-21T14:33:00-08:00
---

# Beer Judge Mobile — Unified Marketing, Content & Multi-Channel Automation Engine

This playbook defines how **Beer Judge Mobile** turns a single brewing insight or product feature into coordinated, brand-compliant campaigns across **YouTube (`@beer-iq`)**, **Facebook Community Page & Boosted Ads**, **Homebrew Groups**, and **`https://beerjudgemobile.com`** — automated end-to-end with human co-founder (`Ben & Steve`) approval gates at every live publish step.

---

## 1. System Architecture Overview ("Build Once, Adapt & Publish Everywhere")

```mermaid
flowchart TD
  subgraph S1["1. Ideation & Product Truth"]
    IDEA["Brewer Pain Point / Feature Drop\n(Community Comments · Analytics · App Release)"]
    TRUTH["Product Truth & Guardrails\n(beerjudgemobilev1/knowledge + marketing-copy)"]
    IDEA --> TRUTH
  end

  subgraph S2["2. Automated Asset Factory (~/marketing + Studio :8765)"]
    CAP["iOS & Android Simulator Choreography\n(Lossless 9:41 PNGs + Screen Clips)"]
    STUDIO["BJM Marketing Studio (studio.sh / studio.bat)\n• 4:5 FB Boosted Video Ads (TTS + Swift Compositor)\n• 4:5 Community & Group Graphic Cards\n• 16:9 YouTube Episodes + Thumbnails + 9:16 Shorts\n• Curated Web Screenshots (.webp / .png)"]
    DRIVE["Shared Google Drive Auto-Mirror\n(My Drive/BJM Marketing/2026 Studio & Campaigns/)"]
    TRUTH --> CAP --> STUDIO <--> DRIVE
  end

  subgraph S3["3. Automated Quality & Co-Founder Approval Gates"]
    AUDIT["Copy & Guardrail Linters\n• audit_ad_copy.py (cadence, 3-line fold, zero trademarks)\n• Youtube_Manager preflight check\n• website/test_site.sh (routes, WCAG, SEO, 3-viewport diff)"]
    APPROVE["Human Sign-Off Gate\n(Ben ✓ + Steve ✓ in Studio / localhost:8788 Preview)"]
    STUDIO --> AUDIT --> APPROVE
  end

  subgraph S4["4. API & MCP Publishing Outlets"]
    YT["▶️ YouTube (@beer-iq)\nyoutube-manager OAuth 2.0 CLI\n16:9 Episodes · 9:16 Shorts · Chapters"]
    WP["🌐 Website (beerjudgemobile.com)\nwp_sync.py + mcp-wordpress\nDraft Preview -> Live Conversion Hub"]
    FB["📘 Facebook Page & Boosted Ads\nmcp-fb-page (Meta Graph API v21.0)\n70/30 Queue · First-Comment Links"]
    GRP["🍻 Homebrew Groups\nBrand-Free Organic Prompts\n(Zero Promo Links)"]
    APPROVE --> YT
    YT -->|"Canonical Video IDs\n(publish_ledger.json)"| WP
    APPROVE --> WP
    WP -->|"Landing URLs + UTM"| FB
    APPROVE --> FB
    APPROVE --> GRP
  end

  subgraph S5["5. Conversion & Learning Loop"]
    STORES["App Store & Google Play Installs\n+ QR Bottle Label Viral Loop (/app-download/)"]
    INSIGHTS["Analytics & Comment Triage\n(fb_page_insights · fb_unanswered_comments · YT Analytics)"]
    WP --> STORES
    FB --> WP
    YT --> WP
    FB --> INSIGHTS
    YT --> INSIGHTS
    INSIGHTS -->|"What resonated?"| IDEA
  end
```

---

## 2. The Six Stages of the Workflow (How Everything Ties Together)

### Stage 1: Marketing Idea → Campaign Brief
* **Inputs**:
  1. **App Feature Releases** from `beerjudgemobilev1` (e.g., *2-Way Brewfather Sync*, *Zero-Key BeerSmith Import*, *Batch Consensus & Off-Flavor Radar*).
  2. **Brewing Calendar & Brewer Pain Points** (e.g., *"My friends just say 'It's good'"*, *"Did my Batch #2 hop tweak actually work?"*, *Club-night blind flights*, *Competition prep*).
  3. **Live Community Signals** pulled via `mcp-fb-page` (`fb_unanswered_comments`, `fb_page_insights`) and `youtube-manager` analytics.
* **Output**: A concise OKF campaign spec in `~/marketing/knowledge/campaigns/` locking the hook, target brewer lens, and exact product-truth claims before any rendering begins.

### Stage 2: Automated Visual & Video Creation (`~/marketing` + `BJM Marketing Studio`)
Instead of manually editing graphics in Canva or Premiere, one campaign config generates **four native formats** from real app captures:
1. **Lossless App Captures (`9:41` iOS `iPhone 18 Pro` & Android `Pixel 8`)**:
   * Choreographed simulator scripts capture real app states (`Centennial West Coast IPA · Batch #4`, `Sample Blonde Ale · Batch #2`, QR Request Label, Guided Wizard, History Batch Consensus `43.5/50`, Brewfather Notes).
2. **`4:5` (`1080×1350`) Narrated Facebook Video Ads (`scripts/fb_ads_engine.py`)**:
   * Combines Google Cloud TTS (`en-US-Chirp3-HD-Charon`), original `92 BPM` Content-ID-safe acoustic brewhouse score with lookahead sidechain ducking, HTML/CSS callout plates, and native Swift `AVAssetWriter` compositing (`concept01..03.mp4`).
3. **`4:5` (`1080×1350`) Community Cards & Carousels (`scripts/render_community_page_cards.py`)**:
   * Headless Chrome renders high-DPI `4:5` cards for the `70/30` Facebook Page queue and brand-free discussion cards for external Homebrew Groups.
4. **`16:9` YouTube Deep-Dive Episodes + `16:9` Thumbnails + `9:16` Shorts (`scripts/render_youtube_playlist.py`)**:
   * Renders chapter-segmented `1920×1080` walkthroughs (`Ep 01`–`Ep 07` + Flagship Website Intro) and `<45s` vertical Shorts teasers.
5. **Cross-Machine Co-Founder Sync (`scripts/sync_drive.py`)**:
   * Automatically mirrors all rendered MP4s, PNGs, copy decks, and Studio JSON queues to shared Google Drive (`My Drive/BJM Marketing/2026 Studio & Campaigns/`) across Ben's Mac, Ben's Windows PC, and Steve's computer while keeping `.git`, `.venv`, and API tokens strictly local.

### Stage 3: Automated Guardrails & Co-Founder Review Gates
Every asset must pass deterministic checks before human review unlocks publishing:
* **Copy & Spoken-Script Linter (`marketing-copy` -> `audit_ad_copy.py`)**:
  * Enforces `<= 14–16` word spoken sentences, `~120`-char 3-line Facebook mobile fold, exact **Brewfather (2-way sync)** vs. **BeerSmith (file import only)** accuracy, *"first few batches on us"* trial phrasing (never *"zero paywalls"* or *"free forever"*), and **zero third-party certification trademarks**.
* **YouTube Pre-Flight (`Youtube_Manager/preflight_pipeline.py check`)**:
  * Zero-quota local check of H.264/AAC streams, `<2MB` thumbnails, `00:00` chapter timestamps, title/description character caps, and trademark scan.
* **Website 3-Tier QA (`website/test_site.sh` -> `http://localhost:8788/dashboard.html`)**:
  * **Tier 1 & 2A (`0` AI tokens)**: Verifies all 8 locked mobile-app URLs, QR deep-link JS, WCAG AA contrast, SEO meta, and side-by-side **Before vs. After** Phone (`390px`), iPad (`768px`), and Desktop (`1440px`) previews.
  * **Tier 2B (`/browser` + `chrome-devtools` Interactive Gate)**: Runs *only after* scripted checks pass ("Script First, `/browser` Second" to save 80% of tokens) to click-test interactive UI (mobile nav drawers, FAQ accordions, Contact forms, `localhost:8765` Studio modals, and logged-in WordPress `?preview=true` drafts) while strictly enforcing a **Read/Preview-Only** boundary inside logged-in browser tabs.
* **Co-Founder Sign-Off**:
  * **BJM Marketing Studio (`http://127.0.0.1:8765`)**: Requires **`Ben ✓ + Steve ✓`** checkboxes before Meta Graph API scheduling unlocks.
  * **Website (`wp_sync.sh`)**: Stages to a private WordPress `[DRAFT PREVIEW]` first; live promotion is locked behind `--confirm-live`.

### Stage 4: Sequencing & Publishing Across Outlet Channels (Why Order Matters!)
Always publish in **Upstream → Downstream order** so every social post and video links to an already-updated, message-matched destination:

1. **Step 4A — Upload Videos to YouTube First (`youtube-manager` -> `@beer-iq`)**:
   * Upload the `16:9` Flagship / Feature Episode (`private` or `unlisted` first if staging, or scheduled `public`) + custom thumbnail via `preflight_pipeline.py publish --execute` and `sync-thumbnails --execute`.
   * Record the returned YouTube `video_id` in `publish_ledger.json`.
2. **Step 4B — Update Website Landing Hub (`wp_sync.py` / `mcp-wordpress` -> `beerjudgemobile.com`)**:
   * Sync curated screenshots from `~/marketing` into `website/site/media/` (`wp_upload_media`) and embed the canonical `@beer-iq` YouTube `video_id` into Homepage (`#858`), `FAQ` (`#53`), or `Resources` (`#889`).
   * Stage draft -> verify on `http://localhost:8788/dashboard.html` -> publish live (`--confirm-live`).
3. **Step 4C — Schedule Facebook Page Queue, Boosted Ads & YouTube Shorts (`mcp-fb-page` + `youtube-manager`)**:
   * Schedule the `70/30` Facebook Community Page posts (`poll_question`, `troubleshooting_tip`, `feature_drop`, `homebrew_share_prompt`) and `4:5` video ads (`concept01..03.mp4`) via Meta Graph API `v21.0`, placing `https://beerjudgemobile.com` + store links in `first_comment` (for organic reach) or CTA buttons (for boosted ads).
   * Publish paired `9:16` YouTube Shorts funneling viewers to the full `16:9` episode and `beerjudgemobile.com`.
4. **Step 4D — Organic Homebrew Group Discussions**:
   * Share the brand-free adaptation from `post_queue.json` in external Facebook Homebrew Groups (opening with a genuine fellow-brewer question, zero store links).

### Stage 5: Website Conversion & In-App Viral Loop
* **Message Scent**: Visitors clicking from Facebook or YouTube land on `beerjudgemobile.com` seeing the **exact same Craft Malt & Hop palette, real `9:41` app screenshots, and *"Grain-to-Glass Feedback System"* story** they just watched in the feed — converting cleanly to **App Store** and **Google Play**.
* **Bottle QR Viral Loop**: Once a brewer creates a batch and sticks QR Request Labels on bottles/growlers, every friend who scans a bottle hits `/app-download/` (`#1008`), turning tasters into new brewers.

### Stage 6: Analytics & Community Triage Loop
* Run `"fb page insights"` + `"check fb comments"` (`mcp-fb-page`) and `yt_manager.py analytics` (`youtube-manager`) weekly to reply to brewers in founder voice and feed top-performing hooks back into **Stage 1**.

---

## 3. Repository & Tool Responsibility Matrix

| Tool / Repo | Path | Role in the Architecture |
| :--- | :--- | :--- |
| **App Source of Truth** | `/Users/happylife/beerjudgemobilev1` | Product features, UI screens, `monetization.md`, simulator capture source, deep-link routes. |
| **Creative Factory & Studio** | `/Users/happylife/marketing` (`localhost:8765`) | Screenshot/clip library, `4:5` FB ad & card renderers, `16:9`/`9:16` YouTube renderers, `post_queue.json`, `Ben + Steve` sign-off UI. |
| **Shared Asset Mirror** | `My Drive/BJM Marketing/2026 Studio & Campaigns/` | Auto-synced MP4s, PNGs, thumbnails, and copy decks across Mac & Windows (`sync_drive.py`). |
| **Copy Guardrail Skill** | `~/.gemini/config/skills/marketing-copy/` | Brand voice rules + `audit_ad_copy.py` automated guardrail verifier. |
| **Facebook MCP Plugin** | `~/.gemini/config/plugins/fb-community-manager/` | `mcp-fb-page` Meta Graph API v21.0 publishing, scheduling, `first_comment`, comment replies, and Page insights. |
| **YouTube CLI Skill** | `~/.gemini/config/skills/youtube-manager/` (`Youtube_Manager`) | OAuth 2.0 `@beer-iq` video/Short/thumbnail uploader, `publish_ledger.json`, chapters, and analytics. |
| **Website Repo & WP Plugin** | `/Users/happylife/website` + `wp-site-manager` (`localhost:8788`) | Git-backed WordPress/Elementor source, `wp_sync.py` draft/publish/rollback CLI, and 3-Tier Visual QA Dashboard. |
