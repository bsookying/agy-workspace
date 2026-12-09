---
type: Full Script
title: Ep 01 Full Script — My Killer AI Setup (5 Tools Wired Into One Portable System)
description: Word-for-word teleprompter & voiceover script (~9:45 @ ~150 WPM) with [VISUAL] and [DEMO] cues plus 3 complete Shorts scripts for Layer 1 of My Killer AI Setup.
tags: [youtube, full-script, teleprompter, killer-setup, antigravity, claude-code, notebooklm, ai-studio, okf]
timestamp: 2026-11-27T11:34:00-08:00
---

# Episode 1 Full Script — My Killer AI Setup
**Estimated Runtime:** `~9:45` (`~1,460 spoken words` @ `150 WPM`)
**Format:** Faceless / Screen-Driven Tech Walkthrough · Mid-Roll Eligible · 100% Grounded in Live Tools

---

## Beat 1 — The Hook (`0:00 – 0:45`)

**[VISUAL: Fast 3-second cuts — chaotic Desktop full of `test2_final.py`, a fresh AI chat saying "Could you explain your project?", and a red "Quota Limit Reached" warning.]**

Most people use AI like five disconnected browser tabs.

You open a new chat, spend ten minutes re-explaining what you're building, copy-paste a huge document that eats half your token limit, and the second you switch from your desktop to your laptop—half your notes are gone.

**[VISUAL: Snap cut to clean glowing 5-tool Mermaid ecosystem diagram with GitHub + OKF at the center.]**

Today, I'm going to show you my **Killer AI Setup**—five tools wired into **one portable system** that remembers everything you've built, works identically on **Windows and Mac**, lets two completely different AI coding agents hand off the same project with zero amnesia, and costs **zero dollars** to get started.

Let's break down all five tools—and more importantly, *how they actually connect*.

---

## Beat 2 — Tool 1: GitHub + Open Knowledge Format (OKF) (`0:45 – 2:35`)

**[VISUAL: Clean `projects/` root folder on screen (`ai-bootcamp`, `learn-ai-with-happy`, `mastering-caldera`) → zoom into `docs/index.md` and `docs/log.md`.]**

Tool number one isn't even an AI model. It's the **foundation** that makes every AI model ten times smarter: **GitHub** paired with a lightweight documentation standard called **Open Knowledge Format—or OKF**.

Here's the mistake almost everyone makes: they drop scripts on their Desktop and expect their AI coding tool to magically remember yesterday's session.

Every AI model has a limited **Context Window**—its short-term working memory. If your folder is messy, the AI burns your tokens hunting through forty random files, slows down, and starts guessing.

**[VISUAL: Side-by-side comparison — "Without OKF: AI scans 40 files" vs. "With OKF: AI reads 20-line `docs/index.md` → opens 1 exact file".]**

With **OKF**, every project gets a `docs/` folder with three simple pieces:
1. Concept files that start with a tiny YAML header—like a library card telling the AI what the file is.
2. An **`index.md`** map—a twenty-line table of contents. Instead of reading your entire repo, the AI scans `index.md` in two seconds and opens *only* the one file it needs.
3. And a **`log.md`**—a reverse-chronological build journal of what you built, what broke, and what's next.

**[VISUAL: Diagram showing Global Rules (`~/.gemini/GEMINI.md`) + Project Rules (`AGENTS.md` / `CLAUDE.md`) flowing into the AI Agent.]**

On top of that, I separate my **Global Rules**—my personal habits that travel with me across every project, like *"explain things plainly"* and *"never commit secrets"*—from my **Project-Level Rules**, which live inside each repo as `AGENTS.md` and `CLAUDE.md`.

**[VISUAL: Split animation — Windows PC `git push` → GitHub cloud → MacBook `git pull`.]**

And here's the real superpower: **portability**. Because my code, my AI rules, and my OKF memory all live in GitHub, I can work on a Windows PC this morning, walk over to a MacBook tonight, run `git pull`, and pick up the *exact* minute I left off in under thirty seconds.

---

## Beat 3 — Tool 2: Antigravity + MCP ("USB-C for AI") (`2:35 – 4:15`)

**[VISUAL: Antigravity IDE open on a real repository, showing `/plan` and file tree.]**

Tool number two is **Antigravity**—my primary visual workspace and multi-agent orchestrator.

When I'm starting a big feature, I don't just tell an AI to start editing files. I use Antigravity to plan the architecture first, run parallel research agents, and verify everything step by step.

**[VISUAL: Animated "USB-C" hub diagram: Antigravity in the center plugging into `supabase`, `chrome-devtools`, `dart-flutter`, `stitch`, and `github`.]**

What turns Antigravity from a chatbot into a real engineering cockpit is **MCP—the Model Context Protocol**.

If you've never heard of MCP, here's the easiest analogy: **MCP is USB-C for AI agents.**

Before USB-C, every gadget needed a different custom cable. Before MCP, you had to copy-paste database schemas, browser errors, and build logs into your AI chat by hand.

With MCP servers plugged straight into Antigravity, my agent can inspect a live Postgres database, check browser console errors in Chrome DevTools, run a Flutter analyzer, or stage social posts directly—using standardized, permission-gated tools.

---

## Beat 4 — Tool 3: Claude Code & The Live "Two-Tool Handoff" (`4:15 – 5:45`)

**[VISUAL: LIVE DEMO — Antigravity appends a dated summary to `docs/log.md` → switch to terminal → run `claude` → Claude Code auto-reads `CLAUDE.md` and immediately reports where Antigravity left off.]**

Tool number three is **Claude Code**—Anthropic's terminal-native coding agent.

Now you might be wondering: *Why use both Antigravity AND Claude Code?*

Two huge reasons.

First, **never lock yourself into one AI tool**. Antigravity is incredible for visual workspace orchestration and multimodal tasks. Claude Code is razor-fast right inside the terminal for focused coding loops.

Second, **quota balancing**. Running two tools gives you two independent quota pools—so if one gets warm during a marathon build session, you don't stop shipping.

**[VISUAL: Zoom in on `CLAUDE.md` pointing directly to `AGENTS.md`, `docs/index.md`, and `docs/log.md`.]**

And watch how cleanly they connect: inside every repo, I put a ten-line **`CLAUDE.md`** file that points straight to **`AGENTS.md`** and **`docs/log.md`**.

When I finish a step in Antigravity, I update `docs/log.md`. Then I open my terminal, type `claude`, and say: *"Read `docs/log.md` and tell me where we left off."*

Claude Code picks up the exact same project, rules, and context with **zero amnesia**. That's what clean folders and OKF unlock.

---

## Beat 5 — Tool 4: Google NotebookLM (The Free Grounded Research Brain) (`5:45 – 7:30`)

**[VISUAL: LIVE DEMO in Google NotebookLM (`notebook.google.com`) — pasting `README.md` via Copied Text → clicking **Mind Map** → zooming into a branch to chat → hovering over **Audio Overview**.]**

Tool number four is one of the most underrated tools in AI right now: **Google NotebookLM**.

For *human* learning, NotebookLM is a cheat code. Drop in a GitHub README, a 100-page PDF, or official documentation, and click **Mind Map**. In ten seconds you see the entire subject as one visual map—and you can click any branch to zoom in and chat strictly about that topic. Or hit **Audio Overview** and turn your study notes into a ten-minute podcast you can listen to while driving or walking.

**[VISUAL: Cut to terminal running `ask_question.py` via the `notebooklm` skill — Antigravity querying the `Faceless YouTube Production Workflows` notebook and getting a cited answer back.]**

**Here is the hidden hack most people don't know:** I wired NotebookLM **directly into Antigravity** using the `notebooklm` skill.

Instead of stuffing ten giant PDFs into Antigravity and burning hundreds of thousands of tokens, I store all my heavy research inside NotebookLM **for free**.

When Antigravity needs a fact—say, YouTube's retention rules or official security docs—it queries my NotebookLM library headlessly and pulls back **only a crisp, 200-word source-grounded answer**.

Massive token savings. Near-zero hallucinations.

---

## Beat 6 — Tool 5: Gemini Web App + Google AI Studio (`7:30 – 9:05`)

**[VISUAL: Split screen — Left: Gemini Web recurring scheduled tasks (`AI Job Scout`, `Morning Learning Recap`); Right: Google AI Studio (`aistudio.google.com/apikey`) + terminal running `python aistudio_cli.py test` → `Model: gemini-3.8-flash | Response: GOOGLE AI STUDIO CONNECTED`.]**

Tool number five is the **Gemini Web App** paired with **Google AI Studio**.

In the **Gemini Web App**, I build **daily AI habits** using recurring scheduled tasks—like a twice-weekly AI Job Scout or a 2-minute morning recap that quizzes me on what I learned yesterday so it actually sticks.

And in **Google AI Studio**, you get something huge if you're just starting to build agents: **a free `GEMINI_API_KEY` in two clicks—no credit card required.**

You paste that key into a local `.env` file (never pushed to GitHub!), and suddenly you can:
* Run real Python AI agents and automated **25-case Eval suites** locally on `gemini-3.8-flash` for **$0**.
* Prototype structured JSON outputs visually and hit **Get Code** to export clean Python.
* Use **Stream Realtime** to share your screen live with Gemini when you're stuck on an error.
* And offload high-volume batch tasks to the API so your Antigravity quota stays reserved for deep engineering.

---

## Beat 7 — Recap, Free Template & Bridge to Part 2 (`9:05 – 9:45`)

**[VISUAL: Full Layer 1 diagram lit up → quick teaser flash of Part 2 (OBS WebSocket + Podman `120 MB` lab + YouTube CLI upload).]**

So that's **Layer 1** of my Killer AI Setup:
1. **GitHub + OKF** for portable memory.
2. **Antigravity + MCP** as the visual orchestrator.
3. **Claude Code** for fast terminal handoffs.
4. **Google NotebookLM** as a free, grounded research brain.
5. **Gemini Web + Google AI Studio** for daily habits and a zero-dollar API.

If you want to try this exact workflow yourself, I've linked our starter repos in the description below.

And in **Part 2**, I'm going to show you **Layer 2**—how I bolted **Podman**, **OBS WebSocket**, **AI Studio Video QA**, and the **YouTube Data API** onto this exact setup to run a 1-person automated YouTube studio. Hit subscribe so you don't miss it—grab a drink, and I'll see you in the next one.

---

## 3 Complete YouTube Shorts Scripts (`25 – 35s` Each)

### Short 1 — The Two-Tool Handoff (`~30s`)
> **[VISUAL: Split screen of Antigravity + Terminal running `claude`.]**
> Most people think switching AI coding tools means starting over from scratch. Watch this. I just finished a build step in Antigravity and logged three bullets in `docs/log.md`. Now I open my terminal, launch **Claude Code**, and point it at the exact same folder. Because `CLAUDE.md` reads our Open Knowledge Format log, Claude Code picks up the exact same project, rules, and next step in **three seconds—zero amnesia**. Two agents, one shared brain. Full setup link in bio.

### Short 2 — The NotebookLM Token Hack (`~30s`)
> **[VISUAL: Terminal running `ask_question.py` against NotebookLM.]**
> Stop burning your AI coding quota on giant PDFs. Instead of stuffing 200-page docs into your coding agent, upload them into **Google NotebookLM** for free. Then wire the NotebookLM skill into **Antigravity**. Now whenever my coding agent needs a fact, it queries NotebookLM headlessly and pulls back *only* a 200-word cited answer. Zero hallucinations, massive token savings. Watch the full Killer AI Setup video linked below.

### Short 3 — 3-Command Windows-to-Mac Portability (`~28s`)
> **[VISUAL: Windows PC → GitHub → MacBook `git pull`.]**
> Want your AI setup to follow you from a Windows PC to a MacBook in 30 seconds? Stop leaving scripts on your Desktop. Put your code, your AI rules (`AGENTS.md` and `CLAUDE.md`), and a simple `docs/log.md` journal into GitHub. Switch computers, run `git pull`, open Antigravity or Claude Code—and your AI picks up the exact minute you left off. Full 5-tool breakdown on the channel.
