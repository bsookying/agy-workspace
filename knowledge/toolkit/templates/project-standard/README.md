# `project-standard` Template Bundle (Pure AGY + OKF v0.2)

Reusable, cross-platform (macOS & Windows) project scaffolding templates for **Antigravity (AGY)** applied via:

```bash
python3 ~/knowledge/toolkit/scripts/scaffold_project.py <target_dir> [options]
```

> **Note**: This directory intentionally avoids literal `.env*` and `.gitignore` filenames so `sync_agy.py` and `agy-workspace/.gitignore` mirror every template cleanly across machines.

---

## Template Inventory

| Template Path | Target Path in Repo | Purpose |
| :--- | :--- | :--- |
| `AGENTS.md` | `AGENTS.md` | Single-source AGY project instructions (<150 lines) |
| `gitignore.rules` | `.gitignore` (merged) | Hygiene rules for `.agents/`, `.env*`, secrets, OS/Python caches |
| `hooks/pre-commit` | `.git/hooks/pre-commit` | Zero-dep Python 3 pre-commit hook (secrets, `.env`, max size) |
| `okf/knowledge/` | `knowledge/` | Private repo OKF v0.2 starter bundle (`--docs-mode knowledge`) |
| `okf/docs/` | `docs/` | Public repo OKF v0.2 starter bundle (`--docs-mode docs`) |

---

## Supported Placeholders

- `{{PROJECT_NAME}}` — Project display name (`--name` or target directory name)
- `{{DOCS_DIR}}` — `knowledge` or `docs` (`--docs-mode`)
- `{{DOCS_LABEL}}` — `Knowledge Bundle` or `Documentation`
- `{{TECH_STACK}}` — Detected or placeholder tech stack summary
- `{{LINT_COMMAND}}`, `{{BUILD_COMMAND}}`, `{{TEST_COMMAND}}` — Detected or placeholder commands
- `{{DATE_YYYY_MM_DD}}`, `{{TIMESTAMP_UTC}}` — Generation date/timestamp
