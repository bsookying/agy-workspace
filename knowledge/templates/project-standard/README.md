# `project-standard` Template Bundle

Reusable, cross-platform (Windows & macOS) project scaffolding templates applied via:

```bash
python ~/knowledge/scripts/scaffold_project.py <target_dir> [options]
```

> **Note**: This directory intentionally avoids literal `.env*` and `.gitignore` filenames so `sync_agy.py` and `agy-workspace/.gitignore` mirror every template cleanly across machines.

---

## Template Inventory

| Template Path | Target Path in Repo | Purpose |
|---|---|---|
| `AGENTS.md` | `AGENTS.md` | Single-source agent instructions (<150 lines) |
| `CLAUDE.md` | `CLAUDE.md` | 2-line Claude Code shim delegating to `AGENTS.md` |
| `gitignore.rules` | `.gitignore` (merged) | Hygiene rules for `.agents/`, `.env*`, secrets, OS/Python caches |
| `hooks/pre-commit` | `.git/hooks/pre-commit` | Zero-dep Python 3 pre-commit hook (secrets, `.env`, max size) |
| `.claude/commands/*.md` | `.claude/commands/*.md` | `/review`, `/test-all`, `/release-check` slash commands |
| `.claude/settings.json` | `.claude/settings.json` | Opt-in (`--with-claude-hooks`) `PreToolUse` `Edit\|Write` secret guard |
| `.mcp.json` | `.mcp.json` | Opt-in (`--with-mcp`) universal Claude Code MCP config |
| `okf/knowledge/` | `knowledge/` | Private repo OKF v0.2 starter bundle (`--docs-mode knowledge`) |
| `okf/docs/` | `docs/` | Public repo OKF v0.2 starter bundle (`--docs-mode docs`) |

---

## Supported Placeholders

* `{{PROJECT_NAME}}` — Project display name (`--name` or target directory name)
* `{{DOCS_DIR}}` — `knowledge` or `docs` (`--docs-mode`)
* `{{DOCS_LABEL}}` — `Knowledge Bundle` or `Documentation`
* `{{TECH_STACK}}` — Detected or placeholder tech stack summary
* `{{LINT_COMMAND}}`, `{{BUILD_COMMAND}}`, `{{TEST_COMMAND}}` — Detected or placeholder commands
* `{{DATE_YYYY_MM_DD}}`, `{{TIMESTAMP_UTC}}` — Generation date/timestamp

---

## Optional Stack-Specific `.mcp.json` Snippets

Add these entries manually to a repo's `.mcp.json` only when the project uses the corresponding toolchain (Claude Code `.mcp.json` requires `"type": "http"` or `"type": "stdio"`):

### Flutter / Dart
```json
"dart-flutter": {
  "type": "stdio",
  "command": "dart",
  "args": ["mcp-server"]
}
```

### RevenueCat
```json
"revenuecat": {
  "type": "http",
  "url": "https://mcp.revenuecat.ai/mcp"
}
```

### Stitch UI (set `STITCH_API_KEY` in environment, never in `.mcp.json`)
```json
"stitch": {
  "type": "http",
  "url": "https://stitch.googleapis.com/mcp",
  "headers": {
    "X-Goog-Api-Key": "${STITCH_API_KEY}"
  }
}
```
