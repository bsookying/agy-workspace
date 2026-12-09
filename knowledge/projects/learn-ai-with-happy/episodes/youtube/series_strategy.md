---
okf_version: "0.2"
type: Strategy
title: "Applied AI Engineering — Series Strategy & Ranked Publishing Order"
description: Layer 2 YouTube strategy for @learnaiwithhappy's Applied AI Engineering track (Pillar 1), including Beginner Context & 15-Second Plain-English Jargon Gate, cross-pillar funnel bridges, CTR/search-ranked publishing order, viral bridge episodes, and Shorts matrix.
tags: [youtube, strategy, applied-ai-engineering, coding-agents, claude-md, skills, mcp, okf, shorts, learn-ai-with-happy]
timestamp: 2026-12-01T04:25:00-08:00
status: active
---

# Applied AI Engineering — Series Strategy & Publishing Order

## 1. Series Viewer Promise & Channel Pillar Bridges

- **Series Promise:** *"Turn unpredictable AI chat windows into reliable engineering teammates using plain-text project rules, portable repo memory, reusable skills, and multi-agent verification gates — no CS degree required."*
- **Primary Audience:** Ambitious builders, career-switchers, and working developers who are tired of chasing viral "magic prompts," watching AI coding tools overwrite working code, or re-explaining their project every morning.
- **Channel Placement & Distinct Scope Inside Pillar 1 (`P1: Applied AI & Gemini Agents`):**
  - On the `@learnaiwithhappy` homepage, this series lives inside **Shelf 1 (`P1: Applied AI & Gemini Agents`)** — our widest top-of-funnel developer and builder reach (`channel_positioning_and_backlog.md`).
  - **`mastering-gemini-agents` (Sibling Repo):** Focuses on writing Python agents from scratch with the `google-genai` SDK (`EP01–EP05`).
  - **`applied-ai-engineering/` (This Series):** Focuses on **AI Engineering Workflows, Tooling Setup & Multi-Agent Architecture** — the 4-file AI setup (`CLAUDE.md` → Memory → Skills → Agents), `/plan` before code, 5-agent teams (`Planner → 3 Workers → Verifier`), `google-adk` starters, `nlm` MCP grounding, OPSEC gates, and *Building the Machine*.

### How This Series Bridges Into Other `@learnaiwithhappy` Pillars

| Bridge Direction | Target Pillar / Repo | Viewer Handoff Trigger |
| :--- | :--- | :--- |
| **Lateral (Workflows → Python SDK)** | **P1 Companion: `mastering-gemini-agents`** (`EP01–EP05`) | Viewers who master the 4-file AI setup and `google-adk-starter/` jump into `mastering-gemini-agents` to write 60-line custom `google-genai` Python agents, `Pydantic` schemas, and 20-case evals. |
| **Outbound (AI Workflows → AI Red-Teaming)** | **P2: Agentic AI Security Labs** (`../../agentic-ai-security-labs/youtube/index.md`) | Viewers connecting **MCP** servers (`nlm`) or testing prompt-level rules immediately ask *"What happens if a third-party skill or webpage hijacks my agent?"* — bridging straight to **DVMCP**, **OWASP LLM01**, and **OWASP LLM03**. |
| **Outbound (Swarm Engineering → Adversary Emulation & AppSec)** | **P3 & P4: Security Tools & MITRE Caldera** (`../../security-tools/youtube/index.md`) | Viewers intrigued by `mastering-caldera/CLAUDE.md` and `.claude/commands/` click through to see the live Caldera 5.2 range walkthroughs built with those rules, alongside `security-tools/`'s own Layer 2 YouTube Engine for OWASP Juice Shop walkthroughs. |

---

## 2. Beginner Context & Plain-English Jargon Gate

Many viewers discovering `@learnaiwithhappy` are new to coding terminals, new to multi-agent AI tools, or switching careers without a computer science degree. Dropping acronyms like `OKF`, `YAML`, `MCP`, or `CLI` without explaining them first breaks trust immediately. Every episode in this series anchors on these plain-English definitions:

- **`CLAUDE.md` & `AGENTS.md` (Project Rulebooks):** A `CLAUDE.md` file is a short, plain-text instruction sheet sitting at the top of a project folder that Claude Code reads automatically the moment you open it. `AGENTS.md` is the universal, tool-agnostic version of that same employee handbook so **Google Antigravity**, **Claude Code**, **Cursor**, and **Codex** all follow the exact same rules (`CLAUDE.md` simply says `Read and follow AGENTS.md.`).
- **`Memory` & `OKF` (Open Knowledge Format):** **OKF** is a lightweight, open Markdown documentation layout (`docs/index.md` + `docs/log.md` + labeled concept files) so both humans and AI tools find answers in seconds. `index.md` is a short table of contents, and `log.md` is a newest-first build journal that cures AI amnesia between sessions and tools.
- **`Skills` (`SKILL.md` & `.claude/commands/`):** A **Skill** is a reusable, step-by-step recipe card saved as a Markdown file. Its top label (`YAML` frontmatter) acts like a library index card so the AI only loads the full instructions when your current task actually matches — saving working memory (`Context Window`).
- **`Agents` & `Subagents` (`5-Agent Team`):** An **Agent** doesn't just chat back; it runs in a loop with real tools (reading files, running tests) to finish a multi-step job. A **Subagent** is a helper AI spun up for one narrow job — like a **Planner** (draws the map), **3 Workers** (edit separate files with zero collisions), and a **Read-Only Verifier** (runs checks without grading its own homework).
- **`Context Window`:** An AI model's short-term working memory — everything in your current chat, pasted files, and tool outputs has to fit inside it, or the AI slows down, burns tokens, and starts guessing.
- **`MCP` (Model Context Protocol):** Think of **MCP** as **"USB-C for AI"** — one universal plug that lets your AI connect safely to browsers, notebooks (`nlm`), or databases without custom glue code.
- **`/plan` & `Verification Gate`:** `/plan` forces your AI to inspect files and present a step-by-step plan before editing a single line, and a **Verification Gate** is an automated pass/fail check (such as `pytest` or `git diff --stat`) that proves nothing broke.

> **Mandatory Episode Rule (The 15-Second Plain-English Jargon Gate):**
> Every episode and vertical Short in this series **must** define every acronym or technical term (`CLAUDE.md`, `AGENTS.md`, `Memory`, `OKF`, `YAML`, `Skills`, `Agents`, `Subagent`, `Context Window`, `MCP`, `API` / `API Key`, `.env` / `.gitignore`, `CLI`, `JSON`, `LLM`, `TTS`, `Prompt Injection`, `CI` / `Verification Gate`, `SDK`) in **one plain-English sentence** *before* showing code, file contents, a terminal command, or a tool UI. Zero assumed CS degree.

---

## 3. Ranked Publishing Order (Search Demand + CTR + Newcomer Hook)

> **Why this ranking?** Cold browse viewers click myth-busting and anti-chaos curiosity hooks first (**Rank #1: "Claude Secret Codes" Debunked**), then immediately convert into actionable discipline (**Rank #2: `/plan` Before Code**), scale proof (**Rank #3: 5-Agent Swarm**), and hands-on builder setup (**Ranks #4–#6**), rather than starting with dry folder tours.

| Rank | Episode / Lab | Search / Browse Driver | Target Runtime | Monetization / CTA Bridge |
| :-: | :--- | :--- | :---: | :--- |
| **1** | **EP01 — "Claude Secret Codes" Debunked: The Real 4-File AI Setup & 5-Agent Team** ([`./episodes/ep01_claude_secret_codes_debunked_pack.md`](./episodes/ep01_claude_secret_codes_debunked_pack.md) · [3 Shorts](./episodes/ep01_claude_secret_codes_debunked_shorts.md)) | **Peak Browse CTR + Myth-Busting Search:** Captures massive curiosity around "Claude secret codes" / prompt hacks and pivots viewers to the real, tool-agnostic 4-file setup (`CLAUDE.md` → Memory → Skills → Agents) and 5-agent team. | `9:30–10:15` | Star/clone `learn-ai-with-happy` → End-screen bridge directly to **Rank #2 (Lab 01: `/plan` Before Code)**. |
| **2** | **EP02 — Stop Letting AI Edit Blindly: The `/plan` + Verification Gate Workflow** ([`../labs/01-plan-before-code/README.md`](../labs/01-plan-before-code/README.md)) | **High-Intent Builder Search:** Solves the #1 pain point (*"AI broke my working code during a refactor"*) with Lab 01's exact `/plan` prompt and `git diff --stat` gate. | `8:30–9:30` | Clone Lab 01 starter → End-screen bridge to **Rank #3 (5-Agent Swarm Architecture)**. |
| **3** | **EP03 — How 5 AI Agents Built 8 Verified Labs in 10 Minutes (Zero File Collisions)** ([`../architecture/README.md`](../architecture/README.md) · [`../../docs/design_and_dev_process.md`](../../docs/design_and_dev_process.md)) | **High Browse CTR + Architecture Proof:** Shows the live disjoint-ownership swarm (`Planner → Workers → Read-Only Verifier`) + `.github/workflows/lab-gate.yml` Red→Green CI proof. | `9:30–10:30` | Fork the architecture blueprint → End-screen bridge to **Rank #4 (5-Step Google AI Pro Builder Setup)**. |
| **4** | **EP04 — 5 Steps to Set Up Google AI Pro for Building AI Agents (ADK Starter)** ([`../my-killer-ai-setup/builder_setup_google_ai_pro_adk.md`](../my-killer-ai-setup/builder_setup_google_ai_pro_adk.md) · [`../google-adk-starter/README.md`](../google-adk-starter/README.md)) | **High-Intent Search + Portfolio Funnel:** Walks beginners from Gemini Agent Planner Skill → Gemini Notebook → OKF + `nlm` MCP → AI Studio `.env` hygiene → runnable `google-adk-starter/` (`adk web`). | `10:00–14:00` | Clone `google-adk-starter/` + run `$0` `pytest` → Lateral bridge to `mastering-gemini-agents` (`EP01`) & **Rank #5**. |
| **5** | **EP05 — You're Only Using 10% of Google AI (Everyday Power-User Setup)** ([`../my-killer-ai-setup/track1_up_your_ai_game_google_ecosystem.md`](../my-killer-ai-setup/track1_up_your_ai_game_google_ecosystem.md)) | **Mass Browse Reach:** Zero-code entry covering Gemini Web `Canvas`, `Deep Research`, **Gemini Skills *(formerly Gems)***, `10` Scheduled Actions, **Gemini Notebook *(formerly NotebookLM)***, AI Studio, and Gemini Live. | `9:30–10:30` | Download starter prompt pack in GitHub → End-screen bridge to **Rank #6 (Terminal + `nlm` MCP Bridge)**. |
| **6** | **EP06 — Wire Google AI Pro Into Your Terminal (Antigravity + 55-Tool `nlm` MCP Bridge)** ([`../my-killer-ai-setup/track1_part2_terminal_mcp_bridge.md`](../my-killer-ai-setup/track1_part2_terminal_mcp_bridge.md)) | **Trending Developer Search (`MCP`, `Antigravity`):** Connects Antigravity (`agy`), dual-pool Gemini/Claude quotas inside Antigravity, OKF memory, and the 55-tool `nlm` MCP bridge. | `9:30–10:30` | Install `nlm-cli` skill workflow → End-screen bridge to **Rank #7 (Lab 02)** & P2 `agentic-ai-security-labs` (**DVMCP**). |
| **7** | **EP07 — Live System Inspection With MCP Servers (`Lab 02` — Planned)** ([`../README.md`](../README.md)) | **Trending Tooling Search (`MCP servers`):** Teaches connecting coding agents safely to live browsers, databases, and logs via MCP. | `9:00–10:00` | Bridges straight to P2 (`03-supply-chain-mcp-rugpull`) + **Rank #8**. |
| **8** | **EP08 — Single-Source Pipelines & Automated OPSEC / Secret-Leak Gates (`Lab 03` — Planned)** ([`../README.md`](../README.md)) | **DevSecOps & Builder Search (`pre-commit secret scan`):** Deterministic `.git/hooks/pre-commit` secret scanning and `.env` protection. | `8:30–9:30` | Bridges to **Rank #9 (`/swarm` Repo Audits)** and P2 OWASP LLM02. |
| **9** | **EP09 — Parallel Multi-Agent Repo Audits & Disjoint Swarms (`/swarm`, `Lab 04` — Planned)** ([`../README.md`](../README.md)) | **Advanced Builder Search:** Hands-on multi-agent code audit lab with read-only reviewers and `GO / NO-GO` release gates. | `9:30–10:30` | Portfolio capstone + Pro Lab Pack / Cohort waitlist bridge. |

---

## 4. Missing Gateway & Viral Bridge Episodes (View Multipliers)

These 3 high-leverage bridge episodes multiply impressions and binge watch-hours across the core labs without duplicating existing series:

1. **Gateway Explainer — *How I Organize Any AI Repo So Agents Stop Guessing (`OKF` in 7 Minutes)*** (`7:00–8:30`)
   - **Why It Multiplies Views:** Targets broad searches (*"how to structure codebase for AI"*, *"CLAUDE.md vs docs"*) using `docs/index.md` + `docs/log.md` and feeds viewers straight into **Rank #1 (`EP01`)** and **Rank #4 (`google-adk-starter/`)**.
2. **Comparison / Browse Magnet — *My `$0–$20/mo` AI Coding Stack (Antigravity Dual-Pool vs. Standalone Tools)*** (`9:00–10:30`)
   - **Why It Multiplies Views:** Pricing and stack-comparison videos dominate cold browse CTR while accurately clarifying how `$19.99/mo` Google AI Pro unlocks Gemini + Claude pools inside Antigravity vs. standalone Claude Code CLI using shared `CLAUDE.md` → `AGENTS.md` files.
3. **Full-Course Supercut — *Applied AI Engineering: Complete Workflow Course (`4-File Setup` → `/plan` → `ADK` → `5-Agent Swarms`)*** (`38:00–48:00`)
   - **Why It Multiplies Views:** Long-form chaptered compilations dominate YouTube Search and Suggested sidebars for 4,000-hour watch-time velocity once Ranks #1–#4 are published.

---

## 5. High-Retention Shorts Matrix (2–3 Vertical Angles Per Flagship)

| Flagship Episode | Short #1 (Hook / Myth-Buster) | Short #2 (Framework / Live Proof) | Short #3 (Scale / Gotcha Fix) |
| :--- | :--- | :--- | :--- |
| **EP01: "Claude Secret Codes" Debunked** ([Full Scripts](./episodes/ep01_claude_secret_codes_debunked_shorts.md)) | **No Secret Codes:** Why 1-line "cheat code" prompts fail on multi-file repos (`30s`). | **The 4-File AI Setup:** `CLAUDE.md` → `Memory` → `Skills` → `Agents` explained in 32 seconds (`32s`). | **The 5-Agent Team:** `Planner → 3 Workers → Verifier` with disjoint file ownership (`33s`). |
| **EP02: `/plan` Before Code (`Lab 01`)** | **Stop Letting AI Edit First:** Watching a blind prompt break a working module vs. `/plan`. | **The 3-Line `/plan` Prompt:** Inspect → list files + risks → wait for approval. | **Exit Code `0` Proof:** Why `git diff --stat` + tests are the only real finish line. |
| **EP03: 5-Agent Swarm (`Building the Machine`)** | **Why 5 Agents Without Rules Collide:** Two AI workers editing the same file overwrite each other. | **8 Verified Labs in ~10 Minutes:** Disjoint ownership matrix + read-only `@verifier`. | **Red → Green CI Grader:** `.github/workflows/lab-gate.yml` proving starter fails and solution passes. |
| **EP04: 5-Step Google AI Pro Builder Setup** | **File Chaos vs. 4-File OKF:** Stopping AI amnesia across sessions in 30 seconds. | **Skills Symmetry:** Writing a `SKILL.md` once so your agent repeats the exact checklist. | **Never Commit `.env`:** `.env.example` + `.gitignore` + `$0` `pytest` before spending API tokens. |
| **EP05: 10% of Google AI (Everyday Setup)** | **You're Only Using 10%:** Chat box vs. `Canvas`, `Deep Research`, and `10` Scheduled Actions. | **Gemini Skills *(formerly Gems)*:** The 3-part repeatable prompt template that stops copy-paste. | **Meta Reference Notebook:** Grounding Gemini Notebook so it stops hallucinating APIs. |
| **EP06: Terminal + 55-Tool `nlm` MCP Bridge** | **55 Tools in 1 Plug:** Running `nlm --ai` via MCP inside Antigravity without blowing your Context Window. | **`/grill-me` Before `/plan`:** Having AI interview you one decision at a time first. | **Two-Pool Quota Math:** Using Gemini + Claude pools intentionally instead of burning one window. |
