---
name: marketing-copy
description: >-
  Direct-response social ad copywriting, spoken video scriptwriting (Facebook 4:5 boosted ads,
  YouTube episodes & Shorts), above-the-fold hook craft, and Beer Judge Mobile brand/product-truth
  guardrails. Use whenever drafting, editing, critiquing, or auditing marketing copy, post captions,
  on-screen headlines, or spoken voiceover scripts.
---

# Marketing Copy & Spoken Video Scriptwriting Skill

Actionable rules and automated checks for writing natural, high-retention social ads and spoken voiceover scripts—specifically tuned for **Beer Judge Mobile** and fellow homebrewers.

---

## 1. Core Spoken-Script Rules ("Write for the Ear, Not the Brochure")

1. **The "See the Proof, Speak the Takeaway" Rule**
   - **Never read screen numbers, decimal scores, file extensions, or fault counts out loud** when the visual already shows them (e.g., never narrate *"scored thirty-six point five out of fifty with two diacetyl flags"* or *"dot B S M X"*).
   - **Screen job**: Show concrete proof (`Batch #1: 36.5 → Batch #2: 43.5`, `Brewfather Notes`, `QR Label`).
   - **Voice job**: Speak the plain-English brewer feeling (*"See if Batch two actually improved — instead of guessing."*).
2. **14-Word Spoken Sentence Ceiling & Breath Cadence**
   - Keep spoken sentences **under 14–16 words** so TTS (`en-US-Chirp3-HD-Charon`) breathes naturally instead of sounding rushed or robotic.
   - **Kill 4–5 item laundry lists in narration**: Never say *"appearance, aroma, flavor, off-flavor flags, and quick ratings"* in one breath. Pick 2–3 plain words (*"aroma, flavor, and quick ratings"*) and let on-screen callout chips carry the rest.
3. **Word Budget by Video Target (`~2.5` spoken words/sec including scene pauses)**
   - **15–20s Teaser / Short**: `32–42` spoken words total (`3` scenes).
   - **32–38s Punchy Facebook Feed Ad (`4:5`)**: `68–98` spoken words total (`5` scenes, `12–19` words per scene).
   - **42–48s Feature Walkthrough Feed Ad (`4:5`, `target_duration_sec: 45`)**: `98–124` spoken words total (`5` scenes, unhurried cadence synced to multi-screenshot flashes).
4. **Club-Night Barstool Test (Zero Jargon / Zero SaaS Speak)**
   - Read every line asking: *"Would a homebrewer actually say this handing a bottle to a buddy at Homebrew Share?"*
   - Replace stiff/clinical words (*"actionable sensory telemetry"*, *"flagging diacetyl"*, *"structured evaluation workflow"*) with plain brewer talk (*"know what to tweak next brew day"*, *"spot off-flavors early"*, *"more than a polite 'it's good'"*).
   - **Underwhelmed Taster Shrug Nuance**: When quoting casual unhelpful taster feedback, prefer flat, underwhelmed **"…It's good."** (not enthusiastic *"Tastes good!"*), using an ellipsis (`... it's good.`) in TTS so the voice drops into a flat shrug.

---

## 2. Facebook Boosted Post Copy ("3-Line Mobile Fold")

On mobile feeds, Facebook truncates post text after **3 short lines (`~115–130` characters)** with its own `…See more` link:
1. **Lines 1–2**: Relatable brew-day setup or rhythmic checklist (`<= 42` chars per line).
2. **Line 3**: The **Pattern Break / Tension Question** right before Facebook's fold (`"Feedback from the glass? 'Tastes good, man.'"` or `"Did your tweak work — or just taste different?"`).
3. **Never type literal `…See more`** inside `post_copy` (Facebook injects that UI control itself).
4. **Body Structure Below the Fold**:
   - 1-sentence bridge naming the category: **Beer Judge Mobile is your Grain-to-Glass Feedback System** *(available today on iOS & Android)*.
   - **3 crisp bullets max** (`•`): (1) QR Request Labels + guided prompts, (2) Batch-over-batch History / Batch Drawer, (3) **NEW** Brewfather & BeerSmith Recipe Import + Brewfather Notes sync.
   - Closing CTA: *"Available today on iOS & Android. Give it a try — your first few batches are on us."*

---

## 3. Non-Negotiable Beer Judge Mobile Product-Truth Guardrails

> [!IMPORTANT]
> Every script, on-screen headline, callout card, and post caption MUST obey all 7 rules:

1. **Available Today vs. NEW**: Beer Judge Mobile is **already available today** on iOS & Android; **Brewfather & BeerSmith Recipe Import** is the **NEW** feature.
2. **NO `"side-by-side"` Claim**: Never claim *"side-by-side"* batch comparison (batches open via the **Batch Drawer** in History, not a split-screen UI).
3. **NO Overpromising Essays**: Never promise *"real tasting notes"* as if casual friends write paragraphs. Say **guided prompts** walk tasters through aroma, flavor, and quick ratings.
4. **Exact QR Label Phrasing**: Say **"Create QR Request Labels, stick on a bottle or growler, and share"** (never *"bottle collars"*). Use **"Homebrew Share"** when naming casual sharing.
5. **Brewfather vs. BeerSmith Accuracy**:
   - **Brewfather**: 1-tap cloud import **AND** auto-logs feedback summaries tagged by `Batch #` into **Brewfather Recipe Notes** (`PATCH /v2/recipes/:id`). Use a clearly badged `SCREENSHOT PLACEHOLDER` until a live screenshot is supplied (never `fresh_screens/bf_*.png` HTML mockups).
   - **BeerSmith / BeerXML**: Direct recipe file import (`.bsmx` / `.xml`) — **never** claim BeerSmith auto-syncs notes back!
6. **Approved Trial CTA**: Use **"Give it a try — your first few batches are on us"** (never *"100% Free Forever"*).
7. **Zero Certification Trademarks**: Include **zero** third-party judging organization or certification acronym/trademark strings anywhere.

---

## 4. Mandatory Validation Step

After drafting or editing any ad script or `fb_ads_config.json`, run the automated copy & pacing auditor:

```bash
python3 ~/.gemini/config/skills/marketing-copy/scripts/audit_ad_copy.py /Users/happylife/marketing/campaigns/grain-to-glass-fb/fb_ads_config.json
```

Fix all flagged word-budget overruns, >16-word spoken sentences, spoken jargon/decimals, fold overflows, and guardrail violations before rendering TTS/MP4.
