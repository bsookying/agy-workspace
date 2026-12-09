---
type: Campaign Specification
title: Grain-to-Glass Facebook Boosted Video Ads (Concepts 1–3)
description: Architecture, creative specs, copy guardrails, and rendering pipeline for the three official 4:5 (1080×1350) Facebook boosted video ads.
resource: campaigns/grain-to-glass-fb/fb_ads_config.json
tags: [facebook, video-ads, 4x5, brewfather, beersmith, recipe-tweak, grain-to-glass]
status: stable
generated:
  by: antigravity/v1.0
  at: 2026-11-20T23:48:00-08:00
---

# Grain-to-Glass Facebook Boosted Video Ads (`4:5` · `1080×1350`)

Official suite of three native `4:5` (`1080×1350` H.264 + `48 kHz` Stereo AAC) Facebook feed video ads positioning **Beer Judge Mobile** as **Your Grain-to-Glass Feedback System**, narrated with Google Cloud TTS (`en-US-Chirp3-HD-Charon` at `+4%`) over lookahead-ducked acoustic brewhouse background music.

---

## 1. Official Ad & Sneak-Peek Concepts

| Concept ID | Output MP4 & Duration | Plugin Module | Target Audience & Core Hook |
| :--- | :--- | :--- | :--- |
| **`concept1`** | [`concept01_grain_to_glass_4x5.mp4`](/campaigns/grain-to-glass-fb/concept01_grain_to_glass_4x5.mp4) (`46.4s`) | [`concept1_plugin.py`](/campaigns/grain-to-glass-fb/concept1_plugin.py) | **Broad Homebrewers (Category Flag-Plant)**: *Recipe perfected ✓ · Flawless brew day ✓ · Fermentation dialed in ✓ · Packaged to share ✓ → “…Tastes good, man.”* |
| **`concept2`** | [`concept02_recipe_tweak_4x5.mp4`](/campaigns/grain-to-glass-fb/concept02_recipe_tweak_4x5.mp4) (`48.2s`) | [`concept2_plugin.py`](/campaigns/grain-to-glass-fb/concept2_plugin.py) | **Recipe Iterators (`Batch #1 → #2`)**: *Tweaked hops, mash, or yeast on Batch #2? All you get back is… “It’s good.” Did your tweak work — or just taste different?* |
| **`concept3`** | [`concept03_brewfather_sync_4x5.mp4`](/campaigns/grain-to-glass-fb/concept03_brewfather_sync_4x5.mp4) (`47.0s`) | [`concept3_plugin.py`](/campaigns/grain-to-glass-fb/concept3_plugin.py) | **100% Brewfather Brewers (Launch Day)**: *Using Brewfather to track every batch? Mash, gravity, and fermentation are logged. Why let your batch data stop at the glass?* |
| **`concept4a`** | [`concept04a_brewfather_teaser_story_4x5.mp4`](/campaigns/grain-to-glass-fb/concept04a_brewfather_teaser_story_4x5.mp4) (`46.7s`) | [`concept4a_plugin.py`](/campaigns/grain-to-glass-fb/concept4a_plugin.py) | **Brewfather Pre-Launch Teaser (Option A · Story Hook)**: *Mash, Gravity & Fermentation logged → “…It’s good.” → `SNEAK PEEK · DROPPING SOON` 2-Way Brewfather Sync reveal.* |
| **`concept4b` ⭐** | [`concept04b_brewfather_teaser_uifirst_4x5.mp4`](/campaigns/grain-to-glass-fb/concept04b_brewfather_teaser_uifirst_4x5.mp4) (`52.9s`) | [`concept4b_plugin.py`](/campaigns/grain-to-glass-fb/concept4b_plugin.py) | **Brewfather Pre-Launch Sneak Peek (Option B · Founder Approved ⭐)**: *Dialed-in batch vs. “…It’s good, bro” → 3-Tab `Brewfather API` Settings (`✓ Connected`) → Tap `Brewfather` → `Recipes (5)` → `QR Request Label` → Bottle Scan → Brewfather Notes (+ `1.7s` hold) → Consensus & Detail Drill-Down → Android & iOS Closer.* |

---

## 2. Visual & Technical Architecture

- **Master Config**: [`campaigns/grain-to-glass-fb/fb_ads_config.json`](/campaigns/grain-to-glass-fb/fb_ads_config.json)
- **Compositing & Audio Engine**: [`scripts/fb_ads_engine.py`](/scripts/fb_ads_engine.py) + native Swift `AVAssetWriter` compositor (`scripts/compose_youtube_video.swift`, `scripts/mux_audio_mp4.swift`).
- **Synced `9:41` Screenshot Choreography**:
  - Uses crisp `1206×2622` 3x Retina iOS screenshots with gentle `3.5%` Ken Burns motion inside `RECT_4x5_PHONE = [350, 304, 380, 820, 40]` so screen states never drift ahead of voiceover.
  - Pre-renders clean batch-consistent custom overlays in [`campaigns/grain-to-glass-fb/shots/`](/campaigns/grain-to-glass-fb/shots) (`Sample Blonde Ale · Batch #2` for Concept 2; `Centennial West Coast IPA · Batch #4` for Concept 3) with zero `"No data"` placeholders.
  - Includes a realistic **Phone Camera QR Scanner Viewfinder** over [`scene_blonde_ale_bottle_qr_vertical.jpg`](/youtube/raw_assets/scenes/scene_blonde_ale_bottle_qr_vertical.jpg) in Scene 3 and crisp inline SVG store badges in Scene 5.

---

## 3. Real Brewfather Recipe Notes Screenshot (`brewfather_real_notes.png`)

Scene 4 of `concept4b` (and configured across `concept1`, `concept3`, and `concept4a` in [`fb_ads_config.json`](/campaigns/grain-to-glass-fb/fb_ads_config.json)) uses the live dark-mode Brewfather web screenshot [`campaigns/grain-to-glass-fb/brewfather_real_notes.png`](/campaigns/grain-to-glass-fb/brewfather_real_notes.png) (`Sample Blonde Ale — 4.7%`), rendered as a two-tier layout:
1. **Top Window**: Full `web.brewfather.app` dark-mode recipe view with an emerald focus border around the `Notes` section.
2. **Bottom Magnified Loupe (`✓ LIVE BREWFATHER NOTES`)**: Zoomed-in crop of the real synced `🍺 **Beer Judge Mobile Feedback**` lines (`Homebrew Mike`, `Cascade Sarah`, `Malty Dave`) so every word and `[View Official Scoresheet]` link is legible on mobile feeds.

To swap in a different Brewfather screenshot later, replace `campaigns/grain-to-glass-fb/brewfather_real_notes.png` (or update `"brewfather_screenshot_path"` in Studio) and run:
   ```bash
   .venv/bin/python scripts/fb_ads_engine.py concept4b
   ```

---

## 4. Automated Copy & Guardrail Verification

Before re-rendering or publishing any ad edit, run the deterministic copy & spoken-cadence linter:

```bash
python3 ~/.gemini/config/skills/marketing-copy/scripts/audit_ad_copy.py campaigns/grain-to-glass-fb/fb_ads_config.json
```

Enforces:
- **3-Line Mobile Fold**: `<= 138` total characters across the first 3 lines (`<= 58` chars/line) before Facebook's `…See more` cutoff, with no literal `"See more"` text.
- **Spoken Breath Cadence**: `<= 17` words per sentence and zero clinical jargon or decimal scores read aloud.
- **Product-Truth Guardrails**: Zero third-party certification trademarks, no `"side-by-side"` batch UI claims, no `"bottle collar"` phrasing (*"stick on a bottle or growler"*), and exact **Brewfather (2-way cloud API sync)** vs. **BeerSmith (`.bsmx`/BeerXML file import only)** distinction.
