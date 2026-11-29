---
type: Playbook
title: "Obsidian MCP Integration, Active Plugins & Sketch Your Mind Visual PKM Reference"
description: "Canonical setup and workflow reference for C:\\Users\\benso\\Obsidian\\Main, Official Obsidian Sync, live native Local REST API HTTP MCP, Templater OKF workflows, and Excalidraw 16:9 presentations."
tags: [obsidian, mcp, local-rest-api, excalidraw, visual-pkm, sketch-your-mind, kanban, tasks, okf]
status: stable
timestamp: 2026-11-28T22:10:00-08:00
---

# Obsidian MCP Integration & Visual PKM Playbook

## 1. Live Antigravity (`agy`) ↔ Obsidian MCP Connection
Antigravity connects directly to Obsidian over **native HTTP MCP** provided by the **Local REST API** plugin (no external Python/Node wrapper required):

* **Config File**: `~/.gemini/config/mcp_config.json` (synced via `sync_agy.py push`; `Authorization` header vaulted locally in `.mcp_secrets.json` — never committed to GitHub).
* **Local Vault Path (Windows)**: `C:\Users\benso\Obsidian\Main` *(migrated `2026-11-28` out of `G:\My Drive\Obsidian\Plaud Notes` so Official Obsidian Sync runs locally with zero Google Drive conflict duplicates; `remotely-save` disabled)*.
* **Sync Engine**: **Official Obsidian Sync** (Windows PCs, Mac, Android — never double-sync with Google Drive).
* **MCP Server Name**: `obsidian`
* **Endpoint**: `https://127.0.0.1:27124/mcp/` *(requires Obsidian desktop running locally with `Main` open)*
* **Auth Header**: `Authorization: Bearer <local-rest-api-key>` *(key generated in Obsidian → Settings → Community plugins → Local REST API)*
* **Fallback Note**: If any client rejects Obsidian's self-signed HTTPS cert on `27124`, enable Local REST API's non-encrypted localhost HTTP port (`27123`) and point `serverUrl` to `http://127.0.0.1:27123/mcp/` (or fall back to the installed `mcp-obsidian` Python wrapper).

---

## 1.5 Canonical Vault Architecture & Workflows (`C:\Users\benso\Obsidian\Main`)
* **Max 2–3 Levels Deep + Lightweight OKF Overlay** (YAML frontmatter renders natively as Obsidian Properties; `index.md` hubs act as both human MOCs and Antigravity progressive disclosure maps):
  * `00 Inbox/Plaud/` — Zero-friction landing zone for all incoming Plaud recordings (Work, Business, or Personal) until weekly triage.
  * `10 Work/` — `_General Meetings/` + project-root folders (`<Project>/{Meetings, Documentation, Presentations}`, e.g. `TS Labs/`).
  * `20 Business/SS Solutions/` — `Beer Judge Mobile/{Business, Technology, Finance, Legal}` and `Learn AI with Happy/{Business, Technology, Finance, Legal, Presentations}`.
  * `30 Personal/` — `Reviews/` (Weekly Notes Review with live `Tasks` rollups), `Learning/{Antigravity, AI Engineering, Excalidraw, Terraform}`, `Professional Portfolio/`, `Drawings/`.
  * `90 System/` — `Templates/` (Templater auto-triggered OKF templates), `Attachments/` (`Reference PDFs/`), `Excalidraw Scripts/`.
* **Excalidraw Presentations (`16:9` HD)**:
  * Template: `90 System/Templates/Excalidraw Presentation Template.excalidraw.md` (3 pre-sized `960×540` frames that export at crisp `1920×1080` with `pngExportScale: 2`).
  * Helper Script: `90 System/Excalidraw Scripts/Create 16x9 Slide Frame.md` + Excalidraw Script Store **`Slideshow`** runner.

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

### Starter `ExcalidrawAutomate` Script (Two-Sided Architecture Map + `16:9` Video Frame)
Grounded in `ExcalidrawAutomate.d.ts` — exposed globally as `ea` (`app.plugins.plugins["obsidian-excalidraw-plugin"].ea`), runnable via Templater, QuickAdd, or triggered via Obsidian MCP. Creates a hand-drawn 3-node workflow diagram inside a `16:9` export frame and appends structured OKF notes to the back of the `.excalidraw.md` note:

```javascript
// 1. Initialize ExcalidrawAutomate
const ea = app.plugins.plugins["obsidian-excalidraw-plugin"].ea;
ea.reset();

// 2. Set Visual Canvas Styling (Hand-drawn aesthetic)
ea.style.strokeColor = "#1e1e1e";
ea.style.roughness = 1;              // 0 = architect/clean, 1 = hand-drawn, 2 = sketchy
ea.style.fontFamily = 1;             // 1 = Virgil (hand-drawn), 2 = Helvetica, 3 = Cascadia
ea.style.strokeWidth = 2;
ea.style.roundness = { type: 3 };    // Smooth rounded corners

// 3. Define Node Dimensions & Positions
const boxWidth = 220;
const boxHeight = 100;
const startX = 100;
const startY = 200;
const gap = 140;

// Node 1: Mobile Idea
ea.style.backgroundColor = "#ffec99";
ea.style.fillStyle = "solid";
const node1 = ea.addRect(startX, startY, boxWidth, boxHeight);
ea.addText(startX + 20, startY + 30, "📱 Mobile Idea\n(remotely-save)", {
  textAlign: "center",
  verticalAlign: "middle",
  box: node1
});

// Node 2: Antigravity CLI
ea.style.backgroundColor = "#b2f2bb";
const x2 = startX + boxWidth + gap;
const node2 = ea.addRect(x2, startY, boxWidth, boxHeight);
ea.addText(x2 + 20, startY + 30, "⚡ Antigravity CLI\n(Build Engine)", {
  textAlign: "center",
  verticalAlign: "middle",
  box: node2
});

// Node 3: Obsidian Vault (MCP)
ea.style.backgroundColor = "#d0bfff";
const x3 = x2 + boxWidth + gap;
const node3 = ea.addRect(x3, startY, boxWidth, boxHeight);
ea.addText(x3 + 20, startY + 30, "🧠 Obsidian MCP\n(:27124/mcp/)", {
  textAlign: "center",
  verticalAlign: "middle",
  box: node3
});

// 4. Connect Nodes with Hand-Drawn Arrows
ea.style.strokeColor = "#495057";
ea.style.strokeWidth = 2;
ea.style.roundness = { type: 2 };
ea.connectObjects(node1, "right", node2, "left", { startArrowHead: null, endArrowHead: "arrow" });
ea.connectObjects(node2, "right", node3, "left", { startArrowHead: null, endArrowHead: "arrow" });

// 5. Create a 16:9 Frame for Video Export (produce_track1.py)
ea.style.strokeColor = "#868e96";
ea.style.strokeWidth = 1;
ea.style.strokeStyle = "dashed";
ea.style.fillStyle = "transparent";
ea.addRect(startX - 60, startY - 80, 1100, 420);
ea.addText(startX - 50, startY - 60, "Frame 1: Ecosystem Flow (16:9)", { fontSize: 16 });

// 6. Define Structured Markdown for the "Back" of the Note (OKF docs)
const backOfNoteMarkdown = `
# Back: Structured Documentation

## 📌 Architecture Reference
- **Frontend / Capture**: Obsidian Mobile synced via \`remotely-save\`.
- **Orchestration**: Antigravity CLI interacting via live native HTTP MCP.
- **Backend / Store**: Obsidian Local REST API on \`https://127.0.0.1:27124/mcp/\`.

## 🎬 Video Export Plan (\`produce_track1.py\`)
- **Target Frame**: 16:9 PNG exported to \`media/frame_01.png\`.
- **Motion**: Sub-pixel smooth pan across nodes.
`;

// 7. Generate the Two-Sided File in Obsidian
const filename = "Visuals/Automated-Architecture-Map.excalidraw.md";
await ea.create({ filename: filename, foldername: "/", onNewPaneType: "active-pane" });

const file = app.vault.getAbstractFileByPath(filename);
if (file) {
  const currentContent = await app.vault.read(file);
  await app.vault.modify(file, currentContent + "\n\n" + backOfNoteMarkdown);
}
```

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
