---
name: wrapup
description: End-of-session wrapup skill (/wrapup) that verifies codebase health, updates OKF docs/index.md and docs/log.md with a bold Next Step breadcrumb, logs model/credit usage, checks git status, and syncs global AGY settings & ~/knowledge/ via sync_agy.py push.
---

# `wrapup` Skill — End-of-Session Handover & Cross-OS Sync (`/wrapup`)

When the user invokes **`/wrapup`** (or asks to wrap up the session):

1. **Inspect Codebase & Git State:**
   * Run `git status` and `git diff --stat` in the active repository to verify what changed (never touch unrelated dirty files).
   * Confirm builds/tests/renders are healthy before logging.
2. **Update Project OKF Memory (`docs/` or `knowledge/`):**
   * Refresh `index.md` so it stays short like a restaurant menu (1 link + 1 short sentence per doc) and update YAML `status:` fields (`draft` → `active`, superseded docs → `deprecated`).
   * Append a dated handover entry to the top of `log.md` with:
     * Concise bullets of what was shipped and which files changed
     * A bold **`Next Step:`** line so Future You (and your AI) pick right back up in 5 seconds.
3. **Log Model & Quota Usage:**
   * Run `python ~/knowledge/scripts/log_model_usage.py --task "<Task Name>" --recommended-model "<Best Model — brief reason>"` (`python3` on macOS/Linux) to update `~/knowledge/model_usage_log.md`.
   * Call out whether a lighter or separate-pool model (`Gemini 4 Carbon`, `Gemini 4 Hydrogen`, or `Claude Sonnet 5.5`) would have been more token-efficient.
4. **Sync Global AGY Setup Across Windows ↔ Mac:**
   * Run `python ~/knowledge/scripts/sync_agy.py push -m "<meaningful summary>"` (`python3` on macOS/Linux) to push `~/.gemini/config/` (`GEMINI.md`, `skills/`, sanitized `mcp_config.template.json`) and `~/knowledge/` to `github.com/bsookying/agy-workspace`.
5. **Deliver a Crisp Handover Summary:**
   * Report git status (any uncommitted files), confirm sync status, and state the exact **`Next Step`** for the next session.
