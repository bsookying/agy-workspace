# {{PROJECT_NAME}} — Agent Instructions (AGENTS.md)

**Stack**: {{TECH_STACK}}
**Canonical Docs**: `{{DOCS_DIR}}/` (OKF v0.2)

This file is the single source of truth for AI coding agents working in `{{PROJECT_NAME}}`. (`CLAUDE.md` delegates directly here.)

---

## 1. Documentation & Code Verification First

1. **Read `{{DOCS_DIR}}/` first**: Before proposing architecture, schema, UI, or feature changes, read `{{DOCS_DIR}}/index.md` and `{{DOCS_DIR}}/log.md` (plus relevant concept docs).
2. **Verify against code second**: Inspect actual source files, tests, and schemas before making recommendations. Never guess limits, endpoints, flags, or behaviors.
3. **OKF v0.2 conventions**:
   - Declare `okf_version: "0.2"` **only** in root `{{DOCS_DIR}}/index.md` (never in `log.md` or subdirectory docs).
   - Use YAML frontmatter (`type`, `title`, `description`, `status`) in concept `.md` files.
   - Maintain progressive-disclosure subdirectory `index.md` files listing each concept with a 1-sentence description.
   - Record chronological changes under `## YYYY-MM-DD` headings (newest first) in `{{DOCS_DIR}}/log.md`.
4. **Lifecycle commands (`/update`, `/wrapup`)**: Refresh affected concept docs and indexes, append a summary to `{{DOCS_DIR}}/log.md`, and verify build/test health before finishing.

---

## 2. Build, Lint & Test Commands

```bash
# Lint / static analysis
{{LINT_COMMAND}}

# Build
{{BUILD_COMMAND}}

# Test suite
{{TEST_COMMAND}}
```

* Run relevant lint, build, and test commands after edits and report exact commands and exit codes.
* Never fabricate test results or claim checks passed without running them.

---

## 3. Git & Commit Hygiene

* **Conventional multi-line commits**: Use `feat|fix|refactor|docs|chore(scope): summary` followed by a concise **Why** and bulleted **Changes** body.
* **Explicit consent**: Never run `git commit` or `git push` unless explicitly requested by the user.
* **Local-only artifacts**: Keep `.agents/`, `.claude/settings.local.json`, `.env`, `.env.*` (except `*.example`/`*.template`), `.mcp_secrets.json`, and key files untracked.

---

## 4. Security & Pre-Commit Guardrails

* Never hardcode API keys, PATs, passwords, private keys, or internal/PII data in tracked files or `{{DOCS_DIR}}/`.
* Keep `.git/hooks/pre-commit` enabled and passing; never bypass hooks with `--no-verify`.
* Store real credentials only in ignored local `.env*` files and document variable names in `.env.example`.

---

## 5. Repo-Specific Notes

* Document project-specific invariants, architecture boundaries, and local setup caveats in `{{DOCS_DIR}}/` rather than bloating this file (keep `AGENTS.md` strictly under 150 lines).
