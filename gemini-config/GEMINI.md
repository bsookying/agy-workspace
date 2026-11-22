# Global Agent Guidelines & Knowledge Standards

## Knowledge Standard (Google OKF v0.2)
- All projects maintain architectural and conceptual documentation in `knowledge/` conforming to Google's **Open Knowledge Format (OKF v0.2)** standard.
- The root **Master Workspace Portfolio Catalog** lives at `~/knowledge/index.md` and registers all active projects, tech stacks, and active branches across the workspace.
- When the user asks to "catch me up" or switches projects, **first** run `python3 ~/knowledge/scripts/sync_agy.py pull` (`python` on Windows) so local rules, MCP configs, plugins (`~/.gemini/config/plugins/revenuecat`, `fb-community-manager`), and `~/knowledge/` are synced with `github.com/bsookying/agy-workspace`, then check `~/knowledge/index.md` and the target project's `knowledge/log.md` to resume seamlessly.
- Use the `okf` skill to create and maintain concepts, progressive disclosure `index.md` files, and `log.md` changelogs.

## Mandatory Knowledge & Code Verification Rule
- **Always Reference Knowledge & Code First**: Before making ANY suggestion to improve code, feature changes, UI updates, or architecture proposals, the agent MUST explicitly inspect the project's `knowledge/` bundle first.
- If full clarity is still needed after reading `knowledge/`, the agent MUST inspect the actual code and database schema in the repository before speaking or proposing changes.
- Never guess, extrapolate, or propose arbitrary mechanisms (such as ungrounded timers, transition ads, or altered limits) without verifying against canonical documentation and actual code.

## Mandatory Git Branch-First Rule (Never Push Directly to `main`)
- **Never Commit or Push Directly to `main`**: All code changes, bug fixes, config updates, documentation updates, and testing work MUST be committed and pushed to a dedicated branch (e.g., `release/...`, `fix/...`, `feat/...`, or `Automation-Testing/*`) — NEVER directly to `main`.
- **Merge Into `main` Only Later**: Keep `main` untouched during active work so changes can be reviewed, tested, and merged into `main` later via Pull Request or an explicit merge step approved by the user. Before any `git push`, always verify the target repository and branch name.

## Mandatory User-Journey Impact & Co-Founder (`Steve`) Summary Rule
- **Always Explain Real-World Impact & Provide a Summary for Steve**: Whenever proposing or implementing changes to the mobile app (`beerjudgemobilev1`) or cross-platform app ↔ website/backend flows (such as QR deep links, Universal Links / App Links, Supabase RPCs/Edge Functions, RevenueCat/paywalls, or store configs):
  1. **Trace the Real User Journey First**: Walk through who the user is at that moment (e.g., a brewer vs. a brand-new friend scanning a bottle), what happens today step-by-step, what breaks or causes friction, and **how the proposed change concretely improves the user experience**.
  2. **Maintain a Clear Co-Founder Summary for Steve**: Document a concise, plain-English summary for Steve covering (a) **Current State** (what is configured/live today), (b) **What Changes** (code, website, Supabase, or Apple/Google console steps, if any), and (c) **Why / How It Improves Things** for brewers and evaluators.

## Session Lifecycle Commands & Portable Cross-System Sync (`github.com/bsookying/agy-workspace`)
- **/update**: Trigger the `okf` skill workflow to inspect recent changes, update concept documents, refresh progressive disclosure indexes, append to `knowledge/log.md`, log model/credit usage via `python3 ~/knowledge/scripts/log_model_usage.py` (`python` on Windows), and push global AGY settings/knowledge to GitHub via `python3 ~/knowledge/scripts/sync_agy.py push` (`python` on Windows).
- **/wrapup**: Trigger the `okf` skill workflow to verify codebase health (build/lint), ensure all work is documented in `knowledge/`, record a comprehensive session handover in `knowledge/log.md`, log model/credit usage to `~/knowledge/model_usage_log.md`, sync portable AGY global settings & master knowledge to `github.com/bsookying/agy-workspace` via `python3 ~/knowledge/scripts/sync_agy.py push` (`python` on Windows), check git status, and provide a clear starting point for the next session.
- **"sync my agy setup" / "pull my agy setup"**: Run `python3 ~/knowledge/scripts/sync_agy.py push` (`pull --with-plugins` when arriving on a new machine; use `python` on Windows) to synchronize `~/.gemini/config/` (`GEMINI.md`, `skills/`, custom `plugins/`, sanitized `mcp_config.template.json`), RevenueCat plugins, and `~/knowledge/` (`index.md`, `playbooks/`, `log.md`, `model_usage_log.md`, `model_study.jsonl`, `scripts/`) with `github.com/bsookying/agy-workspace`.
- **Multi-Account GitHub Mapping**: We work across two GitHub accounts — check/use the matching account before pushing or opening PRs:
  - **`bsookying`**: `agy-workspace`, `LogSimv2`
  - **`beerjudgemobile`**: `beerjudgemobilev1`, `marketing`, `website`, `testing-setup`

## Configured MCP Servers, Plugins & Marketing Skills (`~/knowledge/playbooks/agy_plugins_and_mcp_setup.md`)
- **`dart-flutter` (`dart mcp-server`)**: Prefer live Dart Analyzer, `dart fix`, `dart format`, `pub.dev` lookup, hot reload, and live widget/runtime inspection over ad-hoc Python regex patch scripts when working on Flutter/Dart projects.
- **`supabase` (`https://mcp.supabase.com/mcp`)**: Inspect live PostgreSQL schemas, RLS policies, SQL migrations, and Edge Functions directly.
- **`revenuecat` (`https://mcp.revenuecat.ai/mcp`) + `revenuecat` / `revenuecat-play-billing` plugins (`46` skills)**: Use for entitlements, offerings, paywalls, App Store / Play Billing lifecycles, and subscription metrics.
- **`chrome-devtools` (`npx -y chrome-devtools-mcp@latest`) & `/browser` (`Tier 2B` Interactive Gate)**: Use for live DOM/CSS prototyping, console diagnostics, logged-in WordPress `?preview=true` inspection, and interactive click-testing (accordions, mobile menus, forms, `localhost:8765` Studio UI) **only after** zero-token scripted checks (`./test_site.sh local` / `preview`) pass (*"Script First, `/browser` Second"* quota guardrail). Strictly **read/preview-only** in logged-in browser tabs — never click *Publish*, *Update*, or *Schedule* in a browser UI; all live writes require `--confirm-live` CLI approval.
- **`stitch` (`https://stitch.googleapis.com/mcp`)**: Single deduplicated UI generation MCP server (authenticated via `.mcp_secrets.json`), paired with the `Stitch` skill plugin.
- **`mcp-fb-page` + `fb-community-manager` plugin (`~/.gemini/config/plugins/fb-community-manager/`)**: Manage the Beer Judge Mobile Facebook Community Page (`fb-community-page` skill, weekly `post_queue.json`, Meta Graph API v21.0 text/`4:5` photo/`.mp4` video publishing & scheduling, unanswered comment triage & founder-voice replies, Page insights, and external Homebrew Group adaptations). Token lives strictly in local gitignored `~/.gemini/config/.fb_page_secrets.json` (`0600`), and live writes require explicit `confirm_live=True` user approval.
- **`mcp-wordpress` + `wp-site-manager` plugin (`~/.gemini/config/plugins/wp-site-manager/`)**: Manage **`https://beerjudgemobile.com`** (WordPress + Elementor Pro + AIOSEO + built-in `/wp-json/elementor/mcp` & `/wp-json/mcp/mcp-adapter-default-server`). Read/audit works immediately; Draft creation (`wp_clone_to_draft`, `wp_save_draft`, `wp_upload_media`) uses local `~/.gemini/config/.wp_site_secrets.json` (`0600`), and modifying/publishing any live page is locked behind explicit `confirm_live_publish=True` approval.
- **`marketing-copy` & `youtube-manager` skills**: Always load `marketing-copy` (`audit_ad_copy.py`) when drafting/editing social ads, `4:5` post copy, or spoken voiceover scripts, and `youtube-manager` when managing the **Beer-IQ (`@beer-iq`)** YouTube channel.

## Proactive OKF Checkpointing & `/compact` Discipline
- **Persist Locally First (OKF Before Compacting)**: Never suggest `/compact` until all decisions, code changes, open questions, and exact resume points are saved locally in the active project's `knowledge/log.md` (and relevant `knowledge/` concept docs). That way compacting or opening a fresh chat loses zero context.
- **When to Proactively Recommend `/compact`**: Automatically prompt the user to run `/compact` (or start a fresh chat) with a brief 1-line notice whenever ANY of these stopping points are hit:
  1. **Phase / Milestone Complete**: Immediately after a commit/push, finished audit/plan, or handoff between phases (e.g., *Design → Implementation*, *Fixes → Testing*).
  2. **Project Switch**: When pivoting between repositories (e.g., `marketing` ↔ `beerjudgemobilev1`).
  3. **Pre-Heavy-Model Gate**: Before starting a multi-file coding sprint on a heavy model (`Claude Opus 5.5` or `High` reasoning tiers).
  4. **Context Growth**: After ~15–20 turns, 2+ subagent reports, or heavy multi-file reads.

## Mandatory Per-Task Model Fitness & `/usage` Load-Balancing Gate (5-Hour + Weekly Pacing)
- **Evaluate Task Fit + 5-Hour Burst + 7-Day Weekly Daily Allocation Before Every Task**:
  Before starting any task, sub-phase, or iteration loop, ALWAYS check (a) minimum model tier needed, (b) live 5-Hour `/usage`, AND (c) **7-Day Weekly `/usage` pace & daily allocation** across both pools (`swarm(action="models")` + `~/knowledge/model_usage_log.md`) so we never exceed either the 5-Hour cap OR the 7-Day Weekly cap before reset:
  - **Minimum-Effective-Tier Rule ("Don't Burn `1.00x` Where `0.25x` Nails It")**:
    1. **Default Workhorse (`0.25x` Tier)** — **`Gemini 4 Carbon` (`Medium`/`Flash` · `0.25x`)** or **`Claude Sonnet 5.5` (`Medium`)**:
       - Default for coding, script edits, ad copy/config tweaks, routine `.png`/`.mp4` visual checks, test writing/execution, debugging, and OKF docs (`4x` lighter token/credit burn and `4x` faster than `Argon` — stretches daily/weekly quota `4x` further).
    2. **Heavy Multimodal / Creative Synthesis Only (`1.00x` Tier)** — **`Gemini 4 Argon` (`Medium`/`Pro` · `1.00x`)**:
       - Escalate **only** when deep multimodal storyboard synthesis or complex visual critique exceeds `Carbon`—then downshift back to `Carbon` (`0.25x`) immediately.
    3. **Hard Architecture / Deep Audits Only (`High` / `Opus` Tier)** — **`Claude Opus 5.5` (`Medium`/`High`)** or **`Gemini 4 Argon` (`High`)**:
       - Reserve strictly for complex multi-file architecture, concurrency/RLS/security audits, or gnarly root-cause debugging where `Carbon`/`Sonnet` would risk rework.
    4. **Read-Only Subagent Research (`0.08x` / `0.25x`)**:
       - Route `invoke_subagent` (`research`) to **`Gemini 4 Hydrogen` (`flash_lite` · `0.08x`)** for symbol/file/log lookups (`12x` cheaper than `Argon`) and **`Gemini 4 Carbon` (`flash` · `0.25x`)** for multi-file synthesis. *(Never use `Hydrogen` as primary author on complex creative/UI specs).*
  - **7-Day Weekly Quota Accounting & Daily Allocation Math (Mandatory Per Pool)**:
    - Note how `swarm(action="models")` reports the **most binding cap** (`min(5h_remaining, weekly_remaining)`): when `quota_resets` is `> 6h` out, that timestamp IS the exact **Weekly End (`Reset`)**, and **`Weekly Start = Weekly End − 7 days` (`168h`)**! Persist discovered weekly anchors & live `%` via `log_model_usage.py`.
    - Always track and consider these **5 Weekly Metrics** per pool (`GEMINI` vs. `CLAUDE/GPT`):
      1. **Window Bounds**: **`Week Start`** (`Day 0`) → **`Week End / Reset`** (`Day 7`), plus `Days Elapsed` and `Days Remaining`.
      2. **Baseline Even Daily Allocation**: **`14.3% / day`** (`100% ÷ 7 days`; for `GEMINI` `634.40 cr` weekly limit = **`90.63 cr / day`**, ~`4.1` 5h bursts/day).
      3. **Actual Burn Rate**: **`Weekly Used %` (or `cr`)** and **`Avg Used / Day`** (`Weekly Used ÷ max(1.0, Days Elapsed)` + today's 24h spend).
      4. **Recommended Safe Daily Allocation (Remaining Pace)**:
         **`Safe Daily Budget = Remaining Weekly Quota ÷ Days Remaining`** *(the exact max `%/day` or `cr/day` we can spend each remaining day without hitting `0%` before `Week End`)*.
      5. **Weekly Pacing Guard**:
         - If **`Today's Spend >= Safe Daily Budget`** or **`Safe Daily Budget < 10%/day`** (ahead of weekly curve!), **freeze `1.00x` models on that pool** and either shift to the healthier pool (`GEMINI` ↔ `CLAUDE/GPT`) or run strictly on `Carbon` (`0.25x`) / `Hydrogen` (`0.08x`).
  - **Enforce the Gate Before Starting Work**:
    - Always verify the **true active model** from the latest `PLANNER_RESPONSE.model` in `<appDataDir>/brain/<conversation-id>/.system_generated/logs/transcript.jsonl` (or `log_model_usage.py --conv-id <id>`), never by guessing.
    - **If active model + 5h/Weekly daily budget already match**: Proceed directly.
    - **If over-provisioned (`1.00x` on a `0.25x` task), under-provisioned, or over daily/weekly pace on the active pool**: **Pause before executing** and show a concise **Model & `/usage` Check** (`Active` vs. `Recommended`, 5h `%` + Weekly `Start → End`, `Used/Day` vs. **`Safe Daily Allocation`**, and why), asking *"Switch to `<Model>` to stay within daily/weekly budget, or stay on `<Current>`?"* Upon approval, switch in-place via `swarm(action="model", model="<id>")` (or via the UI selector).
- **Account Quota Pools (`bensookying@gmail.com`)**:
  1. **`GEMINI MODELS` Pool** (`Gemini 4 Argon`, `Gemini 4 Carbon`, `Gemini 4 Hydrogen`, `Gemini 4 Neon`, `Gemini 3.8`):
     - Calibrated 100% Ceilings: **5-Hour Limit = `22.03 cr`** (~`140` Argon turns / `220K` tokens) · **Weekly Limit = `634.40 cr`** (~`3,560` Argon turns / `6.34M` tokens).
  2. **`CLAUDE AND GPT MODELS` Pool** (`Claude Opus 5.5`, `Claude Sonnet 5.5`, `GPT-OSS 120B`):
     - Separate independent 5-Hour and Weekly quota pool! Check exact live % remaining and reset timestamps anytime via `swarm(action="models")`.
- **Smart Subagent Model Routing (`invoke_subagent`)**:
  - **Do NOT spawn write-subagents (`self`) for routine file edits or test runs**; perform file edits and shell commands directly in the main agent thread to avoid UI approval popups.
  - **`flash_lite` (`Gemini 4 Hydrogen` · `0.08x`)**: Read-only `research` subagent for symbol/file/log lookups.
  - **`flash` (`Gemini 4 Carbon` · `0.25x`)**: Read-only `research` subagent for deeper multi-file architecture synthesis.
  - **`pro` (`Gemini 4 Argon` · `1.00x`)**: Heavy multimodal storyboard/video synthesis.
- **Quota Pacing Guard Rails (`25% / 50% / 75% / 95%` 5-Hour Fuel Gauge)**:
  - **🟢 `25%` (Pace Check)** · **🟡 `50%` (Halfway: `/compact` & route research to `flash_lite`/`flash`)** · **🟠 `75%` (Pool-Swap Gate if >45m left)** · **🔴 `95%` (Hard Reserve for OKF `/wrapup` & `git push`)**.
- **Model-vs-Task Study & Quota Logging (`~/knowledge/model_usage_log.md` + `~/knowledge/model_study.jsonl`)**:
  - Run `python3 ~/knowledge/scripts/log_model_usage.py --task "<Task Name>" --category <audit|bugfix|feature|e2e-test|refactor|marketing|docs|multimodal|general> --outcome <1-shot|minor-fix|rework|in-progress>` (`python` on Windows) to record per-task telemetry and refresh `~/knowledge/model_usage_log.md` (`--study-summary` to compare models by category).

## Git Hygiene, Public Repo Clarity & Windows Handoffs
- **Meaningful Multi-Line Git Commit Messages**: Never write terse one-line commit messages. Always use a conventional subject (`feat/fix/refactor/docs(scope): summary`) plus a concise multi-line body explaining **Why** the change was made and bulleted **Changes**.
- **Public-Facing Repo Folder Naming**: Keep internal OKF v0.2 frontmatter inside markdown docs, but in **public open-source repositories** prefer universally intuitive folder names (`docs/` instead of `knowledge/`, `screenshots/` instead of `receipts/` for walkthrough visuals, and flat top-level `kebab-case` folders without spaces).
- **Windows UAC Elevation & Short One-Liners**: On Windows, never pass `--silent` to `winget install` for apps installing to `C:\Program Files\` (fails with `exit code 50 / 0x80070032` in non-admin shells). Instead, give the user a short, non-wrapping interactive one-liner (e.g., `winget install RedHat.Podman`), ask them to approve the UAC prompt, and resume once confirmed.

## Natural Language Convenience Commands
- **"shut it down"**: Automatically execute `./stop_app.sh` in the project root to gracefully force-stop the app, power off the Android emulator via `adb emu kill`, and stop idle Gradle daemons.
- **"start the app" / "launch the app"**: Automatically execute `./run_app.sh` in the project root to boot the emulator and launch `flutter run`.
- **"check fb comments" / "check page queue" / "fb page insights"**: Use `mcp-fb-page` (`fb_unanswered_comments`, `fb_queue_manage`, `fb_page_insights`) from the `fb-community-manager` plugin.
