#!/usr/bin/env python3
"""
Systematic Obsidian + OKF v0.2 Scaffolder for Projects & YouTube Episodes.
Cross-platform (macOS/Linux symlinks & Windows mklink /J junctions).

Usage:
  # 1. Create or link a clean OKF Project under ~/knowledge/projects/<slug>
  python3 ~/knowledge/scripts/new_obsidian_workspace.py project my-app --title "My App" [--repo ~/my-app]

  # 2. Create a standardized Episode folder under projects/learn-ai-with-happy/episodes/<series>/<episode>
  python3 ~/knowledge/scripts/new_obsidian_workspace.py episode my-killer-ai-setup ep01-google-ai-pro --title "Ep 01 — 5-Tool Google AI Pro Setup"
"""

from __future__ import annotations

import argparse
import datetime as dt
import os
import subprocess
import sys
from pathlib import Path

KNOWLEDGE_ROOT = Path.home() / "knowledge"
PROJECTS_ROOT = KNOWLEDGE_ROOT / "projects"
EPISODES_ROOT = Path.home() / "learn-ai-with-happy" / "applied-ai-engineering"


def now_iso() -> str:
    return dt.datetime.now().astimezone().isoformat(timespec="seconds")


def write_if_missing(path: Path, content: str) -> bool:
    if path.exists():
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return True


def link_dir(src: Path, dst: Path) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)
    if dst.exists() or dst.is_symlink():
        return
    if os.name == "nt":
        subprocess.run(["cmd", "/c", "mklink", "/J", str(dst), str(src)], check=False, capture_output=True)
    else:
        os.symlink(src, dst)


def scaffold_project(slug: str, title: str, repo_path: str | None) -> Path:
    ts = now_iso()
    if repo_path:
        repo = Path(repo_path).expanduser().resolve()
        docs_dir = repo / ("docs" if (repo / "docs").is_dir() else "knowledge")
        docs_dir.mkdir(parents=True, exist_ok=True)
        link_dir(docs_dir, PROJECTS_ROOT / slug)
        target = docs_dir
    else:
        target = PROJECTS_ROOT / slug
        target.mkdir(parents=True, exist_ok=True)

    for sub in ("concepts", "diagrams"):
        (target / sub).mkdir(parents=True, exist_ok=True)

    write_if_missing(
        target / "index.md",
        f"""---
okf_version: "0.2"
type: Index
title: "{title}"
project: "{slug}"
tags: [project, {slug}, okf]
status: active
timestamp: {ts}
---

# {title}

## Core Files
- [Session Log](./log.md) — Chronological engineering & milestone changelog
- [Project Tasks](./tasks.md) — Active `- [ ]` checklist rolled up by Obsidian Tasks
- [Concepts](./concepts/) — Architecture, specs, and domain docs
- [Diagrams](./diagrams/) — Editable `.excalidraw.md` visual maps
""",
    )
    write_if_missing(
        target / "log.md",
        f"""# {title} — Session Changelog

## {ts[:10]} — Project Initialized
* Scaffolded standardized OKF v0.2 project structure in Obsidian (`index.md`, `log.md`, `tasks.md`, `concepts/`, `diagrams/`).
* **Next Step:** Define core goals and first milestone.
""",
    )
    write_if_missing(
        target / "tasks.md",
        f"""---
okf_version: "0.2"
type: Tasks
title: "{title} — Tasks"
project: "{slug}"
tags: [tasks, {slug}]
status: active
timestamp: {ts}
---

# {title} — Action Items

- [ ] Define Project Scope & First Milestone

## Live Rollup (All Notes in This Project)
```tasks
not done
path includes {slug}
```
""",
    )
    print(f"✓ Project ready: {PROJECTS_ROOT / slug} (backed by {target})")
    return PROJECTS_ROOT / slug


def scaffold_episode(series: str, ep_slug: str, title: str) -> Path:
    ts = now_iso()
    ep_dir = EPISODES_ROOT / series / ep_slug
    ep_dir.mkdir(parents=True, exist_ok=True)
    for sub in ("diagrams", "assets"):
        (ep_dir / sub).mkdir(parents=True, exist_ok=True)

    write_if_missing(
        ep_dir / "00_index.md",
        f"""---
okf_version: "0.2"
type: Episode Hub
title: "{title}"
series: "{series}"
episode: "{ep_slug}"
tags: [youtube, {series}, episode]
status: planning
timestamp: {ts}
---

# {title}

## Episode Pipeline
- [01 — Research & Tool Capabilities](./01_research.md)
- [02 — Beat Sheet & Scene Timing](./02_beat_sheet.md)
- [03 — Spoken Script Draft](./03_script.md)
- [04 — Viewer Homework & Hands-On Lab](./04_homework.md)
- [Diagrams](./diagrams/) · [Assets](./assets/)

## Production Checklist
- [ ] Lock Research & Tool Capabilities (`01_research.md`)
- [ ] Approve Scene-by-Scene Beat Sheet (`02_beat_sheet.md`)
- [ ] Finalize Spoken Script (`03_script.md`)
- [ ] Record Real Mic Audio (`s01`..`sN`)
- [ ] Render Dark-Mode Excalidraw Master via `excalidraw_episode_kit.py`
- [ ] Multimodal QA Review & Stage `unlisted` on `@LearnAIwithHappy`
""",
    )
    write_if_missing(
        ep_dir / "01_research.md",
        f"""---
okf_version: "0.2"
type: Research
title: "{title} — Research & Capabilities"
series: "{series}"
tags: [youtube, research, {series}]
status: draft
timestamp: {ts}
---

# Research & Capabilities — {title}

## Connect & Verify

## Core Capabilities

## In-Episode vs. Homework Triage
""",
    )
    write_if_missing(
        ep_dir / "02_beat_sheet.md",
        f"""---
okf_version: "0.2"
type: Beat Sheet
title: "{title} — Beat Sheet"
series: "{series}"
tags: [youtube, beat-sheet, {series}]
status: draft
timestamp: {ts}
---

# Beat Sheet — {title}

| Scene | Timestamp | Beat | Visual (`excalidraw_episode_kit.py`) | Goal |
| :---: | :---: | :--- | :--- | :--- |
| **S01** | `0:00–0:45` | Hook | | |
""",
    )
    write_if_missing(
        ep_dir / "03_script.md",
        f"""---
okf_version: "0.2"
type: Script
title: "{title} — Spoken Script"
series: "{series}"
tags: [youtube, script, {series}]
status: draft
timestamp: {ts}
---

# Spoken Script — {title}

## `S01` — Hook (`0:00–0:45`)
""",
    )
    write_if_missing(
        ep_dir / "04_homework.md",
        f"""---
okf_version: "0.2"
type: Lab
title: "{title} — Viewer Homework & Hands-On Lab"
series: "{series}"
tags: [youtube, homework, lab, {series}]
status: draft
timestamp: {ts}
---

# Viewer Homework — {title}

## 10-Minute Try-It-On-Your-Own Challenge
1. 
2. 
3. 
""",
    )
    print(f"✓ Episode ready: {ep_dir}")
    return ep_dir


def main() -> None:
    parser = argparse.ArgumentParser(description="Systematic Obsidian + OKF Project & Episode Scaffolder")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_proj = sub.add_parser("project", help="Scaffold or link a standardized OKF Project")
    p_proj.add_argument("slug", help="Folder slug (e.g. my-new-app)")
    p_proj.add_argument("--title", required=True, help="Human-readable project title")
    p_proj.add_argument("--repo", help="Optional local Git repo path to link into ~/knowledge/projects/")

    p_ep = sub.add_parser("episode", help="Scaffold a standardized YouTube Episode folder")
    p_ep.add_argument("series", help="Series folder slug (e.g. my-killer-ai-setup)")
    p_ep.add_argument("ep_slug", help="Episode folder slug (e.g. ep01-google-ai-pro)")
    p_ep.add_argument("--title", required=True, help="Human-readable episode title")

    args = parser.parse_args()
    if args.cmd == "project":
        scaffold_project(args.slug, args.title, args.repo)
    elif args.cmd == "episode":
        scaffold_episode(args.series, args.ep_slug, args.title)


if __name__ == "__main__":
    main()
