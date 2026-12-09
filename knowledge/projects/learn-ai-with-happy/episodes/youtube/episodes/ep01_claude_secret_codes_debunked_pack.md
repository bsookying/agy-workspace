---
okf_version: "0.2"
type: EpisodePack
title: "EP01 Pack — Claude 'Secret Codes' Debunked: The Real 4-File AI Setup & 5-Agent Team"
description: Production-ready Episode Pack for Applied AI Engineering EP01 (@learnaiwithhappy) debunking viral "Claude Secret Codes" and teaching the real 4-file AI setup (CLAUDE.md -> Memory -> Skills -> Agents) and 5-agent team (Planner -> 3 Workers -> Verifier) in plain English.
tags: [youtube, episode-pack, ep01, applied-ai-engineering, claude-code, claude-md, agents-md, skills, multi-agent, okf, shorts]
timestamp: 2026-12-01T04:25:00-08:00
status: active
---

# EP01 Episode Pack — "Claude Secret Codes" Debunked: The Real 4-File AI Setup & 5-Agent Team

- **Series / Rank:** `#1` Flagship in [`../series_strategy.md`](../series_strategy.md) (**Applied AI Engineering** — Pillar 1)
- **Channel & Tagline:** `@learnaiwithhappy` — *"Easy-to-follow labs. Build real AI skills. Build your Portfolio."*
- **Grounded Repo Assets:**
  - [`applied-ai-engineering/my-killer-ai-setup/track1_part2_terminal_mcp_bridge.md`](../../my-killer-ai-setup/track1_part2_terminal_mcp_bridge.md) (`/grill-me` interview workflow & `55`-tool `nlm` MCP bridge) & [`applied-ai-engineering/labs/01-plan-before-code/README.md`](../../labs/01-plan-before-code/README.md) (`/plan` + Verification Gate)
  - [`applied-ai-engineering/my-killer-ai-setup/skills/adk-agent-bootstrap/SKILL.md`](../../my-killer-ai-setup/skills/adk-agent-bootstrap/SKILL.md) & [`docs/how-to-build-antigravity-skills.md`](../../my-killer-ai-setup/docs/how-to-build-antigravity-skills.md)
  - [`applied-ai-engineering/google-adk-starter/`](../../google-adk-starter/README.md) (`my_agent/agent.py`, `my_agent/tools.py`, `tests/test_tools.py`)
  - [`applied-ai-engineering/architecture/README.md`](../../architecture/README.md) & [`docs/design_and_dev_process.md`](../../../docs/design_and_dev_process.md) (5-Agent Swarm + `.github/workflows/lab-gate.yml`)
  - Companion live examples: `mastering-caldera/CLAUDE.md`, `mastering-caldera/AGENTS.md`, `mastering-caldera/.claude/commands/{release-check,review,test-all}.md`, `docs/index.md`, `docs/log.md`, `agentic-ai-security-labs/owasp-atlas-labs/01-prompt-injection-rag/PROCTOR.md`, and `agentic-ai-security-labs/ai-goat-walkthroughs/02-microsoft-ai-red-teaming-playground`
- **Target Runtime & Spoken Word Budget:** `9:45–10:15` (`~1,430–1,480` spoken words @ `145–150 WPM` — clears the `8:00` mid-roll threshold naturally)
- **Voice & Mastering Spec:** Conversational plain English ready for Google Cloud TTS (`Chirp 3: HD`), `edge-tts` draft (`+6%` rate), or live mic · `-26.0 dB` ambient bed · `-14 LUFS` (`-1.5 dBTP` per `scripts/visual_engine.py:708`) · Pillow `AFFINE` zoom only (`scripts/visual_engine.py`)
- **Shorts Companion File:** [`./ep01_claude_secret_codes_debunked_shorts.md`](./ep01_claude_secret_codes_debunked_shorts.md)

---

## 1. Packaging (3 Variants for A/B Testing)

| Variant | Title (`<= 60` chars) | Char Count | Thumbnail Visual Concept | Overlay (`<= 3` words) | Contrast / Color Note | Psychological Click Trigger |
| :---: | :--- | :---: | :--- | :--- | :--- | :--- |
| **A (Control)** | `Stop Chasing Claude Secret Codes (Use This 4-File Setup)` | **56** chars | Split frame: left shows blurred `"SECRET PROMPT"` buzzwords crossed out in red; right shows a clean glowing 4-file tree (`CLAUDE.md` → `Memory` → `Skills` → `Agents`). | `NO SECRET CODES` (**3** words) | `#0F172A` deep slate bg, `#EF4444` crimson X, `#22C55E` emerald files, `#FFFFFF` bold sans text | **Myth-Busting + Concrete Alternative:** Calls out widespread social hype and immediately promises the real, non-gimmicky replacement in 4 simple files. |
| **B (Scale Proof)** | `The 4-File AI Setup That Actually Ships (5-Agent Team)` | **54** chars | Clean dark-mode org card: 4 stacked file badges feeding into a `Planner → 3 Workers → Verifier ✓` hub with a green `8/8 VERIFIED` stamp. | `THE REAL SETUP` (**3** words) | `#090D16` charcoal bg, `#38BDF8` cyan cards, `#F59E0B` amber arrow, `#22C55E` verified badge | **Systems Curiosity + Proof:** Appeals to ambitious builders tired of fragile AI chats who want a repeatable engineering org chart that actually finishes work. |
| **C (Anti-Chaos)** | `Why "Secret AI Prompts" Break Code — And What Works` | **51** chars | Left side: tangled red git diff crash warning (`BROKEN`); right side: tidy `docs/index.md` + `CLAUDE.md` + green `EXIT 0` terminal bar. | `STOP GUESSING` (**2** words) | `#111827` slate bg, `#F43F5E` coral error highlight, `#10B981` green pass badge, `#FACC15` yellow headline | **Pain Relief + Clarity:** Hits the exact frustration of watching an AI overwrite working code after pasting a viral "magic prompt." |

---

## 2. Opening 30 Seconds (`0:00–0:30` Retention Hook)

> **Hook Guardrails:** Zero channel logo jingles, zero generic greeting filler, zero subscribe asks in the first 60 seconds, and zero undefined technical filenames or acronyms on screen during `0:00–0:30`.

| Window | Visual on Screen | Exact Spoken Script |
| :--- | :--- | :--- |
| **`0:00–0:08`** *(Confirm the Click)* | Full-screen dark studio plate: viral `"SECRET CLAUDE CODES"` buzzword cards slammed by a crisp crimson strikethrough (`#EF4444`), snapping straight into a clean four-folder stack. | *"There is no secret cheat code hidden inside Claude. // Stop pasting one-line magic prompts and wondering why your code keeps breaking."* |
| **`0:08–0:20`** *(Live Visual Proof)* | Rapid `3s`-per-shot montage (`Pillow AFFINE` smooth zoom) using plain-English labels: `"Project Rulebook"` → `"Session Notes"` → `"Recipe Card"` → `"Tool Runner"` → `"8 Labs Built & Checked in 10 Minutes"` with a green `"Automated Pass/Fail Check: 5/5 PASS"` stamp. | *"Instead of magic words, real builders use a simple four-file setup and a five-helper team. // That exact system just built eight verified labs in ten minutes."* |
| **`0:20–0:30`** *(Stakes & Roadmap)* | Clean 2-column plain-English roadmap card: Left = **4-File Setup** (`"Project Rules"`, `"Session Notes"`, `"Recipe Cards"`, `"Tool Runners"`); Right = **5-Helper Team** (`"1 Mapper"`, `"3 Builders"`, `"1 Checker"`). | *"No computer science degree needed. // Today you will see why secret prompts fail, learn all four files, and wire up the five-helper team."* |

---

## 3. Beat-by-Beat Storytelling & Retention Architecture (`9:45–10:15` Target)

> **Mandatory 15-Second Plain-English Jargon Gate:** Every technical term (`LLM`, `Context Window`, `slash-grill-me`, `slash-plan`, `Prompt Injection`, `OWASP`, `RAG`, `Proctor`, `Verification Gate`, `CLI`, `Markdown`, `CLAUDE.md`, `AGENTS.md`, `Git`, `Memory`, `OKF`, `YAML`, `MCP`, `Skills`, `SKILL.md`, `Agents`, `SDK`, `Google ADK`, `JSON`, `API`, `API Key`, `.env`, `.gitignore`, `pytest`, `adk web`, `Subagent`, `Planner`, `Worker`, `Verifier`, `CI`) is explicitly defined in **one plain-English sentence** *before* any `[VISUAL: ...]` cue shows that file, code, command, labeled diagram, or UI.

| Time | Beat & Narrative Job | Visual Change (Every `10–15s`) | Open Loop / Pattern Interrupt & 15s Jargon Gate |
| :--- | :--- | :--- | :--- |
| **`0:00–0:30`** | **Hook: Click Confirm + Live Proof + Roadmap** | `0:00` Strikethrough myth card → `0:08` `"Project Rulebook"` & `"Session Notes"` → `0:12` `"Recipe Card"` & `"Tool Runner"` → `0:16` `"8 Labs Built & Checked (5/5 PASS)"` → `0:20` Plain-English Roadmap (`4-File Setup` + `5-Helper Team`). | **Open Loop:** *"How did four tiny plain-text files replace 500-word magic prompts?"* Zero undefined filenames or acronyms on screen. |
| **`0:30–1:45`** | **Beat 1: Why "Claude Secret Codes" Fail** `[SHORT #1]` | `0:30` Slot-machine wish plate → `0:45` Overflowing bucket metaphor → `0:55` Bucket labeled `"Context Window"` (`40` random files) → `1:05` `track1_part2_terminal_mcp_bridge.md` (`/grill-me`) & `labs/01-plan-before-code/README.md` (`/plan` + Verification Gate) → `1:20` `01-prompt-injection-rag/PROCTOR.md` Stage 1 fail vs Stage 2 `5/5` green → `1:33` Bridge to File 1. | **15s Jargon Gate:** Define **`LLM`**, **`Context Window`**, **`slash-grill-me`**, **`slash-plan`**, **`Verification Gate`**, **`Prompt Injection`**, **`OWASP`**, **`RAG`**, and **`Proctor`** in plain English *before* showing each labeled plate or repo file. |
| **`1:45–3:15`** | **Beat 2: File 1 — `CLAUDE.md` & `AGENTS.md`** `[SHORT #2]` | `1:45` Plain-English `"Project Rulebook"` plate → `2:00` Terminal CLI window → `2:15` Zoom on `mastering-caldera/CLAUDE.md` (2 lines!) → `2:30` Zoom on `mastering-caldera/AGENTS.md` (`70` lines, `<150` rule) → `2:45` `mastering-gemini-agents/CLAUDE.md` + `learn-ai-with-happy/AGENTS.md` (3 modes) → `3:00` Global (`GEMINI.md`) vs Project (`AGENTS.md` in Git) split plate. | **15s Jargon Gate:** Define **`CLI`**, **`Markdown`**, **`CLAUDE.md`**, **`AGENTS.md`**, and **`Git`** in plain English *before* opening `CLAUDE.md`, `AGENTS.md`, or terminal views. **Pattern Interrupt:** Reveal `CLAUDE.md` is literally **2 lines long**. |
| **`3:15–4:45`** | **Beat 3: File 2 — `Memory` (`index.md`, `log.md` & Grounded Notebooks)** `[SHORT #2]` | `3:15` Two-window amnesia illustration → `3:30` Zoom on `docs/index.md` (`16` lines) → `3:45` Zoom on `docs/log.md` (`Next Session Resume`) → `4:00` `YAML` frontmatter library-card highlight + Two-Tool Handoff → `4:15` Universal-plug analogy (`MCP` defined) → `4:30` **Gemini Notebook *(formerly NotebookLM)*** + `nlm` MCP bridge (`55` tools) keeping Context Window clean. | **15s Jargon Gate:** Define **`Memory`**, **`OKF`**, **`YAML`**, and **`MCP`** (*"USB-C for AI"*) in plain English *before* zooming into `docs/index.md`, YAML headers, or the `nlm` MCP diagram. |
| **`4:45–6:15`** | **Beat 4: File 3 — `Skills` (`SKILL.md` & `.claude/commands/`) + AI Field Note / Gotcha** `[SHORT #2]` | `4:45` Closed recipe-card stack analogy → `5:00` `how-to-build-antigravity-skills.md` (auto-trigger) → `5:15` `adk-agent-bootstrap/SKILL.md` + `.claude/commands/{review,release-check}.md` → `5:30` **AI Field Note / Gotcha #1** (`500-Line CLAUDE.md Trap`) → `5:45` Context-bloat side-by-side (`500` lines red vs. `2` lines + Skills green) → `6:00` **AI Field Note / Gotcha #2** (unvetted third-party skills hijack risk). | **15s Jargon Gate:** Define **`Skills`** and **`SKILL.md`** *before* opening `how-to-build-antigravity-skills.md` or `SKILL.md`. **AI Field Note / Gotcha:** Stuffing 500 lines into `CLAUDE.md` bloats memory and breaks rules; unvetted third-party skills risk hidden prompt hijacks. |
| **`6:15–7:35`** | **Beat 5: File 4 — `Agents` + Mid-Roll Soft CTA** `[SHORT #2]` | `6:15` Plain Chat vs. Think-Tool-Check loop → `6:30` `google-adk-starter/my_agent/agent.py` + `tools.py` (`JSON` outputs) → `6:45` `"Private Key Drawer"` safety analogy → `7:00` `.env.example` + `.gitignore` lock plate → `7:12` Terminal `.venv\Scripts\pytest tests/test_tools.py -v` (`7/7 PASS`) + `adk web` (`:8000`) → `7:24` **Mid-Roll Soft CTA Overlay** (`github.com/bsookying/learn-ai-with-happy`). | **15s Jargon Gate:** Define **`Agents`**, **`SDK`**, **`Google ADK`** (*Agent Development Kit*), **`JSON`**, **`API`**, **`API Key`**, **`.env`**, **`.gitignore`**, **`pytest`**, and **`ADK Web`** *before* showing `agent.py`, `.env.example`, `pytest`, or `adk web`. **Mid-Roll Soft CTA (`7:24`):** Earned after the 4-file setup clicks. |
| **`7:35–9:15`** | **Beat 6: The 5-Agent Team (`Planner → 3 Workers → Verifier`)** `[SHORT #3]` | `7:35` Two cursors colliding over one file → `7:50` 5-Agent Org Chart (`Planner → W1 / W2 / W3 → Verifier`) → `8:05` `slash-grill-me` → `slash-plan` ownership map → `8:20` `02-microsoft-ai-red-teaming-playground` (`3` authors + `1` verifier + orchestrator) → `8:35` `owasp-atlas-labs` `03–10` (`4` authors + `1` verifier in `~10` min) → `8:50` Read-Only `Verifier` (`release-check.md` `GO / NO-GO`) → `9:03` `.github/workflows/lab-gate.yml` Red → Green CI proof. | **15s Jargon Gate:** Define **`Subagent`**, **`Planner` / `Worker` / `Verifier`**, and **`CI`** (*Continuous Integration*) in plain English *before* showing the 5-agent org chart, `release-check.md`, or `lab-gate.yml`. **Pattern Interrupt:** *"Never let the writer grade its own homework."* |
| **`9:15–10:00`** | **Beat 7: Recap & End-Screen Bridge** | `9:15` Master 4-File summary card → `9:30` 5-Agent Team connection summary → `9:45` Live `labs/01-plan-before-code/README.md` preview + End-Screen clickable video box + GitHub pointer. | **End-Screen Bridge:** Direct verbal & visual handoff to **Rank #2: Stop Letting AI Edit Blindly (`/plan` + Verification Gate)**. |

---

## 4. Full Plain-English Spoken Narration Script

> **Voice & TTS Direction:** Speak warmly, clearly, and conversationally — like explaining your workflow across the desk to a smart friend with no computer science degree. Pause `0.4s–0.5s` at every `//` marker so visual transitions land cleanly. Spoken text below excludes `[VISUAL: ...]` stage cues, headings, blockquotes, `//` pause markers, and standalone `—` dividers (`~1,430–1,480` words ≈ `9:45–10:00` @ `148 WPM`, ready for Google Cloud TTS `Chirp 3: HD`, `edge-tts`, or live microphone).

### [0:00 – 0:30 | HOOK]

[VISUAL: Dark studio frame — viral "SECRET CLAUDE CODES" buzzword cards get slammed by a bold crimson X, snapping cleanly to a four-folder stack.]

There is no secret cheat code hidden inside Claude. // Stop pasting one-line magic prompts and wondering why your code keeps breaking.

[VISUAL: Rapid 3-second smooth Pillow AFFINE zooms across plain-English plates: "Project Rulebook", "Session Notes", "Recipe Card", "Tool Runner", and "8 Labs Built & Checked in 10 Minutes (5/5 PASS)".]

Instead of magic words, real builders use a simple four-file setup and a five-helper team. // That exact system just built eight verified labs in ten minutes.

[VISUAL: Clean two-column plain-English roadmap plate — Left: 4-File Setup ("Project Rules", "Session Notes", "Recipe Cards", "Tool Runners"). Right: 5-Helper Team ("1 Mapper", "3 Builders", "1 Checker").]

No computer science degree needed. // Today you will see why secret prompts fail, learn all four files, and wire up the five-helper team.

---

### [0:30 – 1:45 | BEAT 1: WHY "CLAUDE SECRET CODES" FAIL]

[VISUAL: Slot-machine animation labeled "One Vague Wish — Hope It Works" spinning and outputting a messy red file diff.]

Let us bust this myth first. // Social feeds promise secret phrases that make an **LLM** — short for Large Language Model, the brain behind tools like Claude or Gemini — write flawless code instantly.

[VISUAL: Simple overflowing bucket metaphor filling rapidly with 40 scattered puzzle pieces.]

That fails because of a **Context Window**, which is simply the AI's short-term working memory. // Every chat message, project file, and tool result shares that bucket, or the AI slows down and guesses.

[VISUAL: Bucket diagram now labeled "Context Window" filling past 90% as an AI scans 40 random files.]

Vague prompts make it scan random files and edit blind. // Instead, we start with **slash-grill-me** — a guided interview command that asks one sharp question at a time to lock your requirements down first.

[VISUAL: Zoom onto `applied-ai-engineering/my-killer-ai-setup/track1_part2_terminal_mcp_bridge.md` showing the `/grill-me` interview workflow.]

Next comes **slash-plan** — forcing the AI to list every file and risk before touching code — paired with a **Verification Gate**, an automated pass-or-fail test script proving nothing broke.

[VISUAL: Zoom onto `applied-ai-engineering/labs/01-plan-before-code/README.md` showing the `/plan` prompt and the `EXIT 0` Verification Gate.]

Prompt wording is not security armor either. // **Prompt Injection** hides instructions inside documents to hijack your AI. // Our **OWASP** open-security **RAG** lab — where an AI looks up outside documents, graded by an automated coach called **Proctor** — proves clever prompts alone still fail.

[VISUAL: Split screen of `agentic-ai-security-labs/owasp-atlas-labs/01-prompt-injection-rag/PROCTOR.md` — Stage 1 prompt rule failing vs. Stage 2 code check passing 5 out of 5.]

Only hard code checks hold up. // Now let us walk through the four plain-text files that replace secret codes.

---

### [1:45 – 3:15 | BEAT 2: FILE 1 — CLAUDE.MD & AGENTS.MD]

[VISUAL: Clean root folder plate lighting up Layer 1: "Project Rulebook".]

So if secret prompts do not work, what does? // It starts with four plain-text files, and number one is your project rulebook. // When builders work inside a **CLI** — a text-based terminal window where you type short commands instead of clicking browser menus — nobody wants to re-explain their project rules every morning.

[VISUAL: Clean terminal window comparison plate showing a human typing short commands in a CLI.]

Notice our rulebook files end in **dot-M-D**, short for **Markdown**, which is just plain text using simple symbols like hashtags for headings and dashes for bullet lists. // A **CLAUDE dot-M-D** file is a tiny instruction sheet at the top of your folder that Claude Code reads on launch, pointing straight to **AGENTS dot-M-D** — the universal employee handbook shared across **Google Antigravity**, Claude Code, Cursor, and Codex.

[VISUAL: Zoom onto `mastering-caldera/CLAUDE.md` showing literally 2 lines (`# CLAUDE.md` / `Read and follow AGENTS.md.`).]

Look at our live Caldera repo — that startup sheet is literally two lines long, while **AGENTS dot-M-D** holds all your shared project rules and test commands in one place.

[VISUAL: Zoom onto `mastering-caldera/AGENTS.md` (70 lines, cleanly under the 150-line cap).]

Better yet, those rules travel with your code in **Git** — a free change-tracking tool that saves every version of your project folder — so you never lose your setup if you switch editors.

[VISUAL: Side-by-side zoom onto `mastering-gemini-agents/CLAUDE.md` and `learn-ai-with-happy/AGENTS.md` (3 coaching modes).]

We keep personal style preferences inside global rules on our laptop, and shared project rules inside **AGENTS dot-M-D** — keeping it under a hundred fifty lines so the AI never skims past important constraints.

[VISUAL: Split plate comparing Global Rules (`GEMINI.md` on laptop) vs. Project Rules (`AGENTS.md` tracked in Git).]

---

### [3:15 – 4:45 | BEAT 3: FILE 2 — MEMORY (INDEX.MD, LOG.MD & GROUNDED NOTEBOOKS)]

[VISUAL: Two plain AI windows side by side — one finishing a task while the second opens fresh with total amnesia.]

Rulebooks cover how to work, // but they do not remember what you built yesterday. // That brings us to File Two: **Memory**. // In our repos, **Memory** means two simple Markdown files — a short table of contents called **index dot-M-D**, and a newest-first build journal called **log dot-M-D** — following **OKF**, short for Open Knowledge Format, a lightweight folder layout so humans and AI find answers in seconds.

[VISUAL: Zoom onto `learn-ai-with-happy/docs/index.md` showing 16 clean index lines.]

Whenever an AI finishes a milestone, it writes three crisp lines at the top of the build journal summarizing what shipped, key decisions made, and where to resume next.

[VISUAL: Zoom onto `learn-ai-with-happy/docs/log.md` highlighting the "Next Session Resume" entry.]

Inside our concept docs, **YAML** frontmatter is a tiny labeled block at the top of a page — like a library index card — telling your AI what kind of document it is reading before loading every word. // Watch how cleanly this works: Antigravity finishes a feature, updates the journal, and Claude Code opens the exact same folder and picks up right where you stopped.

[VISUAL: Highlight of a YAML frontmatter block (`okf_version`, `type`, `title`, `description`) at the top of a concept doc + Antigravity to Claude Code handoff.]

And when you have two hundred pages of outside manuals, you do not paste them into chat. // You use **MCP** — think of Model Context Protocol as USB-C for AI, one universal plug connecting your agent safely to external tools — to query outside knowledge on demand.

[VISUAL: Universal-plug analogy diagram labeled "MCP (USB-C for AI)" connecting a terminal window to external tools.]

Specifically, we connect **Gemini Notebook**, formerly NotebookLM, through the `nlm` MCP bridge with fifty-five tools, keeping your coding Context Window fast, light, and clean.

[VISUAL: Plate showing Gemini Notebook (formerly NotebookLM) feeding answers through the `nlm` MCP bridge (55 tools) while the Context Window stays green.]

---

### [4:45 – 6:15 | BEAT 4: FILE 3 — SKILLS + AI FIELD NOTE / GOTCHA]

[VISUAL: Blank desk next to a stack of closed recipe cards that stay off the table until needed.]

Now look at File Three: **Skills**. // A **Skill** is a reusable, step-by-step recipe card saved as a **SKILL dot-M-D** Markdown file that stays closed on the shelf until your current task actually matches its short label.

[VISUAL: Zoom onto `applied-ai-engineering/my-killer-ai-setup/docs/how-to-build-antigravity-skills.md` showing automatic task-matching rules.]

Inside our starter setup, **SKILL dot-M-D** opens with a short name and trigger description telling your AI when to pull that card automatically, followed by strict guardrails and repeatable steps. // We also use **Gemini Skills**, formerly Gems, in the browser to interview us before coding, plus scoped slash commands inside Claude Code so a read-only code review cannot accidentally edit files.

[VISUAL: Zoom onto `skills/adk-agent-bootstrap/SKILL.md` alongside `mastering-caldera/.claude/commands/review.md` and `release-check.md`.]

Here is a huge field gotcha most tutorials skip. // First, never stuff five hundred lines of checklists directly into **CLAUDE dot-M-D** because that file loads on every single message, bloats your Context Window, and causes missed rules.

[VISUAL: Bold amber warning plate: "AI FIELD NOTE / GOTCHA #1: The 500-Line CLAUDE.md Trap".]

Keep **CLAUDE dot-M-D** tiny, keep **AGENTS dot-M-D** focused on repo-wide rules, and move repeatable multi-step workflows into Skills so your AI only pays the token cost when a workflow is actually running.

[VISUAL: Side-by-side memory bar — bloated 500-line rulebook (red) vs. tiny 2-line rulebook + on-demand Skills (green).]

Second, never install random third-party skills from the internet without auditing every line first. // Hidden instructions inside a shared Markdown skill can hijack your agent, leak keys, or run destructive shell commands just like an untrusted webpage.

[VISUAL: Bold crimson warning plate: "AI FIELD NOTE / GOTCHA #2: Unvetted Third-Party Skills".]

---

### [6:15 – 7:35 | BEAT 5: FILE 4 — AGENTS + MID-ROLL SOFT CTA]

[VISUAL: Simple comparison card: "Plain Chat (1 text reply)" vs. "Think -> Use Tool -> Check Result -> Repeat".]

Finally, File Four brings everything together: **Agents**. // Unlike a plain chatbot that only replies with text, **Agents** run in a loop with real tools — reading files, checking data, and testing results — until the job is done. // We build ours with an **SDK** — a software toolkit like **Google ADK**, short for Agent Development Kit — so Python tools return **JSON**, a neat labeled format like status-success.

[VISUAL: Loop diagram labeled "Agents" next to `applied-ai-engineering/google-adk-starter/my_agent/agent.py` and `my_agent/tools.py`.]

Inside our starter folder, **agent dot-P-Y** connects a fast Gemini model straight to those typed Python tools. // To talk to a live model securely, you use an **API** — the official doorway into the service — and an **API Key**, your private password card.

[VISUAL: Safe-storage analogy plate: "Private Key Drawer" kept off-limits from public cloud uploads.]

You store that key inside a local **dot-env** file, a private drawer on your laptop, while **dot-git-ignore** tells Git never to upload that drawer to GitHub.

[VISUAL: Zoom onto `google-adk-starter/.env.example` and `.gitignore` lock plate.]

Because those tools are plain Python, we run **pytest** — an automated Python test runner — for zero dollars first, then open **ADK Web**, a built-in browser debugger, to trace live tool calls.

[VISUAL: Terminal running `.venv\Scripts\pytest tests/test_tools.py -v` (7/7 PASS) followed by `adk web` Trace Panel at `http://127.0.0.1:8000`.]

If this four-file map makes AI coding click, star or clone `learn-ai-with-happy` below to grab every template free and open-source.

[VISUAL: Clean GitHub repo overlay (`github.com/bsookying/learn-ai-with-happy` -> `applied-ai-engineering/`) with Star button highlight.]

---

### [7:35 – 9:15 | BEAT 6: THE 5-AGENT TEAM (PLANNER -> 3 WORKERS -> VERIFIER)]

[VISUAL: Two generic AI cursors crashing into the same file with a red collision alert.]

Now, what happens when a job is too big for one AI? // If you tell five helpers to fix your app at once, they overwrite each other's files and create chaos. // Instead, we use **Subagents** — helper AIs spun up by a lead coordinator for one narrow job — organized into a clear five-agent team: one **Planner** who maps the work, three **Workers** who build in separate folders, and one **Verifier** who checks the results.

[VISUAL: Clean 5-Agent Org Chart: `1 Planner -> 3 Workers (W1 | W2 | W3) -> 1 Verifier`.]

First, the **Planner** never writes app code. // It interviews you with **slash-grill-me**, inspects the repo with **slash-plan**, and locks a strict ownership map so no two Workers are ever allowed to touch the same file.

[VISUAL: Step 1 highlight on the Planner locking a Disjoint File Ownership table via `/grill-me` and `/plan`.]

Second, parallel **Workers** build their own isolated folders at the exact same time with zero merge collisions. // That is how our team shipped the Microsoft AI Red Teaming Playground guide using three parallel authors, one read-only checker, and a lead orchestrator.

[VISUAL: Step 2 highlight showing isolated folders for `02-microsoft-ai-red-teaming-playground` (`3` parallel authors + `1` verifier + orchestrator).]

And that same non-overlapping architecture scaled to four parallel authors plus one read-only checker — five agents total — to build eight complete security labs in roughly ten minutes.

[VISUAL: Scaling plate showing `owasp-atlas-labs` `03–10` built by `4` parallel authors + `1` read-only verifier (`5` agents total) in `~10` minutes.]

Third, an independent **Verifier** enters with strict read-only permissions so the writer never grades its own homework. // It checks finished files against **AGENTS dot-M-D**, writes a clear go or no-go report, and hands off to **CI** — Continuous Integration, an automated pass-or-fail test runner in GitHub Actions.

[VISUAL: Step 3 highlight on Read-Only Verifier (`mastering-caldera/.claude/commands/release-check.md` `GO / NO-GO` checklist).]

Before anything merges, CI automatically proves every starter lab breaks as designed and every finished solution passes five out of five checks.

[VISUAL: `.github/workflows/lab-gate.yml` Red -> Green CI badge proving `5/5 PASS`.]

---

### [9:15 – 10:00 | BEAT 7: RECAP & END-SCREEN BRIDGE]

[VISUAL: Master summary plate — 4-File Setup (`CLAUDE.md` -> `Memory` -> `Skills` -> `Agents`).]

So skip the viral secret codes. // Put your rules in **CLAUDE dot-M-D** and **AGENTS dot-M-D**, keep project memory in **docs index dot-M-D** and **log dot-M-D**, package repeatable workflows as Skills, and wire typed Python tools into Agents.

[VISUAL: Master summary plate expanding to connect the 5-Agent Team (`Planner -> Workers -> Read-Only Verifier`).]

When tasks grow larger, scale safely with a Planner, isolated Workers, and an independent Verifier. // Every single file you saw today is waiting free in our public GitHub repo so you can inspect it, run the tests, and adapt it to your own projects.

[VISUAL: End-Screen clickable video card pointing to `Lab 01: Plan Before Code (/plan + Verification Gate)` alongside GitHub repo overlay.]

Ready to put step one into practice right now? // Click the video on screen to run Lab One, where we stop letting AI edit blindly using the slash-plan workflow and a hard verification gate.

---

## 5. Conversion & Repurposing

### 5.1 Mid-Roll Soft CTA (`~7:24` — Earned After the 4-File Walkthrough)
- **Trigger:** Immediately after showing `.env` safety + `$0` `pytest` passing `7/7` + `adk web` on `google-adk-starter/`.
- **Action:** Single primary CTA — star or clone `github.com/bsookying/learn-ai-with-happy` (`applied-ai-engineering/`) to grab the exact `AGENTS.md`, OKF `docs/`, `SKILL.md`, and `google-adk-starter/` files. Zero paywall bait-and-switch; core GitHub labs remain open-source.

### 5.2 End-Screen Bridge CTA (`9:45–10:00` — Next Ranked Video in Playlist)
- **Target Video:** **Rank #2 in [`../series_strategy.md`](../series_strategy.md)** — *EP02: Stop Letting AI Edit Blindly — The `/plan` + Verification Gate Workflow* ([`../../labs/01-plan-before-code/README.md`](../../labs/01-plan-before-code/README.md)).
- **Verbal & Visual Handoff:** *"Click the video on screen to run Lab One, where we stop letting AI edit blindly using the slash-plan workflow and a hard verification gate."* (Place End-Screen Video element over the right-side card box with `15s` clean runway.)

### 5.3 Pinned Comment Template (Post Within 5 Minutes of Publishing)
```text
Skip the "secret prompt" hype — here are the exact real repo files shown in this video:

1. Applied AI Engineering Hub (Lab 01 + Google ADK Starter + Architecture):
   https://github.com/bsookying/learn-ai-with-happy/tree/main/applied-ai-engineering
2. Next Episode — Lab 01 (/plan Before Code + Verification Gate):
   [INSERT EP02 / LAB 01 YOUTUBE LINK AFTER UPLOAD]

Want your AI coding tool to explain this repo to you step-by-step? Clone it and paste:
"Read AGENTS.md and docs/index.md first, then walk me through applied-ai-engineering/labs/01-plan-before-code/README.md in plain English."

Question for you: Which of the 4 files (CLAUDE.md, Memory, Skills, or Agents) are you adding to your workflow first?
```

### 5.4 Three Vertical `9:16` Shorts Cut-Points (`1080×1920` Safe Zone)
Full word-for-word standalone scripts, `1080×1920` safe-zone cues, Jargon Gate compliance, and Shorts metadata live in [`./ep01_claude_secret_codes_debunked_shorts.md`](./ep01_claude_secret_codes_debunked_shorts.md):

| Short # | Source Timestamp Window | Target Length | 3-Second Spoken Hook | Visual Framing (`1080×1920` Safe Zone) & Related Video CTA |
| :-: | :---: | :---: | :--- | :--- |
| **Short #1** | `0:30–1:45` *(Debunking Myth)* | `~30s` | *"Stop chasing 'Claude secret codes' — magic prompts break your multi-file code."* | `x: 140..940, y: 220..1600`: Crimson X over `"SECRET CLAUDE CODE"` → overflowing bucket → `/plan` + `EXIT 0` gate. **Related Video:** EP01 Full Flagship. |
| **Short #2** | `1:45–3:15` / `3:15–4:45` / `4:45–6:15` / `6:15–7:35` *(Composite 4-File Beats)* | `~31s` | *"Stop stuffing five hundred rules into chat — use four plain files."* | `x: 140..940, y: 220..1600`: 4-card vertical stack (`CLAUDE.md` → `Memory` → `Skills / Recipe Cards` → `Agents / Typed Python Tools`) lighting up top-to-bottom. **Related Video:** EP01 Full Flagship. |
| **Short #3** | `7:35–9:15` *(5-Agent Team)* | `~31s` | *"Stop telling five AI helpers to fix your app at once."* | `x: 140..940, y: 220..1600`: Vertical org flow (`Planner` → `W1 | W2 | W3` → `Verifier ✓` `5/5 CI PASS`). **Related Video:** EP01 Full Flagship. |
