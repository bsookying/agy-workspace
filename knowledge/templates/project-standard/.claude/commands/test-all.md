---
description: Run project linters, builds, and test suites defined in AGENTS.md
allowed-tools: Read, Glob, Bash
---

Verify code health for `{{PROJECT_NAME}}`:

1. Read `AGENTS.md` (and `{{DOCS_DIR}}/index.md` if test environment notes exist) to obtain the canonical lint, build, and test commands.
2. Execute checks in order:
   - Lint / static analysis
   - Build / type-check
   - Automated test suite
3. Never fabricate outputs or skip failing gates. Report the exact commands executed, their exit codes, and a concise summary of any failures with `file:line` context.
