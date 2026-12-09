---
description: Read-only code and architecture review against AGENTS.md and {{DOCS_DIR}}/
argument-hint: [file-or-scope]
allowed-tools: Read, Grep, Glob, Bash(git status:*), Bash(git diff:*), Bash(git log:*)
---

Review changes or the requested scope (`$ARGUMENTS`) for `{{PROJECT_NAME}}` without modifying files:

1. **Read canonical context first**: Read `AGENTS.md`, `{{DOCS_DIR}}/index.md`, and `{{DOCS_DIR}}/log.md` (plus any concept docs relevant to `$ARGUMENTS`).
2. **Inspect actual diffs and files**: Run `git status -s` and `git diff` (or inspect `$ARGUMENTS` directly).
3. **Audit for defects & guardrails**:
   - Correctness, edge cases, regressions, and missing error handling
   - Security & secrets hygiene (no hardcoded credentials, `.env*` leaks, or unsafe defaults)
   - Test coverage gaps for changed behavior
   - Drift between implementation and `{{DOCS_DIR}}/` documentation
4. **Report concisely**: Group findings by severity (`P0` blocker, `P1` high, `P2` medium/minor) with exact `file:line` references and concrete remediation steps.
