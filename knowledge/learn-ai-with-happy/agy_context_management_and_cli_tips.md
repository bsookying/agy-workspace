---
okf_version: "0.2"
type: Episode Seed
title: "Antigravity CLI Context Management, Power Habits & Low-Vision Themes"
description: "Upcoming @learnAIwithHappy episode & Shorts seed covering context window management (/context, /compact, /btw, /new, rewind, subagents, OKF lossless resets) plus a bonus CLI themes & accessibility tip."
tags: [learn-ai-with-happy, antigravity-cli, agy, context-management, themes, accessibility, youtube-ideas]
status: idea-logged
created: 2026-12-19T12:38:00-08:00
---

# Stop Letting Your AI Lose Its Mind: Context Management in Antigravity CLI (`agy`)

**Target Audience:** Antigravity CLI (`agy`) users moving past day-one basics who hit slowdowns, fuzzy answers ("context rot"), or fast quota burn in long sessions.  
**Core Framing:** Treat your **context window like RAM, not a hard drive**. Everything active in a session—rules, tool definitions, file reads, terminal logs, and chat history—shares that space.

---

## Episode Beats (Main Video ~6–8 min)

### 1. The Hook — Why Long AI Chats Get Fuzzy & Expensive
* Show a cluttered session full of file dumps and command logs vs. a lean session.
* Introduce the mental model: **Context = RAM**. When RAM fills up with old noise, responses slow down, get less accurate ("context rot"), and burn more quota per turn.

### 2. Inspect Your RAM Live (`/context`)
* Demo **`/context`** to show the real-time breakdown by category (system instructions, files, conversation history, checkpoints).
* Takeaway: Don't guess why a session feels sluggish—check `/context` first.

### 3. Trim Without Losing Your Place (`/compact`)
* **`/compact`** — Summarizes the session into a tight checkpoint and drops bulky older tool outputs while keeping key decisions intact.
* **`/compact <next task>`** — Compacts first, then immediately starts the next task on a clean window.
* Explain **auto-compaction** (safety net near the limit) vs. **proactive compaction** (running `/compact` right after finishing a milestone or exploration phase).

### 4. Ask Side Questions Without Polluting the Thread (`/btw`)
* **`/btw <question>`** — Ask a quick tangent (like checking a CLI flag or theme setting) without injecting those tokens into your main conversation history.

### 5. Clean Breaks & Rewinding Dead Ends (`/new`, `/clear`, `Esc` `Esc`)
* **`/new`** *(alias: **`/clear`**)* — Reset completely when switching to an unrelated repo or task so old logs don't drag along.
* **Rewind (`Esc` twice on an empty prompt)** — Step backward in the session if you went down a rabbit hole instead of letting failed attempts clutter the context.

### 6. Offload Heavy Searches to Subagents (`research`)
* Subagents run in **their own isolated context window**—they can search and read dozens of files and return only a concise summary to your main chat.
* Mention Antigravity's built-in automatic context savings: **lazy-loaded MCP tool schemas** and **on-demand Skills** (`SKILL.md` loads only when relevant), whereas **Rules (`GEMINI.md`)** load every turn (so keep rules tight).

### 7. The Secret Weapon — Lossless Resets With Markdown Memory (`log.md`)
* Pair `/compact` or `/new` with a quick Markdown session log (OKF `log.md` / `/update`).
* Write down what's done and what's next *before* resetting—now every fresh session reads `log.md` and picks up with zero amnesia and a 100% clean context window.

---

## Bonus Tip / Standalone Short: Readable CLI Themes for Tired or Low-Vision Eyes (`/theme`)

* **Interactive Picker:** Run **`/theme`** to preview palettes live, or **`/theme <name>`** to switch immediately (`~/.gemini/antigravity-cli/settings.json` persists it).
* **Best Built-In Accessibility Picks:**
  * **`colorblind-friendly dark`** — High-contrast blues, yellows, and crisp text without muddy grays or dim reds/greens (great even if you aren't colorblind).
  * **`colorblind-friendly light`** *(or **`light`**)* — Often sharper if white-on-black text causes glare or a "halo" blur (common with astigmatism or bright rooms).
  * **`adaptive`** — Auto-switches between your chosen `lightColorScheme` and `darkColorScheme` when your terminal background changes.
  * **Skip `solarized`** — Intentionally low-contrast, which strains weaker or tired eyes.
* **Custom Themes (`~/.gemini/antigravity-cli/themes/`):** Supports `/theme import <path-or-github-url>`, `/theme new <name>`, `/theme delete <name>`, plus Native JSON (with live auto-reload), iTerm2 `.itermcolors`, Ghostty, Windows Terminal JSON, and Base16/Base24 YAML.
* **Non-Theme Terminal Wins:** Increase font size (`Cmd` + `+`), disable window transparency for a 100% solid background, and try a high-legibility font like **Atkinson Hyperlegible Mono** or **JetBrains Mono**.

---

## YouTube Shorts Seeds (45–60 sec Each)

1. **Short 1 — "The 1 Command That Stops AI Context Rot"**: `/context` -> `/compact <next task>` + the RAM analogy.
2. **Short 2 — "Stop Polluting Your AI Chat With Side Questions"**: Live demo of `/btw` + `Esc` `Esc` rewind.
3. **Short 3 — "Make Your Terminal 10x Easier on Your Eyes"**: `/theme` -> `colorblind-friendly dark` vs. `light` (why astigmatism hates dim dark themes) + solid background + Atkinson Hyperlegible Mono.
