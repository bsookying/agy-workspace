---
okf_version: "0.2"
type: Concept Document
title: AGY Dashboard v3.1 — Safe Write Backend & Quota Calibration (Security Design)
description: Threat model, request gate, typed action allowlist, preview→apply→backup→undo flow, quota config schema, UI wiring, and test matrix for v3.1. Build spec for the Sonnet implementation pass.
tags: [agy-dashboard, v3.1, security, architecture, actions, quota, okf]
status: approved-for-build
updated: 2026-12-11
---

# v3.1 — Safe Write Backend & Quota Calibration

🧠 Designed on **Claude Opus 5.5** · ⚙️ Build on **Claude Sonnet 5.5** (`CLAUDE AND GPT MODELS` pool).

Grounded in the current code: `agy_dashboard.py` (225 lines, GET-only `BaseHTTPRequestHandler`), `collectors.py` (`GEMINI_MD_PATH = ~/.gemini/config/GEMINI.md`, `load_quota_config()`, `collect_skills()` 4 source roots), `coach.py` (`build_coach_playbook()` cards with `id`, `kind`, `markdown`, `already_covered`), and the disabled `Apply (v3.1)` buttons in `web/js/home.js:177` and `web/js/coach.js:102`.

## 1. Threat model (what we defend against)

The server listens on `127.0.0.1`, but **any web page open in the user's browser can send requests to it**.

| Threat | Attack | Defence |
|---|---|---|
| CSRF | `evil.com` auto-submits a form / `fetch` POST to `127.0.0.1:8765` | Per-launch token in `X-AGY-Token` (custom header forces CORS preflight, which we never approve) + strict `Origin` check + JSON-only `Content-Type` |
| DNS rebinding | `evil.com` re-resolves to `127.0.0.1` and reads `/api/refresh` or posts actions | **`Host` header allowlist on every request (GET and POST)**: only `127.0.0.1:<port>` and `localhost:<port>` |
| Arbitrary write / traversal | Client sends a path or file content | **Typed actions only.** The client never sends a path or file content. Server derives target + content from its own data |
| Stale / swapped preview | Apply something different from what the user saw | `apply` accepts only a one-shot `preview_id`; server re-hashes the target and returns `409` if it changed since preview |
| Token leak via snapshot | Shared `--snapshot` HTML exposes token | Token is injected only in `--serve` page render; snapshot gets an empty token → UI shows "Live mode only" |
| Secrets exposure | Reading `.mcp_secrets.json`, `~/.ssh`, MCP `env` | Not reachable: no generic read/write action exists; history entries store masked labels only |
| Data loss | Bad write corrupts `GEMINI.md` | Timestamped byte-exact `.bak`, atomic `tmp + os.replace`, undo with hash guard |

## 2. Request gate (`agy_dashboard.py`)

Applied in this order; first failure returns JSON `{"error": "...", "code": "..."}`.

1. **Host check (all methods):** `Host` ∈ `{127.0.0.1:<port>, localhost:<port>}` else `403 bad_host`. (Port comes from the server's bound port, stored on the handler class.)
2. **POST only for `/api/action/{preview,apply,undo}`**; `OPTIONS` → `405` with no CORS headers. Never emit `Access-Control-Allow-*`.
3. **Origin check (POST):** `Origin` must equal `http://127.0.0.1:<port>` or `http://localhost:<port>`. Missing Origin → `403 bad_origin` (browsers always send it on `fetch` POST; tests send it explicitly).
4. **Content-Type:** must start with `application/json` else `415`.
5. **Body size:** `Content-Length` required, `<= 16384` bytes else `413`.
6. **Token:** `hmac.compare_digest(header X-AGY-Token, server_token)` else `403 bad_token`. Token = `secrets.token_urlsafe(32)` generated once in `main()` per launch.
7. **JSON parse:** object with `action` (str) + `params` (object) for preview; `preview_id` for apply; `action_id` for undo. Else `400`.

`GET /api/action/history` also requires the Host check and the token (reads local audit info).

Token delivery: `web/index.html` gets `<meta name="agy-action-token" content="__AGY_TOKEN__" />`. `render_page(payload, inline, token="")` replaces it; `--snapshot` always passes `""`. `/api/refresh` never includes the token. Add a snapshot test asserting the meta content is empty.

## 3. Typed action allowlist (`actions.py`, new module)

`ActionEngine(state_dir, gemini_md_path, skill_roots, now=…)` — all paths injected so tests run in a temp dir.

| Action | Params (validated) | Target (server-derived) | Write |
|---|---|---|---|
| `coach.apply_rule` | `card_id` matching `^[a-z0-9][a-z0-9._-]{0,80}$` | `~/.gemini/config/GEMINI.md` | Append card `markdown` under `## AGY Dashboard Coach Rules` |
| `skill.disable` / `skill.enable` | `slug` matching `^[a-z0-9][a-z0-9._-]{0,63}$`, no `..` | `<root>/<slug>` ↔ `<root>-disabled/<slug>` for roots **Personal** `~/.gemini/config/skills` and **Community Pack** `~/.gemini/skills` only | Folder move (`os.replace`/`shutil.move` on same volume) |
| `quota.set` | `pool` ∈ `gemini`/`claude`; `preset` ∈ `calibrated-default`/`custom`; `limits` numbers in `(0, 1e7]` | `~/.agy-dashboard/quota_config.json` | JSON rewrite |
| `quota.calibrate` | `pool`, `window` ∈ `5h`/`24h`/`7d`, `agy_pct` number in `[1, 100]` | `~/.agy-dashboard/quota_config.json` | New ceiling = `used / (agy_pct/100)`, append to `calibrations[]` |

Rules:
- **`coach.apply_rule`** — the server looks the card up in its **own cached playbook** (refreshed from `collectors.build_dashboard_payload()` if the id is missing). Only `kind == "rule"` or `"underused_skill"` cards are appliable. Reject with `409 already_present` if `already_covered` or the normalized bullet text already appears in the file. Section placement: if the heading exists, insert after the last bullet of that section; otherwise append `\n\n## AGY Dashboard Coach Rules\n<bullet>\n` at EOF. Preserve existing newline style (detect `\r\n`) and a leading UTF-8 BOM if present.
- **Skills** — `slug` must exist in the server's current skills list with source `Personal` or `Community Pack` (for disable) or exist under a `-disabled` root (for enable). Plugin and Curated CLI skills are not togglable (managed by their plugin or the CLI). Refuse if the destination already exists. Note: disabling a Personal skill moves it out of the folder `sync_agy.py` syncs; the preview text says so. UI for toggles ships in v3.3; backend + tests ship now.
- **`git.commit`** (v3.4) — reserved name; returns `501 not_implemented` in v3.1.
- Anything else → `400 unknown_action`.

## 4. Preview → Apply → Backup → Undo

- **Preview** returns `{preview_id, action, summary, target_label, diff, warnings[]}`. `target_label` is home-masked (`~/.gemini/config/GEMINI.md`). `diff` = `difflib.unified_diff` (n=3) for file writes, or a 2-line `move:` description for folder moves. Previews live in memory (dict under a `threading.Lock`), single-use, TTL **5 minutes**, max 20 kept. Stores `base_sha256` of the target (or `"absent"`).
- **Apply** `{preview_id}` → re-hash target; mismatch → `409 target_changed`. Then:
  1. Back up the exact original bytes to `~/.agy-dashboard/backups/<UTCts>-<action_id>-<basename>.bak` (skip for folder moves and for absent files; record `"backup": null`).
  2. Atomic write: temp file in the same directory → `os.replace`.
  3. Append audit line to `~/.agy-dashboard/actions.jsonl`: `{id, ts, action, target_label, before_sha, after_sha, backup (masked), summary, undone: false}`. Action id = `secrets.token_hex(6)`.
  4. Return `{action_id, summary, undo_available: true}`.
- **Undo** `{action_id}` → find entry, require `undone == false` and current target sha == `after_sha` (else `409 target_changed_since_apply` + message pointing to the backup). File: restore backup bytes atomically. Move: move back if source slot is empty. Append a new `{"undo_of": id}` line (append-only log; "undone" is derived when reading).
- **History** `GET /api/action/history` → last 50 entries newest-first with derived `undone` and `can_undo`.
- One global `threading.Lock` serializes apply/undo (ThreadingHTTPServer).

## 5. Quota config & calibration

Load order in `collectors.load_quota_config()`: `DEFAULT_QUOTA` → `~/knowledge/scripts/quota_budget_config.json` → **`~/.agy-dashboard/quota_config.json`** (dashboard-owned, wins). The dashboard never writes the knowledge file (owned by `log_model_usage.py`).

```json
{
  "version": 1,
  "gemini": {"preset": "calibrated-default", "rolling_5h_credit_limit": 22.03, "daily_24h_credit_limit": 88.12, "weekly_7d_credit_limit": 634.40},
  "claude": {"preset": "custom", "rolling_5h_token_limit": null, "weekly_7d_token_limit": null},
  "calibrations": [{"ts": "...", "pool": "gemini", "window": "5h", "agy_pct": 62, "est_used": 13.6, "new_limit": 21.9}]
}
```

- **Gemini pool** is measured in calibrated credits (existing `windows` 5h/24h/7d).
- **Claude/GPT pool** currently has weight `0.00` in `TIER_WEIGHTS`, so it is invisible. v3.1 adds a parallel `claude_windows` (5h/7d **estimated tokens** from the same `cal_toks` math) to the payload. Ceilings start as `null` ("not calibrated yet") until the user calibrates once from AGY's own % readout.
- **Presets:** `calibrated-default` (this machine's measured 22.03 / 88.12 / 634.40 cr) and `custom`. **No invented AI Pro / AI Ultra numbers**: we add named presets only when real ceilings are known (open question for Ben).
- Calibrate modal copy: *"AGY says you've used __% of your 5-hour window → we'll set your estimated ceiling to __ cr."* Every number is labelled **estimated**.

## 6. UI wiring (vanilla ES modules, CSP-safe)

- New `web/js/actions.js` (added to `SNAPSHOT_JS_ORDER` before `home.js`): `actionsEnabled()` (token non-empty), `postAction(path, body)` with `X-AGY-Token`, `openDiffModal(preview)`, `showUndoToast(result)`, `openHistoryDrawer()`, `openCalibrateModal(pool)`.
- **Apply buttons** (`home.js`, `coach.js`): enabled when `actionsEnabled()` and the card kind is appliable → preview → diff modal (Cancel / Apply) → toast "Added to GEMINI.md · Undo" (8 s) → refresh payload. Snapshot: keep disabled with title "Live mode only".
- **Diff rendering:** built with `textContent` only (no `innerHTML` of server text). Added lines get a `+` prefix + teal; removed lines a `−` prefix + rose; meaning never rides on colour alone (WCAG 1.4.1).
- **History** button in the header → drawer listing actions with Undo where `can_undo`.
- **Calibrate** button on Usage (and Home HUD) quota gauges → modal (pool, window, AGY %) → preview diff of `quota_config.json` → Apply.
- Modals reuse existing `.overlay-backdrop` / `.modal-dialog` / `.drawer-panel` styles, `Escape` closes, focus returns to the trigger.

## 7. Test matrix (`tests/test_actions.py` + extend `tests/test_static.py`)

Engine (temp dirs, no network):
1. `coach.apply_rule` preview shows the bullet in the diff; apply writes it under the section; `.bak` is byte-identical to the original; undo restores byte-for-byte.
2. Section created when missing; inserted after existing bullets when present; CRLF and BOM preserved.
3. Duplicate rule → `409 already_present`.
4. Target changed between preview and apply → `409 target_changed`; changed after apply → undo `409`.
5. Preview id single-use and expires after TTL (inject clock).
6. `skill.disable` → `skill.enable` round trip; Plugin / Curated slug → `403`; `../x`, `a/b`, `.hidden`, uppercase or 70-char slugs → `400`.
7. `quota.set` / `quota.calibrate` persist the right numbers; out-of-range values → `400`; calibration math (`used 13.6 cr, agy 62%` → `21.94`).
8. Unknown action → `400`; `git.commit` → `501`.

HTTP (in-memory socket harness from `test_static.py`):
9. Missing / wrong token → `403`; foreign `Origin` (`https://evil.com`) → `403`; missing Origin → `403`; foreign `Host` (`evil.com:8765`) on GET `/` and POST → `403`; `text/plain` → `415`; oversized body → `413`; `OPTIONS` → `405` with no `Access-Control-*` headers.
10. `--snapshot` output contains `content=""` for `agy-action-token` and no token value.
11. Happy path over HTTP: preview → apply → history → undo.

## 8. Build order (Sonnet)

1. `actions.py` engine + engine tests.
2. `agy_dashboard.py` gate, routes, token injection, `actions.py` wiring, HTTP tests.
3. `collectors.py` quota overlay + `claude_windows`.
4. `web/js/actions.js`, Apply buttons, History drawer, Calibrate modal, CSS.
5. Full `unittest`, `--snapshot`, restart daemon, Playwright check (0 console/CSP errors, Apply → Undo on a throwaway rule in a **temp GEMINI.md** first), screenshots, commit + push, Phase-Boundary Ritual.

## Open question

- Do you know the real AI Pro / AI Ultra quota ceilings for either pool? If not, v3.1 ships only `calibrated-default` + `custom` + Calibrate, which learns your real ceiling from AGY's own percentage.
