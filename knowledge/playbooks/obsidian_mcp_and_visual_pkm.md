---
okf_version: "0.2"
type: Playbook
title: "Obsidian MCP Integration, Active Plugins & Sketch Your Mind Visual PKM Reference"
description: "Canonical setup and workflow reference for connecting Antigravity (agy) to Obsidian via native Local REST API HTTP MCP, active community plugins, and Zsolt Viczián's Sketch Your Mind / Excalidraw Visual PKM Wiki."
tags: [obsidian, mcp, local-rest-api, excalidraw, visual-pkm, sketch-your-mind, kanban, tasks, okf]
status: active
timestamp: 2026-11-28T00:21:00-08:00
---

# Obsidian MCP Integration & Visual PKM Playbook

## 1. Live Antigravity (`agy`) ↔ Obsidian MCP Connection
Antigravity connects directly to Obsidian over **native HTTP MCP** provided by the **Local REST API** plugin (no external Python/Node wrapper required):

* **Config File**: `~/.gemini/config/mcp_config.json` (synced via `sync_agy.py push`; `Authorization` header vaulted locally in `.mcp_secrets.json` — never committed to GitHub).
* **MCP Server Name**: `obsidian`
* **Endpoint**: `https://127.0.0.1:27124/mcp/` *(requires Obsidian desktop running locally)*
* **Auth Header**: `Authorization: Bearer <local-rest-api-key>` *(key generated in Obsidian → Settings → Community plugins → Local REST API)*
* **Fallback Note**: If any client rejects Obsidian's self-signed HTTPS cert on `27124`, enable Local REST API's non-encrypted localhost HTTP port (`27123`) and point `serverUrl` to `http://127.0.0.1:27123/mcp/` (or fall back to the installed `mcp-obsidian` Python wrapper).
* **Verified Live**: `200 OK` on `https://127.0.0.1:27124/vault/` (`21` root vault items verified `2026-11-28`).

---

## 2. Active Obsidian Community Plugins (`8` Verified)
Read live from `.obsidian/community-plugins.json`:

| Plugin ID | Role in Workflow | How Antigravity Can Leverage It |
| :--- | :--- | :--- |
| `obsidian-local-rest-api` | Local HTTPS/HTTP REST + native `/mcp/` server | Core live bridge for reading, searching, creating, and patching notes from any project. |
| `obsidian-excalidraw-plugin` | Visual PKM sketching, diagrams & two-sided notes | Generate `.excalidraw.md` visual architecture maps, flowcharts, and YouTube storyboard diagrams. |
| `obsidian-kanban` | Markdown-backed Kanban boards | Add/update project & YouTube episode cards directly in Markdown Kanban format. |
| `obsidian-tasks-plugin` | Vault-wide task & checklist tracking | Append structured `- [ ]` tasks with due dates/tags straight into Daily Notes or project boards. |
| `templater-obsidian` | Dynamic note templates | Match vault YAML frontmatter & template conventions when creating new notes. |
| `omnisearch` | Fast full-vault fuzzy/OCR search | Rapid local retrieval across notes and embedded visual assets. |
| `remotely-save` | Cross-device vault sync | Keeps notes written by Antigravity synced automatically across Windows, Mac & mobile. |
| `copilot` | In-Obsidian AI assistant | Complementary in-editor Q&A alongside terminal-driven Antigravity workflows. |

---

## 3. Sketch Your Mind — Visual PKM & Obsidian Excalidraw Reference
* **Canonical Community Wiki**: **[Sketch Your Mind Wiki](https://community.sketch-your-mind.com/Wiki)** *(by Zsolt Viczián, creator of Obsidian-Excalidraw & ExcaliBrain)*
* **Official Excalidraw Plugin Developer Docs & Automation API**:
  * **Plugin Docs**: `https://github.com/zsviczian/obsidian-excalidraw-plugin/tree/master/docs`
  * **API Docs**: `https://github.com/zsviczian/obsidian-excalidraw-plugin/tree/master/docs/API`
  * **`ExcalidrawAutomate` TypeScript API**: `https://github.com/zsviczian/obsidian-excalidraw-plugin/blob/master/docs/API/ExcalidrawAutomate.d.ts` *(programmatic diagram creation, custom scripts & element automation)*
* **Core Visual PKM Concepts to Apply With Antigravity**:
  1. **Hybrid / Two-Sided Notes**: Combine a visual Excalidraw diagram on the front with structured OKF/Markdown notes on the back — ideal for agent architectures, YouTube episode storyboards, and cyber lab topologies.
  2. **Modular Visual Thinking ("LEGO-izing" Notes)**: Reuse visual components and link drawing elements directly to Markdown concept notes via `[[wikilinks]]`.
  3. **Visual Knowledge Graphs**: Pair OKF `docs/index.md` hierarchies in Git repos with visual Excalidraw maps in Obsidian for rapid recall and presentation assets.

---

## 4. Using Obsidian Excalidraw for YouTube Video Graphics & Concept Illustrations
Excalidraw doubles as a **hand-drawn visual graphics studio** for `@learnaiwithhappy` episodes (warm whiteboard/sketch feel instead of sterile slide decks):

1. **Generate Draft Diagrams Programmatically**: Antigravity writes a clean `.excalidraw.md` two-sided note (visual diagram JSON on the front + episode beat/OKF notes on the back) directly into your Obsidian vault via the `obsidian` MCP server (or via `ExcalidrawAutomate` scripts).
2. **Human Polish in 10 Seconds**: Open the diagram in Obsidian Excalidraw to nudge boxes, add hand-drawn arrows, or drop in icons/stickers from your Excalidraw library.
3. **Export for Video Production**: Export high-res `16:9` PNG/SVG frames (transparent or dark-studio background) into `media/` for `produce_track1.py` (with our zero-shake sub-pixel Pillow `AFFINE` zoom!), OR record a live Excalidraw **frame-by-frame / zoom-to-node walkthrough** directly on the canvas.
4. **Dual Payoff**: Every graphic you build for a YouTube episode permanently enriches your Obsidian Visual PKM vault at the exact same time.

---

## 5. Quick Verification Commands (When Obsidian Is Running)
```powershell
# Confirm Local REST API is alive (no auth required)
curl.exe -k https://127.0.0.1:27124/
```
*(In any new `agy` session, the `obsidian` MCP server loads automatically with direct read/search/patch tools.)*

---

# Citations
[1] [Sketch Your Mind Community Wiki](https://community.sketch-your-mind.com/Wiki)
[2] [Obsidian Excalidraw Plugin Docs](https://github.com/zsviczian/obsidian-excalidraw-plugin/tree/master/docs)
[3] [Obsidian Excalidraw API Docs](https://github.com/zsviczian/obsidian-excalidraw-plugin/tree/master/docs/API)
[4] [ExcalidrawAutomate.d.ts TypeScript Definitions](https://github.com/zsviczian/obsidian-excalidraw-plugin/blob/master/docs/API/ExcalidrawAutomate.d.ts)
