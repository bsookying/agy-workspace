# Portable Antigravity (AGY) Global Workspace (`bsookying/agy-workspace`)

Private cross-machine synchronization repository (**macOS**, **Windows**, & **Linux/WSL**) for **Antigravity (AGY)** global rules, custom skills, MCP servers, plugins, calibrated quota/credit tracking, and the Master OKF v0.2 Workspace Catalog.

## What Is Synced
| Portable Repo Path | Local Machine Path | Purpose |
| :--- | :--- | :--- |
| `gemini-config/GEMINI.md` | `~/.gemini/config/GEMINI.md` | Global Agent Rules, OKF v0.2 standard, Smart Model Routing & Dual-Pool Quota rules |
| `gemini-config/skills/` | `~/.gemini/config/skills/` | Global custom skills (`okf`, `flutter`, `android-studio`, `mobile-uiux`, `youtube-manager`, `marketing-copy`) |
| `gemini-config/plugins/` | `~/.gemini/config/plugins/` | Custom portable plugins (`fb-community-manager`) |
| `gemini-config/mcp_config.template.json` | `~/.gemini/config/mcp_config.json` | Sanitized cross-platform MCP stack (`{{HOME}}` & `.mcp_secrets.json` placeholders) |
| `knowledge/index.md` | `~/knowledge/index.md` | Master Workspace Portfolio Catalog (active projects, branches, tech stacks) |
| `knowledge/playbooks/` | `~/knowledge/playbooks/` | Cross-platform setup & operations playbooks (including AGY Plugins & MCP Setup) |
| `knowledge/log.md` | `~/knowledge/log.md` | Cross-project session handover & architectural changelog |
| `knowledge/model_usage_log.md` | `~/knowledge/model_usage_log.md` | Live 5-Hour & Weekly Quota Dashboard & Credit Ledger |
| `knowledge/scripts/` | `~/knowledge/scripts/` | `log_model_usage.py`, `quota_budget_config.json`, and `sync_agy.py` |

---

## Configured MCP Servers & Plugins

| Integration | Type | Endpoint / Command | Purpose |
| :--- | :--- | :--- | :--- |
| **`dart-flutter`** | MCP (`stdio`) | `dart mcp-server` | Live Dart Analyzer, `dart fix`/`format`, `pub.dev`, hot reload, widget tree & runtime errors |
| **`supabase`** | MCP (`http`) | `https://mcp.supabase.com/mcp` | OAuth 2.1 live Postgres schema, RLS policies, SQL queries & Edge Functions |
| **`revenuecat`** | MCP (`http`) + Plugins | `https://mcp.revenuecat.ai/mcp` | OAuth entitlements, offerings, paywalls, metrics + `revenuecat` (26 skills) & `revenuecat-play-billing` (20 skills) |
| **`chrome-devtools`** | MCP (`stdio`) | `npx -y chrome-devtools-mcp@latest` | Live browser DOM/CSS inspection, console logs & local HTML/web verification |
| **`stitch`** | MCP (`http`) + Skill | `https://stitch.googleapis.com/mcp` | AI UI/UX screen generation & design systems (deduplicated; key in `.mcp_secrets.json`) |
| **`mcp-lambdatest`** | MCP (`http`) | `https://mcp.lambdatest.com/mcp` | Cloud QA orchestration (auto-enabled when `MCP_AUTH_MCP_LAMBDATEST` is in `.mcp_secrets.json`) |
| **`mcp-adb`** | MCP (`stdio`) | `{{HOME}}/.gemini/mcp-venvs/adb/...` | Android emulator ADB bridge (auto-enabled on hosts with local ADB MCP venv) |
| **`mcp-fb-page`** | MCP (`stdio`) + Plugin | `python3 .../fb_mcp_server.py` | Beer Judge Mobile Facebook Community Page manager (`fb-community-manager` plugin; token in local `.fb_page_secrets.json`) |

Full setup, OAuth onboarding, and troubleshooting details live in [`knowledge/playbooks/agy_plugins_and_mcp_setup.md`](knowledge/playbooks/agy_plugins_and_mcp_setup.md).

---

## Quick Start on a New System

### macOS / Linux / WSL
```bash
env -u GH_TOKEN gh auth login
env -u GH_TOKEN gh repo clone bsookying/agy-workspace ~/agy-workspace
python3 ~/agy-workspace/sync_agy.py pull --with-plugins
```

### Windows (PowerShell)
```powershell
gh auth login
gh auth setup-git
gh repo clone bsookying/agy-workspace "$HOME\agy-workspace"
python "$HOME\agy-workspace\sync_agy.py" pull --with-plugins
```

*(Optional)* Copy `~/.gemini/config/.mcp_secrets.json` (`MCP_HEADER_STITCH_X_GOOG_API_KEY`, `MCP_AUTH_MCP_LAMBDATEST`, etc.) to the new machine and re-run `sync_agy.py pull` to auto-enable secret-backed servers.

---

## Everyday Commands

- **Push local global settings & knowledge updates to GitHub** (automatically triggered on `/update` and `/wrapup`):
  ```bash
  python ~/knowledge/scripts/sync_agy.py push
  ```
- **Pull latest global settings & knowledge when switching systems**:
  ```bash
  python ~/knowledge/scripts/sync_agy.py pull
  ```
- **Install/verify recommended plugins (`RevenueCat/ai-toolkit`) & Stitch deduplication**:
  ```bash
  python ~/knowledge/scripts/sync_agy.py plugins
  ```
- **Check sync status**:
  ```bash
  python ~/knowledge/scripts/sync_agy.py status
  ```
*(Use `python3` on macOS/Linux or `python` on Windows.)*
