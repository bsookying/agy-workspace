---
type: backlog
title: AGY Dashboard — Planning Backlog
status: collecting
created: 2026-12-10
updated: 2026-12-10
repo: https://github.com/learnaiwithhappy/agy-dashboard
local_path: C:\Users\benso\source\repos\agy-dashboard
---

# AGY Dashboard — Planning Backlog

Rough ideas collected for **one big planning session** (`/grill-me` → `/plan`). Nothing here is built yet. Items marked 🔍 need a feasibility check first.

## 🧭 North Star (applies to every item below)

> **Help users get the most out of their Gemini subscription and keep improving their AI habits.**

The **"So what?" test**: every number, chart or widget must answer:
1. **What does this mean for me?** (in plain English, beginner-friendly)
2. **Is this good or bad?** (a benchmark or trend, not just a raw count)
3. **What should I do next?** (one concrete, copyable action: a rule, skill, model switch or habit)

If a widget can't answer all three, redesign it or cut it. The dashboard is a **habit coach**, not a stats display. It should close the loop: spot a habit → suggest a change → show that it improved.

---

## 🐛 Bugs

- [ ] **Active context and compact meter don't update after `/compact` runs.** The meter keeps showing the old context size, so it never reflects the compacted state. *(Not investigated yet.)*

---

## 🎨 1. Overall UI overhaul and app structure

- [ ] **Full redesign.** Discuss the direction first, then code it. Candidate skills: `frontend-design`, `ui-ux-pro-max`, `high-end-visual-design`, `design-taste-frontend`, `ux-audit`, `web-design-guidelines`, `ui-a11y` (maybe `stitch` for mockups). Constraints: zero dependencies, loopback-only, Stream-Safe Mode.
- [ ] **Reorganize the tabs/navigation.** Proposed tabs to discuss: Overview · Usage · Coach · Skills · Repos · MCP & Plugins · (Terminal).
- [ ] **Better-organized filter pills.** The current pills (Slack, Used, Personal, Plugins, etc.) are hard to scan. Group them into labeled sets (e.g. *Source:* personal / plugin / built-in · *Status:* used / unused / disabled · *Category:* dev / marketing / cloud …), or use a sidebar facet filter with counts.

## 🖥️ 2. Embedded AGY terminal (centerpiece) 🔍

- [ ] **Dashboard as a wrapper around the live AGY CLI**, with widgets around it (context meter, Coach, tasks, usage).
  - **Terminal tech:** a browser terminal (xterm.js-style) needs a pseudo-terminal backend (Windows ConPTY). That conflicts with the zero-dependency rule. Vendor it, make it an optional add-on, or build a desktop wrapper (Tauri/Electron/WebView2)?
  - **Security:** a shell in a browser tab is effectively remote code execution. It needs loopback-only access, a per-launch auth token, and Origin checks. Off by default in the public repo?
  - **Live widgets:** real-time updates from the session (might also fix the stale meter bug).
  - **Stream-Safe:** mask terminal output too.
  - **Alternative:** a side-by-side layout next to Windows Terminal instead of embedding it.
  - **Unlocks:** the action buttons in sections 6–8 (enable/disable skills, manage MCP, git actions) become easier once the dashboard has a trusted local backend.

## 📊 3. Smarter Overview and Usage (beginner-friendly)

- [ ] Terms like tokens, context, credits, 5-hour and weekly pools, model tiers and `/compact` assume prior knowledge. Options:
  - "ⓘ What's this?" tooltips on every metric, plus a glossary drawer.
  - A one-line "so what?" summary per widget (e.g. "You've used 70% of your 5-hour budget. Switch to Claude Sonnet to keep going.").
  - Beginner and Pro modes (traffic lights by default, detailed charts one click away).
  - Analogies: context = a whiteboard that fills up, credits = a fuel gauge, `/compact` = erase and summarize.
  - A first-run guided tour.
  - A weekly **health score** with the top 1–3 tips.
  - Trend storytelling: "this week vs last week" in words.
  - Content tie-in: reuse the explainers for Learn AI with Happy videos.

## 🛠️ 4. Rework "Top Tools (Last 7 Days)"

- [ ] *Today it's a raw count of tool calls by name (top 8 bars, `collectors.py` `tool_counts_7d`). It fails the "so what?" test.* Ideas:
  1. **Success and failure rate per tool** + top error signatures → links to Coach fixes. ⭐
  2. **Wasted-call detector** (repeated reads, blind re-runs, loops) → "~N calls / ~X tokens wasted" + a one-click rule. ⭐
  3. **Token cost per tool** (output size, not call count) + tips (line ranges, search before reading).
  4. **Tool mix health check:** Explore / Act / Verify bands with plain-English warnings.
  5. **"Better tool" suggestions** (e.g. greps → `research` subagent on `flash_lite`; Dart regex → `dart-flutter` MCP; manual checks → `playwright`).
  6. **Per-session tool timeline** strip, so loops are visible at a glance.
  7. **Week-over-week trend** proving the Coach rules work ("failed calls ↓ 30% since the Python rule"). ⭐

  ⭐ = highest value for the effort; the data is already collected.

## 🧠 5. Recent Tasks & Coach overhaul

- [ ] The New Skills panel and the per-session breakdown aren't intuitive yet.
  - **`💡 Try:` chips (loved, but they need UI work):** say *why* the tip appears (evidence from this session) and *how* it would help here (fewer retries, smaller context, cheaper model). Hide it, or show ✅ "nicely done", when the session was already efficient.
  - **Session breakdown as a story:** what you worked on → what went well → the one thing to improve.
  - **Playbook cards:** problem → fix → expected benefit → clear Apply step.
  - Open question: rank sessions by "most room to improve" instead of by date?
  - Preview box for **Copy AGY Prompt** (offered, not decided yet).

## 🧩 6. Skills & Analytics overhaul

- [ ] **UI overhaul of the Skills tab:** with ~250+ installed skills, it needs better grouping, search and "recommended for you" picks.
- [ ] **Underused-skills audio briefing** 🔍: summarize the user's underused skills (what each does, why it fits their recent work, how to try it) → send to **Gemini Notebook (formerly NotebookLM)** to generate an Audio Overview "podcast" the user can listen to.
  - **Tooling found ✅ (2026-12-10):** the `nlm-cli` skill (`~/.gemini/antigravity-cli/skills/nlm-cli`) + the `notebooklm-mcp-cli` **v0.16.9** `nlm.exe` / `notebooklm-mcp.exe` are installed (`AppData\Local\Python\pythoncore-3.14-64\Scripts\`). They can create notebooks, add text/file sources, generate **audio podcasts** (Studio) and download them as `.m4a`. Remaining gaps:
    - `nlm login --check` → "Profile not found: default" (might just be the sandbox; otherwise the user runs `nlm login` once — the agent must never run it).
    - The `gemini-notebook-mcp` server isn't loaded in AGY sessions yet → `nlm setup add antigravity`?
    - Check `nlm usage` quota limits before Studio generation.
  - **Draft pipeline:** the dashboard builds an "Underused skills briefing" markdown → `nlm notebook create` → `nlm source add` (text) → `nlm studio` audio → `nlm download audio` → a play button in the dashboard.
  - **Player UX (user wants a one-click play, no manual download):** Gemini Notebook audio sits behind a Google login, so the dashboard page can't stream it directly. Options:
    - **A (recommended):** the local server fetches and caches the `.m4a` behind the scenes; the user just sees an inline ▶️ player (plus "Regenerate weekly" and the date). It's invisible to the user, works offline after the first fetch, and never exposes credentials.
    - **B:** an "🎧 Listen in Gemini Notebook" button that opens the notebook in a new tab. No local file, but it leaves the dashboard.
    - Both can be offered: A as the main option, B as a fallback.
  - Fallbacks: export a ready-to-upload source doc plus a "Open in Gemini Notebook" button, or generate the audio locally with a TTS skill (`podcast-generation`, `fal-audio`, Gemini TTS).
  - Must pass the "so what?" test: personalized to *their* sessions, not a generic list.
- [ ] **One-click enable/disable skills** 🔍: a toggle per skill.
  - Feasibility to check: how AGY discovers skills (e.g. move the folder to a `skills-disabled/` folder, or a config flag?), and whether a restart is needed.
  - It needs a write-capable local backend (today the dashboard is read-only). Ties to the terminal/backend decision in section 2.
  - Bonus: "disable unused skills to slim your context" as a Coach tip, if skill listings cost context tokens.

## 📁 7. Repos tab (new) 🔍

- [ ] A separate **Repos** tab with a submenu to manage multiple repos (the user has 3 GitHub accounts: bsookying, learnaiwithhappy, beerjudgemobile, ~20 repos).
  - Per repo: account and identity (from the includeIf setup), branch, dirty/clean, ahead/behind, last commit, open PRs/CI (via `gh`).
  - A recent commits feed across all repos, with commit message quality checks (conventional subject + Why/Changes body).
  - Warnings: missing remote, wrong identity, uncommitted work, unpushed commits.
  - Question: is multi-repo/multi-account common? Probably yes for creators and freelancers. Make it work fine with just 1 repo too.

## 🔌 8. MCP & Plugin management 🔍

- [ ] View the configured MCP servers (chrome-devtools, dart-flutter, playwright, stitch, mcp-adb, mcp-fb-page …) and plugins (revenuecat, Stitch, fb-community-manager): status, tools count, last used, usage frequency.
- [ ] Enable/disable or add/remove servers and plugins (same write-backend question as skills).
- [ ] **Never read or display MCP secrets** (`.mcp_secrets.json`). Show the server name and status only.
- [ ] Coach tie-in: "you installed X but never used it" / "this MCP would replace your manual workflow".

---

## 🧹 Carry-over / housekeeping

- [ ] Apply the remaining Coach cards: sandbox permission errors, read traceback before retrying, diagnose failed commands, underused skills, `/compact` efficiency.
- [ ] Turn off the Windows App execution aliases for `python.exe` and `python3.exe`.
- [ ] Register agy-dashboard in `~/knowledge/index.md`. Point `open_agy_dashboard.bat` at the repo's `launch.bat` and remove the v1 prototypes (`agy_dashboard.html`, `skills_explorer.html`).
- [ ] Decide whether to back up or sync the `~/.gitconfig-*` identity files.
- [ ] Check the noreply emails against GitHub → Settings → Emails.
- [ ] Choose git identities for `brewjudge-website` and `living-portfolio` once they have remotes.
- [ ] Run `sync_agy.py push` so the GEMINI.md rule changes get synced.

## 🗺️ Suggested order for the planning session

1. North Star and information architecture (tabs, navigation, pills).
2. Big architecture decision: the terminal and a write-capable backend (this unblocks sections 6–8).
3. Quick wins with existing data: Top Tools ⭐ items, the "Try" chip context, beginner tooltips, the meter bug.
4. New tabs: Repos, MCP & Plugins, skill toggles.
5. Stretch goals: the audio briefing.

## ✅ Decisions — `/grill-me` session (2026-12-10)

| # | Topic | Decision |
|---|---|---|
| Q1 | Audience | **Public novices first** (Learn AI with Happy viewers). Beginner mode is the default; Pro mode is opt-in. Keep zero dependencies and a one-click install. |
| Q2 | Navigation | **4 core tabs:** Home · Usage · Coach · Skills. **Pro mode adds** Repos · MCP & Plugins · (Terminal). |
| Q3 | Architecture | **Phased.** v3 adds a write-capable **stdlib backend** (loopback only, per-launch token, Origin check, confirm dialogs). **No embedded terminal in v3**: side-by-side with Windows Terminal plus the Copy AGY Prompt flow. Embedded terminal = **v4 optional add-on**. |
| Q4 | Write safety | **Diff preview → explicit Apply → timestamped `.bak` → one-click Undo.** Every write is logged in a local **Actions history**. Allowlist only: GEMINI.md rules, skill folder moves, the dashboard's own cache. |
| Q5 | Skill toggles | **Folder move** to a sibling `skills-disabled/` (applies from the next session, undoable). Add **Skill Packs** for group toggles and a Coach tip: "N skills are hidden by the context budget; disable unused ones". *(Note: AGY's settings.json can't be read from the sandbox, so no official flag is confirmed.)* |
| Q6 | Home | Weekly **AI Habits Score (0–100)** from 4 traffic-light pillars: **Efficiency · Context hygiene · Model fit · Skill reach**. Shows the change vs last week and the **top 3 "do this next"** actions with Copy/Apply. |
| Q7 | Quota | **Plan presets** on first run (AI Pro / Ultra / custom) set ceilings for **both pools**. A **Calibrate** button takes the % shown in AGY. Numbers are always labelled "estimated". |
| Q8 | Top Tools | Replace it with a **Tool Habits** card that includes **all 7 ideas**. Actionable insights become cards with Copy/Apply. Pure context (mix, timeline, raw counts) goes into a compact **HUD strip**. |
| Q9 | Recent Tasks & Coach | **"Needs attention"** list ranked by most room to improve, then a collapsed **"Went well ✅"** list with no tips. Each session is a 3-line story: worked on → went well → 1 thing to improve. The **💡 Try chip expands** to Why (evidence) · How it helps (estimated savings) · Copy/Apply. |
| Q10 | Skills tab | A **Recommended for you** row (3–6 picks, each with a "why it fits" line and a "Try it" prompt), plus search and a **left facet sidebar with counts**: Source / Status (incl. disabled and hidden by budget) / Category. Packs are toggled from the same sidebar. *(Category assignment: keyword rules plus a user override file, to be decided in /plan.)* |
| Q11 | Audio briefing | **Opt-in Pro feature.** A "Generate my weekly briefing" button checks `nlm usage`, runs the pipeline, and the local server caches the `.m4a` for an **inline ▶️ player**. Without nlm or a login, show a setup card (an `nlm login` `.bat`) and fall back to "Download doc + Open Gemini Notebook". **No auto runs.** |
| Q12 | Repos (Pro) | **Read-only in v3.** Auto-discover repos under configured roots (default `~/source/repos`). Show identity, branch, dirty state, ahead/behind, last commit, a commit-quality badge, warnings, and a cross-repo feed. `gh` PR/CI status only if `gh` is installed. |
| Q13 | MCP & Plugins (Pro) | **Read-only in v3.** Parse only server name, transport and command. **Never env, headers or args values.** Show tools count (`mcp/<server>/`), usage from transcripts, plugins with their skill counts, and Coach tips. MCP toggles = v4. |
| Q14 | UI direction | **Calm, friendly coach look:** dark default plus a light toggle, soft cards, one accent colour, plain-English headlines, traffic lights, subtle motion. **Process:** 2–3 **Stitch** mockups of Home → user picks one → build with `frontend-design` + `ux-audit` + `ui-a11y` in vanilla HTML/CSS/JS. |
| Q15 | Sequencing | **Design-first, then features.** Step 1: full UI overhaul across all tabs (new IA, chosen design, existing data, plus the meter bug fix). Step 2: feature milestones: **v3.1** write backend + plan presets/calibrate → **v3.2** Coach brain (Score, Tool Habits + HUD, story sessions, Try chips, before/after trends) → **v3.3** Skills (facets, Recommended, toggles + Packs, audio) → **v3.4** Pro tabs (Repos, MCP & Plugins). **v4** = terminal add-on + MCP toggles. |

**Next:** `/plan`, which turns these decisions into an implementation plan, starting with the UI overhaul step (Stitch mockups).

## 📝 More items

_Add new ideas here as they come up._
