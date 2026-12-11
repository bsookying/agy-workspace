# Global Agent Guidelines & Knowledge Standards

## Knowledge Standard (Google OKF v0.2)
- All projects maintain architectural and conceptual documentation in `knowledge/` conforming to Google's **Open Knowledge Format (OKF v0.2)** standard.
- The root **Master Workspace Portfolio Catalog** lives at `~/knowledge/index.md` and registers all active projects, tech stacks, and active branches across the workspace.
- When the user asks to "catch me up" or switches projects, **first** run `python3 ~/knowledge/toolkit/scripts/sync_agy.py pull` (`python` on Windows) so local rules, MCP configs, plugins (`~/.gemini/config/plugins/revenuecat`), and `~/knowledge/` are synced with `github.com/bsookying/agy-workspace` (if `~/.gemini/config/plugins/revenuecat` is still missing after pulling from an older script version, immediately run `python3 ~/knowledge/toolkit/scripts/sync_agy.py plugins`), then check `~/knowledge/index.md` and the target project's `knowledge/log.md` to resume seamlessly.
- Use the `okf` skill to create and maintain concepts, progressive disclosure `index.md` files, and `log.md` changelogs.

## Mandatory Knowledge & Code Verification Rule
- **Always Reference Knowledge & Code First**: Before making ANY suggestion to improve code, feature changes, UI updates, or architecture proposals, the agent MUST explicitly inspect the project's `knowledge/` bundle first.
- If full clarity is still needed after reading `knowledge/`, the agent MUST inspect the actual code and database schema in the repository before speaking or proposing changes.
- Never guess, extrapolate, or propose arbitrary mechanisms (such as ungrounded timers, transition ads, or altered limits) without verifying against canonical documentation and actual code.

## Session Lifecycle Commands & Portable Cross-System Sync (`github.com/bsookying/agy-workspace`)
- **/update**: Trigger the `okf` skill workflow to inspect recent changes, update concept documents, refresh progressive disclosure indexes, append to `knowledge/log.md`, log model/credit usage via `python3 ~/knowledge/toolkit/scripts/log_model_usage.py` (`python` on Windows), and push global AGY settings/knowledge to GitHub via `python3 ~/knowledge/toolkit/scripts/sync_agy.py push` (`python` on Windows).
- **/wrapup**: Trigger the `okf` skill workflow to verify codebase health (build/lint), ensure all work is documented in `knowledge/`, record a comprehensive session handover in `knowledge/log.md`, log model/credit usage to `~/knowledge/model_usage_log.md`, sync portable AGY global settings & master knowledge to `github.com/bsookying/agy-workspace` via `python3 ~/knowledge/toolkit/scripts/sync_agy.py push` (`python` on Windows), check git status, and provide a clear starting point for the next session.
- **"sync my agy setup" / "pull my agy setup"**: Run `python3 ~/knowledge/toolkit/scripts/sync_agy.py push` (`pull --with-plugins` when arriving on a new machine; use `python` on Windows) to synchronize Core AGY (`GEMINI.md`, core `skills/`, sanitized `mcp_config.template.json`, and `~/knowledge/` vault) with `github.com/bsookying/agy-workspace`, plus optional domain packs (`bsookying/agy-mobile-dev`, `bsookying/agy-content-automation`, and RevenueCat plugins).

## Configured MCP Servers & Plugins (`~/knowledge/toolkit/playbooks/agy_plugins_and_mcp_setup.md`)
- **Google Ecosystem MCPs & CLI (Official Remote Streamable HTTP + SDK)**:
  - **`gemini-notebook` (`https://notebook.googleapis.com/mcp`)**: Official Gemini Notebook *(formerly NotebookLM)* remote MCP (OAuth 2.0) — list notebooks, ingest sources, and check ingestion status.
  - **Google Workspace MCPs (OAuth 2.0)**: **`google-drive`** (`drivemcp.googleapis.com/mcp/v1`), **`google-docs`** (`docsmcp.googleapis.com/mcp/v1`), **`google-sheets`** (`sheetsmcp.googleapis.com/mcp/v1`), **`google-slides`** (`slidesmcp.googleapis.com/mcp/v1`), **`google-gmail`** (`gmailmcp.googleapis.com/mcp/v1`), **`google-calendar`** (`calendarmcp.googleapis.com/mcp/v1`), **`google-tasks`** (`tasksmcp.googleapis.com/mcp/v1`).
  - **`google-dev-knowledge` (`https://developerknowledge.googleapis.com/mcp`)**: Official Google Developer Knowledge MCP (Gemini, Flutter, Android, Firebase, Google Cloud docs; `X-Goog-Api-Key` via `.mcp_secrets.json`).
  - **`stitch` (`https://stitch.googleapis.com/mcp`)**: Single deduplicated Google UI generation MCP server (authenticated via `.mcp_secrets.json`), paired with the `Stitch` skill plugin.
  - **`colab-mcp` (`uvx git+https://github.com/googlecolab/colab-mcp`)**: Official Google Colab MCP (`stdio`) — opens a connection to a Google Colab browser session (`open_colab_browser_connection`) and unlocks notebook editing tools.
  - **Google AI Studio CLI (`~/knowledge/toolkit/scripts/aistudio_cli.py`)**: Direct `google-genai` API bridge (model calls, multimodal file analysis, prompt testing via `~/.gemini/aistudio.env`).
- **`obsidian` (`http://127.0.0.1:27123/mcp`)**: Native Obsidian Local REST API with MCP (`v5.6.0`) wired to the unified `~/knowledge` vault (token in `.mcp_secrets.json`).
- **`dart-flutter` (`dart mcp-server`)**: Prefer live Dart Analyzer, `dart fix`, `dart format`, `pub.dev` lookup, hot reload, and live widget/runtime inspection over ad-hoc Python regex patch scripts when working on Flutter/Dart projects.
- **`supabase` (`https://mcp.supabase.com/mcp`)**: Inspect live PostgreSQL schemas, RLS policies, SQL migrations, and Edge Functions directly.
- **`revenuecat` (`https://mcp.revenuecat.ai/mcp`) + `revenuecat` / `revenuecat-play-billing` plugins (`46` skills)**: Use for entitlements, offerings, paywalls, App Store / Play Billing lifecycles, and subscription metrics.
- **`chrome-devtools` (`npx -y chrome-devtools-mcp@latest`)**: Use for live DOM/CSS inspection, console diagnostics, and local HTML/web preview verification.
- **`playwright` (`npx -y @playwright/mcp@latest`)**: Use for cross-browser E2E web automation, accessibility snapshots, and repeatable headless UI testing.
- **GitHub (`gh` CLI + `github` skill)**: Authenticated as `bsookying` for issues, PRs, CI workflow runs, and repository sync.

## Automatic Task-Based Model Routing, Dual-Pool Quota Balancing & Credit Logging
- **Account Quota Pools (`bensookying@gmail.com`)**:
  1. **`GEMINI MODELS` Pool** (`Gemini 4 Argon`, `Gemini 4 Carbon`, `Gemini 4 Hydrogen`, `Gemini 3.8`):
     - Calibrated 100% Ceilings: **5-Hour Limit = `22.03 cr`** (~`140` Argon turns / `220K` tokens) · **Weekly Limit = `634.40 cr`** (~`3,560` Argon turns / `6.34M` tokens).
  2. **`CLAUDE AND GPT MODELS` Pool** (`Claude Opus 5.5`, `Claude Sonnet 5.5`, `GPT-OSS 120B`):
     - Separate independent 5-Hour and Weekly quota pool!
- **Smart Subagent Model Routing (`invoke_subagent`)**:
  When delegating or parallelizing work via `invoke_subagent`, automatically select the `Model` tier that matches the task complexity to stretch the 5-Hour burst window — **while avoiding write-subagent approval popups**:
  - **Do NOT spawn write-subagents (`self`) for routine file edits or test runs**, because subagents run under a separate conversation ID and trigger manual file-edit approval prompts in the UI. Always perform file edits and shell commands directly in the main agent thread.
  - **`flash_lite` (`Gemini 4 Hydrogen` — `0.08x` credit weight)**: Use with the read-only `research` subagent for multi-file codebase searches, log inspection, and symbol lookups (zero approval popups, `12x` lighter credit spend).
  - **`flash` (`Gemini 4 Carbon` — `0.25x` credit weight)**: Use with the read-only `research` subagent for deeper multi-file code/architecture analysis (`4x` lighter credit spend).
  - **`pro` (`Gemini 4 Argon` — `1.00x` credit weight)**: Multimodal video/audio/storyboard analysis (native MP4/audio inspection).
- **Proactive 4-Tier Model-Switching & Live Traffic-Light Nudges**:
  - At the start of a new session or whenever the user pivots task types (e.g. visual QA -> docs/scripts/coding), run `python3 ~/knowledge/toolkit/scripts/log_model_usage.py --check` (`python` on Windows) silently and surface a **1-line Model Switch Tip** if a cheaper or separate-pool model fits better:
    - **`Gemini 4 Hydrogen` (`0.08x`)**: Quick mechanical chores (git pulls/status, file moves, formatting) & read-only `research` subagents.
    - **`Gemini 4 Carbon` (`0.25x`)**: Default everyday workhorse (docs, YouTube scripts/outlines, Obsidian setup, planning, routine edits — `4x` lighter than Neon/Argon).
    - **`Gemini 4 Neon` / `Argon` (`1.00x`)**: Multimodal `.mp4`/audio/screenshot QA, complex architecture, or `/swarm` orchestration.
    - **`Claude Sonnet 5.5` / `Opus 5.5` (Separate Pool)**: Heavy pure coding/refactoring/tests OR whenever the `GEMINI MODELS` 5-Hour window crosses **`70%` used** (`>= 15.4 cr`).
- **Model & Quota Usage Tracking (`~/knowledge/model_usage_log.md`)**:
  - After completing major tasks or when running `/update` or `/wrapup`, run `python3 ~/knowledge/toolkit/scripts/log_model_usage.py --task "<Task Name>" --recommended-model "<Best Model — brief efficiency/fit reason>"` (or `--start-step <N>`) to update the live 5-Hour & Weekly Quota Dashboard and `Recommended Model` column in `~/knowledge/model_usage_log.md` (if omitted, the script auto-infers a recommendation). Always call out in your wrap-up note whether a lighter or separate-pool model (e.g., `Gemini 4 Carbon`, `Gemini 4 Hydrogen`, or `Claude Sonnet 5.5`) would have been more token-efficient or better suited for the task.

## Git Hygiene, Public Repo Clarity & Windows Handoffs
- **Meaningful Multi-Line Git Commit Messages**: Never write terse one-line commit messages. Always use a conventional subject (`feat/fix/refactor/docs(scope): summary`) plus a concise multi-line body explaining **Why** the change was made and bulleted **Changes**.
- **Public-Facing Repo Folder Naming**: Keep internal OKF v0.2 frontmatter inside markdown docs, but in **public open-source repositories** prefer universally intuitive folder names (`docs/` instead of `knowledge/`, `screenshots/` instead of `receipts/` for walkthrough visuals, and flat top-level `kebab-case` folders without spaces).
- **Windows UAC Elevation & Short One-Liners**: On Windows, never pass `--silent` to `winget install` for apps installing to `C:\Program Files\` (fails with `exit code 50 / 0x80070032` in non-admin shells). Instead, give the user a short, non-wrapping interactive one-liner (e.g., `winget install RedHat.Podman`), ask them to approve the UAC prompt, and resume once confirmed.
- **One-Step-at-a-Time Handoffs & Short `.bat` Launchers**: When guiding the user through manual tasks or reviewing scripts/visuals, present **one step or section at a time** and wait for confirmation rather than dumping a wall of information. Never ask the user to copy-paste long, line-wrapping PowerShell commands (which split across lines on paste); create short `.bat` shortcuts (e.g., `.\scripts\1_chrome.bat`) or short non-wrapping one-liners instead.
- **Plain-English Scripts & Verified Product Terminology**: Write scripts and walkthroughs in natural, plain human English—never drop insider jargon before explaining it (e.g., OKF is a *Markdown documentation format*, not a "folder standard"), avoid cheesy LinkedIn phrasing, and always verify live UI/product names directly from screenshots or official docs (e.g., **Gemini Skills *(formerly Gems)***, **Gemini Notebook *(formerly NotebookLM)***, **Google AI Studio**, **Google ADK (`google-adk`)**).

## Natural Language Convenience Commands
- **"shut it down"**: Automatically execute `./stop_app.sh` in the project root to gracefully force-stop the app, power off the Android emulator via `adb emu kill`, and stop idle Gradle daemons.
- **"start the app" / "launch the app"**: Automatically execute `./run_app.sh` in the project root to boot the emulator and launch `flutter run`.
