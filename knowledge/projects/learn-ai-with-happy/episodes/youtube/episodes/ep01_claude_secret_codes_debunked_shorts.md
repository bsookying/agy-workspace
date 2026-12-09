---
okf_version: "0.2"
type: Script
title: "EP01 Shorts Scripts — Claude 'Secret Codes' Debunked, 4-File AI Setup & 5-Agent Team"
description: Three standalone, word-for-word 25-35 second vertical 9:16 YouTube Shorts scripts with 1080x1920 safe-zone visual cues, 3-second hooks, Mandatory 15-Second Plain-English Jargon Gate, and Related Video CTAs.
tags: [youtube-shorts, script, ep01, applied-ai-engineering, claude-md, skills, multi-agent, 9x16, learn-ai-with-happy]
timestamp: 2026-12-01T04:25:00-08:00
status: active
---

# EP01 Vertical Shorts Scripts (`3 × 9:16`)

- **Flagship Episode Pack:** [`./ep01_claude_secret_codes_debunked_pack.md`](./ep01_claude_secret_codes_debunked_pack.md)
- **Channel & Tagline:** `@learnaiwithhappy` — *"Easy-to-follow labs. Build real AI skills. Build your Portfolio."*
- **Canvas & Safe-Zone Spec (`scripts/produce_track1.py` `render_9x16_card`):**
  - **Resolution & Audio:** `1080 × 1920` (`9:16`, `30 fps`, `-14 LUFS` integrated loudness, `-26.0 dB` ambient bed).
  - **Safe Content Box:** Outer card `x: 70..1010, y: 220..1680`; inner text & visual focal zone **`x: 140..940, y: 220..1600`** (clears top `220px` YouTube Shorts header, right-edge Like/Comment/Share buttons, and bottom `320px` caption, handle, & **Related Video** link pill).
  - **Word Budget:** `70–80` spoken words per Short (`~25–35s` @ `140–155 WPM`), excluding `[VISUAL: ...]` stage cues, `//`, and `—`.
  - **Mandatory 15-Second Plain-English Jargon Gate:** Each standalone Short defines its core technical term in **one plain-English sentence** *before* zooming into files, commands, or architecture diagrams.

---

## Short 1 — Debunking "Claude Secret Codes" (`~30s`)

### YouTube Shorts Metadata
- **ID:** `ep01_short_01_secret_codes_debunked`
- **Badge:** `MYTH BUSTED`
- **On-Screen Title:** `NO "SECRET" CLAUDE CODES`
- **4 Safe-Zone Bullets (`x: 140..940, y: 220..1600`):**
  - `1. Vague prompts blow your Context Window`
  - `2. AI edits blindly without a /plan`
  - `3. Prompts alone can't enforce quality`
  - `4. Real fix: /plan + Verification Gate`
- **Description + Hashtags:** `There are no hidden cheat codes inside Claude. Here is why one-line prompt tricks break multi-file repos — and the real /plan + verification workflow that stops the chaos. #LearnAIwithHappy #ClaudeCode #AICoding #AppliedAI`
- **Related Video Target:** EP01 Full Flagship (*Stop Chasing Claude Secret Codes*)

### Word-for-Word Script (`~30s`)

> **[VISUAL: `1080x1920` safe zone (`x: 140..940, y: 260..1540`) — Viral "SECRET CLAUDE CODE" prompt card slammed by a bold crimson X (`#EF4444`).]**
>
> Stop chasing "Claude secret codes" — magic prompts break your multi-file code.
>
> **[VISUAL: `x: 140..940, y: 320..1460` — Simple overflowing bucket graphic filling rapidly with 40 scattered puzzle pieces.]**
>
> Your AI has a **Context Window**, which is just its short-term working memory. // Paste a vague one-liner, and it burns that memory guessing across random files.
>
> **[VISUAL: `x: 140..940, y: 320..1460` — Context Window bucket clears cleanly as a simple 3-step checklist locks into place.]**
>
> Instead, use slash-plan — a planning command that lists every file and risk first — then run a **Verification Gate** — an automated pass-or-fail test script — before finishing.
>
> **[VISUAL: `x: 140..940, y: 340..1520` — Zoom onto `labs/01-plan-before-code/README.md` showing `/plan` list -> green `EXIT 0` Verification Gate; bottom `320px` clear for Related Video pill.]**
>
> Tap the Related Video below for the full four-file setup.

---

## Short 2 — The 4-File AI Setup (`CLAUDE.md` → `Memory` → `Skills` → `Agents`) (`~32s`)

### YouTube Shorts Metadata
- **ID:** `ep01_short_02_four_file_setup`
- **Badge:** `4-FILE SYSTEM`
- **On-Screen Title:** `THE 4-FILE AI SETUP`
- **4 Safe-Zone Bullets (`x: 140..940, y: 220..1600`):**
  - `1. CLAUDE.md / AGENTS.md -> House rules`
  - `2. index.md + log.md -> Portable Memory`
  - `3. SKILL.md -> On-demand recipe cards`
  - `4. agent.py -> Typed tools + $0 tests`
- **Description + Hashtags:** `Cure AI amnesia across Claude Code, Antigravity, and Cursor with 4 plain-text files: CLAUDE.md, OKF Memory, Skills, and Agents. #LearnAIwithHappy #CLAUDEmd #AIAgents #AppliedAI`
- **Related Video Target:** EP01 Full Flagship (*Stop Chasing Claude Secret Codes*)

### Word-for-Word Script (`~31s`)

> **[VISUAL: `1080x1920` safe zone (`x: 140..940, y: 240..1560`) — Cramped 500-line prompt box fades into 4 blank stacked emerald/cyan cards.]**
>
> Stop stuffing five hundred rules into chat — use four plain files.
>
> First, **CLAUDE dot-M-D** is a tiny startup rule sheet pointing to **AGENTS dot-M-D**, one shared handbook for every tool. // Second, **Memory** keeps a short index map and build journal so your AI remembers yesterday.
>
> **[VISUAL: `x: 140..940, y: 260..1500` — Card 1 (`CLAUDE.md` -> `AGENTS.md`) and Card 2 (`Memory: docs/index.md + docs/log.md`) light up sequentially.]**
>
> Third, **Skills** are step-by-step recipe cards opened only when needed. // Fourth, **Agents** run in a loop with real Python tools.
>
> **[VISUAL: `x: 140..940, y: 280..1560` — Card 3 (`Skills / Recipe Cards`) and Card 4 (`Agents / Typed Python Tools — 7/7 Tests`) glow; bottom `320px` completely clear.]**
>
> Tap the Related Video right here for every template.

---

## Short 3 — The 5-Agent Team (`Planner` → `3 Workers` → `Verifier`) (`~33s`)

### YouTube Shorts Metadata
- **ID:** `ep01_short_03_five_agent_team`
- **Badge:** `5-AGENT TEAM`
- **On-Screen Title:** `PLANNER -> 3 WORKERS -> VERIFIER`
- **4 Safe-Zone Bullets (`x: 140..940, y: 220..1600`):**
  - `1. Planner -> Draws map & locks file owners`
  - `2. 3 Workers -> Parallel, zero collisions`
  - `3. Verifier -> Read-only pass/fail judge`
  - `4. Real Proof -> 8 verified labs in ~10m`
- **Description + Hashtags:** `Why telling 5 AI agents to edit at once creates chaos — and how Planner -> 3 Workers -> Read-Only Verifier shipped 8 verified labs in 10 minutes. #LearnAIwithHappy #MultiAgent #AIAgents #AppliedAI`
- **Related Video Target:** EP01 Full Flagship (*Stop Chasing Claude Secret Codes*)

### Word-for-Word Script (`~31s`)

> **[VISUAL: `1080x1920` safe zone (`x: 140..940, y: 240..1560`) — Two generic helper cursors colliding over one file (`CONFLICT`).]**
>
> Stop telling five AI helpers to fix your app at once.
>
> They overwrite each other unless you split work across **Subagents** — helper AIs given one narrow task. // One **Planner** draws the file map first, so three **Workers** build separate folders with zero collisions.
>
> **[VISUAL: `x: 140..940, y: 260..1460` — Snaps into vertical 5-Agent Org Chart: top node `PLANNER` highlights, drawing 3 non-overlapping arrows down to `W1 | W2 | W3` inside `x: 140..940`.]**
>
> Then one read-only **Verifier** runs **CI** — automated pass-or-fail checks — so the writer never grades its own homework.
>
> **[VISUAL: `x: 140..940, y: 300..1560` — Bottom node `VERIFIER (READ-ONLY)` turns `#22C55E` green with `5/5 CI PASS` stamp; bottom `320px` clear.]**
>
> Tap the Related Video below to see how it built eight labs in ten minutes.
