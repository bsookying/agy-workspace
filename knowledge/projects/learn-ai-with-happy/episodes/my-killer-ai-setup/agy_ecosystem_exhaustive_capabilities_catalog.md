---
okf_version: "0.2"
type: Research Catalog
title: "My Killer AI Setup — Exhaustive AGY + Multi-Tool Capabilities & Hands-On Lab Encyclopedia"
description: "Exhaustive, zero-skimp reference of everything Antigravity CLI (agy) can connect to, verify, automate, and build across GitHub, MCP, Claude Code, Gemini Notebook (formerly NotebookLM), Google AI Studio / Gemini / ADK, and Free Obsidian — plus hands-on viewer labs and Episode vs. Homework triage."
tags:
  - killer-setup
  - antigravity
  - github
  - claude-code
  - gemini-notebook
  - notebooklm
  - ai-studio
  - obsidian
  - mcp
  - labs
status: active
timestamp: 2026-12-08T19:42:00-08:00
---

# My Killer AI Setup — Exhaustive AGY + Multi-Tool Capabilities & Lab Encyclopedia

> **Purpose:** Complete, unedited inventory of **everything Antigravity CLI (`agy`) can do** with every tool in the *My Killer AI Setup* ecosystem — including exact **connect + verify** steps, exhaustive capability lists, and concrete **hands-on labs**. Use the triage tags to decide what goes **on camera in Episode 1**, what becomes **Viewer Homework**, and what spins off into **Dedicated Deep-Dive Episodes**.
>
> **Triage Legend:** 🎬 `Episode 1 Core` · 🧪 `Viewer Homework` · 📦 `Dedicated Deep Dive`

---

## Tool 1: GitHub (`gh` CLI + Git + OKF v0.2 + `sync_agy.py`)
**Role in Stack:** Portable backbone, single source of truth, versioned AI memory, and cross-OS (`Windows ↔ macOS`) sync engine.

### Connect & Verify
- **Connect:** `gh auth login` (HTTPS + browser OAuth) → `gh auth setup-git` → clone `bsookying/agy-workspace` + project repos.
- **Verify (5s):** `gh auth status` + `git status -sb` + `python3 ~/knowledge/scripts/sync_agy.py status`.

### Exhaustive Capabilities (What AGY Can Do)
1. **Repository & Branch Lifecycle**
   - Initialize repos (`gh repo create`), clone, branch, rebase, cherry-pick, stash, tag releases (`v1.0.25+143`), and enforce branch protection (never push directly to `main`).
   - Run **isolated `git worktree`** checkouts so multiple subagents or `/swarm` workers edit different branches simultaneously with zero file collisions.
   - Multi-account GitHub switching (`gh auth token --user <handle>` + per-repo `credential.helper`) for separating personal, public creator (`Learn AI with Happy`), and company org repos.
2. **Pull Requests & Automated Code Review**
   - Draft multi-line conventional commits (`feat/fix/refactor/docs(scope): ...`) with **Why + Bullet Changes**.
   - Open PRs (`gh pr create`), inspect diffs (`gh pr diff`), post line-level review comments, check mergeability, and merge (`gh pr merge --squash`).
   - Cross-check diffs against OKF `knowledge/` docs to catch undocumented architecture drift.
3. **Issues, Projects & Release Management**
   - Triage, label, close, and cross-link GitHub Issues (`gh issue list/create/comment`).
   - Create GitHub Releases with auto-generated changelogs and attached build artifacts (`gh release create`).
   - Query & update GitHub Projects v2 boards (`gh project`).
4. **CI/CD & GitHub Actions Diagnostics**
   - Inspect live workflow runs (`gh run list`), pull failing step logs (`gh run view --log-failed`), diagnose root causes, push fixes, and re-run failed jobs (`gh run rerun --failed`).
   - Inspect Dependabot / secret-scanning alerts and audit `.gitignore` hygiene before pushing.
5. **Cross-Machine Portable AI Brain (`agy-workspace` + `sync_agy.py`)**
   - Synchronize `GEMINI.md`, custom `skills/`, custom `plugins/`, sanitized `mcp_config.template.json` (with `{{HOME}}` placeholders & zero leaked secrets), and `~/knowledge/` across Windows, macOS, and Linux/WSL in 1 command.
   - Auto-recreate OS-native symlinks (`ln -s` on macOS/Linux) and directory junctions (`mklink /J` on Windows, zero Admin required).

### Hands-On Labs
- 🎬 **Lab 1A (3-Command Machine Switch):** Push an OKF update + skill from Machine A → `sync_agy.py pull` on Machine B → verify exact state & zero leaked secrets.
- 🧪 **Lab 1B (CI Failure Auto-Triage):** Trigger a failing GitHub Action, have AGY pull `gh run view --log-failed`, patch the bug, and open a PR.

---

## Tool 2: Antigravity CLI (`agy`) Core + MCP Hub ("USB-C for AI")
**Role in Stack:** Primary orchestrator, multi-agent engine, custom skills host, and live MCP bridge.

### Connect & Verify
- **Connect:** Install `agy` CLI → configure `~/.gemini/config/GEMINI.md`, `skills/`, `mcp_config.json`, and gitignored `.mcp_secrets.json` (`chmod 600`).
- **Verify (5s):** `agy --version` + inspect connected MCP servers & live tool calls (`dart-flutter`, `supabase`, `obsidian`, `chrome-devtools`, `playwright`, `revenuecat`, `stitch`).

### Exhaustive Capabilities (What AGY Can Do)
1. **Custom Skills (`~/.gemini/config/skills/<name>/SKILL.md`)**
   - Package repeatable workflows, guardrails, helper Python scripts, and reference docs into reusable skills (`okf`, `okf-init`, `wrapup`, `flutter`, `marketing-copy`, `youtube-studio-production`, `fb-community-page`, `wp-site`).
   - Progressive disclosure: AGY loads only the skill instructions relevant to the current task — saving context tokens.
2. **Hierarchical Rules (`GEMINI.md` + `AGENTS.md`)**
   - Global behavioral rules (OKF verification first, OPSEC gates, human-in-the-loop publishing gates, smart model routing) + project-specific `AGENTS.md` overrides.
3. **Slash-Command Workflows**
   - `/plan` (step-by-step architecture before code), `/grill-me` (interactive design interview), `/compact` (smart context compression after OKF checkpointing), `/update` & `/wrapup` (automated OKF sync + credit logging), `/schedule` (recurring crons & one-shot timers), `/teamwork` & `/swarm` (multi-agent teams).
4. **Subagents & Smart Model Routing (`invoke_subagent`)**
   - Delegate read-only multi-file codebase/log research to lightweight `research` subagents (`flash_lite` / `Gemini 4 Hydrogen` at `0.08x` credit weight or `flash` / `Gemini 4 Carbon` at `0.25x`) while keeping edits in the main thread.
   - Delegate visual/storyboard work to `image-generator` or multimodal `pro` (`Gemini 4 Argon`).
5. **Programmatic Parallel Orchestration (`run_workflow`)**
   - Write Python workflow scripts that fan out across 10–30 independent files/modules/review angles in parallel, aggregate findings, and feed staged pipelines.
6. **Live MCP Ecosystem ("USB-C for AI")**
   - **`supabase` MCP:** Inspect live PostgreSQL tables, RLS policies, SQL migrations, Edge Functions, and run read-only verification queries directly.
   - **`dart-flutter` MCP:** Live Dart Analyzer, `dart fix`, `dart format`, `pub.dev` lookup, hot reload, widget inspector, and runtime error capture.
   - **`chrome-devtools` & `playwright` MCP:** Live DOM/CSS inspection, console/network logs, Lighthouse audits, cross-browser E2E automation, accessibility snapshots, and automated screenshot/video capture.
   - **`obsidian` Native HTTP MCP (`v5.6.0`):** Direct vault search, backlinks, tags, heading patches, and popping notes open live inside Obsidian.
   - **`revenuecat` MCP + Plugins:** Entitlements, offerings, paywalls, experiments, charts, and billing diagnostics.
   - **`stitch` MCP:** UI/UX screen generation & design systems.
   - **Custom Local MCP Servers:** Build your own Python/Node MCPs (e.g., `mcp-fb-page` for Meta Graph API, `wp-site-manager` for WordPress/Elementor, `mcp-adb` for Android emulator control).

### Hands-On Labs
- 🎬 **Lab 2A (Live MCP "No More Copy-Paste"):** Connect AGY to a live MCP (`obsidian` or `chrome-devtools` or `supabase`) and execute a live inspection + mutation without copying a single log.
- 🧪 **Lab 2B (Build Your First Custom Skill):** Create a 30-line `SKILL.md` in `~/.gemini/config/skills/` and watch AGY automatically activate and enforce it.
- 📦 **Lab 2C (`run_workflow` Parallel Audit):** Fan out 10 parallel read-only agents to audit a repo for security/docs issues in 60 seconds.

---

## Tool 3: Claude Code (`claude` CLI) — Dual-Agent Handoff & Headless Engine
**Role in Stack:** Second independent coding agent, separate quota pool, adversarial code reviewer, and headless Unix-pipe automation engine.

### Connect & Verify
- **Connect:** Install Claude Code CLI → authenticate → create a 5-line `CLAUDE.md` in each repo pointing to the exact same `AGENTS.md`, `knowledge/index.md`, and `knowledge/log.md`.
- **Verify (5s):** `claude --version` + `claude -p "Read knowledge/log.md and summarize the last session in 2 sentences."`.

### Exhaustive Capabilities (What AGY + Claude Code Can Do Together)
1. **Zero-Amnesia Two-Tool Handoff**
   - Work in **Antigravity** → checkpoint to `knowledge/log.md` → open **`claude`** in the same repo → Claude Code reads `CLAUDE.md` → `knowledge/log.md` and picks up at the exact line you stopped.
   - **Dual-Pool Quota Balancing:** When Gemini's 5-hour burst window nears 70%, seamlessly shift pure-code refactoring/test runs to Claude Code (independent quota pool) with zero context loss.
2. **Adversarial Cross-Review ("Builder vs. Auditor")**
   - Have **AGY** implement a feature on a branch, then run **Claude Code** headlessly to red-team/security-audit AGY's diff (or vice versa) — catching blind spots a single model misses.
3. **Headless Scripting & Unix Pipes (`claude -p`)**
   - Non-interactive single-shot execution: `claude -p "<prompt>"`.
   - Structured machine-readable output: `--output-format json` (pipe into `jq` or Python).
   - Unattended automation: `--allowedTools "Bash,Read,Grep"` + `--permission-mode dontAsk`.
   - **GitHub PR Pipe:** `gh pr diff 42 | claude -p "Audit this diff for SQL injection, RLS bypasses, and leaked secrets" --output-format json`.
   - **Log Triage Pipe:** `tail -n 200 app.log | claude -p "Cluster errors by root cause and suggest fixes"`.
4. **Shared MCP Access**
   - Point Claude Code at the **same** Obsidian (`127.0.0.1:27123/mcp`) and GitHub tools so both agents share the exact same live vault and repo context.
5. **Parallel Git Worktree Sessions**
   - Run AGY on `worktree-a` (e.g., frontend UI) and Claude Code on `worktree-b` (e.g., backend SQL/tests) simultaneously on the same repo.

### Hands-On Labs
- 🎬 **Lab 3A (Live 10-Second Two-Tool Handoff):** Make a change in AGY → update `knowledge/log.md` → launch `claude -p` in the same terminal and watch Claude Code instantly summarize and verify AGY's work.
- 🧪 **Lab 3B (Headless PR Security Gate):** Run `gh pr diff | claude -p "..." --output-format json` on a real PR to generate an automated JSON security report.

---

## Tool 4: Gemini Notebook *(formerly NotebookLM)* — Grounded Research Brain & Multimodal Studio
**Role in Stack:** `$0` grounded RAG engine (zero hallucinations, inline citations), token-saving offloading layer for massive PDFs/docs, and one-click Audio/Video/Mind Map content studio.

### Connect & Verify
- **Connect:**
  - **Web UI:** `notebook.google` / `notebooklm.google.com` (free with Google account).
  - **AGY CLI / MCP / Headless Automation:** Install community `notebooklm-mcp-cli` (`nlm`) / `notebooklm-mcp` or Playwright-backed `notebooklm` skill (`ask_question.py`) authenticated via browser session.
- **Verify (5s):** `nlm notebook list` (or query a test notebook via MCP/skill and confirm a grounded, cited answer returns in terminal).

### Exhaustive Capabilities (What AGY + Gemini Notebook Can Do)
1. **Multi-Format Source Ingestion (Up to 50–300 Sources / Millions of Words Free)**
   - Ingest PDFs (200-page textbooks, compliance frameworks, RFCs), Google Docs/Slides, public URLs, YouTube video transcripts, raw audio files, and **Copied Text / Markdown** (e.g., entire repo `README.md`, `knowledge/` bundles, or concatenated codebases).
   - **Web / Deep Research Source Discovery:** Ask Gemini Notebook to discover and import vetted web sources directly into a notebook.
2. **Studio Multimodal Content Generation (The Big Showstoppers!)**
   - **Audio Overviews (2-Host Deep-Dive Podcasts):** Generate realistic conversational podcasts summarizing your sources — with **custom focus instructions** (*"Focus on practical developer pitfalls and skip marketing fluff"*), **adjustable length**, **multi-language support**, and **Interactive Mode** (interrupt the hosts live and ask follow-up questions!).
   - **Video Overviews (Visual + Audio Explainers):** Generate narrated explainer videos pulling key diagrams, quotes, and data points from your sources in customizable visual styles (**whiteboard, explainer, watercolor**, etc.) — downloadable for study or B-roll reference!
   - **Interactive Mind Maps:** Auto-generate clickable hierarchical concept trees of every topic in your sources; click any branch to drill down into cited explanations.
   - **Study & Executive Artifacts:** One-click **Study Guides**, **Briefing Docs**, **FAQs**, **Timelines**, **Flashcards**, **Interactive Quizzes**, **Slide Decks**, **Infographics**, and **Structured Data Tables**.
3. **The "Hidden Token Hack" (Offloading Giant Docs From AGY's Context Window)**
   - **Problem:** Stuffing a 180-page SDK manual or 10 research PDFs into AGY burns massive tokens and triggers context compaction.
   - **Solution:** Upload the giant PDFs into **Gemini Notebook for `$0`** → AGY queries Gemini Notebook via CLI/MCP (`nlm query` / `ask_question.py`) → pulls back a **crisp, 200-word strictly grounded answer with exact citations** → saves 90%+ coding tokens and virtually eliminates hallucinations!
4. **Automated CLI / MCP Pipelines (`nlm` / `notebooklm-mcp`)**
   - Programmatically create notebooks (`nlm notebook create "Project X Docs"`).
   - Push fresh Markdown/URLs directly from a Git repo (`nlm source add`).
   - Trigger headless Audio Overview or Study Guide generation (`nlm audio create`) and download `.mp3`/`.wav` exports straight to disk.
   - Query private notebooks from inside AGY CLI or Claude Code mid-coding session.

### Hands-On Labs
- 🎬 **Lab 4A (Repo → Grounded Brain + Audio & Video Overview):** Feed a real project's `README.md` + `knowledge/` docs into Gemini Notebook → generate a **Mind Map**, an **Audio Overview** (steered for developers), AND a **Video Overview** → then query the notebook headlessly from AGY CLI to prove the zero-hallucination token hack!
- 🧪 **Lab 4B (200-Page PDF Exam / SDK Prep):** Drop a massive technical PDF (e.g., OWASP / GCP / Kubernetes spec) into Gemini Notebook → generate Flashcards + Quiz + Commute Podcast → query specific edge cases from AGY CLI while coding.

---

## Tool 5: Google AI Studio + Gemini API (`google-genai`) + Gemini Web App + Google ADK (`google-adk`)
**Role in Stack:** `$0` developer API sandbox, native multimodal video/audio QA inspector, media generation, recurring personal AI habits, and production agent framework.

### Connect & Verify
- **Connect:**
  - Create free API key at `https://aistudio.google.com/apikey` (no credit card required for starter tier).
  - Save as `GEMINI_API_KEY=...` in gitignored `~/.gemini/aistudio.env` (`chmod 600`).
  - Install `google-genai` (and optionally `google-adk`).
- **Verify (5s):** `python3 ~/knowledge/scripts/aistudio_cli.py test` → prints `GOOGLE AI STUDIO CONNECTED`.

### Exhaustive Capabilities (What AGY + Google AI Studio / Gemini Can Do)
1. **Multimodal Video, Audio & Document QA (`aistudio_cli.py`)**
   - Upload finished `.mp4` YouTube videos, screen recordings, or `.wav` podcasts via the Gemini Files API (`client.files.upload`) and have Gemini **watch and listen to the entire video natively** — catching audio/visual desyncs, typos on slides, dead air, pacing drops, and pronunciation glitches *before* you publish!
   - Parse dense multi-page PDFs, charts, invoices, and screenshots in a single pass with zero separate OCR/Whisper pipeline.
2. **Native Media Generation (Images & Video)**
   - **Image Generation (`Nano Banana` / Imagen):** Generate thumbnails, UI concept mockups, icons, and multi-turn sequential image edits (including RGBA transparent assets).
   - **Video Generation (`Gemini Omni Flash` / Veo 3):** Generate short high-fidelity B-roll or hook clips with native audio from text or keyframe images (plus Google Flow for AI Ultra subscribers).
3. **Structured Outputs, Function Calling & Code Execution**
   - Force strict **JSON Schema / Pydantic** outputs so Python automation scripts never break on prose formatting.
   - Enable server-side **Python Code Execution** inside Gemini to run math, CSV analysis, and chart plotting automatically.
   - Define custom **Tool / Function Calling** schemas tested visually in AI Studio and exported as copy-paste Python/TypeScript code.
4. **Grounding (Google Search + URL Context)**
   - Turn on live **Google Search Grounding** so local scripts and agents cite real-time 2026 facts/URLs instead of stale training data.
   - Pass specific URLs via **URL Context** for targeted page analysis.
5. **1M+ Token Context Caching & Batch API**
   - **Context Caching:** Pin a huge codebase, book, or hour-long video in Google's cache to cut repeat query latency and token cost dramatically.
   - **Batch API:** Run overnight bulk evaluations, transcript tagging, or dataset labeling at 50% cost.
6. **Stream Realtime / Live API**
   - Real-time low-latency **screen-share + voice tutor** directly in Google AI Studio (share your terminal/IDE screen and talk through a bug live!).
7. **Gemini Web App — Recurring Scheduled Prompts & Gemini Skills *(formerly Gems)***
   - Set up **Scheduled Actions** (e.g., *Daily AI Engineering Job Scout*, *Morning Recall Quiz* from yesterday's notes, *Weekly Competitor Digest*).
   - Build custom **Gemini Skills *(formerly Gems)*** for specialized personas (e.g., Technical Editor, Interview Coach, SQL Reviewer).
8. **Google ADK (`google-adk`) — Building Your Own Production Agents**
   - Scaffold multi-agent Python systems (`LlmAgent`, `SequentialAgent`, `ParallelAgent`, `LoopAgent`) with built-in MCP toolsets, local Dev UI (`adk web`), evaluation harnesses, and 1-command deployment to Cloud Run.

### Hands-On Labs
- 🎬 **Lab 5A (Automated AI Video QA Critic):** Run `aistudio_cli.py` against a real `.mp4` clip (like a Gemini Notebook Video Overview or screen recording) to get a timestamped multimodal critique of pacing, visuals, and audio!
- 🧪 **Lab 5B (Zero-Code Daily Habit):** Create a recurring scheduled prompt in Gemini Web App (*Morning 3-Question Recall Quiz* or *Weekly Tech Radar*).
- 📦 **Lab 5C (First Local `google-adk` Agent):** Scaffold a 30-line `google-adk` agent wired to live Google Search + your local OKF docs and test it in `adk web`.

---

## Tool 6: Free Obsidian (`1.15+`) — Visual Second Brain & Native MCP Cockpit
**Role in Stack:** `$0` human visual HUD sitting directly on top of your `.md` OKF files — Graph View, Bases, Canvas, Excalidraw, Dataview, Tasks, and built-in native MCP.

### Connect & Verify
- **Connect:**
  - Install Free Obsidian → open `~/knowledge` → symlink/junction project repos into `~/knowledge/projects/*`.
  - Install **`Local REST API with MCP` (`v5.6.0`)** → enable HTTP `http://127.0.0.1:27123/mcp` → add `"obsidian"` to `mcp_config.json` with Bearer token in `.mcp_secrets.json`.
- **Verify (5s):** `curl -s http://127.0.0.1:27123/vault/ -H "Authorization: Bearer ..."` + `POST /open/Dashboard.md` pops the note open live in Obsidian.

### Exhaustive Capabilities (What AGY + Obsidian Can Do)
1. **Direct Filesystem + Native Streamable HTTP MCP (`v5.6.0`)**
   - Direct `.md` read/write (works even when Obsidian is closed — ~90% of bulk OKF work).
   - Native MCP over `127.0.0.1:27123/mcp` (zero Node/Python middleware!): live search, `#tag` & backlink traversal, heading-level patches, active-note inspection, and opening any note/diagram right in front of the user.
2. **Obsidian 1.15 `Bases` (`.base` Core Plugin — Zero Extra Plugins)**
   - Native Notion-style **Table, Cards, and Kanban** views over YAML frontmatter with inline cell editing — plain-text `.base` format means **AGY generates project trackers directly**.
3. **Excalidraw (`.excalidraw.md`) — AI-Generated Editable Diagrams**
   - Because `.excalidraw.md` is JSON inside Markdown, AGY (or `generate_excalidraw_deck.py`) generates multi-box, color-coded architecture diagrams straight onto your canvas — and you drag/refine them by hand.
4. **Canvas (`.canvas`) & Dark-Mode CSS Dashboards**
   - AGY generates visual `.canvas` walls pinning diagrams, specs, and repo indexes side-by-side.
   - Lightweight `.obsidian/snippets/dashboard.css` + **Dataview/DataviewJS** + **Tasks** turns `Dashboard.md` into a dark-mode KPI Command Center rolling up every `- [ ]` task across all linked repos.
5. **Capture, Templates & Power Plugins**
   - **Obsidian Web Clipper** (browser → clean `.md` in `inbox/` → AGY summarizes/tags/links).
   - **Templater** (dynamic OKF concept cards, ADRs, Lab Cards), **QuickAdd**, **Omnisearch**, **PDF++**, **Smart Connections**, **Homepage**.
6. **Portability Tiers**
   - **`$0` Free Git Sync (`sync_agy.py`)**: Mac ↔ Windows with strict OPSEC (excludes `plugins/` & `workspace.json`).
   - **Optional Paid Upgrades:** **Obsidian Sync (`$4/mo`)** for instant E2E-encrypted iPhone/iPad/Android capture; **Obsidian Publish (`$8/mo`)** for public docs.

### Hands-On Labs
- 🎬 **Lab 6A (1-Click Unified Vault + Native MCP Pop-Open):** Wire `~/knowledge` + `Local REST API with MCP` → have AGY update an OKF note with a `- [ ]` task and pop it open live in Obsidian.
- 📦 **Lab 6B (Visual Powerhouse — Dedicated Mini-Series):** Build Dark-Mode `Dashboard.md`, `.base` Kanban tracker, `Command_Center.canvas`, and AGY-generated Excalidraw architecture diagrams.

---

## Tool 7: Cross-Tool Mega-Labs (End-to-End Capstone Combos for Episode 1 & Homework)

| Lab | Tools Chained | What the Viewer Actually Builds / Produces | Suggested Placement |
| :--- | :--- | :--- | :---: |
| **Capstone 1: "Repo → Grounded Research Brain → Audio & Video Overview"** | `GitHub/OKF` → `AGY` → `Gemini Notebook` | Export a project's OKF docs → ingest into **Gemini Notebook** → generate an **Audio Overview podcast**, **Video Overview explainer**, and **Mind Map** → query it headlessly from **AGY CLI** with citations! | 🎬 **Episode 1 Hero Lab!** |
| **Capstone 2: "The 10-Second Zero-Amnesia Two-Tool Handoff"** | `AGY` → `OKF (log.md)` → `Claude Code` → `GitHub` | Build/checkpoint a change in **AGY** → run **`claude -p`** in the same repo → Claude Code reads `CLAUDE.md` + `log.md`, verifies AGY's diff, and prints a JSON audit! | 🎬 **Episode 1 Core Demo** |
| **Capstone 3: "Live Obsidian Second Brain + Native MCP"** | `AGY` → `Obsidian MCP` → `Tasks` → `Excalidraw` | AGY reads a repo, logs a `- [ ]` task + OKF summary into `~/knowledge`, pops it open live in Obsidian, and drops an editable Excalidraw map. | 🎬 **Ep 1 Teaser** → 📦 **Obsidian Mini-Series** |
| **Capstone 4: "AI Studio Multimodal Video Critic"** | `Gemini Notebook Video` → `Google AI Studio (aistudio_cli.py)` → `AGY` | Feed the Video Overview (or any `.mp4`) into **Google AI Studio API** to get a timestamped multimodal critique of pacing, visuals, and clarity. | 🧪 **Episode 1 Homework** *(or Ep 2 Studio)* |
| **Capstone 5: "Automated PR Security Auditor"** | `GitHub (gh)` → `Claude Code (-p)` → `Obsidian` | Pipe `gh pr diff` into headless Claude Code (`--output-format json`) and log any flagged security findings straight into an Obsidian OKF review note. | 🧪 **Viewer Homework** |
| **Capstone 6: "Web Clipper → Inbox → Daily Briefing"** | `Web Clipper` → `Obsidian inbox/` → `AGY` → `Gemini Web` | Clip 3 technical articles into `inbox/` → AGY turns them into OKF concept cards + `- [ ]` tasks → Gemini Web runs a scheduled morning recall quiz. | 🧪 **Viewer Homework** |
