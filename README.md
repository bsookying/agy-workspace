# Portable Antigravity (AGY) Global Workspace (`bsookying/agy-workspace`)

Private cross-machine synchronization repository for **Antigravity (AGY)** global rules, skills, calibrated quota/credit tracking, and the Master OKF v0.2 Workspace Catalog.

## What Is Synced
| Portable Repo Path | Local Machine Path | Purpose |
| :--- | :--- | :--- |
| `gemini-config/GEMINI.md` | `~/.gemini/config/GEMINI.md` | Global Agent Rules, OKF v0.2 standard, Smart Model Routing & Dual-Pool Quota rules |
| `gemini-config/skills/` | `~/.gemini/config/skills/` | Global custom skills (`okf`, `flutter`, `android-studio`, `mobile-uiux`) |
| `gemini-config/mcp_config.template.json` | `~/.gemini/config/mcp_config.json` | Sanitized MCP configuration (`{{HOME}}` & local `.mcp_secrets.json` placeholders) |
| `knowledge/index.md` | `~/knowledge/index.md` | Master Workspace Portfolio Catalog (active projects, branches, tech stacks) |
| `knowledge/log.md` | `~/knowledge/log.md` | Cross-project session handover & architectural changelog |
| `knowledge/model_usage_log.md` | `~/knowledge/model_usage_log.md` | Live 5-Hour & Weekly Quota Dashboard & Credit Ledger |
| `knowledge/scripts/` | `~/knowledge/scripts/` | `log_model_usage.py`, `quota_budget_config.json`, and `sync_agy.py` |

---

## Quick Start on a New System (Mac / Linux / WSL)

1. Authenticate GitHub CLI to `bsookying`:
   ```bash
   env -u GH_TOKEN gh auth login
   ```
2. Clone and bootstrap in 2 commands:
   ```bash
   env -u GH_TOKEN gh repo clone bsookying/agy-workspace ~/agy-workspace
   python3 ~/agy-workspace/sync_agy.py pull
   ```
3. *(Optional)* If you use authenticated MCP servers (like `mcp-lambdatest`), copy `~/.gemini/config/.mcp_secrets.json` to the new machine and re-run `python3 ~/knowledge/scripts/sync_agy.py pull`.

---

## Everyday Commands

- **Push local global settings & knowledge updates to GitHub** (automatically triggered on `/update` and `/wrapup`):
  ```bash
  python3 ~/knowledge/scripts/sync_agy.py push
  ```
- **Pull latest global settings & knowledge when switching systems**:
  ```bash
  python3 ~/knowledge/scripts/sync_agy.py pull
  ```
- **Check sync status**:
  ```bash
  python3 ~/knowledge/scripts/sync_agy.py status
  ```
