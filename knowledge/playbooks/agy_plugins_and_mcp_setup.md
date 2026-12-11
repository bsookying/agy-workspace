---
okf_version: "0.2"
type: Playbook
title: AGY Plugins, MCP Servers & Cross-Platform Setup
description: Canonical configuration, OAuth/secret onboarding, deduplication rules, and macOS/Windows synchronization guide for Antigravity (AGY) plugins and Model Context Protocol (MCP) servers.
resource: https://github.com/bsookying/agy-workspace
tags: [antigravity, agy, mcp, plugins, flutter, supabase, revenuecat, stitch, chrome-devtools, github-cli, cross-platform]
status: stable
timestamp: 2026-12-10T18:26:00-08:00
---

# AGY Plugins, MCP Servers & Cross-Platform Setup

This playbook documents the unified **Antigravity (AGY)** plugin, skill, and **Model Context Protocol (MCP)** stack synchronized across **macOS** (`/Users/happylife`) and **Windows** (`C:\Users\benso`) via [`bsookying/agy-workspace`](https://github.com/bsookying/agy-workspace).

---

## 1. Architecture Overview

Antigravity extensions operate across three distinct layers:

| Layer | Local Directory / Config | Synced in `agy-workspace`? | Role |
| :--- | :--- | :--- | :--- |
| **1. Global Custom Skills** | `~/.gemini/config/skills/` | Yes (`gemini-config/skills/`) | Project-tailored workflows (`okf`, `flutter`, `android-studio`, `mobile-uiux`, `youtube-manager`). |
| **2. CLI Plugins** | `~/.gemini/config/plugins/` | Bootstrapped via `sync_agy.py plugins` | Vendor skill & command bundles (`revenuecat`, `revenuecat-play-billing`, `Stitch`, `android-cli-plugin`, `modern-web-guidance-plugin`). |
| **3. Live MCP Servers** | `~/.gemini/config/mcp_config.json` | Yes (`gemini-config/mcp_config.template.json`) | Live tool bridges (`stdio` & remote `http`) connecting the agent to compilers, browsers, databases, and cloud APIs. |

---

## 2. Active MCP Server Stack

All MCP servers live in `~/.gemini/config/mcp_config.json` and are sanitized to `gemini-config/mcp_config.template.json` by [`sync_agy.py`](../scripts/sync_agy.py).

### 2.1 Google Ecosystem MCPs & CLI
| Server / Tool | Transport | Command / URL | Primary Use Cases | Auth / Host Requirement |
| :--- | :--- | :--- | :--- | :--- |
| **`gemini-notebook`** | `http` | `https://notebook.googleapis.com/mcp` | Official **Gemini Notebook *(formerly NotebookLM)*** remote MCP — list notebooks, add sources (URLs/docs), and check ingestion status. | Google OAuth 2.0 (browser sign-in on first use). |
| **`google-drive`** | `http` | `https://drivemcp.googleapis.com/mcp/v1` | Search, read & manage Google Drive files directly from AGY across macOS and Windows. | Google OAuth 2.0 (Workspace MCP API enabled). |
| **`google-docs`** | `http` | `https://docsmcp.googleapis.com/mcp/v1` | Read, draft & edit Google Docs documents. | Google OAuth 2.0 (Workspace MCP API enabled). |
| **`google-sheets`** | `http` | `https://sheetsmcp.googleapis.com/mcp/v1` | Read, query & update Google Sheets spreadsheets. | Google OAuth 2.0 (Workspace MCP API enabled). |
| **`google-slides`** | `http` | `https://slidesmcp.googleapis.com/mcp/v1` | Inspect & generate Google Slides presentations. | Google OAuth 2.0 (Workspace MCP API enabled). |
| **`google-gmail`** | `http` | `https://gmailmcp.googleapis.com/mcp/v1` | Search, read & draft Gmail messages. | Google OAuth 2.0 (Workspace MCP API enabled). |
| **`google-calendar`** | `http` | `https://calendarmcp.googleapis.com/mcp/v1` | Inspect schedules & create/update Google Calendar events. | Google OAuth 2.0 (Workspace MCP API enabled). |
| **`google-tasks`** | `http` | `https://tasksmcp.googleapis.com/mcp/v1` | Read & manage Google Tasks lists and items. | Google OAuth 2.0 (Workspace MCP API enabled). |
| **`google-dev-knowledge`** | `http` | `https://developerknowledge.googleapis.com/mcp` | Official Google Developer Knowledge search & grounded Q&A across Gemini, Flutter, Android, Firebase & Google Cloud docs. | `X-Goog-Api-Key` in `~/.gemini/config/.mcp_secrets.json` (`MCP_HEADER_GOOGLE_DEV_KNOWLEDGE_X_GOOG_API_KEY`). |
| **`stitch`** | `http` | `https://stitch.googleapis.com/mcp` | Google AI UI/UX screen generation, design variants & `DESIGN.md` synthesis. | `X-Goog-Api-Key` in `~/.gemini/config/.mcp_secrets.json` (`MCP_HEADER_STITCH_X_GOOG_API_KEY`). |
| **`colab-mcp`** | `stdio` | `uvx git+https://github.com/googlecolab/colab-mcp` | Official Google Colab MCP — opens a connection to a Colab browser session (`open_colab_browser_connection`) and unlocks notebook editing tools. | `uv`/`uvx` installed (macOS: `/opt/homebrew/bin/uvx`; Windows/Linux: `uvx` on `PATH`) + signed-in Colab browser session. |
| **Google AI Studio** | `CLI` | `~/knowledge/toolkit/scripts/aistudio_cli.py` | Direct `google-genai` SDK bridge for model calls, prompt iteration & multimodal file analysis. | Free `GEMINI_API_KEY` in `~/.gemini/aistudio.env` (`chmod 600`). |

### 2.2 Knowledge, Engineering & QA MCPs
| Server Name | Transport | Command / URL | Primary Use Cases | Auth / Host Requirement |
| :--- | :--- | :--- | :--- | :--- |
| **`obsidian`** | `http` | `http://127.0.0.1:27123/mcp` | Native Obsidian `Local REST API with MCP` (`v5.6.0`) over unified `~/knowledge` vault. | `MCP_AUTH_OBSIDIAN` in `.mcp_secrets.json` + Obsidian Desktop running. |
| **`dart-flutter`** | `stdio` | `dart mcp-server` | Live Dart Analyzer, `dart fix` / `dart format`, `pub.dev` search, hot reload/restart, running widget-tree inspector & runtime errors [1]. | Built into Dart SDK `>= 3.8` (`Flutter` on `PATH`). |
| **`supabase`** | `http` | `https://mcp.supabase.com/mcp` | Inspect live PostgreSQL schemas, RLS policies, SQL queries, migrations & Edge Functions for `beerjudgemobilev1`/`v2` and `Brew-IQ` [2]. | Browser OAuth 2.1 (or `Authorization: Bearer <PAT>` in `.mcp_secrets.json`). Append `?read_only=true` for strict read-only sessions. |
| **`revenuecat`** | `http` | `https://mcp.revenuecat.ai/mcp` | Manage apps, entitlements, offerings, App Store / Play Store products, paywalls & subscription metrics [3]. | Browser OAuth (or API v2 secret key). |
| **`chrome-devtools`** | `stdio` | `npx -y chrome-devtools-mcp@latest` | Live browser DOM/CSS inspection, console/network diagnostics & visual checks for local web targets [4]. | Node.js `>= 18.19` + Chrome installed. |
| **`playwright`** | `stdio` | `npx -y @playwright/mcp@latest` | Cross-browser E2E web automation, accessibility snapshots, form filling, and repeatable headless UI verification. | Node.js `>= 18.19` (uses Playwright/Chrome). |
| **`mcp-lambdatest`** | `http` | `https://mcp.lambdatest.com/mcp` | Cloud mobile device QA orchestration (`testing-setup`). | `MCP_AUTH_MCP_LAMBDATEST` in `.mcp_secrets.json` (auto-disabled locally if absent). |
| **`mcp-adb`** | `stdio` | `{{HOME}}/.gemini/mcp-venvs/adb/bin/r-adb-mcp-server` | Local Android emulator ADB bridge (`testing-setup`). | Local Python venv + Android SDK (auto-disabled on hosts without the venv). |

---

## 3. Installed CLI Plugins & Deduplication Rules

### 3.1 RevenueCat AI Toolkit (`RevenueCat/ai-toolkit`)
Installed via `agy plugin install` (automated by `python ~/knowledge/scripts/sync_agy.py plugins`):
- **`revenuecat` (`v2.5.1` — 26 skills)**: Includes Flutter-specific implementation guides (`platforms/flutter.md`) for SDK setup, entitlements gating, paywalls, purchase flows, customer center, ad tracking, experiments, and troubleshooting [3].
- **`revenuecat-play-billing` (`v1.0.0` — 20 skills)**: Deep Google Play Billing lifecycle coverage (subscriptions, one-time consumables, plan/price changes, grace periods/payment recovery, RTDN webhooks, and security) [3].

### 3.2 Stitch Deduplication Guardrail
Previously, `Stitch` loaded **two** identical 18-tool MCP namespaces (`stitch` from `~/.gemini/config/mcp_config.json` and unauthenticated `Stitch_stitch` from `~/.gemini/config/plugins/Stitch/mcp_config.json`).
- **Canonical Rule**: Keep the `Stitch` plugin solely for its `/stitch` command and `stitch` skill (`~/.gemini/config/plugins/Stitch/skills/stitch/SKILL.md`), and host the single authenticated `stitch` MCP server in `~/.gemini/config/mcp_config.json`.
- `sync_agy.py` enforces this automatically via `deduplicate_stitch_plugin()` on every `push`, `pull`, and `plugins` run.

### 3.3 GitHub CLI (`gh`) Integration
Rather than loading a heavy GitHub MCP server into every conversation context, GitHub operations (`issues`, `prs`, `runs`, `api`, and repo sync) use the official `gh` CLI paired with the `github` skill:
- Authenticated account: `bsookying` (OS keyring)
- Git credential helper: `gh auth setup-git` on Windows; `!env -u GH_TOKEN -u GITHUB_TOKEN gh auth git-credential` on macOS/Linux.

---

## 4. Secret Isolation & Cross-OS Hydration (`sync_agy.py`)

Secrets **never** enter `~/agy-workspace` or Git history. All header and environment credentials live exclusively in `~/.gemini/config/.mcp_secrets.json` (`chmod 600` / gitignored):

```json
{
  "MCP_HEADER_STITCH_X_GOOG_API_KEY": "<your-stitch-google-api-key>",
  "MCP_AUTH_MCP_LAMBDATEST": "Basic <your-lambdatest-credentials>"
}
```

### How Cross-Platform Sync Works
1. **On `push` (`sanitize_mcp_config_to_template`)**:
   - Extracts any sensitive HTTP headers (`Authorization`, `X-Goog-Api-Key`, `*Token*`, `*Secret*`) and sensitive `env` values into `~/.gemini/config/.mcp_secrets.json` and writes `{{MCP_...}}` placeholders into `gemini-config/mcp_config.template.json`.
   - Normalizes both Windows (`C:\Users\...`, `C:/Users/...`) and POSIX (`/Users/...`) home directories to `{{HOME}}`.
   - Preserves `"disabled": false` in the portable template for servers that were only auto-disabled locally due to a missing host secret or host-specific binary.
2. **On `pull` (`hydrate_mcp_template_to_local`)**:
   - Expands `{{HOME}}` to the current machine's home directory (`HOME.as_posix()`).
   - Injects secrets present in local `~/.gemini/config/.mcp_secrets.json`.
   - Automatically sets `"disabled": true` locally for any server whose `{{MCP_...}}` secret placeholder is missing on that machine or whose explicit binary path does not exist on disk—preventing startup errors when switching between macOS and Windows.

---

## 5. Step-by-Step Setup & Verification Commands

### Bootstrap on Windows (PowerShell)
```powershell
gh auth status
gh auth setup-git
gh repo clone bsookying/agy-workspace "$HOME\agy-workspace"
python "$HOME\agy-workspace\sync_agy.py" pull --with-plugins
```

### Bootstrap on macOS / Linux / WSL
```bash
env -u GH_TOKEN gh auth status
env -u GH_TOKEN gh repo clone bsookying/agy-workspace ~/agy-workspace
python3 ~/agy-workspace/sync_agy.py pull --with-plugins
```

### Verify Installed Plugins & MCP Servers
```powershell
agy plugin list
agy mcp list
```

### Manual CLI Registration Reference (If Rebuilding From Scratch)
```powershell
# 1. Add MCP servers
agy mcp add dart-flutter dart mcp-server
agy mcp add supabase https://mcp.supabase.com/mcp
agy mcp add revenuecat https://mcp.revenuecat.ai/mcp
agy mcp add chrome-devtools -- npx -y chrome-devtools-mcp@latest

# 2. Install RevenueCat AI Toolkit plugins
git clone --depth 1 https://github.com/RevenueCat/ai-toolkit.git "$env:TEMP\rc-ai-toolkit"
agy plugin install "$env:TEMP\rc-ai-toolkit\revenuecat"
agy plugin install "$env:TEMP\rc-ai-toolkit\revenuecat-play-billing"
Remove-Item -Recurse -Force "$env:TEMP\rc-ai-toolkit"
```

### First-Time OAuth Sign-In (`supabase` & `revenuecat`)
- Both `https://mcp.supabase.com/mcp` and `https://mcp.revenuecat.ai/mcp` support browser-based OAuth 2.1 on first tool invocation (or via your IDE/CLI MCP login flow).
- Alternatively, if using Personal Access Tokens / API v2 keys in headless sessions, add an `Authorization: Bearer <TOKEN>` header via `agy mcp add --header "Authorization: Bearer <TOKEN>" <name> <url>`; `sync_agy.py push` will automatically vault the token into `~/.gemini/config/.mcp_secrets.json`.

---

# Citations

[1] [Dart & Flutter MCP Server Documentation](https://dart.dev/tools/mcp-server)
[2] [Supabase Model Context Protocol (MCP) Documentation](https://supabase.com/docs/guides/getting-started/mcp)
[3] [RevenueCat AI Toolkit & Official MCP Server (`RevenueCat/ai-toolkit`)](https://github.com/RevenueCat/ai-toolkit)
[4] [Chrome DevTools MCP Server (`ChromeDevTools/chrome-devtools-mcp`)](https://github.com/ChromeDevTools/chrome-devtools-mcp)
