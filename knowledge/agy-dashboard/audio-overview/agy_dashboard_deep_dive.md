---
okf_version: "0.2"
type: Briefing Source
title: AGY Dashboard — Deep Dive Overview (Problems, Why & Benefits)
status: ready
created: 2026-12-10
repo: https://github.com/learnaiwithhappy/agy-dashboard
---

# AGY Dashboard: Turning Raw AI Usage into Better Everyday Habits

## Executive Summary

**AGY Dashboard** is a free, zero-dependency, 100% local web companion (`http://127.0.0.1:8765/`) for **Antigravity CLI (AGY)**. Instead of leaving users guessing why their AI quota ran out, why responses slowed down, or which of their 250+ installed skills they are forgetting to use, AGY Dashboard turns local session logs into a **plain-English AI Habit Coach**.

Everything runs on the user's own machine using Python 3's built-in standard library—no cloud uploads, no external packages, no API keys exposed.

---

## 1. The Problems This Project Solves

Even experienced developers—and especially everyday newcomers—run into the same five invisible walls when using AI coding and assistant CLIs:

1. **The "Invisible Fuel Tank" Problem (Quota Shock)**
   - Subscription plans enforce rolling **5-hour burst limits** and **weekly limits** across separate model pools (for example, Gemini models vs. Claude/GPT models).
   - Without visibility, users burn through their 5-hour burst window using a heavy flagship model for simple tasks like git checks or quick file lookups, then hit a hard wall mid-project.

2. **Context Bloat (The Overcrowded Whiteboard)**
   - Every turn in a long conversation re-sends the growing conversation history. Once context climbs past ~120K–150K tokens, every single message becomes slower, more expensive in credits, and more prone to "lost in the middle" mistakes.
   - Users don't know *when* to run `/compact` (erase and summarize the whiteboard) or *how much* it actually saved them.

3. **250+ Skills Sitting on the Shelf**
   - Users install dozens or hundreds of skills and plugins, but Antigravity's context budget hides excess skills, and users forget what they already have.
   - As a result, people manually prompt through tasks—like UI audits, PDF exports, or debugging—when a specialized skill already installed on their disk could have done it faster and more reliably.

4. **Repeating the Same Friction Over and Over**
   - Across sessions, users hit recurring papercuts: Windows `python` resolving to the Microsoft Store stub instead of real Python, missing git author identities across multiple repos, sandbox permission retries, or long single-tool loops where the agent repeats the same failing command.
   - Without looking back across sessions, nobody notices the pattern, so the same errors waste time and credits every week.

5. **Intimidating Jargon & Raw Numbers**
   - Terms like *cache_read_tokens*, *fresh input*, *5-hour rolling credits*, and *tool call counts* mean nothing to a beginner. Showing raw telemetry charts without interpretation fails the user.

---

## 2. The "Why": The Habit Coach Philosophy & North Star

Every single widget, chart, and number in AGY Dashboard is judged against one North Star:

> **Help users get the most out of their Gemini subscription and keep improving their AI habits.**

To earn a place on screen, every widget must pass the **"So What?" Test**:
1. **What does this mean for me?** (In plain English, using everyday analogies: *context = a whiteboard*, *credits = a fuel gauge*, *`/compact` = erase & summarize*.)
2. **Is this good or bad?** (Traffic-light benchmarks and week-over-week trends—not raw counts.)
3. **What should I do next?** (One concrete, actionable step: switch models, run `/compact`, try an installed skill, or copy/apply a new rule.)

If a widget cannot answer all three, it gets redesigned or cut. The dashboard is not a passive analytics viewer—it is a **closed-loop habit coach**:
**Spot a habit → Suggest a concrete fix → Show that next week improved.**

---

## 3. What It Does Today (v2) vs. Where It's Going (v3)

### Working Today in v2
- **Rolling 5-Hour, 24-Hour & 7-Day Quota Gauges** computed directly from local Antigravity transcripts.
- **Active Context & `/compact` Meter** showing fresh input vs. prompt cache hits and green/amber/red guidance on when to compact.
- **Model Efficiency Coach** that inspects recent sessions and flags when a lighter model (`Carbon` at 0.25× weight, `Hydrogen` at 0.08× weight) or a separate model pool (`Claude`) would save credits.
- **🧠 Coach Playbook** that scans the last 14 days of sessions for recurring user corrections, command errors, tool loops, and context bloat—then generates ready-to-paste `GEMINI.md` rules or suggests installed skills that matched the work (`💡 Try:` chips).
- **Skills Explorer & Analytics** across Personal, Plugin, Curated CLI, and Community Pack skills—tracking which skills were actually loaded (`Used X×`) vs. untouched.
- **Stream-Safe Mode** (one-click toggle that masks local paths and sensitive prompt text for YouTube creators, educators, and screen-sharing).

### Coming Next in v3 (Planned Architecture)
- **Calm, Beginner-First UI Overhaul:** 4 core tabs (**Home · Usage · Coach · Skills**) with "ⓘ What's this?" tooltips, a plain-English Glossary drawer, and an opt-in **Pro Mode** toggle revealing **Repos** (multi-account git hygiene) and **MCP & Plugins** (read-only status & usage, never reading secrets).
- **Weekly AI Habits Score (0–100):** Scored across four 25-point pillars—*Efficiency*, *Context Hygiene*, *Model Fit*, and *Skill Reach*—plus the top 3 highest-impact actions for the week.
- **Actionable Tool Habits (Replacing Raw Top Tools):** Failure rates with top error signatures, a wasted-call detector (repeated reads & blind retries), token cost per tool, "better tool" suggestions, and week-over-week proof (*"failed calls ↓ 30% since adding your Python rule"*).
- **Safe Local Write Backend:** Preview a diff → click **Apply** → automatic timestamped `.bak` backup → one-click **Undo**, strictly allowlisted to `GEMINI.md` rules, moving unused skill folders to `skills-disabled/`, and dashboard preferences.
- **Opt-In Weekly Audio Briefing (Pro):** Uses the local Gemini Notebook CLI to turn a user's personalized underused-skills report into a playable `.m4a` podcast right inside the dashboard.

---

## 4. How Users Benefit Moving Forward

- **Stretch Every Subscription Dollar:** Avoid burning 5-hour burst limits on tasks a 12× lighter model can handle just as well, and know the exact moment to switch pools or compact context.
- **Learn Good AI Habits Automatically:** Beginners don't need to read 50-page prompt engineering guides—the dashboard teaches them *in context*, using their own real sessions and plain-English explanations.
- **Compounding Productivity:** Every recurring error turned into a `GEMINI.md` rule and every forgotten skill rediscovered removes friction permanently across all future projects.
- **100% Private, Zero-Friction, Creator-Ready:** No sign-ups, no npm/pip dependency hell, loopback-only (`127.0.0.1`), and built-in **Stream-Safe Mode** so educators and creators (like *Learn AI with Happy*) can demo their real workflows safely on camera.
