# Marketing Knowledge Changelog

All notable marketing campaigns, visual assets, copy decks, and capture pipeline updates are recorded here in reverse-chronological order conforming to Google's Open Knowledge Format (OKF v0.2).

---

## 2026-12-06 - Live-Action Veo 3 Recut of Brewfather & BeerSmith Sneak Peek (`concept04b` · `36.6s`) & `Fenrir` Voiceover (`feat/studio-and-drive-sync`)

* **Accomplished**:
  1. **Tightened `concept04b` to a `36.6s` Hybrid Live-Action + Real-UI Cut ([`concept4b_plugin.py`](../campaigns/grain-to-glass-fb/concept4b_plugin.py), [`concept04b_brewfather_teaser_uifirst_4x5.mp4`](../campaigns/grain-to-glass-fb/concept04b_brewfather_teaser_uifirst_4x5.mp4))**:
     - **Scene 1 (`0:00–0:08`):** Spliced full-bleed `4:5` live-action Google Flow / Veo 3 clip ([`sc1_veo_swirl_shrug.mp4`](../campaigns/grain-to-glass-fb/clips/sc1_veo_swirl_shrug.mp4)) with native audio intact (dramatic swirl & sniff fakeout → deadpan *"It's good, bro."* → crushed homebrewer close-up), eliminating TTS on the hook.
     - **Scene 2 (`0:08–0:16`):** Rewrote narrative to feature **both BeerSmith and Brewfather** (*"Getting better feedback has never been this easy. Simply create a request label by importing your favorite BeerSmith or Brewfather recipe."*) over snappy 2s cuts (`Request Feedback` → `03_beersmith_recipe_preview.png` → Brewfather `Recipes` → `QR Request Label`).
     - **Scene 3 (`0:16–0:22`):** Paired `Phone Camera QR Scanner` (`1.9s`) with trimmed live-action clip [`sc3_two_friends_sip_notes.mp4`](../campaigns/grain-to-glass-fb/clips/sc3_two_friends_sip_notes.mp4) (`trimStart: 2.0`, `4.2s`) showing two friends sipping golden IPAs and logging notes behind the QR bottle.
     - **Scenes 4–5 (`0:22–0:36.6`):** Live dark-mode Brewfather Notes → Batch Consensus (`43.5/50`) → Android & iOS CTA.
  2. **Warmer Voiceover & Veo API Helper**:
     - Switched [`youtube/playlist_config.json`](../youtube/playlist_config.json) from rushed `en-US-Chirp3-HD-Charon (+4%)` to **`en-US-Chirp3-HD-Fenrir (0%)`**.
     - Added [`scripts/generate_veo_clip.py`](../scripts/generate_veo_clip.py) (reads local gitignored `.studio_cache/gemini_api_key.txt`) and installed `google-genai` in `.venv/`.

---

## 2026-11-22 (Evening) - Founder-Approved Brewfather Sneak-Peek Video (`concept4b`), Fresh `9:41` iOS Captures & Studio UI Declutter (`feat/studio-and-drive-sync`)

* **Accomplished**:
  1. **Founder-Approved Brewfather Pre-Launch Sneak Peek ([`concept4b_plugin.py`](../campaigns/grain-to-glass-fb/concept4b_plugin.py), [`concept04b_brewfather_teaser_uifirst_4x5.mp4`](../campaigns/grain-to-glass-fb/concept04b_brewfather_teaser_uifirst_4x5.mp4) · `52.9s`) + Alternate Cut ([`concept4a_plugin.py`](../campaigns/grain-to-glass-fb/concept4a_plugin.py) · `46.7s`)**:
     - Booted **iPhone 18 Pro** (`iOS 27.2`, clean `9:41` status bar, suppressed debug/ad banners) and captured 5 lossless `1206×2622` Retina screens from the current `beerjudgemobilev1` codebase: `Request feedback` (`Brewfather` & `BeerSmith` buttons + `Batch #`), **3-Tab `Profile Settings` (`Brewfather API` tab)** with masked demo credentials, and `Import from Brewfather` (`Batches (4)` & `Recipes (5)`).
     - Iteratively refined script, pacing, and screen transitions with Ben:
       - **Scene 1**: Pride in the batch & logged fermentation data vs. **`“…It’s good, bro.”`** doesn't cut it.
       - **Scene 2**: `Settings → Brewfather API` (`✓ Connected`) → animated tap highlight on `☁ Brewfather` → `Recipes (5)` selection → jumps straight to the finished **`QR Request Label`** (*"It's that easy"*), dropping the redundant intermediate form screen.
       - **Scene 3**: Bottle QR label → live Phone Camera scan → guided aroma, flavor, and ratings prompts, with connected `"QR": "cue-are"` phonetic prosody added permanently to [`playlist_config.json`](../youtube/playlist_config.json) and [`yt_studio_engine.py`](../scripts/yt_studio_engine.py).
       - **Scene 4**: Captured live dark-mode `web.brewfather.app` screenshot ([`brewfather_real_notes.png`](../campaigns/grain-to-glass-fb/brewfather_real_notes.png) — `Sample Blonde Ale — 4.7%`) replacing `SCREENSHOT PLACEHOLDER` with a full-window context card on top + magnified `✓ LIVE BREWFATHER NOTES` loupe below, held with an explicit `~1.7s` musical breathing pause (`-65 dBFS` RMS sentence-valley split) before cutting to **Overall Consensus Score (`43.5/50`)** → **Individual Feedback Drill-Down** (*"or drill down to review each feedback in detail"*).
       - **Scene 5**: Strong closer (*"Our next release is just around the corner! Check out Beer Judge Mobile today — available on both Android and iOS"*) paired with left-to-right **Google Play (Android) + App Store (iOS)** badges.
  2. **Staged `#1` Draft in Facebook Page Queue ([`post_queue.json`](../campaigns/community-page/post_queue.json))**:
     - Verified live Meta Graph API `v21.0` Page connection (`477952378732661`, `expires: NEVER`, all `8/8` scopes active) and staged `post_c4b_teaser` (`Option B · 52.9s`) at slot `#1` in `post_queue.json` (`status: "draft"`, `0` audit issues, `124`-char 3-line fold, auto-queued First Comment store link; **zero posts published or scheduled live** pending launch-schedule review).
  3. **BJM Marketing Studio UI Declutter ([`scripts/yt_studio_server.py`](../scripts/yt_studio_server.py), [`scripts/fb_studio_ui.js`](../scripts/fb_studio_ui.js))**:
     - Replaced the 15-button flat sidebar with a **3-Channel Top Switcher (`📘 Facebook` | `▶️ YouTube` | `⚙️ Settings`)**, 2-line descriptive nav buttons, and a pinned **`☁️ Sync Google Drive`** footer button.
     - Grouped `🎬 Video Ads & Teasers` into **`🔥 Sneak Peeks`** vs. **`🚀 Official Ads`**, tucked the `Argon/Carbon/Hydrogen` bake-off behind a collapsed **`🧪 Benchmarks ▾`** toggle, wrapped scene editors & storyboard slides into collapsible `<details>` accordions, and added sticky `?view=` URL routing (`history.replaceState`) so `Cmd+R` preserves the active view.

---

## 2026-11-21 (Afternoon) - Canonical Unified Multi-Channel Marketing Engine & Branch Push (`feat/studio-and-drive-sync`)

* **Accomplished**:
  - Designated `beerjudgemobile/marketing` as the single canonical home for [`unified_marketing_and_channel_engine.md`](./playbooks/unified_marketing_and_channel_engine.md), documenting the 6-stage pipeline connecting **Ideation → `BJM Marketing Studio` (`localhost:8765`) & Google Drive → Automated Copy/Visual QA Gates → YouTube (`@beer-iq`), Website (`beerjudgemobile.com`), & Facebook (`mcp-fb-page`) Publishing → Analytics Feedback Loop**.
  - Added `campaigns/community-page/cards/` & `photos/` to `.gitignore` so Git stays fast and code-focused while `sync_drive.py` mirrors heavy media deliverables across Mac & Windows via Google Drive (`My Drive/BJM Marketing/2026 Studio & Campaigns/`).
  - Secret-scanned, committed, and pushed `feat/studio-and-drive-sync` to `github.com/beerjudgemobile/marketing` (`main` untouched), and added **Tier 2B (`/browser` + `chrome-devtools` Interactive Gate)** + Quota & Read-Only Safety Guardrails to [`unified_marketing_and_channel_engine.md`](./playbooks/unified_marketing_and_channel_engine.md).

---

## 2026-11-21 - Cross-System Google Drive Sync (`BJM Marketing/2026 Studio & Campaigns/`)

* **Accomplished**:
  1. **Organized Shared BeerJudgeMobile Google Drive (`My Drive/BJM Marketing/`)**:
     - Removed empty local `BJM Marketing` duplicate, linked shared BeerJudgeMobile shortcut cleanly to `My Drive/BJM Marketing`, archived legacy 2024–early 2025 folders into `Archive (2024-2025)/` (`12` items preserved), and created `2026 Studio & Campaigns/` for active creative sync.
  2. **Built Cross-OS Google Drive Mirror ([`scripts/sync_drive.py`](../scripts/sync_drive.py), [`sync_drive.sh`](../sync_drive.sh), [`sync_drive.bat`](../sync_drive.bat)) & Studio Auto-Sync**:
     - Auto-discovers Google Drive on **macOS** (`~/Library/CloudStorage/GoogleDrive-*/My Drive/BJM Marketing`) and **Windows** (`G:\My Drive\BJM Marketing` / `%USERPROFILE%\Google Drive\...`), mirroring `campaigns/`, `youtube/`, `knowledge/`, and root copy decks while strictly excluding `.git/`, `.venv/`, `.bin/`, `.studio_cache/`, and all API keys/secrets.
     - Wired background push-on-save/render, startup pull, and a **`☁️ Sync Drive`** toolbar button into [`scripts/yt_studio_server.py`](../scripts/yt_studio_server.py) and [`scripts/fb_studio_ui.js`](../scripts/fb_studio_ui.js).
     - Switched local `marketing` checkout off `main` onto dedicated branch `feat/studio-and-drive-sync` per the global branch-first rule.
* **Next Steps (Resume Point)**:
  1. When ready to sync the Studio + `sync_drive` code across machines via GitHub, commit and push branch `feat/studio-and-drive-sync` to `github.com/beerjudgemobile/marketing` (merge to `main` later via PR).

---

## 2026-11-20 (Late Night 2) - Upgraded Studio into Unified `BJM Marketing Studio (Facebook + YouTube)`

* **Accomplished**:
  1. **Self-Contained Facebook Page Engine ([`scripts/fb_page_service.py`](../scripts/fb_page_service.py))**:
     - Zero external dependencies; portable across macOS/Linux/Windows for both Ben and Steve (resolves `~/.gemini/config/.fb_page_secrets.json` or gitignored `.studio_cache/fb_page_secrets.json` and stores repo-relative media paths in [`campaigns/community-page/post_queue.json`](../campaigns/community-page/post_queue.json)).
     - Supports **text**, **single `4:5` photo**, **multi-photo `4:5` carousels (`attached_media`)**, and **`.mp4` video** publishing/scheduling (`10m–30d`), built-in `marketing-copy` guardrail + 3-line fold auditor (`audit_queue_item`), **2-Step Approval Gate (`Ben` / `Steve` + Confirm Modal)**, `first_comment` store-link posting, `scheduled → published` live reconciliation, unanswered comment replies, and v21.0 Page insights.
  2. **Unified Browser Cockpit ([`scripts/yt_studio_server.py`](../scripts/yt_studio_server.py) + [`scripts/fb_studio_ui.js`](../scripts/fb_studio_ui.js) + [`studio.sh`](../studio.sh) / [`studio.bat`](../studio.bat))**:
     - Reorganized sidebar into **`📘 FACEBOOK`** (`📣 Ad Video Builder`, `📅 Page Queue & Scheduler`, `🍻 Homebrew Group Deck`, `💬 Live Page & Comments`), **`▶️ YOUTUBE`** (`⭐ Flagship Videos`, `Ep 01–07`), and **`⚙️ STUDIO SETTINGS`** (`🎨 Theme`, `🔑 Voice & API Keys`).
     - Seeded a full **4-Week `70/30` Rollout (`20` items: `16` Page posts at `69%` Community / `31%` Product + `4` Group Adaptations)** in [`post_queue.json`](../campaigns/community-page/post_queue.json) with **Dual Co-Founder Sign-Off (`Ben ✓ + Steve ✓` required to unlock Schedule)**, realistic Facebook Mobile Feed Preview, and **14 custom `1080×1350` (`4:5`) graphic cards** ([`scripts/render_community_page_cards.py`](../scripts/render_community_page_cards.py), [`campaigns/community-page/cards/`](../campaigns/community-page/cards)) + 4 brewhouse lifestyle photos so **20 out of 20 posts** have thumb-stopping visuals (`0` guardrail/fold warnings).
* **Next Steps (Resume Point — Intentionally Uncommitted Locally for Tomorrow's Tweaks)**:
  1. Keep current `marketing` Studio + `post_queue.json` + 14 `4:5` cards **local/unpushed** while Ben refines the **BJM Marketing Studio** UI, Facebook post visuals, and copy flow tomorrow (`./studio.sh` → `http://127.0.0.1:8765`), then commit & push to `origin/main` once ready to share with Steve.

---

## 2026-11-20 (Late Night) - Live Facebook Page Connected via `mcp-fb-page` (`Expires: NEVER`)

* **Accomplished**:
  1. **Connected Beer Judge Mobile Facebook Page (`477952378732661` · `84` followers)**:
     - Created Meta Developer App (`1660090715855369`), enabled *"Manage everything on your Page"* + Business Portfolio access (`business_management`), exchanged short-lived User Token for a **Never-Expiring Page Access Token** (`expires: NEVER`), and saved locally to `~/.gemini/config/.fb_page_secrets.json` (`0600`).
     - Verified live `mcp-fb-page` read-only endpoints end-to-end (`fb_auth_status`, `fb_list_posts`, `fb_unanswered_comments`, `fb_queue_manage`) with all 7 scopes (`business_management`, `pages_show_list`, `pages_read_engagement`, `pages_read_user_content`, `pages_manage_posts`, `pages_manage_engagement`, `read_insights`).
  2. **Hardened `fb-community-manager` Plugin & Staged Concept 3**:
     - Upgraded `~/.gemini/config/plugins/fb-community-manager/skills/fb-community-page/scripts/fb_page_cli.py` + `fb_mcp_server.py`: added `/debug_token` scope/expiry reporting, explicit `target_page_id` verification against multi-page portfolios, Graph API v21.0 per-metric `page_insights()` fallback (`page_media_view`, `page_post_engagements`, `page_video_views`, `page_daily_follows_unique`, `page_views_total`), and dynamic module hot-reload (`importlib.reload`).
     - Added Concept 3 (`post_cd8df806` · [`concept03_brewfather_sync_4x5.mp4`](../campaigns/grain-to-glass-fb/concept03_brewfather_sync_4x5.mp4)) to [`campaigns/community-page/post_queue.json`](../campaigns/community-page/post_queue.json) (`5` items staged).
* **Next Steps (Resume Point)**:
  1. Schedule or publish queued Page posts / boosted `4:5` video ads (`concept01`, `concept02`, `concept03`) via `mcp-fb-page` (always requiring explicit `confirm_live=True` approval), swap live Brewfather Notes screenshot if desired, or resume **Track 3 (Pre-Release App QA)**.

---

## 2026-11-20 (Night) - Official Concept 3 Built for Brewfather Brewers (`4:5` · `47.0s` MP4)

* **Accomplished**:
  1. **Official Concept 3 Built & Verified ([`campaigns/grain-to-glass-fb/concept3_plugin.py`](../campaigns/grain-to-glass-fb/concept3_plugin.py), [`concept03_brewfather_sync_4x5.mp4`](../campaigns/grain-to-glass-fb/concept03_brewfather_sync_4x5.mp4) · `47.0s`)**:
     - Tailored **100% exclusively to Brewfather brewers** across post copy, voiceover (`124` words · `125`-char 3-line fold · `0` `audit_ad_copy.py` issues), and visual plates.
     - Anchored every screen end-to-end to `Centennial West Coast IPA · Batch #4` from [`02_brewfather_cloud_sheet.png`](../campaigns/week-02-recipe-import/ios/raw_screenshots/02_brewfather_cloud_sheet.png): 3-beat kinetic Brewfather Batch Log hook (`“…It’s good.”`), 1-tap `Import from Brewfather` (`Batches (4) | Recipes (5)`), clean `Batch #4` QR Request Label + Phone Camera QR Scanner + Guided Wizard, **Brewfather Recipe Notes** card displaying exact `sync-brewfather-feedback` markdown entries + History → Batch Consensus (`43.5/50`) → Review Drill-Down, and crisp vector store CTA.
  2. **Local Studio & Review Docs Updated**:
     - Wired **`🎬 Concept 3 (Brewfather)`** into [`fb_ads_config.json`](../campaigns/grain-to-glass-fb/fb_ads_config.json), [`scripts/fb_ads_engine.py`](../scripts/fb_ads_engine.py), [`scripts/yt_studio_server.py`](../scripts/yt_studio_server.py), and [`campaigns/grain-to-glass-fb/README.md`](../campaigns/grain-to-glass-fb/README.md).
* **Next Steps (Resume Point)**:
  1. Review **Concept 3** (`47.0s`) in Local Studio (`http://127.0.0.1:8765`), commit & push `marketing` to `origin/main` once approved, optionally drop in a live Brewfather Notes screenshot (`brewfather_screenshot_path`) or connect `~/.gemini/config/.fb_page_secrets.json`, or switch back to **Track 3 (Pre-Release App QA)**.

---

## 2026-11-20 (Evening) - Official Concept 2 Locked & Concept 1 Upgraded to Synced-Screenshot Edition (`4:5` MP4s)

* **Accomplished**:
  1. **Official Concept 2 Locked ([`campaigns/grain-to-glass-fb/concept2_plugin.py`](../campaigns/grain-to-glass-fb/concept2_plugin.py), [`concept02_recipe_tweak_4x5.mp4`](../campaigns/grain-to-glass-fb/concept02_recipe_tweak_4x5.mp4) · `48.2s`)**:
     - Replaced drifting screen recordings with crisp `9:41` screenshots (`3.5%` Ken Burns zoom inside `RECT_4x5_PHONE = [350, 304, 380, 820, 40]`), a minimal 3-beat kinetic typography hook featuring the flat taster shrug **`“…It’s good.”`**, a pixel-aligned **Phone Camera `"Scan QR Label"` viewfinder** over `scene_blonde_ale_bottle_qr_vertical.jpg`, and 3 custom `1206×2622` History → Batch Consensus (`43.5/50` across 3 distinct tasters) → Individual Review Drill-Down (`Homebrew Mike · Batch #2 · 44/50 ★ Excellent`) screenshots (`campaigns/grain-to-glass-fb/shots/`).
  2. **Official Concept 1 Upgraded ([`campaigns/grain-to-glass-fb/concept1_plugin.py`](../campaigns/grain-to-glass-fb/concept1_plugin.py), [`concept01_grain_to_glass_4x5.mp4`](../campaigns/grain-to-glass-fb/concept01_grain_to_glass_4x5.mp4) · `46.4s`)**:
     - Upgraded Concept 1 (*"The 4 Checks & Grain-to-Glass System"*) to the same synced-screenshot visual standard: uncluttered Pattern Break stage (`2×2` summary chips + bold `"…Tastes good, man."` card), QR Request Label → Phone Bottle Scanner → Guided Sensory Prompts → 5-Star Summary in Scene 3, `Request feedback` → `Import from Brewfather` → Brewfather Recipe Notes (`SCREENSHOT PLACEHOLDER`) in Scene 4, and crisp vector Apple/Play store badges in Scene 5.
  3. **Custom `marketing-copy` Skill & Automated Copy Linter (`~/.gemini/config/skills/marketing-copy/`)**:
     - Verified both `concept1` and `concept2` pass `audit_ad_copy.py` with **`0` copy, cadence, fold, or product-truth guardrail issues**, and updated [`campaigns/grain-to-glass-fb/README.md`](../campaigns/grain-to-glass-fb/README.md).
  4. **`fb-community-manager` Global Antigravity Plugin (`~/.gemini/config/plugins/fb-community-manager/`)**:
     - Built complete plugin bundling `plugin.json`, `mcp_config.json` (`mcp-fb-page` 9-tool Stdio MCP server), `rules/AGENTS.md` (human-in-the-loop `confirm_live` gate + 70/30 brewer mix + Homebrew Group etiquette), `skills/fb-community-page/SKILL.md`, `references/meta_graph_setup.md` (3-min never-expiring Page Access Token guide), `scripts/fb_page_cli.py` + `fb_mcp_server.py`, seeded [`campaigns/community-page/post_queue.json`](../campaigns/community-page/post_queue.json), and wired `plugins/` sync into `~/knowledge/scripts/sync_agy.py`.
* **Next Steps (Resume Point)**:
  1. Review upgraded **Concept 1** (`46.4s`) in Local Studio (`http://127.0.0.1:8765`), commit/push `concept1` + `concept2` to `github.com/beerjudgemobile/marketing` when ready, and either start **Concept 3** or pivot back to **Track 2 (QA Test Suites)**.

---

## 2026-11-20 (Late Afternoon) - Concept 2 Controlled 3-Model Bake-Off (`Argon` vs. `Carbon` vs. `Hydrogen`)

* **Accomplished**:
  1. **Isolated Blind 3-Model Benchmark ([`campaigns/grain-to-glass-fb/bakeoff_concept2/PROMPT_BRIEF.md`](../campaigns/grain-to-glass-fb/bakeoff_concept2/PROMPT_BRIEF.md), [`knowledge/studies/fb_ad_concept2_3model_bakeoff.md`](studies/fb_ad_concept2_3model_bakeoff.md))**:
     - Launched **`Gemini 4 Argon` (`pro` · `1.00x`)**, **`Gemini 4 Carbon` (`flash` · `0.25x`)**, and **`Gemini 4 Hydrogen` (`flash_lite` · `0.08x`)** in parallel isolated contexts with the exact same Concept 2 brief (*"Did Your Recipe Tweak Actually Work?"*), product-truth guardrails, and technical contract (`AD_SPEC`, `build_html_plates`, `build_timeline`).
     - Rendered all 3 untouched Python plugins (`model_a_argon.py`, `model_b_carbon.py`, `model_c_hydrogen.py`) to `1080×1350` (`4:5`) H.264 MP4s with `en-US-Chirp3-HD-Charon` (`+4%`) and 92 BPM acoustic score (`3%` total 5-hour Gemini quota burn across all 3 combined: `89% → 86%`).
  2. **Key Benchmark Outcome**:
     - 🏆 **Model A (`Argon` · `9.56/10` · `39.8s` MP4 · `8m 42s` · `~2.2%` quota)**: Only model to inspect `.mp4` and `.png` assets multimodally, synchronize two Scene 3 telemetry cards (`5.4s` Batch #1 → `15.6s` Batch #2 `+7.0 PTS`) to live iOS UI transitions, self-test its Python layout math in memory, and render crisp custom SVGs with zero emoji artifacts.
     - 🥈 **Model B (`Carbon` · `8.80/10` · `51.8s` MP4 · `1m 59s` · `~0.6%` quota)**: `7/7` guardrail compliance (`4.4x` faster & `~3.7x` cheaper than Argon) with strong brewer copy (`120`-char fold hook) and alternating Left/Right phone stage, but overshot the `30–45s` ceiling (`51.8s`) and didn't split Scene 3 multimodally.
     - 🥉 **Model C (`Hydrogen` · `5.45/10` · `49.1s` MP4 · `0m 31s` · `~0.2%` quota)**: Re-skinned Concept 1's 4-row layout despite negative constraint, left Scene 3's phone bezel blank for ~10s, claimed BeerSmith auto-syncs on `sc5`, and baked literal `"…See more"` into `post_copy`.
  3. **Local Studio Side-by-Side Comparison (`http://127.0.0.1:8765`)**:
     - Upgraded `scripts/fb_ads_engine.py` and `scripts/yt_studio_server.py` with a **⚖️ Concept 2: 3-Model Bake-Off (Side-by-Side)** view plus individual live editors for all 4 ads (`concept1`, `c2_argon`, `c2_carbon`, `c2_hydrogen`).
* **Next Steps (Resume Point)**:
  1. Review all 3 Concept 2 clips side-by-side at `http://127.0.0.1:8765`, crown/polish the winning Concept 2 cut (or hybridize best lines from Argon + Carbon), and decide whether to commit/push to `github.com/beerjudgemobile/marketing`.

---

## 2026-11-20 (Afternoon) - Facebook Boosted Ad Concept 1 (`4:5`) Built & Wired into Local Studio (`main`)

* **Accomplished**:
  1. **Concept 1 Script & Product-Truth Polish ([`campaigns/grain-to-glass-fb/fb_ads_config.json`](../campaigns/grain-to-glass-fb/fb_ads_config.json))**:
     - Locked Concept 1 around the **4-Check + Pattern Break** hook (*"Recipe perfected ✓ · Flawless brew day ✓ · Fermentation dialed in ✓ · Packaged to share ✓ · Feedback from the glass? 'Tastes good, man.'"*), compacted into 3 lines so the punchline lands above Facebook's mobile `…See more` fold.
     - Grounded every claim in actual product behavior: Beer Judge Mobile framed as **available today** on iOS & Android, *"Create QR Request Labels, stick on a bottle or growler, and share"* with guided prompts (no overpromising essay-quality notes or split-screen side-by-side UI), and **NEW — Brewfather & BeerSmith Recipe Import** syncing batch-anchored summaries into **Brewfather Recipe Notes** (`sync-brewfather-feedback`).
  2. **`4:5` (`1080×1350`) Facebook Video Ad Engine & Draft 1 Render ([`scripts/fb_ads_engine.py`](../scripts/fb_ads_engine.py), [`campaigns/grain-to-glass-fb/concept01_grain_to_glass_4x5.mp4`](../campaigns/grain-to-glass-fb/concept01_grain_to_glass_4x5.mp4))**:
     - Rendered `42.3s` (`9.2 MB`) `4:5` portrait H.264 + 192 kbps AAC video using `en-US-Chirp3-HD-Charon` (`+4%`), progressive 5-beat check animations, real Android screen capture (`bjm_batch1_real.mp4`), and a clearly labeled `SCREENSHOT PLACEHOLDER` slot in Scene 4 ready for a live Brewfather screenshot.
  3. **Local Browser Studio Integration ([`scripts/yt_studio_server.py`](../scripts/yt_studio_server.py)) & Steve Review Page ([`campaigns/grain-to-glass-fb/README.md`](../campaigns/grain-to-glass-fb/README.md))**:
     - Added the **📣 Facebook Ads (4:5)** view to `./yt_studio.sh web` (`http://127.0.0.1:8765`) for zero-token script/voice/slide editing and 1-click re-rendering, plus a GitHub review `README.md` for Steve.
* **Next Steps (Resume Point)**:
  1. Collect Steve's feedback on Concept 1 (`campaigns/grain-to-glass-fb/`) and swap in a real Brewfather Notes screenshot (`brewfather_screenshot_path` in `fb_ads_config.json`).
  2. Sharpen **Concept 2** and **Concept 3** one by one once Concept 1 feedback is in.

---

## 2026-11-20 - Recipe Import Weekend Campaign Strategy: "Grain-to-Glass Feedback System" Positioning (`main`)

* **Decisions Logged**:
  1. **Category Positioning Pivot ([`recipe_import_launch.md`](campaigns/recipe_import_launch.md))**:
     - Shifted the Recipe Import marketing narrative away from a convenience-only hook (*"save 10 seconds / zero double-entry"*) to a category-defining identity: **"Beer Judge Mobile — Your New Grain-to-Glass Feedback System."**
     - Core premise: Homebrewers already track everything from grain to keg in Brewfather/BeerSmith, then data goes dark at the glass. Beer Judge Mobile closes the loop for the first time — tying structured tasting feedback back to the exact recipe and `Batch #` to improve recipes and verify batch-over-batch tweaks.
  2. **Dual Narrative Angles Locked**:
     - **Angle A ("The Missing Half of Your Brew Log")**: Data-gap / connected-brewhouse systems hook (*"Your Brew Log Shouldn't Stop at the Keg."*).
     - **Angle B ("Did Your Tweak Actually Work?")**: Craft & recipe-iteration hook (`Batch #1 → Tweak → Batch #2`, blind QR labels at Homebrew Shares, multi-palate off-flavor consensus).
  3. **Weekend Rollout Arc (Target Kickoff: Fri Night Nov 20, 2026)**:
     - **Friday**: Introduce **Grain-to-Glass Feedback System** (3 framing options drafted in [`recipe_import_launch.md`](campaigns/recipe_import_launch.md) — owned-channel flag-plant, fellow-brewer Facebook Group reveal, and short video/Reel caption).
     - **Saturday**: Craft & Tweak Loop (`Batch #1 → Batch #2` + Anonymous Blind QR).
     - **Sunday**: Connected Brewhouse walkthrough (2-way Brewfather sync + zero-key BeerSmith `.bsmx` / BeerXML import) with updated founder copy (*"Give it a try — your first few batches are on us"*, *"bottle or growler labels"*, *"Homebrew Share"*).
* **Next Steps (Resume Point After Break)**:
  1. Pick final Friday kickoff framing (Option 1, Option 2, Option 3, or hybrid for owned channels vs. Facebook Groups).
  2. Confirm whether the Recipe Import update is live in both App Store & Google Play tonight (launch vs. teaser wording).
  3. Confirm target weekend channels (Facebook Page, Facebook Homebrew Groups, Instagram/Reels, YouTube/Shorts, Reddit) and decide whether to ship tonight using existing `week-02-recipe-import` assets + refreshed copy or generate refreshed `4:5` cards from `youtube/raw_assets/fresh_screens/`.

---

## 2026-11-15 - Evening Session Wrap-up: Google Cloud Text-to-Speech API Integration, Live `Sample Blonde Ale (Batch #1)` Screen Capture & Video #1 / #2 Storyboard Prototypes (`main`)

* **Accomplished**:
  1. **Google Cloud Text-to-Speech API Integration ([`yt_studio_engine.py`](../scripts/yt_studio_engine.py), [`yt_studio_server.py`](../scripts/yt_studio_server.py))**:
     - Wired `https://texttospeech.googleapis.com/v1/text:synthesize` into the Local Browser Studio (`http://127.0.0.1:8765`) with support for **Chirp 3 HD** (`en-US-Chirp3-HD-Charon`, `Puck`, `Fenrir`, `Aoede`, `Kore`), **Journey** (`en-US-Journey-D`/`F`), **Studio** (`en-US-Studio-Q`/`O`), and **Neural2** voices, storing the API key locally in gitignored `.studio_cache/google_tts_api_key.txt`.
  2. **Sentence-Locked Multi-Beat Compositor & PNG Ken Burns Support ([`compose_youtube_video.swift`](../scripts/compose_youtube_video.swift))**:
     - Fixed the 1.75s Chapter Title Card voiceover lag and added support for `visual_beats` / `dual_beats` and `.png`/`.jpg` static/zoom frames alongside `.mp4` clips.
  3. **Live `Sample Blonde Ale — Batch #1` Screen Recording (`youtube/raw_assets/bjm_batch1_real.mp4`)**:
     - Recorded a clean 180s 1080p capture from the Android Emulator (`emulator-5554`) with stale `"Happy Lite"` drafts wiped, showing the new `Brewfather` & `BeerSmith` buttons, `Sample Blonde Ale (Batch #1)` import, `Batch # = 1` auto-fill, EZ Bottle QR Label generation, 3 fellow homebrewers (`Homebrew Mike`, `Cascade Sarah`, `Malty Dave`) scanning & rating `Batch #1`, and `Evaluation History -> Sample Blonde Ale -> Batch: 1 -> Feedback list`.
  4. **Video #1 & Video #2 Script & Visual Prototypes ([`render_video1_website_intro.py`](../scripts/render_video1_website_intro.py), [`render_video2_brewfather_beersmith.py`](../scripts/render_video2_brewfather_beersmith.py), [`render_real_motion_videos.py`](../scripts/render_real_motion_videos.py))**:
     - Built initial prototypes for **Video #1 (Website & Flagship Intro)** modeled on `~/Downloads/FB Intro.mp4` and **Video #2 (Option A: The Batch #1 Bottle Share Story)**.
* **Next Steps (Resume Point)**:
  1. **Refine Video #2 (and Video #1) Visuals & Pacing**:
     - Review why Video #2 still felt "meh" (e.g., compositing/cropping of the emulator screen vs. native Camtasia/motion transitions like `FB Intro.mp4`, Brewfather screen capture vs. live browser recording, and timing between spoken beats and screen actions) and iterate on a cleaner, higher-polish cut tomorrow.

---

## 2026-11-08 - Zero-Token Local Browser YouTube Studio, High-Contrast Dark Palette & Natural Acronym Prosody (`main`)

* **Accomplished**:
  * Built a permanent, zero-token self-serve YouTube editing & rendering workbench (`./yt_studio.sh`, `scripts/yt_studio_server.py`, `scripts/yt_studio_engine.py`, and single-source-of-truth [`youtube/playlist_config.json`](../youtube/playlist_config.json)) backed by repo-local `.venv` + compiled Swift `.bin/` tools so edits survive reboots with zero cloud AI cost:
    1. **Local Browser Studio (`http://127.0.0.1:8765`)**: Live palette color pickers + 3 dark-theme presets (`Dark Stout & Hop Gold`, `Midnight Brewhouse Slate & Amber`, `Rich Mahogany Cellar & Cream`), `Phone Screen Comfort Dimmer` (`phoneDimAlpha` in `scripts/compose_youtube_video.swift`), editable TTS `Pronunciation Dictionary`, per-chapter script/bullet/pill editors, `2s` voice preview, `1.5s` slide PNG preview, and single-episode/Short MP4 render buttons with live progress logs and embedded video playback.
    2. **Natural Acronym Prosody (`I.P.A.`)**: Replaced spaced `"I P A"` (`"IP-A"` split) across all 7 episodes & Shorts with natural English acronyms (`IPA`, `EZ`, `QR`, `SRM`, `PDF`, etc.) paired with `pronunciation_fixes` (`"IPA" -> "I.P.A."`, `"Beer Judge Mobile" -> "Beer-judge Mobile"`, `".bsmx" -> "dot B.S.M.X."`) verified via 40ms RMS waveform analysis to eliminate intra-word gaps.
    3. **High-Contrast Dark Studio Palette**: Eliminated bright cream/orange `light`-theme slides in favor of a unified `Dark Stout & Hop Gold` palette (`#FFFFFF` headlines, `#EDE3D8` body copy, `#FFD180` hop-gold accents on `#2B1B10` badges over `#1B110B` espresso background) plus subtle phone screen comfort dimming (`0.06`).
    4. **Episode 01 Chapter 1 Clarity**: Rewrote Ep 01 Ch 1 (`Setup in Seconds`) card, callout stage, and narration to explicitly frame **creating a custom QR label to track tasting feedback for your brew — either manually in a few clicks or by importing a recipe from BeerSmith or Brewfather**.

---

## 2026-11-08 - Founder Terminology, Brewer-Speak Cadence & TTS Prosody Polish Across All 7 YouTube Episodes & Shorts (`main`)

* **Accomplished**:
  * Applied founder review & broadcast script refinements across all visual HTML plates/callout cards (`scripts/render_youtube_playlist.py`), studio neural TTS voiceover scripts (`scripts/produce_youtube_audio_edition.py`), Shorts, thumbnails, [`YOUTUBE_NARRATION_SCRIPTS.md`](../YOUTUBE_NARRATION_SCRIPTS.md), and [`YOUTUBE_PLAYLIST_GUIDE.md`](../YOUTUBE_PLAYLIST_GUIDE.md):
    1. **Authentic Homebrewing Terminology**: Replaced `"patio share"` / `"backyard share"` with **`"Homebrew Share"`** / **`"homebrew shares"`**, `"bottle collars"` / `"QR collar tags"` with **`"bottle or growler labels"`** / **`"Blind QR Label"`**, and `"drop a share link in your club chat"` with **`"share a direct link with fellow homebrewers"`**.
    2. **Broadcast Cadence & Brewer-Speak Polish**: Split multi-clause sentences into natural breathing beats across all 7 episodes and Shorts, replaced software jargon with brewer-first phrasing (*"counts each compound once per judge"*, *"two for Diacetyl and one for Oxidation"*, *"auto-total"*, *"posts"*, *"crown the club's crowd favorite"*), and replaced comma splices in every CTA with a clean sentence-boundary pause before *"Your first few batches are on us."*
    3. **Zero-Pause Brand Prosody & IPv4 TTS Transport**: Acoustic 40ms RMS dB analysis revealed `en-US-AndrewMultilingualNeural` inserted a `240ms` (`-87 dB`) clause-break pause after `"Beer"` in `"Download Beer Judge Mobile free"`; switching spoken TTS tokens to `"Beer-judge Mobile"` eliminated the pause completely (`0ms` silent gap). Pinned `aiohttp.TCPConnector(family=socket.AF_INET)` + atomic `.part` writes + MD5 content-hash caching (`{stem}_{md5}.mp3`) for fast, rock-solid TTS synthesis.
    4. **Updated End-Slate & Pricing CTA**: Removed `"judging is free forever"` / `"100% Free Forever"` across all 7 episode End Slates, Shorts End Slates, thumbnails, callouts, and voiceovers in favor of **`"Give it a try — your first few batches are on us"`**.

---

## 2026-11-08 - 7-Episode YouTube Feature Deep-Dive Playlist & Shorts Series (`main`)

* **Accomplished**:
  * Built `scripts/compose_youtube_video.swift`, `scripts/render_youtube_playlist.py`, and `scripts/generate_youtube_guide.py` to render multi-chapter `16:9` (`1920×1080` H.264) YouTube videos with clean `2.3s` Chapter Title Cards, `0.28s` crossfades, chapter-synchronized Timed On-Screen Callout Stages (single-phone and dual-phone), `3.2s` CTA End Slates, and automatic `00:00` YouTube Chapter timestamp export (`youtube/chapters_summary.json`).
  * Produced all **7 Full `16:9` Feature Deep-Dive Episodes** (`youtube/episodes/ep01..ep07.mp4`), **7 Paired `9:16` (`1080×1920`) YouTube Shorts** (`youtube/shorts/short_ep01..ep07.mp4`), **7 Custom `16:9` (`1920×1080`) High-CTR Thumbnails** (`youtube/thumbnails/thumb_ep01..ep07.png`), animated GIF previews (`youtube/previews/`), and master publishing kit [`YOUTUBE_PLAYLIST_GUIDE.md`](../YOUTUBE_PLAYLIST_GUIDE.md):
    1. **Ep 01 (`ep01_ez_vs_pro_requests`)**: Manual vs. 1-tap import, `EZ` Casual vs. `Pro` Detailed toggle, `Classic Style` vs. `Free Style` (+ voice mic), `Anonymous` blind switch, and `QR Code` / `Share link` / `Email invite`.
    2. **Ep 02 (`ep02_ez_vs_pro_evaluations`)**: 45-second `EZ` review (`1–5 ★` + SRM glass picker) vs. 5-step `50-pt` `Pro` evaluation, hands-free speech-to-text mic, `FaultsModalWidget` off-flavor checklist, `/50` category math, and 100% free judge PDF export.
    3. **Ep 03 (`ep03_history_deep_dive`)**: Search & `Filter` modal, multi-batch recipe iteration (`Centennial West Coast IPA`: `Batch #1` `36.5/50` w/ `Diacetyl (2)` → `Batch #2` `43.5/50` `Excellent` w/ `0` faults), `Feedback` Judge Portfolio tab, and `5` active brews vs. cloud-synced `Brewery Archive`.
    4. **Ep 04 (`ep04_brewfather_beersmith_sync`)**: `API Integrations` setup (`Brewfather | BeerSmith / XML` + `Test Connection`), 1-tap Brewfather cloud import, `.bsmx`/`.xml` BeerXML upload, and automatic 2-way score writeback (`sync-brewfather-feedback`) into Brewfather batch notes.
    5. **Ep 05 (`ep05_club_night_blind_flights`)**: Pre-meeting `Anonymous` blind QR collar prep, live side-by-side `iPhone 18 Pro` Brewer + `Pixel 8 Android` Taster club pour, and Realtime `PANEL CONSENSUS` reveal.
    6. **Ep 06 (`ep06_off_flavor_panel_consensus`)**: Multi-palate deduplicated fault tagging (`Diacetyl (2)`, `Oxidation (1)`), 5-category sub-score averages, in-app `Resources` guides, and verified `Batch #2` fix.
    7. **Ep 07 (`ep07_free_judging_credits_and_pro`)**: 100% free forever judging, `3` free starter batches (`2 EZ + 1 Pro`), free rewarded or `$0.99` cloud-synced `Beer Credits`, and `Brewer Pro` (`$4.99/mo` or `$39.99/yr` `Annual · Save 33%`).
  * Built `scripts/mux_audio_mp4.swift` and `scripts/produce_youtube_audio_edition.py` to master all **7 Full `16:9` Episodes** and **7 Paired `9:16` Shorts** with `48 kHz` `192 kbps` Stereo AAC audio — combining **Studio Neural TTS Narration (`en-US-AndrewMultilingualNeural`)** (with chapter durations & phone clip speeds dynamically locked to each spoken beat) and a **100% Original Content-ID-Safe Acoustic Brewhouse Background Score** (`92 BPM` fingerpicked guitar harmonics, warm Fender-Rhodes pad, upright bass, and brushed percussion with lookahead sidechain ducking from `-14.5 dBFS` to `-24.5 dBFS` under voiceover).
  * Verified **zero** third-party certification trademark strings across all 7 episodes, Shorts, thumbnails, spoken narration scripts, and markdown documentation.

---

## 2026-11-07 - Redone 4-Week Facebook Homebrew Group Re-Introduction & Rollout (`main`)

* **Accomplished**:
  * Reorganized `campaigns/` cleanly around the **4-Week Facebook Homebrew Group Re-Introduction & Feature Rollout** and authored master schedule + copy deck [`CALENDAR_AND_COPY_DECK.md`](../CALENDAR_AND_COPY_DECK.md):
    * **Week 1 (`campaigns/week-01-meet-beer-judge-mobile/`)**: Flagship Re-Introduction (*"Beyond 'Tastes Good, Man!'"*) — iOS & Android framed `4:5` (`1080×1350` H.264) silent-scroll videos + GIFs, 4 `4:5` (`2160×2700` @2x) cards, and 8 raw `9:41` screenshots (`Dashboard`, `PANEL CONSENSUS · 42.3 / 50`, `50-Pt Pro Scoresheet`, `WelcomeAllowanceSheet`).
    * **Week 2 (`campaigns/week-02-recipe-import/`)**: Relocated and integrated our complete Recipe Import spotlight (`10` `4:5` cards, `6` framed `4:5` MP4s + GIFs, `12` raw PNGs, `6` raw MP4s + GIFs).
    * **Week 3 (`campaigns/week-03-two-phones-one-pour/`)**: Built `scripts/compose_dual_framed_mp4.swift` and produced synchronized **Dual-Phone Side-by-Side `4:5` (`1080×1350` H.264) Split-Screen Videos** + GIFs + `4:5` Cards across **3 editions**: `cross_platform/` (`iPhone 18 Pro` Brewer QR → `4.7 ★` Consensus + `Google Pixel 8` Taster 5-star review), `ios/` (Dual iPhone), and `android/` (Dual Pixel).
    * **Week 4 (`campaigns/week-04-blind-flights-and-modes/`)**: Brewer Mastery (*"Blind Flights, EZ Stars & 50-Point Consensus"*) — iOS & Android framed `4:5` (`1080×1350` H.264) silent-scroll videos + GIFs, 4 `4:5` (`2160×2700` @2x) cards, and 6 raw `9:41` screenshots (`Anonymous Blind QR`, `EZ Casual Sheet`, `Off-Flavor Consensus: Diacetyl (2)`).
  * Verified **zero third-party certification trademark strings** across all scripts, HTML/CSS templates, and copy decks.

---

## 2026-11-07 - Repository Initialization & Cross-Platform Recipe Import Campaign (`main`)

* **Accomplished**:
  * Initialized [`github.com/beerjudgemobile/marketing`](https://github.com/beerjudgemobile/marketing) with Google OKF v0.2 documentation (`knowledge/`) and reusable iOS + Android capture/compositing scripts (`scripts/`).
  * Produced and published the initial Recipe Import Facebook Homebrew Group campaign across **iPhone 18 Pro (iOS)** and **Google Pixel 8 (Android)** (`0` third-party certification trademark references).
