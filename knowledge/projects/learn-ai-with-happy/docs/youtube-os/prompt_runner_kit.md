---
type: Playbook
title: "YouTube Prompt Runner Kit — 6-Prompt Structured & Repeatable System"
description: Context-grounded, repeatable prompt templates, OKF file contracts, and forward-only packaging and first-6-minutes retention gates for running the 6 YouTube Channel OS and Series Engine prompts across @learnaiwithhappy.
tags: [youtube, prompts, workflow, repeatability, okf, content-system, packaging, retention-gates]
timestamp: 2026-12-01T06:38:00Z
status: active
---

# YouTube Prompt Runner Kit (6-Prompt Repeatable System)

This playbook turns your 6 YouTube strategy & production prompts into a **2-Layer Repeatable Operating System** so every series folder inherits the same `@learnaiwithhappy` brand, positioning, and growth rules without generating conflicting channel strategies.

---

## 1. Architecture: Channel OS (Once) vs. Series Engine (Per Folder)

| Layer | Prompts Used | Cadence | Canonical Output Location |
| :--- | :--- | :--- | :--- |
| **Layer 1 — Channel OS** | Prompts **1, 3, 5, 6** | Run once, refresh quarterly | `learn-ai-with-happy/docs/youtube-os/` |
| **Layer 2 — Series Engine** | Scoped **1**, **2**, **4** | Run per series folder & per episode | `<series-folder>/youtube/` |

### Standard Layer 2 Output Contract (Per Series Folder)
When running Layer 2 on any folder (`agentic-ai-security-labs`, `security-tools`, `mastering-caldera`, `mastering-gemini-agents`), generate these exact OKF files:

```text
<series-folder>/
└── youtube/
    ├── index.md                 # No frontmatter; links strategy, workflow & episode packs
    ├── series_strategy.md       # Scoped Prompt 1: episode ranking, search/CTR order, Capstone/playlist lock
    ├── production_workflow.md   # Prompt 4: folder-specific AI pipeline, toolchain, Shorts repurposing & QC
    └── episodes/
        ├── ep01_pack.md         # Prompt 2: titles, thumbnails, 0:00-0:30 hook, retention beats, CTAs, script
        └── ep02_pack.md         # (feeds directly into SCRIPT.md / episode.json / storyboard.json)
```

---

## 2. Grounding Header (Prepend to Every Prompt Run)

Always inject this short context block before running any Layer 2 prompt so outputs stay 100% aligned with your actual repos and channel:

```text
CONTEXT BLOCK (MANDATORY):
- Channel: @learnaiwithhappy ("Learn AI with Happy")
- Tagline: "Easy-to-follow labs. Build real AI skills. Build your Portfolio."
- Channel OS Docs: learn-ai-with-happy/docs/youtube-os/
- Target Folder: <FOLDER_PATH>
- Existing Assets in Folder: <LIST_ACTUAL_LABS_SCRIPTS_OR_BLUEPRINTS>
- Output Format: OKF v0.2 markdown with valid YAML frontmatter (type, title, description, tags, timestamp — omit okf_version on non-root files).
- Rules: Plain human English, zero generic filler, reference actual repo files/commands/tools.
- Mandatory 15-Second Plain-English Jargon Gate: Define any acronym or technical term (e.g., OWASP, MITRE ATLAS, MCP, RAG, SSRF, C2, Podman, API, Pydantic, Evals) in one plain-English sentence *before* showing code, running a command, or opening a lab UI — zero assumed CS or security degree.
- Forward-Only Package-Before-Recording Gate: Lock 3 Title + Thumbnail pairs before scripting/recording; aim 1 step past literal truth ("Huh?" is right, "I don't believe that" is too far); join what viewers already care about with what's new; thumbnail <=3 visual elements, 2-3 non-duplicative words, 120px legibility.
- Forward-Only Win-the-First-6-Minutes Gate: Script first 15-20s word-for-word (what changed, why it matters, what they'll get); land concrete retention payoffs at 1:00, 3:00, and 6:00; front-load payoffs; end inside the last point and cut with no long outro.
```

### 2.1 Forward-Only Production Gates (New Episodes & 1-by-1 `#1` Pack Review)

> **Scope & Rollout Policy (Forward-Only):** Both gates below are **mandatory immediately for every new Episode Pack** and will be **applied to existing `#1` Episode Packs later during 1-by-1 pre-recording review** (`agentic-ai-security-labs/youtube/episodes/`, `applied-ai-engineering/youtube/episodes/`, `security-tools/youtube/episodes/`). Do not bulk-rewrite existing packs out of cycle; enforce both gates as each `#1` pack enters live capture/recording review.

#### Gate 1 — Package-Before-Recording Gate
1. **Title & Thumbnail First (Zero Script Before Click Test):** Draft and lock the 3 Title + Thumbnail A/B pairs *before* recording or writing full narration. If the core promise cannot be shown cleanly in `<= 3` visual focal elements and `2–3` thumbnail words, re-angle the episode before spending capture/render time.
2. **Aim 1 Step Past Literal Truth (Curiosity Calibration):**
   - **Sweet spot (`"Huh?"`):** Create a specific curiosity gap grounded in real lab proof (e.g., *"How 1 Hidden Docstring Hijacks Your MCP Agent"*).
   - **Too far (`"I don't believe that"`):** Never fabricate stakes, fake benchmarks, or overclaim beyond what the repo/lab actually proves (triggers `0:00–0:30` bounce and YouTube Misleading Metadata policy risk — see [`channel_positioning_and_backlog.md`](./channel_positioning_and_backlog.md)).
3. **Join What Viewers Already Care About With What's New:** Anchor every package in an existing high-demand problem or tool (portfolio job prep, Claude/Gemini agents, MCP, OWASP, Caldera) paired with a fresh mechanism, `$0` local constraint, or live exploit/fix proof.
4. **Thumbnail Glance Check (`120px` Legibility):**
   - **`<= 3` visual elements:** Primary focal subject/UI (`40–60%`), supporting proof badge (`20–30%`), clean low-noise background.
   - **`2–3` words max text overlay:** Complements (never repeats) the video title — *thumbnail wins the glance, title closes the click*.
   - **`120px` squint test:** Zoom thumbnail preview down to mobile strip width (`~120px–168px`); verify instant readability before exporting `1280×720`.

#### Gate 2 — Win-the-First-6-Minutes Gate (Aligned With `15-Second Plain-English Jargon Gate`)
1. **Script the First `15–20s` Word-for-Word:** Zero greetings, zero channel logo jingles, zero sub asks. Write the opening `15–20 seconds` verbatim covering all three beats:
   - **(a) What changed** (new attack surface, workflow shift, or broken assumption),
   - **(b) Why it matters** (real risk, wasted time/cost, or career stakes), and
   - **(c) What they'll get** (exact working exploit, lab, agent, or `$0` template viewers walk away with).
   - *Jargon Gate Alignment:* Keep `0:00–0:20` in plain human English and define any technical term/acronym in one plain-English sentence *before* showing code, terminal commands, or lab UI.
2. **Hit Concrete Retention Payoffs at `1:00`, `3:00`, and `6:00`:** Structure the beat table so viewers hit tangible, visible proof (running container, live exploit/output, key mechanism, or working fix — never 3 minutes of dry prerequisites) at or before:
   - **`1:00` Checkpoint:** Quick early proof / local lab booted and live.
   - **`3:00` Checkpoint:** First core exploit, agent build, or mechanism payoff landed.
   - **`6:00` Checkpoint:** Escalating twist, production gotcha, or purple-team verification payoff landed.
3. **Front-Load Payoffs:** Show the real outcome/exploit first and weave setup/theory in bite-sized beats only as needed — move long prerequisites to `EP00` or repo `README.md`.
4. **End Inside the Last Point & Cut (No Long Outro):** Deliver the final technical payoff and cut straight into a 1-sentence end-screen handoff to the exact next playlist video. **Zero** *"so in conclusion"*, **zero** recap summaries, and **zero** slow outro cards that trigger the final-45-second drop-off (see [`analytics_review_system.md`](./analytics_review_system.md) §2).

---

## 3. Layer 2 Repeatable Prompt Templates

### Step A — Series Positioning & Ranked Episode Order (Scoped Prompt 1)
**Target file:** `<series-folder>/youtube/series_strategy.md` (`type: Strategy`)

```text
[Insert Grounding Header]

Act as an elite YouTube market researcher and channel strategist for @learnaiwithhappy.
Using our Channel OS (channel_positioning_and_backlog.md) and the actual assets in <FOLDER_PATH>:
1. Define this series' specific viewer promise and how it bridges into our other channel pillars.
2. Add a "Beginner Context & Plain-English Jargon Gate" section right after Section 1 explaining the series' core concepts/acronyms in plain, accessible English (zero assumed CS/security degree) and locking the Mandatory 15-Second Plain-English Jargon Gate (define any acronym or technical term in one plain-English sentence *before* showing code, running a command, or opening a lab UI).
3. Audit all existing labs/episodes in <FOLDER_PATH> and rank them by PUBLISHING ORDER (highest search demand + CTR + newcomer hook first — do NOT default to dry numerical 01->10 order unless optimal).
4. Identify 2-3 missing "gateway" or "viral bridge" episodes (e.g., beginner explainer, comparison, benchmark, or full-course supercut) that multiply views for the core labs.
5. Map 2-3 high-retention Shorts angles per flagship episode.
6. Output a clean markdown table: Rank | Episode/Lab | Search/Browse Driver | Target Runtime | Monetization/CTA Bridge.
```

### Step B — Episode Packaging & Viral Script Pack (Prompt 2)
**Target file:** `<series-folder>/youtube/episodes/<ep_slug>_pack.md` (`type: EpisodePack`)

```text
[Insert Grounding Header]

Act as a top 1% YouTube content strategist and viral video producer.
Using <FOLDER_PATH>/youtube/series_strategy.md and the actual technical lab/code in <TARGET_LAB_OR_EPISODE>:
Create a complete, production-ready Episode Pack for <EPISODE_NAME>:
1. Packaging (3 Variants for A/B Testing — Package-Before-Recording Gate):
   - Write Title & Thumbnail pairs FIRST before drafting full narration.
   - 3 Titles (<=60 chars; cut worn-out title filler; aim 1 step past literal truth — "Huh?" is right, "I don't believe that" is too far; join what viewers already care about with what's new).
   - Pair each title with a Thumbnail Concept passing the Glance Check: <=3 visual focal elements, 2-3 words text overlay (never duplicating the title), clear contrast/color hierarchy, and 120px mobile legibility.
   - Explain the psychological click trigger for each pair.
2. Opening 15-20 Seconds & 0:00-0:30 Hook (Win-the-First-6-Minutes Gate):
   - Script the first 15-20 seconds WORD-FOR-WORD covering (a) what changed, (b) why it matters, and (c) what viewers will get — zero logo jingles, zero greetings, zero undefined jargon.
   - Confirm the click in 0:00-0:05, show live visual proof inside 0:05-0:20, and lock stakes + roadmap by 0:30.
3. Beat-by-Beat Storytelling & Retention Architecture (8:30-11:30 target):
   - Scene table with timestamps, visual change every 10-15s, front-loaded payoffs, open loops / pattern interrupts, and an "AI Field Note / Gotcha" beat.
   - Explicitly label and verify concrete retention payoffs at 1:00, 3:00, and 6:00.
   - Enforce the Mandatory 15-Second Plain-English Jargon Gate: define every acronym or technical term in one plain-English sentence *before* showing code, running a command, or opening a lab UI (zero assumed CS/security degree).
4. Full Spoken Narration Script:
   - Conversational plain English (ready for live human voiceover per monetization_system.md Hybrid policy, or draft/B-roll TTS), zero doc-speak, applying the 15-Second Plain-English Jargon Gate on every technical term.
   - End INSIDE the last point and cut immediately with a 1-sentence next-video handoff — NO long outro or recap monologue.
5. Conversion & Repurposing:
   - Mid-roll soft CTA (GitHub lab star/clone or free Lab Starter Kit lead magnet) + End-screen bridge CTA (exact next video in playlist, no slow outro).
   - 3 Vertical 9:16 Shorts cut-points (exact timestamp window + 3-second hook for each).
```

### Step C — AI-Assisted Production & Repurposing Workflow (Prompt 4)
**Target file:** `<series-folder>/youtube/production_workflow.md` (`type: Playbook`)

```text
[Insert Grounding Header]

Act as a professional YouTube production manager.
Design an AI-assisted, end-to-end production workflow tailored specifically to <FOLDER_PATH>'s existing toolchain:
- Toolchain in this repo: <e.g., produce_episode.py + happy_studio.py + Cockpit / NotebookLM Hybrid + nlm MCP / Docker Micro-UI + youtube_cli.py>
Deliver:
1. Stage-by-Stage Pipeline (Topic -> Episode Pack -> Asset/Screen Capture -> VO/Audio Mastering -> Assembly -> Thumbnail -> Upload via youtube_cli.py -> Analytics Review).
2. Exact Commands & Templates used at each stage (no hand-waving).
3. Multi-Platform Repurposing SOP (1 Flagship Longform -> 3 YouTube Shorts / TikTok / IG Reels + 1 GitHub README/LinkedIn post).
4. Pre-Publish Quality-Control Checklist (Package-Before-Recording <=3 elements / 2-3 words / 120px legibility / 1-step curiosity; Win-the-First-6-Minutes 15-20s verbatim hook, 1:00/3:00/6:00 payoffs, cut inside last point with no long outro; 10-15s visual cadence; Hybrid human-first voiceover check; -14 LUFS audio; OPSEC/secret scrub; pinned comment; chapters; end-screen).
```

---

## 4. Layer 1 Refresh Prompts (Quarterly / Major Pivot)
Keep the original 4 Channel OS prompts (`Prompt 1`, `Prompt 3`, `Prompt 5`, `Prompt 6`) pointed at `docs/youtube-os/` whenever you hit a channel milestone (`500`, `1,000`, `10,000` subscribers) to update:
- [`channel_positioning_and_backlog.md`](./channel_positioning_and_backlog.md)
- [`growth_and_algorithm_system.md`](./growth_and_algorithm_system.md)
- [`monetization_system.md`](./monetization_system.md)
- [`analytics_review_system.md`](./analytics_review_system.md)
