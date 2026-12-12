---
okf_version: "0.2"
type: Implementation Plan
title: AGY Dashboard v3 Implementation Plan
status: completed
updated: 2026-12-12
repo: https://github.com/learnaiwithhappy/agy-dashboard
---

# AGY Dashboard v3: Implementation Plan

Turns the 15 `/grill-me` decisions ([planning_backlog.md](./planning_backlog.md#L139-L157)) into phased work. **Phase 1 (UI overhaul + meter fix) is planned in full detail.** Milestones v3.1–v3.4 are planned at the scope level. Each one starts with a short plan refresh at its ✋ checkpoint, so later details can use what we learn in Phase 1.

**North Star check for every widget:** What does this mean for me? · Is it good or bad? · What do I do next?

---

## Model routing at a glance

| Phase | What | Model | Pool | Why | Est. effort |
|---|---|---|---|---|---|
| 0 | This plan | 🧠 Opus 5.5 | Claude/GPT | Multi-decision synthesis | done |
| 1A | 3 Stitch mockups of Home → you pick | 🧠 Opus 5.5 (drives Stitch) | Claude/GPT + Stitch | Stitch renders on its own service. Opus reviews the images (Gemini pool ~91%) | ~10–15 turns |
| 1B | Build: meter fix, file split, new IA, design system, all tabs | ⚙️ Sonnet 5.5 | Claude/GPT | Long mechanical HTML/CSS/JS + TDD | ~60–90 turns |
| 1C | Visual + a11y review, polish | 🎨 Argon *(if the Gemini 5-hour window has reset)* else 🧠 Opus | Gemini or Claude | Screenshot judgement | ~15–20 turns |
| v3.1 | Write backend + plan presets/calibrate | 🧠 Opus (security design) → ⚙️ Sonnet (build) | Claude/GPT | Security-sensitive | ~50 turns |
| v3.2 | Coach brain (Score, Tool Habits, stories, Try chips) | 🧠 Opus (scoring model) → ⚙️ Sonnet | Claude/GPT | Heuristic design, then code | ~70 turns |
| v3.3 | Skills (facets, Recommended, toggles, Packs, audio) | ⚙️ Sonnet + 🔍 Hydrogen research | Claude + Gemini (tiny) | Mostly UI. nlm lookups are cheap | ~60 turns |
| v3.4 | Pro tabs: Repos, MCP & Plugins | ⚙️ Sonnet + 🔍 Hydrogen | Claude + Gemini (tiny) | Read-only collectors + UI | ~40 turns |
| v4 | Terminal add-on, MCP toggles | *(future plan)* | | | |

Research subagents are always `research` on `flash_lite` (or `flash` for deep architecture reads).

---

## User Review Required

> [!IMPORTANT]
> **Sequence (Q15), please confirm:** design-first. Phase 1 restyles everything on **existing data**, then features land in v3.1 → v3.4. Features built later reuse the new design system instead of being restyled twice.

> [!IMPORTANT]
> **Split the 58 KB `template.html`** into `web/index.html` + `web/css/*.css` + `web/js/*.js`, with no build step and no dependencies. The server serves `/static/*` from an allowlist, and `--snapshot` still inlines everything into one offline HTML file. This is what makes a full redesign reviewable and safe.

> [!WARNING]
> **Behaviour change:** the old Overview / Tasks / Skills / Infra tabs become **Home · Usage · Coach · Skills**. Repos and MCP & Plugins move behind a **Pro mode** toggle (stored in `localStorage`, off by default). Nothing is removed. It's regrouped.

## Open Questions (Resolved 2026-12-11)

1. **Skill categories:** ✅ **Confirmed** — keep `CATEGORY_RULES` plus optional `~/.agy-dashboard/skill_categories.json` override (read-only in Phase 1, editable in v3.1).
2. **Dashboard state directory:** ✅ **Confirmed** — `~/.agy-dashboard/` (outside the repo and `~/.gemini`).
3. **Mockup count:** ✅ **Confirmed** — **3** Home directions (*Calm Coach*, *Focus Cards*, *Friendly Gauge*).
4. **PRD Reconciliation ([prd_gap_analysis.md](./prd_gap_analysis.md)):** ✅ **Confirmed** — keep v3 as a zero-dependency local companion + allowlisted writer (defer CLI proxy, Colab tunnels, Vault, 2-way `antigravity.config` sync, and SaaS tiers to v4+); fold **Tip of the Day**, **Read-only Swarm & Subagent view**, **Session search + JSON export** into `v3.2`, and **local-only Commit to Repo** into `v3.4`.

---

## Phase 1A: Design mockups (Stitch · Completed ✅ 2026-12-11)

1. ✅ Created Stitch project **"AGY Dashboard v3"** (`projects/6512477605481222129`) and generated 3 Home directions (*Calm Coach*, *Focus Cards*, *Friendly Gauge*).
2. ✅ User selected **Layout B (*Focus Cards* — 2-column action-first split)** enhanced with **WCAG 1.4.1 color-blind accessibility guardrails** (Electric Indigo `#6366F1` interactive CTAs decoupled from status; `✓` Cyan-Teal `#2DD4BF` / `▲` Bright Gold `#FACC15` / `◆` Vermilion-Rose `#FB7185` icon chips; `70%` and `85%` positional tick marks on all gauges).
3. ✅ Generated matching **Usage**, **Coach**, and **Skills** screens in Stitch (`assets/206efeab751548ab852602dbaa328235`) and exported [DESIGN.md](./DESIGN.md).

`✋ Phase 1A done & logged — switch to Sonnet 5.5 and say "go"`

---

## Phase 1B: Build (⚙️ Sonnet / ⚡ Carbon · Completed ✅ 2026-12-11)

### Information architecture

```mermaid
flowchart LR
  subgraph Core["Beginner (default)"]
    H[Home] --- U[Usage] --- C[Coach] --- S[Skills]
  end
  subgraph Pro["Pro mode toggle"]
    R[Repos] --- M[MCP & Plugins]
  end
  Core --- Pro
```

| New tab | Built from today's data |
|---|---|
| **Home** | 1-line headline, fuel gauges (5h/weekly), context meter, **top 3 actions** (top Coach playbook cards), 3 most recent sessions |
| **Usage** | Rolling windows, 7-day chart, model split, token mix, Top Tools + loop alerts (restyled now, replaced in v3.2) |
| **Coach** | Playbook cards (grouped filter), Recent Sessions, Slash cheat sheet |
| **Skills** | Search + **left facet sidebar with counts** (Source / Status: used·unused / Category), card grid, preview modal |
| **Repos** (Pro) | Existing `collect_git_health` table, restyled |
| **MCP & Plugins** (Pro) | Existing `collect_mcp_and_plugins`, restyled (name/transport/command only) |

Beginner touches across tabs: an **ⓘ tooltip on every metric** plus a **Glossary drawer** (token, context = whiteboard, credits = fuel gauge, `/compact` = erase & summarize, 5-hour/weekly pools, model tiers). Each card gets a one-line "so what?" subtitle. A first-run guided tour is deferred to v3.2.

---

### Meter bug fix (TDD first)

**Root-cause evidence** (from this conversation's transcript): context goes `200,742 → CHECKPOINT → 68,768`, so the data is correct. Two suspects:

1. **Stale gap:** `/compact` writes `USER_INPUT` + `CHECKPOINT`, but no new `PLANNER_RESPONSE` token count exists until the next turn (gaps of 1–3 min seen). The meter keeps the pre-compact number. The parser ignores `CHECKPOINT` entirely.
2. **Wrong session:** `active_ctx` uses `sessions[0]`, ordered by **transcript file mtime**. Another conversation (e.g. a subagent's brain dir) can win. *Step 0 of 1B confirms this by printing the top 5 candidate sessions from the bypassed server process.*

#### [MODIFY] `collectors.py`

```diff
+            compactions: list[dict[str, Any]] = []
+            pending_compact: dict[str, Any] | None = None
+            human_prompts = 0
 ...
                         stype = obj.get("type", "")
+                        if stype == "CHECKPOINT":
+                            pending_compact = {"at": dt, "before": last_turn_ctx}
+                            continue
 ...
                         if "input_tokens" in obj or "output_tokens" in obj:
                             ...
                             last_turn_ctx = in_t + cache_t
+                            if pending_compact:
+                                compactions.append({**pending_compact, "after": last_turn_ctx})
+                                pending_compact = None
```

- `active_ctx` picks the session with the **latest event timestamp that has human prompts** (not mtime alone).
- New fields:
  - `state`: `"measured" | "compacted_pending"`
  - `last_compaction`: `{at, before, after, saved_pct}`
  - `compactions_count`
- The UI shows "✅ Compacted at 7:22 PM: 200K → new size after your next message" while pending. Otherwise it shows "Last /compact saved 66%". (The Context-hygiene pillar in v3.2 reuses this.)
- `ctx_peak` stays the max over the whole session (used by Coach `CTX_BLOAT_LIMIT`).

#### [NEW] `tests/test_collectors_ctx.py`
Synthetic `transcript.jsonl` fixtures in a temp `BRAIN_DIR` (monkeypatched):
- (a) normal growth
- (b) compact then no turn yet → `compacted_pending`, still showing `before`
- (c) compact then turn → `measured`, the new small value, `saved_pct`
- (d) two sessions where the mtime order ≠ the event order → the correct session is picked

---

### Front-end split & design system

#### [NEW] `web/index.html`
Shell: header (brand, hero line, Refresh / Auto 30s, Stream-Safe, Theme, **Pro mode**), tab nav (`role="tablist"`, arrow-key navigation), 6 `<section role="tabpanel">`, toast, modal, glossary drawer. Payload is injected as today via `__DATA_JSON__`.

#### [NEW] `web/css/tokens.css` · `base.css` · `components.css`
Tokens from `DESIGN.md`:
- `--bg`, `--surface`, `--accent`, `--ok/--warn/--crit`, radii, spacing, type scale
- `[data-theme="light"]` overrides
- `prefers-reduced-motion` respected
- WCAG AA contrast in both themes

Components: card, gauge, meter, traffic-light chip, facet list, pill group, action card (Copy/Apply slot, with Apply disabled until v3.1), session story row, tooltip, drawer, modal.

#### [NEW] `web/js/` (plain ES modules, no bundler)
| File | Responsibility |
|---|---|
| `state.js` | `DATA`, prefs (theme, proMode, streamSafe, bookmarks) in `localStorage` (existing keys migrated) |
| `util.js` | `esc`, `fmtK`, `mask()` for Stream-Safe, copy-to-clipboard, toast |
| `ui.js` | tabs, tooltip, drawer, modal, glossary content |
| `home.js` `usage.js` `coach.js` `skills.js` `repos.js` `mcp.js` | one renderer per tab (ported from current `renderOverview` / `renderTasks` / `renderPlaybook` / `renderSkills` / `renderInfra`) |
| `main.js` | boot, `renderAll`, refresh loop (keeps the 30 s auto refresh + manual) |

#### [MODIFY] `agy_dashboard.py`

```python
STATIC_DIR = ROOT / "web"
STATIC_TYPES = {".css": "text/css; charset=utf-8", ".js": "text/javascript; charset=utf-8",
                ".svg": "image/svg+xml"}

if path.startswith("/static/"):
    rel = Path(path[len("/static/"):])
    target = (STATIC_DIR / rel).resolve()
    if STATIC_DIR.resolve() not in target.parents or target.suffix not in STATIC_TYPES or not target.is_file():
        return self._send(404, "text/plain; charset=utf-8", b"Not Found")
    return self._send(200, STATIC_TYPES[target.suffix], target.read_bytes())
```

- Path-traversal-safe and extension-allowlisted. Adds `X-Content-Type-Options: nosniff` and a strict `Content-Security-Policy` (self only) to all responses.
- `--snapshot`: `render_page(inline=True)` replaces `<link>`/`<script src>` with inline contents, so it keeps working offline from a single file.

#### [DELETE] `template.html`
Replaced by `web/` once parity is verified.

#### [MODIFY] `collectors.py`: Skills facets
Add `status` (`used`/`unused`) and load the optional `~/.agy-dashboard/skill_categories.json` override (read-only, ignored if missing or invalid). Facet counts are computed client-side.

#### [MODIFY] `README.md`, `docs/index.md`, `docs/roadmap.md`
New tab tour, Pro mode, screenshots (Stream-Safe on) in `docs/screenshots/`.

`✋ Phase 1B done & logged — switch to Argon (or stay on Opus if the Gemini pool is still >70%) and say "go"`

---

## Phase 1C: Review & polish (🎨 Argon / 🧠 Opus · Completed ✅ 2026-12-11)

- ✅ Playwright MCP: inspected all 6 tabs × dark/light × Beginner/Pro × Stream-Safe on, at 1440 and 1024 widths; verified live `/compact` meter (`saved 74.3%`) and 0 console/CSP errors.
- ✅ Ran `ux-audit`, `ui-a11y`, and `web-design-guidelines`: fixed missing SVG favicon (404 + `--snapshot` data-URI inline), `<nav>` landmark, dark-mode `color-scheme` checkboxes, `1024px` HUD header/metric wrapping, and instant tab-indicator switching.
- ✅ Saved Stream-Safe screenshots to `docs/screenshots/{home,usage,coach,skills}.png`, linked in `README.md`, verified 21/21 unit tests, and pushed `dafa2c0` to `learnaiwithhappy/agy-dashboard`.

`✋ Phase 1 done & logged — run /compact, switch to Opus 5.5, then say "go" for v3.1`

---

## Milestones v3.1 – v3.4 (scope; refined at each checkpoint)

**v3.1 Write backend + quota (🧠→⚙️→🎨)** — ✅ **Shipped 2026-12-11 (`c818d31`)** ([v3_1_safe_write_design.md](./v3_1_safe_write_design.md); `33/33` unit/HTTP security tests + live Playwright verification).
- `POST /api/action/{preview,apply,undo}`, loopback-only. A per-launch random token is embedded in the page and required in the `X-AGY-Token` header, and an `Origin`/`Host` check rejects anything else.
- Allowlist: append rule → GEMINI.md, move skill folder ↔ `skills-disabled/`, the dashboard's own `~/.agy-dashboard/` files.
- Flow: diff preview → Apply → timestamped `.bak` → Undo. `actions.jsonl` history and a History panel.
- Plan presets (AI Pro / Ultra / custom) for both pools, plus a **Calibrate** modal ("AGY says 62% → adjust ceiling"). All numbers labelled *estimated*.
- Security tests: wrong token, foreign Origin, path traversal, non-allowlisted target → 403.

**v3.2 Coach brain (🧠→⚙️)** — ✅ **Shipped 2026-12-11** (`40/40` unit/HTTP tests + live Playwright verification + Stream-Safe screenshots).
- **AI Habits Score 0–100** = 4 pillars, 25 points each:
  - Efficiency: failed/retried calls, loops, repeated calls
  - Context hygiene: peak context, compaction savings
  - Model fit: credits on overkill tiers
  - Skill reach: matched-but-unloaded skills
- Shows the change vs last week (`delta`) and the top 3 highest-point-gain actions.
- **Actionable Tool Habits** card (all 7 ideas): failure rate + error signatures, wasted-call detector, token cost per tool family, better-tool suggestions, week-over-week trend, Read/Write/Exec/MCP/Agent mix, and 7-day volume timeline.
- **Guided "Tip of the Day"** (PRD US-10): daily bite-sized tip targeting untried commands/skills with *"Try It Now"*, complete, skip, and mute controls persisted via allowlisted `POST /api/action/tip` (`~/.agy-dashboard/tips_state.json`).
- **Read-only Swarm & Subagent view** (PRD US-11): trace `invoke_subagent` / `swarm` / `run_workflow` handoffs, model tiers, and stalls/overkill flags from `transcript.jsonl`.
- **Session search + JSON export** (PRD US-02): filterable session history by text & friction tag + one-click Stream-Safe-aware JSON export.
- Sessions become 3-line stories: "Needs attention" ranked by `improvement_score`, then a collapsed "Went well ✓".
- Try chip expands to **Why / How it helps / Copy-Apply**, completely hidden on efficient sessions.

**v3.3 Skills (⚙️ Orchestrator (Carbon) + 🔍 Hydrogen)** — ✅ **Shipped 2026-12-12 (`test_skills_v33.py`)**
- **Recommended for You row (3–6 cards):** Smart 3-signal match over *unused* active skills (recent 14d prompt themes + repo stack + Coach friction), prioritizing Personal/Plugin/Curated first, each with a plain-English *"Why it fits"* line.
- **Status facets & Budget Visibility:** Scan `<root>-disabled` folders so disabled skills appear with `status: "disabled"`; detect `hidden_by_budget` skills + add a Coach Playbook tip (*"N skills hidden by context budget"*).
- **Per-Skill Toggles + Auto Category Packs + 1-Click Trim:** Wire Personal & Community Pack enable/disable toggles to `v3.1` preview/undo; **Auto Category Packs** batch-toggle Community Pack skills by their existing `CATEGORY_RULES` category with a single preview + undo; **1-Click "Trim Unused Community Skills"** quick-action batch-moves unused, unbookmarked Community Pack skills to `skills-disabled/` with one preview + 1-click Undo (never touches Personal, Plugin, Curated CLI, Used, or `★` Bookmarked skills).
- **Inline Skill Category Override (`skill.set_category`):** Category dropdown inside `#skillModal` saving user category overrides to `~/.agy-dashboard/skill_categories.json` via the `v3.1` write engine (`.bak` backup + 1-click Undo).
- **Opt-in Async Gemini Notebook (`nlm`) Audio Briefing:** Implemented in `audio_briefing.py` resolving `nlm` cross-platform (`Scripts/nlm.exe` / `~/.local/bin/nlm` / `PATH`), reusing one `"AGY Skills Briefing"` notebook, defaulting to `--format brief --length short`, streaming live step progress (`1/4`–`4/4`), caching `.m4a` in `~/.agy-dashboard/audio/` behind allowlisted `/api/audio/*` endpoints + inline `<audio controls>` player, with `nlm_login.bat` + Markdown download fallback.

**v3.4 Pro tabs (⚙️ Orchestrator (Carbon) + 🔍 Hydrogen)** — ✅ **Shipped 2026-12-12 (`test_repos_mcp_v34.py`)**
- **Multi-Repo Hub + Account Filter Pills:** Scans default roots + `~/.agy-dashboard/repos_config.json` extra folders with top **Account Filter Pills** (`All` / per-account, auto-hidden when 1 account), `includeIf` author identity verification, conventional commit-quality badges, warnings, and **Recent Commits & Hygiene Feed**.
- **"Add / Manage Scan Folders" Modal (`repos.set_roots`):** Edits `~/.agy-dashboard/repos_config.json` extra scan directories via `v3.1` safe writes (`.bak` + Undo).
- **Opt-in GitHub PR & CI check:** `"Check GitHub PRs & CI"` button runs `gh` CLI via `GhStatusCache` with a 5-minute in-memory cache so `/api/refresh` stays instant and offline by default.
- **One-click "Commit to Repo" with Per-File Diff & Safe Soft-Reset Undo (`git.commit`):** Interactive file staging checkboxes + **expandable per-file `git diff` preview** + editable prefilled conventional commit message, verifies `includeIf` author identity (`412` if missing), runs local `git commit` only, and restricts 1-click Undo (`git reset --soft HEAD~1`) to unpushed `HEAD` matching `commit_sha`.
- **MCP & Plugins Actionability:** Sanitized metadata only (zero env/headers/args), 7d/30d call counts & last-used date from transcripts, expandable Tool Drawer (`~/.gemini/antigravity-cli/mcp/<server>/*.json`), 1-click **"Copy Starter Prompt"**, plugin skill load counts, and `eff-unused-mcp` Coach tips.

**v3.0.0 Onboarding & Final Ship Polish (⚙️ Orchestrator (Carbon))** — ✅ **Shipped 2026-12-12 (`test_v30_release.py`, `54/54` tests)**
- **Dismissible 3-Step First-Run Welcome Card on Home:** Guides new users through *(1) Calibrate quota · (2) Meet Whiteboard & `/compact` · (3) Try #1 Coach fix*, persisted in `localStorage` with a **"Replay Welcome Guide"** button in the Glossary drawer.
- **Model Label Parity & Release Wrap-Up:** `Gemini 4 Neon` (`1.00x`) and `Orchestrator` recognized across telemetry, UI tooltips, and glossary; verified `--snapshot`, `54/54` tests, and 6-tab Dark/Light + `Stream-Safe: ON` Playwright walkthrough.

---

## Phase-Boundary Ritual (coordinator only, at every ✋)

1. Append done/next to `~/knowledge/agy-dashboard/log.md`.
2. OKF: update affected concept docs, progressive-disclosure `index.md`, and `docs/roadmap.md`.
3. `& "$env:LOCALAPPDATA\Python\bin\python.exe" ~/knowledge/scripts/log_model_usage.py --task "<phase>" --recommended-model "<model — reason>"`.
4. `sync_agy.py push` (sequentially, after edits finish).

## Verification Plan

### Automated Tests
```powershell
cd C:\Users\benso\source\repos\agy-dashboard
& "$env:LOCALAPPDATA\Python\bin\python.exe" -m unittest discover -s tests -v
& "$env:LOCALAPPDATA\Python\bin\python.exe" agy_dashboard.py --snapshot   # single-file offline build still works
```
- New: `test_collectors_ctx.py` (4 meter cases), `test_static.py` (traversal `/static/../collectors.py` → 404, wrong extension → 404, CSP header present). Existing `test_coach.py` must stay green.
- Server smoke test (one command, BypassSandbox so it can read every brain dir): start → `curl /`, `/static/js/main.js`, `/api/refresh` → assert `active_ctx.session_id` = this conversation → stop.

### Manual Verification
1. Double-click `launch.bat` → Home loads, and the headline + 3 actions make sense to a beginner.
2. Run `/compact` in AGY → within 30 s the meter shows "✅ Compacted… measuring". After the next message it shows the new, smaller number and "saved N%".
3. Toggle Pro mode → Repos and MCP tabs appear. Toggle Stream-Safe → paths and prompts are masked everywhere.
4. Keyboard only: Tab / arrow keys through all tabs, open and close the glossary and modal with Esc.
