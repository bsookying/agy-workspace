---
name: okf-init
description: Initialize the 3-file Open Knowledge Format (OKF v0.2) memory structure (AGENTS.md, docs/index.md, docs/log.md) in any new or existing project folder automatically.
---

# `okf-init` Skill — Bootstrap OKF in Any Folder (10 Seconds)

When the user says **"OKF this project"** or **"run okf-init"**:

1. **Inspect the current folder** (never overwrite existing source code).
2. **Create `AGENTS.md`** at the repo root containing the 1 Golden Autopilot Rule (always read `docs/index.md` + `docs/log.md` first, and update `docs/log.md` on wrap-up) plus `CLAUDE.md` pointing to `AGENTS.md`.
3. **Create `docs/index.md`** with OKF v0.2 YAML frontmatter (`status: active`) and a short restaurant-menu list (1 line + 1 link per major folder or doc).
4. **Create `docs/log.md`** with today's date, a 1–2 bullet snapshot of the project's current state, and a bold **`Next Step:`** line.
5. **Confirm completion** in 3 lines and show the user the 3 created files.
