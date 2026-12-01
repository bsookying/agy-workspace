#!/usr/bin/env python3
"""
Global Antigravity Skills Manager (`~/.gemini/antigravity-cli/skills` <-> `~/skills-library`)

Non-destructively lists, searches, enables, and disables global skill directories
using zero-dependency Python 3 stdlib operations. Never deletes skill directories
or modifies `.antigravity-install-manifest.json`.

Usage:
  python ~/knowledge/scripts/skills_ctl.py list [--archived | --all] [--json]
  python ~/knowledge/scripts/skills_ctl.py search <query> [--archived | --all] [--json]
  python ~/knowledge/scripts/skills_ctl.py enable <name> [<name> ...] [--json]
  python ~/knowledge/scripts/skills_ctl.py disable <name> [<name> ...] [--json]
  python ~/knowledge/scripts/skills_ctl.py status [--json]
"""

from __future__ import annotations

import argparse
import errno
import json
import os
import re
import shutil
import sys
import uuid
from pathlib import Path
from typing import Any

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

MANIFEST_FILENAME = ".antigravity-install-manifest.json"
VALID_NAME_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")


def default_skills_dir() -> Path:
    env_val = os.environ.get("AGY_SKILLS_DIR", "").strip()
    if env_val:
        return Path(env_val).expanduser()
    return Path.home() / ".gemini" / "antigravity-cli" / "skills"


def default_library_dir() -> Path:
    env_val = os.environ.get("AGY_SKILLS_LIBRARY_DIR", "").strip()
    if env_val:
        return Path(env_val).expanduser()
    return Path.home() / "skills-library"


def _strip_inline_comment(value: str) -> str:
    """Strip unquoted YAML trailing comments."""
    in_squote = False
    in_dquote = False
    escaped = False
    for idx, ch in enumerate(value):
        if escaped:
            escaped = False
            continue
        if in_dquote:
            if ch == "\\":
                escaped = True
            elif ch == '"':
                in_dquote = False
            continue
        if in_squote:
            if ch == "'":
                in_squote = False
            continue
        if ch == '"':
            in_dquote = True
        elif ch == "'":
            in_squote = True
        elif ch == "#" and (idx == 0 or value[idx - 1].isspace()):
            return value[:idx].rstrip()
    return value.rstrip()


def _unescape_double_quoted(raw: str) -> str:
    escapes = {
        "n": "\n",
        "r": "\r",
        "t": "\t",
        "\\": "\\",
        '"': '"',
        "/": "/",
        "b": "\b",
        "f": "\f",
    }
    out: list[str] = []
    i = 0
    n = len(raw)
    while i < n:
        ch = raw[i]
        if ch == "\\" and i + 1 < n:
            nxt = raw[i + 1]
            if nxt in escapes:
                out.append(escapes[nxt])
                i += 2
                continue
        out.append(ch)
        i += 1
    return "".join(out)


def _fold_multiline_lines(lines: list[str]) -> str:
    """Fold YAML scalar lines: single newline -> space, blank line -> paragraph newline."""
    paragraphs: list[str] = []
    current: list[str] = []
    for ln in lines:
        stripped = ln.strip()
        if not stripped:
            if current:
                paragraphs.append(" ".join(current))
                current = []
        else:
            current.append(stripped)
    if current:
        paragraphs.append(" ".join(current))
    return "\n".join(paragraphs).strip()


def _parse_inline_list(raw: str) -> list[str]:
    inner = raw.strip()[1:-1].strip()
    if not inner:
        return []
    items: list[str] = []
    buf: list[str] = []
    quote: str | None = None
    idx = 0
    n = len(inner)
    while idx < n:
        ch = inner[idx]
        if quote == '"':
            if ch == "\\":
                if idx + 1 < n:
                    nxt = inner[idx + 1]
                    buf.append(
                        {"n": "\n", "r": "\r", "t": "\t", "\\": "\\", '"': '"'}.get(nxt, nxt)
                    )
                    idx += 2
                    continue
            elif ch == '"':
                quote = None
            else:
                buf.append(ch)
            idx += 1
            continue
        if quote == "'":
            if ch == "'":
                if idx + 1 < n and inner[idx + 1] == "'":
                    buf.append("'")
                    idx += 2
                    continue
                quote = None
            else:
                buf.append(ch)
            idx += 1
            continue
        if ch in ('"', "'"):
            quote = ch
        elif ch == ",":
            item = "".join(buf).strip()
            if item:
                items.append(item)
            buf = []
        else:
            buf.append(ch)
        idx += 1
    tail = "".join(buf).strip()
    if tail:
        items.append(tail)
    return items


def _collect_inline_list(first_val: str, fm_lines: list[str], start_idx: int) -> tuple[str, int]:
    """Collect a single-line or multiline `[...]` flow list into a single bracketed string."""
    parts: list[str] = []
    depth = 0
    quote: str | None = None
    idx = start_idx
    n = len(fm_lines)

    while idx < n:
        chunk = first_val if idx == start_idx else _strip_inline_comment(fm_lines[idx].strip())
        if chunk:
            parts.append(chunk)
            c_idx = 0
            c_len = len(chunk)
            while c_idx < c_len:
                ch = chunk[c_idx]
                if quote == '"':
                    if ch == "\\" and c_idx + 1 < c_len:
                        c_idx += 2
                        continue
                    if ch == '"':
                        quote = None
                elif quote == "'":
                    if ch == "'":
                        if c_idx + 1 < c_len and chunk[c_idx + 1] == "'":
                            c_idx += 2
                            continue
                        quote = None
                else:
                    if ch in ('"', "'"):
                        quote = ch
                    elif ch == "[":
                        depth += 1
                    elif ch == "]":
                        depth -= 1
                c_idx += 1
        idx += 1
        if depth <= 0 and quote is None:
            break

    return " ".join(parts), idx


def _find_closing_dquote(line: str, start: int = 1) -> int:
    escaped = False
    for idx in range(start, len(line)):
        ch = line[idx]
        if escaped:
            escaped = False
            continue
        if ch == "\\":
            escaped = True
        elif ch == '"':
            return idx
    return -1


def _find_closing_squote(line: str, start: int = 1) -> int:
    idx = start
    n = len(line)
    while idx < n:
        if line[idx] == "'":
            if idx + 1 < n and line[idx + 1] == "'":
                idx += 2
                continue
            return idx
        idx += 1
    return -1


def _parse_quoted_scalar(first_val: str, fm_lines: list[str], start_idx: int) -> tuple[str, int]:
    quote = first_val[0]
    close_fn = _find_closing_dquote if quote == '"' else _find_closing_squote
    close_pos = close_fn(first_val, 1)
    if close_pos != -1:
        inner = first_val[1:close_pos]
        text = _unescape_double_quoted(inner) if quote == '"' else inner.replace("''", "'")
        return text, start_idx + 1

    parts: list[str] = [first_val[1:]]
    idx = start_idx + 1
    n = len(fm_lines)
    while idx < n:
        ln = fm_lines[idx]
        cpos = close_fn(ln, 0)
        if cpos != -1:
            parts.append(ln[:cpos])
            idx += 1
            break
        parts.append(ln)
        idx += 1

    raw_lines = [
        _unescape_double_quoted(p) if quote == '"' else p.replace("''", "'")
        for p in parts
    ]
    return _fold_multiline_lines(raw_lines), idx


def _parse_block_scalar(indicator: str, fm_lines: list[str], start_idx: int) -> tuple[str, int]:
    style = indicator[0]  # '>' or '|'
    idx = start_idx + 1
    n = len(fm_lines)
    raw_lines: list[str] = []
    base_indent: int | None = None

    while idx < n:
        ln = fm_lines[idx]
        if not ln.strip():
            raw_lines.append("")
            idx += 1
            continue
        if not ln[0].isspace():
            break
        indent = len(ln) - len(ln.lstrip(" "))
        if base_indent is None:
            base_indent = indent
        raw_lines.append(ln[min(indent, base_indent):])
        idx += 1

    while raw_lines and not raw_lines[-1].strip():
        raw_lines.pop()

    if style == "|":
        return "\n".join(raw_lines).strip(), idx
    return _fold_multiline_lines(raw_lines), idx


def _normalize_tags(raw: Any) -> list[str]:
    if raw is None:
        return []
    if isinstance(raw, list):
        return [str(x).strip() for x in raw if str(x).strip()]
    if isinstance(raw, str):
        s = raw.strip()
        if not s or s.lower() in ("null", "~"):
            return []
        if s.startswith("[") and s.endswith("]"):
            return _parse_inline_list(s)
        return [part.strip().strip('"').strip("'") for part in s.split(",") if part.strip()]
    return []


def parse_frontmatter(text: str) -> dict[str, Any]:
    """
    Zero-dependency column-0-aware YAML frontmatter parser for SKILL.md files.
    Supports utf-8-sig, ---/... delimiters, nested mappings without top-level clobber,
    all 8 YAML description styles, and all 6 tags formats.
    """
    clean = text.lstrip("\ufeff")
    lines = clean.splitlines()
    if not lines or lines[0][:1].isspace() or lines[0].strip() != "---":
        return {}

    fm_lines: list[str] = []
    closed = False
    for ln in lines[1:]:
        if not ln[:1].isspace() and ln.strip() in ("---", "..."):
            closed = True
            break
        fm_lines.append(ln)

    if not closed:
        return {}

    data: dict[str, Any] = {}
    i = 0
    n = len(fm_lines)

    while i < n:
        ln = fm_lines[i]
        if not ln.strip() or ln.lstrip().startswith("#"):
            i += 1
            continue

        # Only parse column-0 keys at top level so nested metadata/plugin keys do not clobber.
        if ln[0].isspace():
            i += 1
            continue

        if ":" not in ln:
            i += 1
            continue

        key, rest = ln.split(":", 1)
        key = key.strip()
        if not key:
            i += 1
            continue

        val = _strip_inline_comment(rest.lstrip())

        if not val:
            # Empty inline value: could be YAML sequence (`- item`), nested mapping, or null.
            j = i + 1
            items: list[str] = []
            is_sequence = False
            saw_nested_mapping = False
            while j < n:
                nxt = fm_lines[j]
                if not nxt.strip() or nxt.lstrip().startswith("#"):
                    j += 1
                    continue
                stripped = nxt.lstrip()
                if not saw_nested_mapping and (stripped.startswith("- ") or stripped == "-"):
                    is_sequence = True
                    item_val = _strip_inline_comment(stripped[2:].strip()) if stripped.startswith("- ") else ""
                    if len(item_val) >= 2 and item_val[0] == '"' and item_val[-1] == '"':
                        item_val = _unescape_double_quoted(item_val[1:-1])
                    elif len(item_val) >= 2 and item_val[0] == "'" and item_val[-1] == "'":
                        item_val = item_val[1:-1].replace("''", "'")
                    if item_val:
                        items.append(item_val)
                    j += 1
                    continue
                if nxt[0].isspace():
                    # Nested mapping or scalar under empty key; skip cleanly without clobbering.
                    if not is_sequence:
                        saw_nested_mapping = True
                    j += 1
                    continue
                break
            data[key] = items if is_sequence else None
            i = j
            continue

        if val[0] in ("|", ">") and re.match(r"^[|>][+-]?\d*$", val):
            text_val, i = _parse_block_scalar(val, fm_lines, i)
            data[key] = text_val
            continue

        if val[0] in ('"', "'"):
            text_val, i = _parse_quoted_scalar(val, fm_lines, i)
            data[key] = text_val
            continue

        if val.startswith("["):
            collected, next_i = _collect_inline_list(val, fm_lines, i)
            if collected.endswith("]"):
                data[key] = _parse_inline_list(collected)
                i = next_i
                continue

        if val.lower() in ("null", "~"):
            data[key] = None
            i += 1
            continue

        # Unquoted scalar (single-line or indented multiline continuation)
        scalar_lines = [val]
        j = i + 1
        while j < n:
            nxt = fm_lines[j]
            if not nxt.strip():
                # Look ahead: only stay in scalar if another indented line follows.
                k = j + 1
                while k < n and not fm_lines[k].strip():
                    k += 1
                if k < n and fm_lines[k][0].isspace() and not fm_lines[k].lstrip().startswith("- "):
                    scalar_lines.append("")
                    j += 1
                    continue
                break
            if nxt[0].isspace() and not nxt.lstrip().startswith("- "):
                scalar_lines.append(nxt.strip())
                j += 1
                continue
            break

        data[key] = _fold_multiline_lines(scalar_lines) if len(scalar_lines) > 1 else val.strip()
        i = j

    if "tags" in data:
        data["tags"] = _normalize_tags(data["tags"])

    return data


def _extract_fallback_description(text: str) -> str:
    clean = text.lstrip("\ufeff")
    lines = clean.splitlines()
    start = 0
    if lines and not lines[0][:1].isspace() and lines[0].strip() == "---":
        for idx, ln in enumerate(lines[1:], start=1):
            if not ln[:1].isspace() and ln.strip() in ("---", "..."):
                start = idx + 1
                break
    for ln in lines[start:]:
        s = ln.strip()
        if s and not s.startswith("#"):
            return s
    return ""


def _read_skill_md(skill_md: Path) -> dict[str, Any]:
    text = skill_md.read_text(encoding="utf-8-sig", errors="replace")
    fm = parse_frontmatter(text)
    name = fm.get("name")
    if not isinstance(name, str) or not name.strip():
        name = skill_md.parent.name
    desc = fm.get("description")
    if not isinstance(desc, str) or not desc.strip():
        desc = _extract_fallback_description(text)
    cat = fm.get("category")
    category = cat.strip() if isinstance(cat, str) else ""
    tags = _normalize_tags(fm.get("tags"))
    return {
        "name": name.strip(),
        "description": desc.strip(),
        "category": category,
        "tags": tags,
    }


def _scan_dir_entry(entry: Path, state: str) -> dict[str, Any]:
    top_skill = entry / "SKILL.md"
    has_top = top_skill.is_file()

    nested_files = sorted(
        p for p in entry.rglob("SKILL.md") if p.is_file() and p != top_skill
    )
    nested_records: list[dict[str, Any]] = []
    for nf in nested_files:
        rel = nf.parent.relative_to(entry).as_posix()
        meta = _read_skill_md(nf)
        nested_records.append(
            {
                "rel_path": rel,
                "name": meta["name"],
                "description": meta["description"],
                "category": meta["category"],
                "tags": meta["tags"],
            }
        )

    if has_top:
        top_meta = _read_skill_md(top_skill)
        kind = "skill"
        description = top_meta["description"]
        fm_name = top_meta["name"]
        category = top_meta["category"]
        tags = top_meta["tags"]
    elif nested_records:
        kind = "nested-bundle"
        fm_name = entry.name
        sub_names = ", ".join(r["rel_path"] for r in nested_records[:5])
        suffix = ", ..." if len(nested_records) > 5 else ""
        description = f"Bundle ({len(nested_records)} sub-skills: {sub_names}{suffix})"
        category = ""
        tags = sorted({t for r in nested_records for t in r["tags"]})
    else:
        kind = "non-skill"
        fm_name = entry.name
        description = "Non-skill directory (no SKILL.md)"
        category = ""
        tags = []

    return {
        "dir_name": entry.name,
        "name": fm_name,
        "state": state,
        "kind": kind,
        "path": str(entry),
        "description": description,
        "category": category,
        "tags": tags,
        "has_top_skill_md": has_top,
        "nested_count": len(nested_records),
        "nested_skills": nested_records,
    }


def _exact_dir_map(root: Path) -> dict[str, Path]:
    if not root.is_dir():
        return {}
    return {
        p.name: p
        for p in sorted(root.iterdir(), key=lambda x: x.name)
        if p.is_dir() and not p.name.startswith(".")
    }


def _collect_entries(
    skills_dir: Path,
    library_dir: Path,
    archived: bool = False,
    all_scopes: bool = False,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Return (skill_entries, non_skill_entries) across requested scope(s)."""
    scopes: list[tuple[str, Path]] = []
    if all_scopes:
        scopes = [("active", skills_dir), ("archived", library_dir)]
    elif archived:
        scopes = [("archived", library_dir)]
    else:
        scopes = [("active", skills_dir)]

    skills: list[dict[str, Any]] = []
    non_skills: list[dict[str, Any]] = []

    for state, root in scopes:
        for _, entry in _exact_dir_map(root).items():
            rec = _scan_dir_entry(entry, state)
            if rec["kind"] == "non-skill":
                non_skills.append(rec)
            else:
                skills.append(rec)

    skills.sort(key=lambda r: (r["dir_name"].lower(), r["dir_name"], r["state"]))
    non_skills.sort(key=lambda r: (r["dir_name"].lower(), r["dir_name"], r["state"]))
    return skills, non_skills


def _validate_skill_names(names: list[str]) -> str | None:
    for name in names:
        if not name:
            return "Invalid skill name: empty string."
        if "\x00" in name:
            return f"Invalid skill name {name!r}: NUL byte not allowed."
        if name.startswith("."):
            return f"Invalid skill name {name!r}: hidden names and dotfiles are not allowed."
        if name.endswith("."):
            return f"Invalid skill name {name!r}: trailing dot is not allowed."
        if "/" in name or "\\" in name:
            if ".." in name:
                return f"Invalid skill name {name!r}: path traversal is not allowed."
            return (
                f"Invalid skill name {name!r}: use the top-level skill directory name "
                "(path separators are not allowed)."
            )
        if ".." in name or ":" in name or not VALID_NAME_RE.fullmatch(name):
            return (
                f"Invalid skill name {name!r}: must match ^[A-Za-z0-9][A-Za-z0-9._-]*$ "
                "without '..'."
            )
    return None


def _truncate(text: str, width: int = 72) -> str:
    single = " ".join(text.split())
    if len(single) <= width:
        return single
    return single[: width - 3].rstrip() + "..."


def cmd_list(args: argparse.Namespace, skills_dir: Path, library_dir: Path) -> int:
    skills, non_skills = _collect_entries(
        skills_dir, library_dir, archived=args.archived, all_scopes=args.all
    )

    active_count = sum(1 for s in skills if s["state"] == "active")
    archived_count = sum(1 for s in skills if s["state"] == "archived")
    non_skill_names = [f"{n['dir_name']} ({n['state']})" for n in non_skills]

    if getattr(args, "json", False):
        payload = {
            "skills_dir": str(skills_dir),
            "library_dir": str(library_dir),
            "scope": "all" if args.all else ("archived" if args.archived else "active"),
            "counts": {
                "skills": len(skills),
                "active": active_count,
                "archived": archived_count,
                "non_skill_dirs": len(non_skills),
            },
            "non_skill_dirs": [
                {"dir_name": n["dir_name"], "state": n["state"], "path": n["path"]}
                for n in non_skills
            ],
            "skills": [
                {
                    "dir_name": s["dir_name"],
                    "name": s["name"],
                    "state": s["state"],
                    "kind": s["kind"],
                    "category": s["category"],
                    "tags": s["tags"],
                    "nested_count": s["nested_count"],
                    "description": s["description"],
                }
                for s in skills
            ],
        }
        print(json.dumps(payload, indent=2, ensure_ascii=False))
        return 0

    for s in skills:
        tag_kind = f" [{s['kind']}]" if s["kind"] != "skill" else ""
        print(f"{s['dir_name']} ({s['state']}{tag_kind}) — {_truncate(s['description'])}")

    summary_parts = [f"{len(skills)} skill(s)"]
    if args.all:
        summary_parts.append(f"{active_count} active, {archived_count} archived")
    if non_skills:
        summary_parts.append(f"{len(non_skills)} non-skill dir(s): {', '.join(non_skill_names)}")
    print(f"\nTotal: {' | '.join(summary_parts)}")
    return 0


def cmd_search(args: argparse.Namespace, skills_dir: Path, library_dir: Path) -> int:
    query = args.query.strip()
    if not query:
        if getattr(args, "json", False):
            print(
                json.dumps(
                    {
                        "query": args.query,
                        "error": "search query cannot be empty.",
                        "matches": [],
                    },
                    indent=2,
                    ensure_ascii=False,
                )
            )
        else:
            print("Error: search query cannot be empty.", file=sys.stderr)
        return 2

    q = query.lower()
    skills, non_skills = _collect_entries(
        skills_dir, library_dir, archived=args.archived, all_scopes=args.all
    )

    matches: list[dict[str, Any]] = []
    for s in skills:
        matched_in: list[str] = []
        if q in s["dir_name"].lower():
            matched_in.append("dir_name")
        if q in s["name"].lower():
            matched_in.append("name")
        if q in s["description"].lower():
            matched_in.append("description")
        if q in s["category"].lower():
            matched_in.append("category")
        if any(q in t.lower() for t in s["tags"]):
            matched_in.append("tags")

        matched_nested: list[str] = []
        for ns in s["nested_skills"]:
            if (
                q in ns["rel_path"].lower()
                or q in ns["name"].lower()
                or q in ns["description"].lower()
                or q in ns["category"].lower()
                or any(q in t.lower() for t in ns["tags"])
            ):
                matched_nested.append(ns["rel_path"])

        if matched_nested:
            matched_in.append("nested_skills")

        if matched_in:
            matches.append(
                {
                    "dir_name": s["dir_name"],
                    "name": s["name"],
                    "state": s["state"],
                    "kind": s["kind"],
                    "category": s["category"],
                    "tags": s["tags"],
                    "nested_count": s["nested_count"],
                    "matched_in": matched_in,
                    "matched_nested": matched_nested,
                    "description": s["description"],
                }
            )

    if getattr(args, "json", False):
        payload = {
            "query": query,
            "scope": "all" if args.all else ("archived" if args.archived else "active"),
            "counts": {
                "matches": len(matches),
                "non_skill_dirs_skipped": len(non_skills),
            },
            "matches": matches,
        }
        print(json.dumps(payload, indent=2, ensure_ascii=False))
        return 0

    if not matches:
        hint = " Try --archived or --all." if not (args.archived or args.all) else ""
        print(f"No matching skills found for {query!r}.{hint}")
        return 0

    for m in matches:
        extra = ""
        if m["matched_nested"]:
            shown = ", ".join(f"{m['dir_name']}/{rel}" for rel in m["matched_nested"][:4])
            more = f" (+{len(m['matched_nested']) - 4} more)" if len(m["matched_nested"]) > 4 else ""
            extra = f" [nested: {shown}{more}]"
        print(f"{m['dir_name']} ({m['state']}){extra} — {_truncate(m['description'])}")

    print(f"\nFound {len(matches)} matching skill(s) for {query!r}.")
    return 0


def _move_dir_atomic(src_path: Path, dst_candidate: Path, src_root: Path, dst_root: Path) -> None:
    """
    Move `src_path` to `dst_candidate` atomically via `os.rename`.
    Same-volume errors (e.g., Windows WinError 32 / WinError 5) raise immediately
    with zero copies or partial deletions. Only cross-device moves (EXDEV) fall
    back to a staged copy-then-delete with full rollback on failure.
    """
    try:
        os.rename(src_path, dst_candidate)
        return
    except OSError as exc:
        if exc.errno != errno.EXDEV:
            raise

    src_temp = src_root / f".{src_path.name}.moving-{uuid.uuid4().hex[:8]}"
    stage_dir = dst_root / f".{dst_candidate.name}.staging-{uuid.uuid4().hex[:8]}"
    os.rename(src_path, src_temp)
    try:
        shutil.copytree(src_temp, stage_dir, symlinks=True)
        if os.path.lexists(dst_candidate):
            raise FileExistsError(f"Destination already exists at {dst_candidate}")
        os.rename(stage_dir, dst_candidate)
    except Exception:
        if os.path.lexists(stage_dir):
            shutil.rmtree(stage_dir, ignore_errors=True)
        if os.path.lexists(src_temp) and not os.path.lexists(src_path):
            os.rename(src_temp, src_path)
        raise
    shutil.rmtree(src_temp)


def _move_batch(
    names: list[str],
    action: str,
    skills_dir: Path,
    library_dir: Path,
    as_json: bool,
) -> int:
    err = _validate_skill_names(names)
    if err:
        if as_json:
            print(json.dumps({"action": action, "error": err, "results": []}, indent=2))
        else:
            print(f"Error: {err}", file=sys.stderr)
        return 2

    if action == "enable":
        src_root, dst_root = library_dir, skills_dir
        success_status, already_status = "enabled", "already_active"
    else:
        src_root, dst_root = skills_dir, library_dir
        success_status, already_status = "disabled", "already_archived"

    results: list[dict[str, Any]] = []
    any_failed = False
    src_map = _exact_dir_map(src_root)
    dst_map = _exact_dir_map(dst_root)

    for name in names:
        src_path = src_map.get(name)
        dst_candidate = dst_root / name
        dst_in_map = name in dst_map

        # Double-check symlink/path containment
        if src_path is not None and src_path.resolve().parent != src_root.resolve():
            any_failed = True
            results.append(
                {
                    "name": name,
                    "status": "error",
                    "detail": f"Resolved path escapes {src_root}.",
                }
            )
            continue

        # Check conflict (present in both source and destination, or destination path collides)
        if src_path is not None and (dst_in_map or os.path.lexists(dst_candidate)):
            any_failed = True
            results.append(
                {
                    "name": name,
                    "status": "conflict",
                    "detail": f"Destination already exists at {dst_candidate}; refusing to overwrite.",
                }
            )
            continue

        if src_path is None:
            any_failed = True
            if dst_in_map:
                results.append(
                    {
                        "name": name,
                        "status": already_status,
                        "detail": f"{name} is already in {dst_root}.",
                    }
                )
            else:
                results.append(
                    {
                        "name": name,
                        "status": "not_found",
                        "detail": f"{name} not found in {src_root} or {dst_root}.",
                    }
                )
            continue

        try:
            dst_root.mkdir(parents=True, exist_ok=True)
            if os.path.lexists(dst_candidate):
                any_failed = True
                results.append(
                    {
                        "name": name,
                        "status": "conflict",
                        "detail": f"Destination already exists at {dst_candidate}; refusing to overwrite.",
                    }
                )
                continue
            _move_dir_atomic(src_path, dst_candidate, src_root, dst_root)
            src_map.pop(name, None)
            dst_map[name] = dst_candidate
            results.append(
                {
                    "name": name,
                    "status": success_status,
                    "src": str(src_path),
                    "dst": str(dst_candidate),
                }
            )
        except (PermissionError, OSError) as exc:
            any_failed = True
            results.append(
                {
                    "name": name,
                    "status": "error",
                    "detail": f"Failed to move {src_path} -> {dst_candidate}: {exc}",
                }
            )

    if as_json:
        payload = {
            "action": action,
            "skills_dir": str(skills_dir),
            "library_dir": str(library_dir),
            "ok": not any_failed,
            "results": results,
        }
        print(json.dumps(payload, indent=2, ensure_ascii=False))
    else:
        for r in results:
            if r["status"] in ("enabled", "disabled"):
                print(f"[{r['status']}] {r['name']} -> {r['dst']}")
            else:
                print(f"[{r['status']}] {r['name']}: {r.get('detail', '')}", file=sys.stderr)

    return 1 if any_failed else 0


def cmd_status(args: argparse.Namespace, skills_dir: Path, library_dir: Path) -> int:
    active_skills, active_non = _collect_entries(skills_dir, library_dir, archived=False, all_scopes=False)
    archived_skills, archived_non = _collect_entries(skills_dir, library_dir, archived=True, all_scopes=False)

    manifest_path = skills_dir / MANIFEST_FILENAME
    manifest_info: dict[str, Any] = {
        "path": str(manifest_path),
        "exists": manifest_path.is_file(),
        "size_bytes": manifest_path.stat().st_size if manifest_path.is_file() else 0,
        "entry_count": None,
    }
    if manifest_path.is_file():
        try:
            mdata = json.loads(manifest_path.read_text(encoding="utf-8", errors="replace"))
            if isinstance(mdata, dict) and isinstance(mdata.get("entries"), list):
                manifest_info["entry_count"] = len(mdata["entries"])
        except Exception:
            pass

    active_total_dirs = len(active_skills) + len(active_non)
    archived_total_dirs = len(archived_skills) + len(archived_non)

    if getattr(args, "json", False):
        payload = {
            "skills_dir": str(skills_dir),
            "library_dir": str(library_dir),
            "active": {
                "skills": len(active_skills),
                "non_skill_dirs": [n["dir_name"] for n in active_non],
                "total_dirs": active_total_dirs,
            },
            "archived": {
                "skills": len(archived_skills),
                "non_skill_dirs": [n["dir_name"] for n in archived_non],
                "total_dirs": archived_total_dirs,
            },
            "total_dirs": active_total_dirs + archived_total_dirs,
            "manifest": manifest_info,
        }
        print(json.dumps(payload, indent=2, ensure_ascii=False))
        return 0

    print(f"Skills dir:   {skills_dir}")
    print(f"Library dir:  {library_dir}")
    print(f"Active:       {len(active_skills)} skills, {len(active_non)} non-skill dirs ({active_total_dirs} total dirs)")
    print(f"Archived:     {len(archived_skills)} skills, {len(archived_non)} non-skill dirs ({archived_total_dirs} total dirs)")
    print(f"Total dirs:   {active_total_dirs + archived_total_dirs}")
    if manifest_info["exists"]:
        entries_note = f", {manifest_info['entry_count']} entries" if manifest_info["entry_count"] is not None else ""
        print(f"Manifest:     present ({manifest_info['size_bytes']} B{entries_note})")
    else:
        print("Manifest:     not present")
    return 0


def build_parser() -> argparse.ArgumentParser:
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument(
        "--skills-dir",
        "--active-dir",
        dest="skills_dir",
        default=argparse.SUPPRESS,
        help="Override active skills directory (env: AGY_SKILLS_DIR)",
    )
    common.add_argument(
        "--library-dir",
        dest="library_dir",
        default=argparse.SUPPRESS,
        help="Override archived skills library directory (env: AGY_SKILLS_LIBRARY_DIR)",
    )
    common.add_argument(
        "--json",
        action="store_true",
        default=argparse.SUPPRESS,
        help="Emit JSON output",
    )

    parser = argparse.ArgumentParser(
        description="Manage global Antigravity skills non-destructively.",
        parents=[common],
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_list = sub.add_parser("list", parents=[common], help="List active and/or archived skills")
    scope_list = p_list.add_mutually_exclusive_group()
    scope_list.add_argument("--archived", action="store_true", help="List archived skills in library")
    scope_list.add_argument("--all", action="store_true", help="List both active and archived skills")

    p_search = sub.add_parser("search", parents=[common], help="Search skill names, descriptions, tags, and sub-skills")
    p_search.add_argument("query", help="Case-insensitive search query")
    scope_search = p_search.add_mutually_exclusive_group()
    scope_search.add_argument("--archived", action="store_true", help="Search archived skills in library")
    scope_search.add_argument("--all", action="store_true", help="Search both active and archived skills")

    p_enable = sub.add_parser("enable", parents=[common], help="Move skill(s) from library into active skills dir")
    p_enable.add_argument("names", nargs="+", metavar="NAME", help="Top-level skill directory name(s)")

    p_disable = sub.add_parser("disable", parents=[common], help="Move skill(s) from active skills dir into library")
    p_disable.add_argument("names", nargs="+", metavar="NAME", help="Top-level skill directory name(s)")

    sub.add_parser("status", parents=[common], help="Show active/archived skill counts and manifest status")

    return parser


def _resolve_dir_arg(
    args: argparse.Namespace, attr: str, flag_label: str, default_fn: Any
) -> Path | None:
    if not hasattr(args, attr):
        return default_fn()
    raw = getattr(args, attr)
    if not isinstance(raw, str) or not raw.strip() or "\x00" in raw:
        print(f"Error: {flag_label} cannot be empty or contain NUL bytes.", file=sys.stderr)
        return None
    return Path(raw).expanduser()


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    skills_dir = _resolve_dir_arg(args, "skills_dir", "--skills-dir/--active-dir", default_skills_dir)
    if skills_dir is None:
        return 2
    library_dir = _resolve_dir_arg(args, "library_dir", "--library-dir", default_library_dir)
    if library_dir is None:
        return 2

    as_json = bool(getattr(args, "json", False))
    args.json = as_json

    if args.cmd == "list":
        return cmd_list(args, skills_dir, library_dir)
    if args.cmd == "search":
        return cmd_search(args, skills_dir, library_dir)
    if args.cmd == "enable":
        return _move_batch(args.names, "enable", skills_dir, library_dir, as_json)
    if args.cmd == "disable":
        return _move_batch(args.names, "disable", skills_dir, library_dir, as_json)
    if args.cmd == "status":
        return cmd_status(args, skills_dir, library_dir)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
