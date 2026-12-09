---
type: Full Script
title: Part 2 Full Script — Wire Google AI Pro Into Your Terminal (Antigravity 2.0 + 55-Tool nlm MCP Bridge)
description: Mid-roll-eligible (10:07 Pass 1 draft, 1,408 Markdown spoken words / 1,489 TTS-expanded JSON words across 28 micro-beats) high-RPM builder YouTube script + 3 Shorts covering Google Antigravity 2.0 (agy CLI, /antigravity-guide, /grill-me, /plan, /schedule, Dual-Pool Gemini + Claude 5.5), OKF portability, the 37+ tool (55 in v0.16.9) nlm MCP bridge (jacob-bd/gemini-notebook-mcp-cli, 1,068-line nlm --ai manual), and Google AI Studio CLI (aistudio_cli.py on gemini-3.8-flash).
tags: [youtube, full-script, antigravity, agy, nlm, mcp, okf, claude, gemini-pro, ai-studio]
timestamp: 2026-11-27T15:41:00-08:00
---

# Part 2 Full Script — Wire Google AI Pro Into Your Terminal (Antigravity 2.0 + 55-Tool `nlm` MCP Bridge)
**Target Runtime:** `10:07` Pass 1 Draft (`1,408 Markdown spoken words` / `1,489 TTS-expanded JSON words` across `28 visual micro-beats` · **Mid-Roll Eligible · High-RPM Dev/Builder Audience**)
**Series:** *Master Google AI Pro* — **Part 2 of 2 (Terminal, OKF & MCP Power Users)**
**Companion Reference:** [`ai_pro_ecosystem_reference.md`](./ai_pro_ecosystem_reference.md) · **Beat Spec:** [`episode_part2.json`](./episode_part2.json)

---

## Section 1 — Hook & 4-Pillar Terminal Blueprint (`0:00 – 1:02` · Beats 1–3)
* **Visual:** Split screen — Left: Part 1's browser tabs (`Gemini Web`, `Gemini Notebook`, `AI Studio`, `Gemini Live`); Right: clean terminal running `agy`, `/antigravity-guide`, and `nlm --ai` bridging **37+ Gemini Notebook tools (55 in `v0.16.9`)** straight into Antigravity.
* **Spoken Script:**
  *(Beat 1 — `p2_01_hook_terminal`)* In Part One, we unlocked the zero-code Google AI Pro ecosystem right inside your browser—Daily Brief, Scheduled Actions, Gemini Notebook, AI Studio, and Gemini Live. Today in Part Two, we take the training wheels off and wire that stack straight into your terminal as one fast, portable workflow.

  *(Beat 2 — `p2_02_hook_dual_pool`)* Here is the power-user secret almost nobody mentions: your `$19.99/mo` Google AI Pro plan unlocks Google Antigravity with both native Gemini models and Claude Sonnet and Opus 5.5 **inside Antigravity**—on separate quota pools. That Claude access lives inside Antigravity, not standalone Claude Code CLI.

  *(Beat 3 — `p2_03_hook_roadmap`)* Here is our four-pillar terminal blueprint today. Pillar one is Google Antigravity 2.0 and the `agy` terminal CLI. Pillar two is clean repo hygiene with Open Knowledge Format so your project memory moves between Windows and Mac in seconds. Pillar three is the community `nlm` MCP bridge for Gemini Notebook. And pillar four is your fast Google AI Studio CLI for batch evals and video QA.

---

## Section 2 — Pillar 1: Google Antigravity 2.0 (`agy` CLI + `/antigravity-guide` + Dual-Pool Quotas) (`1:02 – 3:25` · Beats 4–10)
* **Topics Covered:** Official Google Skills Lab (`skills.google/focuses/163036`), Review/Task tabs, `/antigravity-guide`, `/grill-me`, `/plan`, `/schedule`, MCP server registration, and Dual-Pool model routing (Gemini vs. Claude Sonnet/Opus 5.5 inside Antigravity).
* **Spoken Script:**
  *(Beat 4 — `p2_04_agy_intro`)* Pillar one is Google Antigravity 2.0, covered step by step in the official Google Skills Lab linked below. Most developers treat an AI coding tool like a slot machine—type one vague prompt and hope. Antigravity replaces guesswork with Review tabs, Task tabs, and the terminal `agy` CLI.

  *(Beat 5 — `p2_05_agy_guide`)* Before memorizing a single flag, learn this one habit: open `agy` right from your project terminal and run `/antigravity-guide`. AI developer tools ship new updates every week, so instead of trusting an outdated tutorial, `/antigravity-guide` generates an interactive quick reference, live slash-command cheat sheet, and official documentation sitemap right inside your active shell.

  *(Beat 6 — `p2_06_agy_grill_me`)* Next are three built-in slash workflows that immediately level up how you build. First is `/grill-me`. Instead of letting an agent sprint off and edit twelve files on a vague prompt, `/grill-me` interviews you relentlessly—one decision at a time—until every edge case, schema contract, and naming constraint is locked down before code changes.

  *(Beat 7 — `p2_07_agy_plan`)* Once your requirements are airtight, run `/plan`. Antigravity writes a clean, reviewable Implementation Plan artifact listing the exact files it wants to modify, the architectural trade-offs, and the verification commands it will run afterward. You inspect the plan inside the Review tab and click **Proceed** only when the scope matches your intent.

  *(Beat 8 — `p2_08_agy_schedule_mcp`)* Third is `/schedule`, registering one-shot timers or recurring cron jobs for builds and health checks. Pair those workflows with MCP server registration inside Antigravity—connecting live browsers, databases, and Gemini Notebook—and you stop pasting terminal errors manually.

  *(Beat 9 — `p2_09_agy_dual_pool_how`)* Now let's break down quota math inside Antigravity. On Google AI Pro at `$19.99/mo`, your top-level model picker gives you two completely separate quota pools: the Gemini model pool—including Argon, Carbon, and Hydrogen—and the Claude Sonnet and Opus 5.5 pool inside Antigravity. Each pool tracks its own independent 5-hour burst window and weekly limit.

  *(Beat 10 — `p2_10_agy_dual_pool_when`)* That means you never hit a dead end mid-sprint. Tackling a heavy pure-code refactor in Python, TypeScript, or SQL with no video playback? Flip over to Claude Sonnet or Opus 5.5. Need native multimodal perception on an MP4 render or audio track? Switch right back to Gemini Argon—and keep read-only searches on lightweight Flash or Lite.

---

## Section 3 — Pillar 2: Clean Folders, Global vs. Project Rules & OKF Portability (`3:25 – 5:38` · Beats 11–16)
* **Topics Covered:** `projects/` root hygiene, OKF (`docs/index.md` + `docs/log.md`), Global Rules (`~/.gemini/GEMINI.md`) vs. Project Rules (`AGENTS.md`), secret hygiene (`.env` / `~/.gemini/`), Windows ↔ Mac 3-step portability.
* **Spoken Script:**
  *(Beat 11 — `p2_11_okf_intro`)* Before plugging in MCP servers, Pillar two is the habit that makes Antigravity ten times faster and cheaper: clean project folders paired with Open Knowledge Format—or OKF. When scripts sit scattered across Desktop and Downloads, agents burn thousands of tokens hunting for context. Keep every active repo inside one clean `projects/` root with a lightweight `docs/` bundle.

  *(Beat 12 — `p2_12_okf_index`)* Inside that `docs/` folder, two reserved files do almost all the heavy lifting. First is `docs/index.md`—a clean, twenty-line progressive-disclosure map. Each entry links one architecture guide, database schema, or playbook with a crisp one-line summary. Instead of scanning forty files every morning, Antigravity reads `index.md` and opens only what the task needs.

  *(Beat 13 — `p2_13_okf_log`)* Second is `docs/log.md`—a reverse-chronological engineering journal that survives every context reset. Whenever you finish a milestone, you record what shipped, key architectural decisions, and the exact next steps. Open a fresh session tomorrow, point Antigravity at the top thirty lines of `log.md`, and it resumes immediately without guessing.

  *(Beat 14 — `p2_14_okf_rules`)* Next, separate your instructions cleanly into Global Rules versus Project Rules. Your Global Rules live in `~/.gemini/GEMINI.md`—carrying your personal git commit style, OKF habits, and workflow preferences across every workspace. Your Project Rules live inside each repo's `AGENTS.md`—storing only that project's test commands and guardrails.

  *(Beat 15 — `p2_15_okf_secrets`)* And follow one strict rule before pushing anything to GitHub: keep every single secret completely outside Git. API keys, OAuth client secrets, and session tokens stay strictly local inside your `~/.gemini/` folder or a gitignored `.env` file. Your source code and OKF markdown sync cleanly, while credentials never touch version control.

  *(Beat 16 — `p2_16_okf_portability`)* Put those habits together and your entire engineering brain becomes 100% portable across machines. Step away from your Windows workstation, open a MacBook on the road, run `git pull` alongside your synced `~/.gemini/` settings, and tell Antigravity to catch you up from `docs/index.md` and `docs/log.md`. Thirty seconds, zero re-explaining your architecture.

---

## Section 4 — Pillar 3: The `nlm` MCP Bridge (`jacob-bd/gemini-notebook-mcp-cli`) (`5:38 – 8:13` · Beats 17–23)
* **Topics Covered:** `notebooklm-mcp-cli` (`v0.16.9`, 37+ MCP tools -> **55 tools across 16 groups**), `nlm setup add antigravity`, `nlm login`, `nlm usage`, **`nlm --ai`** (**1,068-line** self-contained AI manual), saving `~/.gemini/antigravity-cli/skills/nlm-cli/SKILL.md`, `notebook_query` / `cross_notebook_query`, `nlm source add` / `research` / `mindmap` / `audio`, and `--confirm` + consumer-notebook safety rules.
* **Spoken Script:**
  *(Beat 17 — `p2_17_nlm_intro`)* Now here is the centerpiece of Part Two: bridging Gemini Notebook into Antigravity with the community `gemini-notebook-mcp-cli` package—command name `nlm`. Instead of trapping your Reference Notebook inside browser tabs, `nlm` unlocks 37+ MCP tools—expanded to 55 tools across 16 groups in `v0.16.9`.

  *(Beat 18 — `p2_18_nlm_setup`)* Setting it up takes just two commands. First, run `nlm setup add antigravity` to register the `gemini-notebook-mcp` server in your Antigravity configuration automatically. Second, run `nlm login` once on your machine to authenticate via browser cookies, then verify with `nlm login --check`. You can also run `nlm usage` anytime to inspect your rolling five-hour and weekly quota.

  *(Beat 19 — `p2_19_nlm_ai_flag`)* And here is the built-in feature that makes `nlm` extraordinary for AI workflows: run `nlm --ai` in your terminal. That single flag prints a self-contained, **1,068-line** manual—expanded from 400+ lines in earlier releases—covering every noun-first and verb-first command, exact flag syntax, authentication recovery, and interactive REPL pitfalls to avoid.

  *(Beat 20 — `p2_20_nlm_skill`)* Do not waste tokens pasting a thousand-line manual into every chat. Save the core rules into an Antigravity skill at `~/.gemini/antigravity-cli/skills/nlm-cli/SKILL.md`, and keep the full `nlm --ai` manual inside `references/`. Antigravity learns all 55 tools automatically.

  *(Beat 21 — `p2_21_nlm_query_tokens`)* Think about what that saves during real engineering sprints. Instead of stuffing five massive manuals into your coding agent's context window, Antigravity calls `notebook_query` headlessly against your **AI Pro Ecosystem Reference** notebook—or runs `cross_notebook_query` across multiple notebooks—and gets back crisp, source-cited answers for a tiny fraction of the token cost.

  *(Beat 22 — `p2_22_nlm_studio_write`)* And it goes far beyond read-only queries. With those 55 tools across 16 groups, your workflow can push fresh URLs or Google Drive docs with `nlm source add`, launch deep web research, generate Mind Maps, Slide Decks, Quizzes, or Audio Overviews right from your shell, and download finished Studio artifacts straight into your project.

  *(Beat 23 — `p2_23_nlm_guardrails`)* One quick transparency note before you wire this in: `nlm` is a community-maintained power-user bridge that authenticates with browser cookies, not an official Google enterprise API. Always treat consumer notebooks responsibly—never upload confidential company secrets—and keep the `--confirm` safety gate enforced on every delete or destructive write command.

---

## Section 5 — Pillar 4: Google AI Studio CLI (`aistudio_cli.py` on `gemini-3.8-flash`) (`8:13 – 9:22` · Beats 24–26)
* **Topics Covered:** Official `google-genai` Python SDK (`gemini-3.8-flash`), free-tier `GEMINI_API_KEY` in `~/.gemini/aistudio.env`, `aistudio_cli.py` (`test`, `ask`, `chapters`), saving Antigravity 5-hour quota via API offloading, and native multimodal `.mp4` / PDF QA.
* **Spoken Script:**
  *(Beat 24 — `p2_24_aistudio_intro`)* Pillar four is the final wire: Google AI Studio via the official `google-genai` Python SDK. Grab a **free-tier `GEMINI_API_KEY`** at `aistudio.google.com/apikey`, store it in `~/.gemini/aistudio.env`, and run `aistudio_cli.py` on `gemini-3.8-flash` beside `agy` and `nlm`.

  *(Beat 25 — `p2_25_aistudio_offload`)* Why keep a separate AI Studio CLI when you already have Antigravity? Because repetitive batch summaries, prompt evaluation sweeps, and single-file extractions should never eat into your interactive coding quota. One shell call to `aistudio_cli.py ask` runs straight through the Gemini Developer API free tier, keeping both of your Antigravity quota pools wide open for complex architecture.

  *(Beat 26 — `p2_26_aistudio_qa`)* My favorite real-world automation lives in the `chapters` subcommand. Run `aistudio_cli.py chapters` on any rendered MP4, and `gemini-3.8-flash` uploads the video via the Files API, watches every frame, listens to the pacing, generates ready-to-paste YouTube chapters and Shorts hooks, flags any visual clipping, and deletes the remote file.

---

## Section 6 — Complete 2-Part Recap & Next Steps (`9:22 – 10:07` · Beats 27–28)
* **Spoken Script:**
  *(Beat 27 — `p2_27_full_stack_recap`)* Look at the complete two-part system you now run across every device. In your browser, Gemini Web handles Daily Brief, ten Scheduled Actions, Canvas, and Gemini Live. In your terminal, Antigravity gives you slash workflows plus dual Gemini and Claude pools, OKF keeps repos portable, `nlm` bridges 55 Notebook tools, and AI Studio CLI runs batch evals and video QA.

  *(Beat 28 — `p2_28_outro_next_steps`)* All seven official documentation links, the community `nlm` GitHub repo, and our sanitized starter templates are waiting right in the description below. Drop those seven links into your **AI Pro Ecosystem Reference** notebook today. If you missed our zero-code tour, watch **Part 1** right here on screen—or jump straight into **Mastering Gemini Agents** next. Grab a drink, and let's build!

---

## 3 Complete Vertical Shorts Scripts (`20 – 25s` · `50 – 56 Markdown words` / `53 – 59 TTS words` each)
1. **Short 1 (`p2_short_01_nlm_ai` — `nlm --ai` Skill Hack):** *"One terminal command—`nlm --ai`—prints a complete 1,068-line manual for all 37+ Gemini Notebook CLI and MCP tools, now 55 tools in `v0.16.9`. Save that into an Antigravity skill once, and your coding agent instantly masters your entire **Gemini Notebook library** without burning context tokens. Full Part 2 walkthrough on the channel."*
2. **Short 2 (`p2_short_02_agy_guide` — `/antigravity-guide`):** *"Stop guessing Antigravity flags from outdated blog posts. Open the `agy` terminal CLI and run `/antigravity-guide` to pull up an interactive, always-current command cheat sheet right inside your shell—covering `/grill-me` to lock requirements, `/plan` for reviewable diffs, `/schedule` timers, and MCP servers. Watch the full Part 2 setup linked below."*
3. **Short 3 (`p2_short_03_dual_pool` — Two Quota Pools, One Plan):** *"Did you know your `$19.99/mo` Google AI Pro plan gives you both native Gemini models and Claude Sonnet and Opus 5.5 inside Google Antigravity, on two completely separate quota pools? Flip to Claude for heavy pure-coding sprints, switch to Gemini for multimodal video QA, and never stall mid-build. Full breakdown in Part 2 on the channel."*
