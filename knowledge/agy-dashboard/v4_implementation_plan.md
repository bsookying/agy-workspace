---
okf_version: "0.2"
type: Implementation Plan
title: "AGY Dashboard v4 — Embedded Terminal Cockpit & Live Control Plan"
description: Phased, model-routed architecture and implementation plan for AGY Dashboard v4 (zero-dependency embedded AGY PTY terminal, Cockpit mode, Stream-Safe live scrubbing, and native agy CLI live controls).
tags: [agy-dashboard, v4, terminal, pty, websocket, sse, mcp, okf]
status: approved
updated: 2026-12-12
---

# AGY Dashboard v4 — Embedded Terminal Cockpit & Live Control Plan

> **Repository:** `C:\Users\benso\source\repos\agy-dashboard` (`github.com/learnaiwithhappy/agy-dashboard`)
> **Baseline:** `v3.0.0` (`4c5bb91`) · **Design System:** [DESIGN.md](./DESIGN.md) (*Obsidian Focus — CVD-Safe*, Stitch `6512477605481222129`)

---

## 1. North Star & Architecture Summary

Every surface in `v4` continues to pass the **"So what?" test**:
1. **What does this mean for me?** (plain-English headlines, `ⓘ` tooltips, Glossary drawer)
2. **Is this good or bad?** (CVD-safe `✓` Cyan-Teal / `▲` Bright Gold / `◆` Vermilion-Rose chips + `70%` / `85%` gauge ticks)
3. **What should I do next?** (one concrete action — now closing the loop from **"Copy Prompt"** to **1-click `"▶ Send to Terminal"`** inside a zero-install local Command Center)

**Core Architectural Guardrails:**
- **100% Zero-Install Clone-and-Run:** Continues working out of the box via `python agy_dashboard.py --serve` or `launch.bat` (`Python 3 stdlib` + vendored local MIT frontend assets, zero `pip` / `npm` install steps, strict local CSP).
- **Accessible by Construction:** Strictly honors all *Obsidian Focus (CVD-Safe)* tokens, focus rings, luminance-separated status glyphs, and threshold ticks in [`DESIGN.md`](./DESIGN.md).
- **Loopback-Only Defense in Depth:** All live terminal, write, audio, and SSE surfaces bind to `127.0.0.1` and enforce strict `Host`, `Origin`, per-launch `X-AGY-Token`, and single-use `ws_ticket` checks.

---

## 2. Locked `/grill-me` Decisions (Q1–Q9 — 2026-12-12)

1. **Q1 — Layout & Cockpit Mode:**
   - Resizable **Split-Pane Terminal Drawer** accessible across any of the 6 tabs (`>_ Terminal` header toggle + `` Ctrl+` `` shortcut).
   - 1-click **Expand to Cockpit** mode switching into a 3-column IDE layout: live **Fuel & Whiteboard HUD** on the left, interactive **AGY Terminal** dead-center, and live **Coach / Swarm Trace / Skills quick-stage** on the right.
2. **Q2 — Zero-Install Packaging:**
   - Vendor MIT-licensed `xterm.js`, `xterm-addon-fit.js`, and `xterm.css` locally under `web/vendor/` (no CDN, preserving strict local CSP).
   - Implement a pure Python 3 stdlib cross-platform PTY bridge (`pty_bridge.py`: Windows `CreatePseudoConsole` / `ResizePseudoConsole` / `ClosePseudoConsole` via `ctypes.windll.kernel32`, macOS/Linux `pty.openpty()` + `fcntl.ioctl(TIOCSWINSZ)`).
   - Implement a pure Python 3 stdlib RFC 6455 loopback WebSocket handler (`ws_stdlib.py`).
3. **Q3 — Process & Network Security Boundary:**
   - **AGY-Only Process Allowlist:** `pty_bridge.py` resolves `agy` (`shutil.which("agy")`, `%LOCALAPPDATA%\agy\bin\agy.exe`, `~/.local/bin/agy`) and spawns **only** the `agy` binary — never `powershell.exe`, `cmd.exe`, `bash`, or arbitrary shell commands, and **never** permits `--dangerously-skip-permissions`.
   - **8-Step Loopback & Ticket Gate:** Server binds strictly to `127.0.0.1`. `POST /api/terminal/session` passes the existing 7-step `Host` / `Origin` / JSON / `16 KB` / `X-AGY-Token` gate, validates enum/UUID launch arguments and an existing workspace directory (restricted to `~` or discovered/configured repo roots), and mints a **single-use, 30-second random `ws_ticket`**. `GET /api/terminal/ws?session=<id>&ticket=<ticket>` re-verifies loopback client IP, `Host`, and `Origin` before consuming the one-shot ticket and completing `101 Switching Protocols`.
   - **Idle-Until-Clicked & Kill-Switch:** Zero PTY processes spawn at server startup; sessions launch only when the user clicks **"Start AGY"**. Passing `--no-terminal` disables all `/api/terminal/*` routes (`403 terminal_disabled`). `--snapshot` strips all tokens/tickets and hides live terminal controls behind an `"Offline Snapshot"` badge.
4. **Q4 — Multi-Session Tabs & Launch Bar:**
   - Up to `MAX_TERMINAL_SESSIONS = 3` concurrent tabbed AGY sessions.
   - Each tab provides a **Launch Bar** with:
     - **Workspace Picker:** `~` plus all discovered Git repositories from `collect_git_health()`.
     - **Session Mode:** `New Session`, `Continue Latest (-c)`, or `Resume Session (--conversation <uuid>)` (wired to a new **"Resume in Terminal"** button on Coach Session Story cards).
     - **Optional Launch Presets:** Model (`--model`, validated against `agy models` / known allowlist), Execution Mode (`--mode`: `default` / `plan` / `accept-edits` / `auto`), and Effort (`--effort`: `low` / `medium` / `high` / `xhigh` / `max`), plus Reconnect / Stop Session controls.
5. **Q5 — `"▶ Send to Terminal"` Safe Staging & Quick-Slash Bar:**
   - Clicking **`▶ Send to Terminal`** on any Coach Playbook card, Session *Try* chip, Guided Tip of the Day, Skill card/modal, MCP Starter Prompt, or Whiteboard `/compact` CTA opens/focuses the active terminal tab (or prompts to start one) and **writes the prompt text into AGY's input buffer without sending `\r`/`\n`**, letting the user review or edit before pressing `Enter`.
   - A **Quick-Slash Chip Bar** (`/compact`, `/plan`, `/grill-me`, `/wrapup`, `/usage`) sits directly above the terminal canvas.
6. **Q6 — Stream-Safe Mode for Live Terminal & Branches:**
   - **Equal-Length Live PTY Masking:** When `Stream-Safe: ON`, PTY output chunks pass through a column-preserving scrubber that replaces the OS username (e.g., `benso` → `user_`, exact same character length) and email addresses with equal-length masked strings so ANSI TUI cursor coordinates and box-drawing borders (`│`) never misalign.
   - **1-Click Blur Curtain:** Terminal header includes an instant **Blur Terminal** privacy curtain toggle (`filter: blur(10px)`) for extra safety on live streams.
   - **Custom Git Branch Masking:** Add `maskBranchName(branch, idx)` in `web/js/util.js` so non-`main`/`master` branches (e.g. `feature/...`) render as `feature/branch-N` when `Stream-Safe: ON`.
7. **Q7 — Track 2 Native `agy` CLI Live Controls:**
   1. **1-Click Live Quota Sync (`POST /api/quota/sync` → `agy usage --json`):** Implemented via an async/cached `QuotaSyncCache` (10-minute TTL) in `agy_cli.py`. **Critical pitfall avoided:** `agy usage --json` boots AGY's Go language server (`CreateLanguageServerAndServe`), so it must **never** run inside synchronous `/api/refresh`; it runs only on explicit `"Sync Live Quota"` click (or non-blocking background refresh) and updates live 5h & weekly % remaining + reset timers for both `GEMINI MODELS` and `CLAUDE AND GPT MODELS`, keeping manual `Calibrate` as the offline fallback.
   2. **Safe MCP & Plugin Enable/Disable Toggles (`mcp.toggle`, `plugin.toggle` in `actions.py`):** Preview → byte-exact `.bak` backup of `~/.gemini/config/mcp_config.json` / plugin config → run `agy mcp enable|disable <server>` or `agy plugin enable|disable <name>` → record in `actions.jsonl` → 1-click Undo. **Never** reads or exposes `.mcp_secrets.json` or MCP `env`/`headers`/`args`.
   3. **Idle Conversation Disk Compactor (`conversations.compact` in `actions.py`):** Surfaces idle brain/conversation disk usage via `agy conversations list` + preview via `agy conversations compact --dry-run`, compacts via `agy conversations compact --yes <id...>`, and wires 1-click Undo to `agy conversations compact --undo <id...>`.
   4. **Real-Time SSE HUD Stream (`GET /api/events` in `sse_watcher.py`):** Stdlib `text/event-stream` watcher polling `mtime`/`size` of the active `transcript.jsonl` and `~/.agy-dashboard/` every `1.0s` (loopback `Host` gated, debounced) so Whiteboard, Fuel, Swarm Traces, and Co-Pilot nudges refresh automatically right after each turn finishes.
8. **Q8 — Non-Intrusive Live Co-Pilot Bar:**
   - Polite status strip (`aria-live="polite"`, never steals keyboard focus, 1-click muteable per rule) above the terminal surfacing:
     - `▲ Whiteboard >= 70%` / `◆ >= 85%` → 1-click `Stage /compact`
     - `▲ 5h Burst Pool >= 70%` → dual-pool switch nudge (honoring the `< 50%` weekly reserve guard)
     - `💡 Active-session tool-error loop` → 1-click `Stage Coach Fix`
9. **Q9 — Design-First Phased Rollout:**
   - Stitch mockups & `DESIGN.md` Section 6 first (**Phase 4A**), followed by **v4.1** → **v4.2** → **v4.3** → **v4.0.0**.

---

## 3. File & Module Map (`C:\Users\benso\source\repos\agy-dashboard`)

| Module / Asset | Status | Purpose & Boundaries |
|---|---|---|
| `pty_bridge.py` | **New** (stdlib) | `ConPtySession` (Windows `ctypes` `CreatePseudoConsole`), `PosixPtySession` (`pty.openpty`), `TerminalSessionManager` (max 3 sessions, `agy`-only argv builder, idle reaper, equal-length Stream-Safe scrubber). |
| `ws_stdlib.py` | **New** (stdlib) | RFC 6455 handshake (`Sec-WebSocket-Accept` SHA-1), text/binary/ping/pong/close frame codec, payload size cap (`64 KB`). |
| `agy_cli.py` | **New** (stdlib) | `resolve_agy_binary()`, `QuotaSyncCache` (`agy usage --json`), `list_agy_models()`, `list_idle_conversations()`, `run_mcp_toggle()`, `run_plugin_toggle()`, `run_conversations_compact()`. |
| `sse_watcher.py` | **New** (stdlib) | `TranscriptSseHub` managing `GET /api/events` subscribers and debounced `transcript.jsonl` + `~/.agy-dashboard/` change notifications. |
| `actions.py` | **Extend** | Allowlisted `mcp.toggle`, `plugin.toggle`, and `conversations.compact` actions with preview diffs, `.bak` / `--undo` rollback, and `actions.jsonl` history. |
| `agy_dashboard.py` | **Extend** | `--no-terminal` CLI flag, `ws://127.0.0.1:* ws://localhost:*` in `CSP_HEADER` `connect-src`, `/api/terminal/{session,resize,close,ws}`, `POST /api/quota/sync`, `GET /api/conversations/idle`, `GET /api/events`, and `SNAPSHOT_JS_ORDER` updates (no-oping live terminal sockets in `--snapshot` with zero duplicate top-level IIFE function names). |
| `web/vendor/` | **New** (vendored MIT) | Local `xterm.js`, `xterm-addon-fit.js`, and `xterm.css`. |
| `web/js/terminal.js` | **New** (`tm*`-prefixed) | Multi-tab terminal drawer, Cockpit controller, Launch Bar, Quick-Slash chips, Co-Pilot bar, Blur Curtain, and `▶ Send to Terminal` staging helpers. |
| `web/index.html`, `web/css/*`, `web/js/*` | **Extend** | Drawer/Cockpit layout shell, `maskBranchName()` in `util.js`, `▶ Send to Terminal` & `Resume in Terminal` buttons across `home.js`, `coach.js`, `skills.js`, `mcp.js`, Live Quota Sync & Idle Compactor triggers on `usage.js`/`home.js`, MCP/Plugin toggles on `mcp.js`, SSE listener in `main.js`. |

---

## 4. Model-Routed Milestones, Quota Pools & Phase Checkpoints

> **Quota Guardrail:** Because the `CLAUDE AND GPT MODELS` weekly pool has `< 50%` remaining with ~6 days until reset while `GEMINI MODELS` has ~75% remaining, default all phases below to the **`GEMINI MODELS`** pool unless Gemini 5h burst crosses `70%`.

### 🎨 Phase 4A — Stitch Mockups & `DESIGN.md` v4 Addendum — ✅ Complete (2026-12-12)
- **Model:** **`Orchestrator (Neon)`** or **`Gemini 4 Neon`** (`GEMINI MODELS` pool — strongest visual layout & accessibility taste while protecting Claude weekly reserve).
- **Deliverables:**
  1. Generated 2 Stitch screens in project `6512477605481222129` (`assets/206efeab751548ab852602dbaa328235`):
     - *Screen 1 (`screens/e54a4dbdf75c4443b23652f1f9802ce5`, `2560×2072`):* Split-Pane Terminal Drawer + Co-Pilot Bar + Quick-Slash Chips docked alongside Home.
     - *Screen 2 (`screens/1e07db99bd2d46f9b5010c46d4f4e19c`, `2560×2048`):* Full 3-Column Cockpit Mode (left Fuel & Whiteboard HUD, center interactive AGY Terminal + Launch Bar, right Coach / Swarm Trace / Skills quick-stage).
  2. Audited CVD-safe contrast, 2-row header clearance, `#FFFFFF` CTA ink on Electric Indigo, and glyph-only status badges.
  3. Appended **Section 6 (Embedded Terminal Drawer, Cockpit & Co-Pilot Bar)** to [`DESIGN.md`](./DESIGN.md).
- **Checkpoint:** Run Phase-Boundary Ritual (`log.md`, OKF, `log_model_usage.py`, `sync_agy.py push`) → stop for **Orchestrator (Carbon)**.

### ⚙️ Milestone v4.1 — Zero-Dep PTY + Loopback WebSocket Engine & Security Gate — ✅ Complete (2026-12-12, uncommitted)
- **Model:** Built on **`Claude Opus 5.5`** (user chose max-craft over efficiency for the Win32 `ctypes` / RFC 6455 layer).
- **Delivered:**
  1. `pty_bridge.py` — Windows ConPTY via `ctypes` (incl. exit-watcher thread so the reader sees EOF on natural exit, `STARTF_USESTDHANDLES` so the child binds to the pseudoconsole, off-thread `ClosePseudoConsole`), POSIX `pty.openpty()`, `agy`-only resolver (rejects non-`agy`/`agy.exe` names incl. `.cmd`), closed argv allowlist, `TerminalSessionManager` (3-session cap, home/repo workspace allowlist, 30s single-use tickets, 200K-char scrollback replay, at-most-one viewer), and column-preserving `StreamSafeScrubber` + `TerminalStreamer` (holds back partial name/email tails across chunks, flushes after 60 ms idle).
  2. `ws_stdlib.py` — RFC 6455 handshake, masked client frames required, 64 KB frame / 256 KB message caps, ping/pong, fragmentation, close handshake.
  3. `agy_dashboard.py` — `GET /api/terminal/{status,ws}`, `POST /api/terminal/{session,ticket,close}`, `--no-terminal` kill-switch, CSP `connect-src 'self' ws://127.0.0.1:* ws://localhost:*`, shutdown of all PTYs on exit.
  4. `tests/test_terminal_v41.py` — 23 tests (codec, allowlist, resolver, scrubber, manager, HTTP/WS gate, real ConPTY smoke).
- **Deviations from plan:** Resize travels over the WebSocket (`{"type":"resize"}`) instead of a separate `/api/terminal/resize` route; added `POST /api/terminal/ticket` so the Reconnect button can mint a fresh one-shot ticket.
- **Verified:** `77/77` tests pass; real-socket end-to-end (TCP + WebSocket + ConPTY child) confirmed upgrade, output, stage-without-Enter, Stream-Safe masking, and exit-code delivery — and caught a real bug (101 was sent as `HTTP/1.0`, which browsers reject), now fixed and pinned by a test.

### ⚙️ Milestone v4.2 — Split-Pane Drawer, Cockpit Mode, Co-Pilot Bar & `▶ Send to Terminal` UI — ✅ Complete (2026-12-12, `8f5067a`)
- **Model:** **`Gemini 4 Neon`** (`GEMINI MODELS` pool — UI/CSS composition + `DESIGN.md` §6 visual/accessibility verification while protecting Claude weekly reserve).
- **Delivered:**
  1. Vendored MIT `@xterm/xterm@5.5.0` (`xterm.js`, `xterm.css`, `XTERM_LICENSE.txt`) and `@xterm/addon-fit@0.10.0` (`xterm-addon-fit.js`) into `web/vendor/`.
  2. Built `web/js/terminal.js` (`tm*`-prefixed top-level helpers/bindings so `--snapshot` IIFE bundling stays collision-free) supporting resizable Split-Pane Drawer (`` Ctrl+` `` + drag/keyboard separator), 3-Column Cockpit Mode (`270px` / `minmax(460px, 1fr)` / `310px`), up to `3` concurrent session tabs, single-row Launch Bar (Workspace, New/Continue/Resume UUID, Model, Execution Mode, Effort, Reconnect, Stop), Quick-Slash chip bar, Blur Curtain (`blur(10px)`), Non-Intrusive Co-Pilot Bar (`aria-live="polite"` + mute/unmute), and dynamic `--header-h` sync (`tmSyncHeaderHeight()`).
  3. Wired `▶ Send to Terminal` / `▶ Stage` (never appends `\r`/`\n`) + `▶ Resume in Terminal` (`conversation_id` emitted by `collectors.py`) across `home.js`, `coach.js`, `skills.js`, `mcp.js`, `ui.js`, and `main.js`, and added `maskBranchName()` in `web/js/util.js` (used in `repos.js`).
  4. Updated `agy_dashboard.py` (`SNAPSHOT_JS_ORDER` + `render_page(inline=True)` stripping `/static/vendor/*` tags) so offline `--snapshot` hides live terminal controls cleanly behind `▲ Offline Snapshot` with zero duplicate top-level functions.
  5. Added `tests/test_terminal_ui_v42.py` (5 tests) — **`82/82`** total unittest pass, `--snapshot` builds cleanly (`3856.7 KB`), and Playwright live check (`1280×800` & `1440×900`, Dark & Light, Stream-Safe ON) verified `0` console/CSP errors and zero header/footer collisions.
- **Checkpoint:** Run Phase-Boundary Ritual (`log.md`, OKF, `log_model_usage.py`, `sync_agy.py push`) → stop for **Orchestrator (Carbon)** (`Milestone v4.3`).

### ⚙️ Milestone v4.3 — Native `agy` CLI Live Control & Real-Time SSE Watcher — ✅ Complete (2026-12-12, `51609b0`)
- **Model:** **`Orchestrator (Carbon)`** (`GEMINI MODELS` pool — Carbon Planner + Hydrogen Executor).
- **Delivered:**
  1. Built `agy_cli.py`: `QuotaSyncCache` (`POST /api/quota/sync` → `agy usage --json`, 10-min TTL, 25s timeout, `live_quota_sync.json` cache, never blocking `/api/refresh`), `overlay_live_quota()`, `list_agy_models()`, `list_idle_conversations()`, `run_mcp_toggle()`, `run_plugin_toggle()`, and `run_conversations_compact()`.
  2. Built `sse_watcher.py`: `TranscriptSseHub` powering `GET /api/events` (loopback Host / IP / `Sec-Fetch-Site` / Origin gated, 1.0s debounced `transcript.jsonl` + `~/.agy-dashboard/` poller) and wired `EventSource` auto-refresh (`✓ Live · SSE`) in `web/js/main.js`.
  3. Extended `actions.py` with allowlisted `mcp.toggle`, `plugin.toggle` (byte-exact `.bak` backup + 1-click Undo; never reads `.mcp_secrets.json` or exposes `env`/`headers`/`args`), and `conversations.compact` (`--dry-run` preview with home-path masking + `--yes` apply + `--undo` rollback).
  4. Extended `collectors.py` (cached live quota overlay + plugin enabled status) and `agy_dashboard.py` (`POST /api/quota/sync`, `GET /api/conversations/idle`, `GET /api/events`, clean `sse_hub.shutdown()`).
  5. Wired `Sync Live Quota`, `Idle Conversation Disk Compactor`, `Disable/Enable` MCP & Plugin toggles, Orchestrator model presets, and SSE badge into `home.js`, `usage.js`, `mcp.js`, `terminal.js`, `actions.js`, `state.js`, `index.html`, and `components.css`.
  6. Added `tests/test_live_control_v43.py` (9 tests) → **`91/91`** total unittest pass (`17.696s`), `--snapshot` built cleanly (`3870.9 KB`), live daemon restarted on `http://127.0.0.1:8765/` (`task-2514`), Playwright verified `✓ Live · SSE`, all v4.3 controls, and `0` console/warning messages.
- **Checkpoint:** Run Phase-Boundary Ritual (`log.md`, OKF, `log_model_usage.py`, `sync_agy.py push`) → stop for **Orchestrator (Neon)** (`Release v4.0.0`).

### 🎨 Release v4.0.0 — Visual & A11y Audit, Docs, Screenshots & Tag
- **Model:** **`Orchestrator (Neon)`** (or **`Orchestrator (Carbon)`** if quota-conserving, `GEMINI MODELS` pool).
- **Deliverables:**
  1. Run full `unittest` suite across all v3 + v4 test files + `--snapshot` build check.
  2. Launch live server on `127.0.0.1:8765` and verify via Playwright across Split-Pane Drawer, Cockpit Mode, all 6 tabs, Dark & Light themes, keyboard navigation, and `Stream-Safe: ON` (`0` console/CSP errors).
  3. Refresh `docs/screenshots/*.png` (including `cockpit.png`), update `README.md`, `docs/index.md`, `docs/roadmap.md`, `~/knowledge/agy-dashboard/log.md`, and `~/knowledge/index.md`.
  4. Multi-line conventional git commits + annotated tag `v4.0.0` pushed to `learnaiwithhappy/agy-dashboard`, followed by `log_model_usage.py` and `sync_agy.py push`.

---

## 5. Verification & Security Test Matrix

### Automated Test Command
```powershell
& "C:\Users\benso\AppData\Local\Python\bin\python.exe" -m unittest discover -s "C:\Users\benso\source\repos\agy-dashboard\tests" -v
```
*(All 54 existing v3 tests across `test_coach.py`, `test_collectors_ctx.py`, `test_static.py`, `test_actions.py`, `test_coach_v32.py`, `test_skills_v33.py`, `test_repos_mcp_v34.py`, and `test_v30_release.py` must remain untouched and passing.)*

### Mandatory v4 Security & Integrity Checks
- **Host / Origin / Token Gate:** Bad `Host` → `403`; foreign `Origin` on POST or WS upgrade → `403`; missing/invalid `X-AGY-Token` → `403`.
- **WebSocket Tickets:** Replayed or expired (> 30s) `ws_ticket` on `/api/terminal/ws` → `403`.
- **Kill-Switch:** Server started with `--no-terminal` rejects all `/api/terminal/*` routes with `403 terminal_disabled`.
- **Strict Process & Workspace Allowlist:** Non-allowlisted flags (`--dangerously-skip-permissions`, shell metacharacters, unknown flags) or workspace paths outside `~` / configured repo roots → `400`/`403`.
- **Concurrency & Scrubbing:** 4th concurrent session tab → `409 max_sessions`; equal-length Stream-Safe scrubber preserves exact string character length for username & emails so ANSI box-drawing borders stay aligned.
- **Secret Hygiene:** `.mcp_secrets.json` and MCP `env` / `headers` / `args` values are never read, cached, or returned by any collector, CLI wrapper, or action endpoint.
