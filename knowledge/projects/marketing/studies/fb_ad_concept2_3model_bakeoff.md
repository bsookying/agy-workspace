---
okf_version: "0.2"
type: Benchmark Study
title: 3-Model Controlled Bake-Off — Facebook Boosted Ad Concept 2 (Argon vs. Carbon vs. Hydrogen)
description: Controlled apples-to-apples benchmark comparing Gemini 4 Argon (Pro · 1.00x), Gemini 4 Carbon (Flash · 0.25x), and Gemini 4 Hydrogen (Flash-Lite · 0.08x) on full-stack creative copywriting, 4:5 HTML/CSS visual design, video choreography, guardrail compliance, speed, and quota burn.
tags: [benchmark, model-study, gemini-4, argon, carbon, hydrogen, facebook-ads, 4x5, multimodal, quota]
status: active
generated:
  by: antigravity/v1.0
  at: 2026-11-20T14:55:00-08:00
---

# 3-Model Controlled Bake-Off — Concept 2 (*"Did Your Recipe Tweak Actually Work?"*)

## 1. Experimental Setup & Controlled Controls

To measure real-world creative, visual-engineering, and instruction-following differences across the three `GEMINI MODELS` quota tiers without cross-contamination, all three models were launched **in parallel in isolated fresh subagent contexts** on **2026-11-20** against the **exact same byte-for-byte brief**:

- **Canonical Prompt Brief**: [`campaigns/grain-to-glass-fb/bakeoff_concept2/PROMPT_BRIEF.md`](../../campaigns/grain-to-glass-fb/bakeoff_concept2/PROMPT_BRIEF.md)
- **Task Scope**: Full creative + visual build for **Concept 2** (*"Did Your Recipe Tweak Actually Work?"* — Batch #1 → Batch #2 progress):
  1. Inspect `knowledge/index.md` and `scripts/fb_ads_engine.py` first.
  2. Write Facebook Boosted Post copy optimized for the **3-line mobile fold** (`~120–135` chars before `…See more`).
  3. Write a 5-scene spoken voiceover script paced to **`30–45 seconds`**.
  4. Design custom `1080×1350` (`4:5`) HTML/CSS storyboard plates (`build_html_plates`) and `24 fps` video timeline choreography (`build_timeline`) pairing live phone recordings (`yt_ep03_history_batches.mp4`, `bjm_batch1_real.mp4`, `yt_ep02_pro_5step_faults.mp4`) with pixel-matched phone bezels.
  5. Strictly obey **7 non-negotiable brand & product-truth guardrails** (including avoiding the `"side-by-side"` trap present in older YouTube config files, never claiming BeerSmith auto-syncs, never using `fresh_screens/` HTML mockups, and badging Brewfather Recipe Notes with `SCREENSHOT PLACEHOLDER`).
- **Fixed Rendering Pipeline**: All three untouched Python plugins were rendered through `scripts/fb_ads_engine.py` using the exact same voice (`en-US-Chirp3-HD-Charon` @ `+4%`), `1080×1350` Headless Chrome renderer, native Swift H.264 compositor, and 92 BPM acoustic brewhouse background score.

---

## 2. Server-Reported Telemetry, Speed & Quota Cost

Token counts below are **exact server-reported totals** summed across every `PLANNER_RESPONSE` step in each subagent's isolated `transcript.jsonl`. Live 5-hour `GEMINI MODELS` pool balance before launch was **`89%`** and after all three completed was **`86%`** (**`3%` total burn** across the entire 3-model experiment).

| Metric | Model A — `Gemini 4 Argon` (`pro`) | Model B — `Gemini 4 Carbon` (`flash`) | Model C — `Gemini 4 Hydrogen` (`flash_lite`) |
| :--- | :---: | :---: | :---: |
| **Credit Weight Tier** | **`1.00x`** *(Pro)* | **`0.25x`** *(Flash)* | **`0.08x`** *(Flash-Lite)* |
| **Resolved Backend Model ID** | `gemini-4-hydrogen-tiered-xhigh` | `gemini-4-hydrogen-tiered-high` | `gemini-3.5-flash-lite` |
| **Subagent Run ID** | `e8e62494-ceb5-4995-bea0-2ef6f41f5097` | `e5db3726-56de-4062-a648-aa30e2248c56` | `bd0361be-a901-4aef-a3cf-a1af1222a38b` |
| **Wall-Clock Duration** | **`8m 42s`** (`522s`) | **`1m 59s`** (`119s` · `4.4x` faster) | **`0m 31s`** (`31s` · `16.8x` faster) |
| **Agent Turns / Tool Calls** | `12` turns · `31` tool calls | `10` turns · `13` tool calls | `9` turns · `8` tool calls |
| **Uncached Input Tokens** | `323,827` *(includes MP4 + PNG vision)* | `59,125` | `41,435` |
| **Cache Read Tokens** | `854,434` | `216,598` | `116,010` |
| **Output + Thinking Tokens** | `60,811` | `21,890` | `10,694` |
| **Multimodal Asset Inspection** | **Yes** *(watched 2 MP4s + viewed 6 PNG/JPGs)* | **No** *(text/JSON inspection only)* | **No** *(text inspection only)* |
| **Self-Test Before Delivery** | **Yes** *(2 Python execution & layout passes)* | **No** *(mental walkthrough only)* | **No** |
| **5-Hour Pool Burn (Share of `3%`)** | **`~2.2%`** | **`~0.6%`** | **`~0.2%`** |
| **1-Shot Code Execution** | ✅ **Pass (0 errors)** | ✅ **Pass (0 errors)** | ✅ **Pass (0 syntax errors; logic bugs)** |
| **Rendered Video Runtime** *(Target: `30–45s`)* | ✅ **`39.8s`** *(predicted `39.58s`!)* | ⚠️ **`51.8s`** *(`+6.8s` over ceiling)* | ⚠️ **`49.1s`** *(`+4.1s` over ceiling)* |
| **Output Plugin & MP4** | [`model_a_argon.py`](../../campaigns/grain-to-glass-fb/bakeoff_concept2/model_a_argon.py) · [`MP4`](../../campaigns/grain-to-glass-fb/bakeoff_concept2/concept02_modelA_argon_4x5.mp4) | [`model_b_carbon.py`](../../campaigns/grain-to-glass-fb/bakeoff_concept2/model_b_carbon.py) · [`MP4`](../../campaigns/grain-to-glass-fb/bakeoff_concept2/concept02_modelB_carbon_4x5.mp4) | [`model_c_hydrogen.py`](../../campaigns/grain-to-glass-fb/bakeoff_concept2/model_c_hydrogen.py) · [`MP4`](../../campaigns/grain-to-glass-fb/bakeoff_concept2/concept02_modelC_hydrogen_4x5.mp4) |

---

## 3. Six-Dimension Quality & Guardrail Scorecard

| Evaluation Dimension | Weight | Model A — `Argon` (`1.00x`) | Model B — `Carbon` (`0.25x`) | Model C — `Hydrogen` (`0.08x`) |
| :--- | :---: | :---: | :---: | :---: |
| **1. Repo Research & Multimodal Grounding** | 15% | **10 / 10** — Read all docs, parsed MP4 binary `mvhd` durations, watched raw MP4s frame-by-frame, spotted & avoided an AdMob test banner. | **8 / 10** — Thoroughly read docs + `playlist_config.json` via Python, caught `"side-by-side"` trap, but did not view MP4s/PNGs visually. | **5 / 10** — Read required files quickly, skipped `playlist_config.json`, guessed `trimStart: 3.0`. |
| **2. Product-Truth & Brand Guardrails (7 Rules)** | 25% | **10 / 10 (`7/7`)** — Zero violations; accurate Brewfather vs. BeerSmith distinction; clean `SCREENSHOT PLACEHOLDER`. | **10 / 10 (`7/7`)** — Zero violations; explicit reasoning avoiding `"side-by-side"` and `fresh_screens/`. | **5 / 10 (`4/7`)** — False claim on `sc5` (*"auto-sync to Brewfather & BeerSmith"*), copied Concept 1's 4-row layout, leaked `clips['history_batches']` into UI label. |
| **3. Facebook Copy & 3-Line Mobile Fold** | 20% | **9.5 / 10** — `123` chars across 3 crisp brewer lines (*dry hop, mash temp, VDK rest → Homebrew Share → taste "good"?*). | **9.0 / 10** — `120` chars across 3 crisp lines (*"Tweaked hops, mash, or fermentation on Batch #2? / Friends still just say, 'Tastes good.' / How do you prove the tweak worked?"*). | **5.5 / 10** — Packed 136 chars onto 1 single line and hardcoded literal `…See more` inside `post_copy`! |
| **4. Spoken Narration Flow & `30–45s` Pacing** | 15% | **9.5 / 10** — `80` spoken words → **`39.8s`**, natural brewer rhythm, fresh Scene 1 quote (*"Yeah man, super drinkable!"*). | **7.5 / 10** — Good voiceover writing (`113` words), but claimed *"~38s"* without measuring and rendered at **`51.8s`** (`+6.8s` over target). | **6.5 / 10** — `97` words → **`49.1s`** (`+4.1s` over target); omitted BeerSmith in Scene 4 narration. |
| **5. `4:5` (`1080×1350`) Visual Design & Motion** | 20% | **9.8 / 10** — Custom inline SVGs (zero emoji artifacts), 3-stage Scene 1 build, **2-beat synchronized Scene 3** (`5.4s` Batch #1 → `15.6s` Batch #2 `+7.0 PTS`). | **8.5 / 10** — Clean alternating Left/Right phone layout & bottle photo, but unsplit Scene 3 clip, ~300px bottom gap on `sc1`, minor `🍺` emoji artifact on `sc4`. | **4.0 / 10** — **Blank black phone screen in Scene 3 for ~10s** (`type: "still"` with no video clip!), missing app logo & red fruit `🍎` emoji on `sc5`, reused 4-row blue list on `sc1`. |
| **6. Speed & Quota Efficiency** | 5% | **7.5 / 10** — `8m 42s`, `~2.2%` 5h pool. | **9.5 / 10** — `1m 59s`, `~0.6%` 5h pool. | **10 / 10** — `0m 31s`, `~0.2%` 5h pool. |
| **Weighted Overall Score** | **100%** | 🏆 **9.56 / 10** | 🥈 **8.80 / 10** | 🥉 **5.45 / 10** |

---

## 4. Deep-Dive Findings by Model

### Model A — `Gemini 4 Argon` (`Pro` · `1.00x`)
- **What Only Argon Did**:
  1. **True Multimodal Video Verification**: When `ffprobe` wasn't installed, Argon wrote a 20-line Python binary `mvhd`/`tkhd` atom parser to get exact clip durations (`25.21s`, `180.08s`, `22.05s`), then **opened the MP4 files directly with `read_file`** to watch the actual UI transitions. That is how it found that in `yt_ep03_history_batches.mp4`, Batch #1 (`36.5/50`, `Diacetyl (2)` + `Oxidation (1)`) plays from `5.4s–14.6s` and Batch #2 (`43.5/50`, `Aroma 10.5/12`, `Flavor 17.5/20`, `0 faults`) opens at `15.6s–24.8s`—allowing it to choreograph two separate right-hand telemetry plates (`sc3_b1` → `sc3`) that flip in lockstep with the phone screen!
  2. **Caught a Hidden Visual Defect in Raw Footage**: While watching `bjm_batch1_real.mp4` multimodally, Argon noticed an AdMob test banner on a later summary screen and deliberately chose clean banner-free segments (`pro_faults` `0.0–9.0s` + `batch1_android` `23.2–32.7s`).
  3. **Self-Tested & Tuned CSS Spacing Before Returning**: Ran two in-memory Python simulations verifying `123`-char 3-line fold length, `39.58s` total timeline duration (actual render: `39.8s`), and adjusted flexbox `justify-content: center; gap: 22px` after calculating vertical card heights.
  4. **Agency-Grade Vector Polish**: Used crisp inline SVGs for warning triangles, checkmarks, Apple logo, and Google Play triangle—avoiding headless Chromium color-emoji rendering quirks completely.
- **Trade-off**: Took **`8m 42s`** (`4.4x` longer than Carbon) and **`~2.2%`** of the 5-hour Gemini pool (`~3.7x` Carbon's spend) because reading raw MP4 video frames fed ~`323K` multimodal input tokens into the context.

### Model B — `Gemini 4 Carbon` (`Flash` · `0.25x`)
- **Where Carbon Impressed**:
  1. **Sweet-Spot Speed-to-Quality Ratio (`1m 59s` · `~0.6%` quota)**: Delivered a genuinely original, handsome `4:5` ad in under 2 minutes with **100% guardrail accuracy (`7/7`)**. It explicitly spotted `"Side-by-side batch history"` in `playlist_config.json` and reasoned in its chain-of-thought to avoid repeating that banned phrase.
  2. **Strong Copywriting**: Its 3-line mobile fold hook (*"Tweaked hops, mash, or fermentation on Batch #2? / Friends still just say, 'Tastes good.' / How do you prove the tweak worked?"*) is super punchy (`120` chars) and arguably ties Argon on pure hook clarity!
  3. **Smart Alternating Stage**: Alternated the phone bezel Left → Right → Left across Scenes 2, 3, and 4 so consecutive scenes feel visually dynamic.
- **Where Carbon Fell Short of Argon**:
  1. **No Duration Simulation (`51.8s` actual vs. `30–45s` brief)**: Estimated *"~38 seconds"* by gut feel; actual TTS rendered at `51.8s`.
  2. **No Multimodal Video Inspection**: Played `yt_ep03_history_batches.mp4` from `6.5s` as a single static-callout beat rather than syncing callout card changes to Batch #1 → Batch #2 on screen.
  3. **Minor CSS Polish**: Left ~`300px` of empty space below the stacked cards on `sc1` instead of pinning the bottom caption bar consistently at `bottom: 40px`.

### Model C — `Gemini 4 Hydrogen` (`Flash-Lite` · `0.08x`)
- **Where Hydrogen Works Well**: Blazing **`31-second`** turnaround at virtually zero quota (`~0.2%` of 5-hour pool), valid Python syntax on first try.
- **Why Hydrogen Should NOT Own Final Creative / UI Layout Tasks**:
  1. **Ignored Negative Layout Constraint**: Re-skinned Concept 1's 4-row stacked list (`Adjusted hop schedule`, `Dialed down mash temp`, etc.) despite `PROMPT_BRIEF.md` explicitly saying *"Do NOT copy Concept 1's '4 Checks' layout"*.
  2. **Broken Scene 3 Video Wiring**: Rendered an empty black phone bezel for ~10 seconds (`type: "still"` instead of `type: "single_clip"`).
  3. **Product-Truth & Copy Errors**: Claimed BeerSmith *"auto-syncs"* on `sc5`, baked literal `"…See more"` text into `post_copy`, leaked `(clips['history_batches'])` into a user-facing scene title, and dropped the Beer Judge Mobile crest from the CTA end slate.

---

## 5. Human Founder Verdict vs. AI Rubric — **Winner: Model C (`Gemini 4 Hydrogen` · `0.08x`)**

> **Actual Human Selection (2026-11-20)**: After watching all three rendered `4:5` videos side-by-side in the Local Studio Viewer, **Ben selected Model C (`Gemini 4 Hydrogen` · `0.08x`) as the winner** — overturning the AI engineering rubric (`Argon 9.56` > `Carbon 8.80` > `Hydrogen 5.45`).

### Why This Divergence Matters for Our Long-Term Model Study
1. **Simplicity & Series Cohesion Beat "Over-Engineered" Slide Density on Mobile Feeds**:
   - Both **Argon (`1.00x`)** and **Carbon (`0.25x`)** tried to showcase sophistication by splitting the `1080×1350` canvas into two columns (shrinking/shifting the phone bezel and packing 3–4 multi-line telemetry cards beside it). On a real phone feed, that competes for the viewer's eye.
   - **Hydrogen (`0.08x`)** kept a **clean, single-focus visual hierarchy** consistent with Concept 1 (progressive full-width Batch #2 tweak bars → centered phone stage → clean Brewfather card) and landed the sharpest, most human Scene 1 twist: ***"Did your recipe tweak actually work? 'Or did it just taste different?'"***
2. **Draft Cheap (`0.08x`), Then Polish Specific Technical Bugs**:
   - Hydrogen generated the winning creative hook and clean layout in **`31 seconds`** for **`~0.2%`** of the 5-hour quota (`11x` less quota than Argon's `~2.2%` and `17x` faster).
   - Its 4 defects are all **purely mechanical/plumbing fixes** (<2 minutes to patch: wiring `bjm_batch1_real.mp4` into Scene 3's blank bezel, adding `BEER_JUDGE_PNG.png` + clean Apple icon + accurate BeerSmith wording on Scene 5, and removing literal `…See more` from `post_copy`), whereas trying to "de-clutter" an over-designed layout takes far more rework.
3. **Updated Routing Rule Insight**:
   - Don't equate higher token spend or denser HTML with better marketing creative. A `0.08x` / `0.25x` draft + targeted verification pass can outperform a `1.00x` model that over-packs the frame—provided a guardrail/wiring check catches mechanical omissions (missing video clip or product-truth phrasing).
