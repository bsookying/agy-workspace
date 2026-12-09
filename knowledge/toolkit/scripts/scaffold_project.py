#!/usr/bin/env python3
"""
Reusable project scaffolding and retrofit CLI for Antigravity CLI & Claude Code parity.

Applies templates from `knowledge/templates/project-standard/` non-destructively:
- Lean `AGENTS.md` (<150 lines) + 2-line `CLAUDE.md` shim
- `.claude/commands/` (`review.md`, `test-all.md`, `release-check.md`)
- Opt-in `.claude/settings.json` (`--with-claude-hooks`) with non-destructive JSON hook merge
- Opt-in `.mcp.json` (`--with-mcp`)
- OKF v0.2 starter `knowledge/` or `docs/` (`--docs-mode`), never overwriting existing docs
- Order-aware `.gitignore` merge (preserving negations like `!.env.resume.example`)
- Zero-dependency cross-platform `.git/hooks/pre-commit` hook (`--install-hook` / `--no-install-hook`)
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

TEMPLATE_DIR = Path(__file__).resolve().parent.parent / "templates" / "project-standard"

IGNORE_RULE_EQUIVALENTS: tuple[tuple[str, set[str]], ...] = (
    (".agents/", {".agents/", ".agents", "/.agents/", "/.agents"}),
    (
        ".claude/settings.local.json",
        {
            ".claude/settings.local.json",
            "/.claude/settings.local.json",
            "settings.local.json",
        },
    ),
    (".mcp_secrets.json", {".mcp_secrets.json", "/.mcp_secrets.json"}),
    (".qa_secrets.json", {".qa_secrets.json", "/.qa_secrets.json"}),
    (".env", {".env", "/.env"}),
    (".env.*", {".env.*", "/.env.*"}),
    ("*.pem", {"*.pem"}),
    ("*.key", {"*.key"}),
    ("*.p12", {"*.p12"}),
    (".DS_Store", {".DS_Store"}),
    ("Thumbs.db", {"Thumbs.db"}),
    ("__pycache__/", {"__pycache__/", "__pycache__", "/__pycache__/"}),
    ("*.py[cod]", {"*.py[cod]"}),
)

REQUIRED_ENV_NEGATIONS: tuple[str, ...] = (
    "!.env.example",
    "!.env.*.example",
    "!.env.template",
)


def _configure_stdio() -> None:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except Exception:
                pass


def _detect_stack(target_dir: Path) -> dict[str, str]:
    if not target_dir.is_dir():
        return {
            "TECH_STACK": "TBD — document primary languages, frameworks, and runtime dependencies",
            "LINT_COMMAND": "# TODO: set lint command",
            "BUILD_COMMAND": "# TODO: set build command",
            "TEST_COMMAND": "# TODO: set test command",
        }

    has_flutter = (target_dir / "pubspec.yaml").is_file()
    has_node = (target_dir / "package.json").is_file()
    has_python = (
        (target_dir / "pyproject.toml").is_file()
        or (target_dir / "requirements.txt").is_file()
        or (target_dir / "setup.py").is_file()
    )

    if has_flutter:
        return {
            "TECH_STACK": "Flutter / Dart",
            "LINT_COMMAND": "flutter analyze",
            "BUILD_COMMAND": "flutter build",
            "TEST_COMMAND": "flutter test",
        }
    if has_node and has_python:
        return {
            "TECH_STACK": "Node.js / TypeScript + Python",
            "LINT_COMMAND": "npm run lint",
            "BUILD_COMMAND": "npm run build",
            "TEST_COMMAND": "pytest && npm test",
        }
    if has_node:
        return {
            "TECH_STACK": "Node.js / TypeScript",
            "LINT_COMMAND": "npm run lint",
            "BUILD_COMMAND": "npm run build",
            "TEST_COMMAND": "npm test",
        }
    if has_python:
        return {
            "TECH_STACK": "Python",
            "LINT_COMMAND": "ruff check .",
            "BUILD_COMMAND": "# TODO: set build command",
            "TEST_COMMAND": "pytest",
        }
    return {
        "TECH_STACK": "TBD — document primary languages, frameworks, and runtime dependencies",
        "LINT_COMMAND": "# TODO: set lint command",
        "BUILD_COMMAND": "# TODO: set build command",
        "TEST_COMMAND": "# TODO: set test command",
    }


def _render_text(template_text: str, placeholders: dict[str, str]) -> str:
    if not placeholders:
        return template_text
    replacements = {f"{{{{{key}}}}}": val for key, val in placeholders.items()}
    pattern = re.compile("|".join(re.escape(token) for token in replacements))
    return pattern.sub(lambda match: replacements[match.group(0)], template_text)


def _write_lf_text(path: Path, content: str, dry_run: bool) -> None:
    normalized = content.replace("\r\n", "\n")
    if not normalized.endswith("\n"):
        normalized += "\n"
    if dry_run:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(normalized.encode("utf-8"))


def _write_lf_bytes(path: Path, raw_bytes: bytes, dry_run: bool, mode: int | None = None) -> None:
    normalized = raw_bytes.replace(b"\r\n", b"\n")
    if dry_run:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(normalized)
    if mode is not None:
        try:
            os.chmod(path, mode)
        except OSError:
            pass


def _handle_standard_file(
    dest: Path,
    content: str,
    *,
    label: str,
    force: bool,
    dry_run: bool,
) -> None:
    normalized = content.replace("\r\n", "\n")
    if not normalized.endswith("\n"):
        normalized += "\n"
    desired_bytes = normalized.encode("utf-8")

    if not dest.exists():
        prefix = "[dry-run] Would create" if dry_run else "[create]"
        print(f"{prefix} {label}")
        _write_lf_bytes(dest, desired_bytes, dry_run)
        return

    existing_bytes = dest.read_bytes().replace(b"\r\n", b"\n")
    if existing_bytes == desired_bytes:
        print(f"[skip] {label} (already up to date)")
        return

    if not force:
        print(f"[skip] {label} already exists (use --force to overwrite)")
        return

    prefix = "[dry-run] Would update" if dry_run else "[update]"
    print(f"{prefix} {label}")
    _write_lf_bytes(dest, desired_bytes, dry_run)


def _merge_gitignore(target_dir: Path, *, dry_run: bool) -> None:
    gitignore_path = target_dir / ".gitignore"
    rules_template = (TEMPLATE_DIR / "gitignore.rules").read_text(encoding="utf-8")

    if not gitignore_path.exists():
        prefix = "[dry-run] Would create" if dry_run else "[create]"
        print(f"{prefix} .gitignore")
        _write_lf_text(gitignore_path, rules_template, dry_run)
        return

    existing_raw = gitignore_path.read_bytes()
    if existing_raw.startswith(b"\xef\xbb\xbf"):
        existing_raw = existing_raw[3:]
    newline = "\r\n" if b"\r\n" in existing_raw else "\n"
    existing_text = existing_raw.decode("utf-8", errors="replace")
    lines = existing_text.splitlines()

    indexed_rules: list[tuple[int, str]] = []
    for line in lines:
        if not line.strip() or line.startswith("#"):
            continue
        rule = line.rstrip("\r\n").rstrip(" ")
        indexed_rules.append((len(indexed_rules), rule))

    existing_rule_set = {rule for _, rule in indexed_rules}
    to_append: list[str] = []

    env_star_queued = False
    for canonical, equivalents in IGNORE_RULE_EQUIVALENTS:
        if not (existing_rule_set & equivalents):
            to_append.append(canonical)
            if canonical == ".env.*":
                env_star_queued = True

    if env_star_queued:
        effective_env_star_idx = len(indexed_rules)
    else:
        env_star_indices = [
            idx for idx, rule in indexed_rules if rule in {".env.*", "/.env.*"}
        ]
        effective_env_star_idx = max(env_star_indices) if env_star_indices else -1

    for neg in REQUIRED_ENV_NEGATIONS:
        already_after = any(
            rule == neg and idx > effective_env_star_idx
            for idx, rule in indexed_rules
        )
        if not already_after and neg not in to_append:
            to_append.append(neg)

    if env_star_queued:
        for idx, rule in indexed_rules:
            if (
                idx < effective_env_star_idx
                and rule.startswith("!.env")
                and rule not in REQUIRED_ENV_NEGATIONS
            ):
                already_after = any(
                    r2 == rule and i2 > effective_env_star_idx
                    for i2, r2 in indexed_rules
                )
                if not already_after and rule not in to_append:
                    to_append.append(rule)

    if not to_append:
        print("[skip] .gitignore (all hygiene rules already present in valid order)")
        return

    prefix = "[dry-run] Would merge" if dry_run else "[merge]"
    print(f"{prefix} .gitignore (+{len(to_append)} rule(s): {', '.join(to_append)})")

    if dry_run:
        return

    body = existing_text
    if body and not body.endswith(("\n", "\r\n")):
        body += newline
    if body and not body.endswith((newline + newline, "\n\n", "\r\n\r\n")):
        body += newline
    addition = newline.join(["# Agent & secret hygiene", *to_append]) + newline
    gitignore_path.write_bytes((body + addition).encode("utf-8"))


def _merge_claude_settings(target_dir: Path, *, force: bool, dry_run: bool) -> None:
    tmpl_path = TEMPLATE_DIR / ".claude" / "settings.json"
    tmpl_data = json.loads(tmpl_path.read_text(encoding="utf-8"))
    dest = target_dir / ".claude" / "settings.json"

    if not dest.exists():
        prefix = "[dry-run] Would create" if dry_run else "[create]"
        print(f"{prefix} .claude/settings.json")
        _write_lf_text(dest, json.dumps(tmpl_data, indent=2) + "\n", dry_run)
        return

    try:
        existing_data = json.loads(dest.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        if force:
            prefix = "[dry-run] Would overwrite" if dry_run else "[update]"
            print(f"{prefix} .claude/settings.json (existing JSON invalid: {exc})")
            _write_lf_text(dest, json.dumps(tmpl_data, indent=2) + "\n", dry_run)
        else:
            print(f"[warn] .claude/settings.json contains invalid JSON ({exc}); skipping")
        return

    if not isinstance(existing_data, dict):
        if force:
            prefix = "[dry-run] Would overwrite" if dry_run else "[update]"
            print(f"{prefix} .claude/settings.json")
            _write_lf_text(dest, json.dumps(tmpl_data, indent=2) + "\n", dry_run)
        else:
            print("[warn] .claude/settings.json root is not a JSON object; skipping")
        return

    if force:
        desired = json.dumps(tmpl_data, indent=2) + "\n"
        current = dest.read_text(encoding="utf-8").replace("\r\n", "\n")
        if current == desired:
            print("[skip] .claude/settings.json (already up to date)")
            return
        prefix = "[dry-run] Would update" if dry_run else "[update]"
        print(f"{prefix} .claude/settings.json")
        _write_lf_text(dest, desired, dry_run)
        return

    changed = False
    existing_hooks = existing_data.get("hooks")
    if existing_hooks is None:
        existing_data["hooks"] = tmpl_data.get("hooks", {})
        changed = True
    elif not isinstance(existing_hooks, dict):
        print("[warn] .claude/settings.json 'hooks' is not a JSON object; skipping merge")
        return
    else:
        for event_name, entries in tmpl_data.get("hooks", {}).items():
            if event_name not in existing_hooks:
                existing_hooks[event_name] = entries
                changed = True
                continue
            target_list = existing_hooks[event_name]
            if not isinstance(target_list, list):
                print(
                    f"[warn] .claude/settings.json hooks.{event_name} is not a list; skipping"
                )
                continue
            for entry in entries:
                if entry not in target_list:
                    target_list.append(entry)
                    changed = True

    if not changed:
        print("[skip] .claude/settings.json (hook already present)")
        return

    prefix = "[dry-run] Would merge" if dry_run else "[merge]"
    print(f"{prefix} .claude/settings.json")
    _write_lf_text(dest, json.dumps(existing_data, indent=2) + "\n", dry_run)


def _scaffold_okf_docs(
    target_dir: Path,
    docs_mode: str,
    placeholders: dict[str, str],
    *,
    dry_run: bool,
) -> None:
    src_root = TEMPLATE_DIR / "okf" / docs_mode
    dest_root = target_dir / docs_mode
    root_index_existed = (dest_root / "index.md").exists()

    # Validate template invariant: okf_version ONLY in root index.md.
    for md_file in src_root.rglob("*.md"):
        rel = md_file.relative_to(src_root).as_posix()
        text = md_file.read_text(encoding="utf-8")
        if rel == "index.md":
            if 'okf_version: "0.2"' not in text:
                raise ValueError(f"Template {md_file} missing okf_version: \"0.2\"")
        elif "okf_version" in text:
            raise ValueError(
                f"Template {md_file} must not declare okf_version outside root index.md"
            )

    for src_file in sorted(src_root.rglob("*.md")):
        rel = src_file.relative_to(src_root)
        rel_posix = rel.as_posix()
        if root_index_existed and rel_posix not in {"index.md", "log.md"}:
            # Preserve existing populated docs/knowledge layout without adding unsolicited stubs.
            continue

        dest_file = dest_root / rel
        if dest_file.exists():
            print(f"[skip] {docs_mode}/{rel_posix} preserved (never overwritten)")
            continue

        rendered = _render_text(src_file.read_text(encoding="utf-8"), placeholders)
        prefix = "[dry-run] Would create" if dry_run else "[create]"
        print(f"{prefix} {docs_mode}/{rel_posix}")
        _write_lf_text(dest_file, rendered, dry_run)


def _resolve_git_dir(target_dir: Path) -> Path | None:
    dot_git = target_dir / ".git"
    if not dot_git.exists():
        return None
    if dot_git.is_dir():
        return dot_git
    if dot_git.is_file():
        content = dot_git.read_text(encoding="utf-8", errors="replace").strip()
        if content.lower().startswith("gitdir:"):
            raw_gitdir = content.split(":", 1)[1].strip()
            if not raw_gitdir:
                print(
                    f"[warn] Invalid .git file in {target_dir} (empty gitdir); "
                    "skipping pre-commit hook installation."
                )
                return None
            candidate = Path(raw_gitdir)
            if not candidate.is_absolute():
                candidate = (target_dir / candidate).resolve()
            if not candidate.is_dir():
                print(
                    f"[warn] Invalid .git file in {target_dir} (gitdir not found: {candidate}); "
                    "skipping pre-commit hook installation."
                )
                return None
            return candidate
        try:
            proc = subprocess.run(
                ["git", "-C", str(target_dir), "rev-parse", "--git-dir"],
                capture_output=True,
                text=True,
            )
            if proc.returncode == 0 and proc.stdout.strip():
                candidate = Path(proc.stdout.strip())
                if not candidate.is_absolute():
                    candidate = (target_dir / candidate).resolve()
                if candidate.is_dir():
                    return candidate
        except OSError:
            pass
        print(
            f"[warn] Unrecognized .git file in {target_dir}; "
            "skipping pre-commit hook installation."
        )
        return None
    return None


def _resolve_common_git_dir(target_dir: Path, git_dir: Path) -> Path:
    try:
        proc = subprocess.run(
            ["git", "-C", str(target_dir), "rev-parse", "--git-common-dir"],
            capture_output=True,
            text=True,
        )
        if proc.returncode == 0 and proc.stdout.strip():
            candidate = Path(proc.stdout.strip())
            if not candidate.is_absolute():
                candidate = (target_dir / candidate).resolve()
            else:
                candidate = candidate.resolve()
            if candidate.is_dir():
                return candidate
    except OSError:
        pass

    commondir_file = git_dir / "commondir"
    if commondir_file.is_file():
        raw_common = commondir_file.read_text(encoding="utf-8", errors="replace").strip()
        if raw_common:
            candidate = Path(raw_common)
            if not candidate.is_absolute():
                candidate = (git_dir / candidate).resolve()
            else:
                candidate = candidate.resolve()
            if candidate.is_dir():
                return candidate

    return git_dir


def _check_custom_hooks_path(
    target_dir: Path, git_dir: Path, common_git_dir: Path
) -> None:
    hooks_path: str | None = None
    try:
        proc = subprocess.run(
            ["git", "-C", str(target_dir), "config", "--get", "core.hooksPath"],
            capture_output=True,
            text=True,
        )
        if proc.returncode == 0 and proc.stdout.strip():
            hooks_path = proc.stdout.strip()
    except OSError:
        for cfg_dir in (git_dir, common_git_dir):
            config_file = cfg_dir / "config"
            if config_file.is_file():
                for line in config_file.read_text(
                    encoding="utf-8", errors="replace"
                ).splitlines():
                    if line.strip().lower().startswith("hookspath"):
                        hooks_path = line.split("=", 1)[-1].strip()
                        break
            if hooks_path:
                break

    if hooks_path:
        print(
            f"[warn] Custom git core.hooksPath={hooks_path!r} is set; "
            "Git may bypass .git/hooks/pre-commit."
        )


def _install_pre_commit_hook(target_dir: Path, *, force: bool, dry_run: bool) -> None:
    git_dir = _resolve_git_dir(target_dir)
    if git_dir is None:
        if not (target_dir / ".git").exists():
            print(f"[skip] No .git found in {target_dir}; skipping pre-commit hook installation.")
        return

    common_git_dir = _resolve_common_git_dir(target_dir, git_dir)
    _check_custom_hooks_path(target_dir, git_dir, common_git_dir)

    src_hook = TEMPLATE_DIR / "hooks" / "pre-commit"
    desired_bytes = src_hook.read_bytes().replace(b"\r\n", b"\n")
    hook_path = common_git_dir / "hooks" / "pre-commit"

    if hook_path.exists():
        existing_bytes = hook_path.read_bytes()
        if existing_bytes == desired_bytes:
            needs_chmod = False
            if os.name != "nt":
                try:
                    current_mode = hook_path.stat().st_mode & 0o777
                    if current_mode != 0o755:
                        needs_chmod = True
                except OSError:
                    pass
            if needs_chmod:
                prefix = "[dry-run] Would chmod 0755" if dry_run else "[chmod]"
                print(f"{prefix} .git/hooks/pre-commit")
                if not dry_run:
                    try:
                        os.chmod(hook_path, 0o755)
                    except OSError:
                        pass
            else:
                print("[skip] .git/hooks/pre-commit (already up to date)")
            return
        if not force:
            print(
                "[warn] Existing custom .git/hooks/pre-commit differs; skipping "
                "(use --force to overwrite)"
            )
            return
        prefix = "[dry-run] Would update" if dry_run else "[update]"
        print(f"{prefix} .git/hooks/pre-commit")
        _write_lf_bytes(hook_path, desired_bytes, dry_run, mode=0o755)
        return

    prefix = "[dry-run] Would create" if dry_run else "[create]"
    print(f"{prefix} .git/hooks/pre-commit")
    _write_lf_bytes(hook_path, desired_bytes, dry_run, mode=0o755)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Scaffold or retrofit a repository with standard AGENTS.md, OKF docs, gitignore hygiene, Claude commands/hooks, and Python pre-commit hook."
    )
    parser.add_argument(
        "target_dir",
        type=Path,
        help="Target repository directory (created if missing, unless --dry-run).",
    )
    parser.add_argument(
        "--name",
        default=None,
        help="Project display name (defaults to target directory name).",
    )
    parser.add_argument(
        "--docs-mode",
        choices=("knowledge", "docs"),
        default="knowledge",
        help="Documentation folder mode: 'knowledge' (private) or 'docs' (public). Default: knowledge.",
    )
    parser.add_argument(
        "--with-mcp",
        action="store_true",
        help="Install opt-in .mcp.json template if missing.",
    )
    parser.add_argument(
        "--with-claude-hooks",
        action="store_true",
        help="Install or merge opt-in .claude/settings.json PreToolUse guard.",
    )
    parser.add_argument(
        "--install-hook",
        action=argparse.BooleanOptionalAction,
        default=True,
        help="Install .git/hooks/pre-commit when .git exists (default: enabled).",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview planned changes without writing any files.",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite existing template-managed files (never overwrites knowledge/, docs/, GEMINI.md, or custom .gitignore entries).",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    _configure_stdio()
    parser = build_parser()
    args = parser.parse_args(argv)

    if not TEMPLATE_DIR.is_dir():
        print(f"ERROR: Template directory not found: {TEMPLATE_DIR}", file=sys.stderr)
        return 1

    target_dir = args.target_dir.expanduser().resolve()
    if target_dir.exists() and not target_dir.is_dir():
        print(f"ERROR: target_dir exists and is not a directory: {target_dir}", file=sys.stderr)
        return 2

    project_name = (args.name or "").strip() or target_dir.name
    now_utc = datetime.now(timezone.utc)
    stack_info = _detect_stack(target_dir)

    placeholders: dict[str, str] = {
        "PROJECT_NAME": project_name,
        "DOCS_DIR": args.docs_mode,
        "DOCS_LABEL": "Knowledge Bundle" if args.docs_mode == "knowledge" else "Documentation",
        "DATE_YYYY_MM_DD": now_utc.strftime("%Y-%m-%d"),
        "TIMESTAMP_UTC": now_utc.strftime("%Y-%m-%dT%H:%M:%SZ"),
        **stack_info,
    }

    # 1. Pre-render and validate AGENTS.md (< 150 lines enforced) before creating target_dir
    agents_rendered = _render_text(
        (TEMPLATE_DIR / "AGENTS.md").read_text(encoding="utf-8"),
        placeholders,
    )
    agents_lines = len(agents_rendered.splitlines())
    if agents_lines >= 150:
        print(
            f"ERROR: Rendered AGENTS.md has {agents_lines} lines (must be < 150).",
            file=sys.stderr,
        )
        return 2

    if not target_dir.exists():
        if args.dry_run:
            print(f"[dry-run] Would create directory {target_dir}")
        else:
            target_dir.mkdir(parents=True, exist_ok=True)
            print(f"[create] directory {target_dir}")

    if (target_dir / "GEMINI.md").exists():
        print("[info] Existing GEMINI.md preserved; review consolidation into AGENTS.md.")

    _handle_standard_file(
        target_dir / "AGENTS.md",
        agents_rendered,
        label="AGENTS.md",
        force=args.force,
        dry_run=args.dry_run,
    )

    # 2. CLAUDE.md (2-line shim)
    claude_shim = (TEMPLATE_DIR / "CLAUDE.md").read_text(encoding="utf-8")
    _handle_standard_file(
        target_dir / "CLAUDE.md",
        claude_shim,
        label="CLAUDE.md",
        force=args.force,
        dry_run=args.dry_run,
    )

    # 3. .claude/commands/
    commands_src = TEMPLATE_DIR / ".claude" / "commands"
    for cmd_file in sorted(commands_src.glob("*.md")):
        rendered_cmd = _render_text(cmd_file.read_text(encoding="utf-8"), placeholders)
        _handle_standard_file(
            target_dir / ".claude" / "commands" / cmd_file.name,
            rendered_cmd,
            label=f".claude/commands/{cmd_file.name}",
            force=args.force,
            dry_run=args.dry_run,
        )

    # 4. Opt-in .claude/settings.json
    if args.with_claude_hooks:
        _merge_claude_settings(target_dir, force=args.force, dry_run=args.dry_run)

    # 5. Opt-in .mcp.json
    if args.with_mcp:
        mcp_text = (TEMPLATE_DIR / ".mcp.json").read_text(encoding="utf-8")
        _handle_standard_file(
            target_dir / ".mcp.json",
            mcp_text,
            label=".mcp.json",
            force=args.force,
            dry_run=args.dry_run,
        )

    # 6. OKF v0.2 knowledge/ or docs/ (never overwrite existing files)
    _scaffold_okf_docs(target_dir, args.docs_mode, placeholders, dry_run=args.dry_run)

    # 7. Order-aware .gitignore merge
    _merge_gitignore(target_dir, dry_run=args.dry_run)

    # 8. .git/hooks/pre-commit
    if args.install_hook:
        _install_pre_commit_hook(target_dir, force=args.force, dry_run=args.dry_run)
    else:
        print("[skip] pre-commit hook installation disabled (--no-install-hook)")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
