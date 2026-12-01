---
description: Verify pre-release hygiene, secrets, OKF docs, and tests before committing
allowed-tools: Read, Grep, Glob, Bash(git status:*), Bash(git diff:*), Bash(python:*), Bash(python3:*)
---

Run a read-only release readiness check for `{{PROJECT_NAME}}` (do NOT run `git commit` or `git push`):

1. **Agent & Shim Hygiene**:
   - Confirm `AGENTS.md` is strictly under 150 lines.
   - Confirm `CLAUDE.md` is the 2-line shim delegating to `AGENTS.md`.
2. **Git & Secret Hygiene**:
   - Inspect `git status -s` and `.gitignore` (ensure `.agents/`, `.claude/settings.local.json`, `.env`, `.env.*`, `!.env.example`, and key patterns are covered).
   - Confirm `.git/hooks/pre-commit` exists and passes on staged changes (run it directly if needed).
3. **OKF Documentation**:
   - Confirm `{{DOCS_DIR}}/index.md` exists and indexes the project's docs; for newly scaffolded OKF v0.2 bundles, confirm `{{DOCS_DIR}}/index.md` declares `okf_version: "0.2"` (and no other file in `{{DOCS_DIR}}/` declares `okf_version`), while for pre-existing/legacy OKF bundles (e.g., OKF v0.1 or legacy per-concept headers) confirm existing indices and docs remain intact and consistent.
   - Confirm `{{DOCS_DIR}}/log.md` reflects recent changes.
4. **Verification Gate**:
   - Summarize test/lint readiness and output a clear **GO / NO-GO** checklist.
