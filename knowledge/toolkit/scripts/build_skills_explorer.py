#!/usr/bin/env python3
"""
Build a self-contained, searchable HTML Skills Explorer (`~/knowledge/skills_explorer.html`)
from all installed Antigravity / Gemini skills across:
  1. Personal skills      (~/.gemini/config/skills/*/SKILL.md)
  2. Plugin skills        (~/.gemini/config/plugins/*/skills/*/SKILL.md)
  3. Curated CLI skills   (~/.gemini/antigravity-cli/skills/*/SKILL.md)
  4. Community skill pack (~/.gemini/skills/*/SKILL.md)

Usage:
  python ~/knowledge/scripts/build_skills_explorer.py
  python ~/knowledge/scripts/build_skills_explorer.py --open
"""

from __future__ import annotations

import argparse
import html
import json
import os
import re
import sys
import webbrowser
from datetime import datetime
from pathlib import Path
from typing import Any

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HOME = Path.home()
KNOWLEDGE_DIR = HOME / "knowledge"
OUTPUT_HTML = KNOWLEDGE_DIR / "skills_explorer.html"

TOP_PICKS = {
    "security-auditor",
    "differential-review",
    "systematic-debugging",
    "terraform-skill",
    "flutter-expert",
    "flutter",
    "revenuecat",
    "mobile-design",
    "android_ui_verification",
    "marketing-copy",
    "fb-community-page",
    "youtube-manager",
    "youtube-studio-production",
    "blog-writing-guide",
    "avoid-ai-writing",
    "frontend-design",
    "bento",
    "okf",
    "wrapup",
    "simplify-code",
    "docker-expert",
    "container-security-hardening",
    "red-team-tactics",
    "playwright-skill",
    "supabase",
}

SLASH_COMMANDS = [
    ("/grill-me", "Fuzzy idea or big design decision — interview me first", "/grill-me let's design our v2 onboarding flow"),
    ("/plan", "Multi-step build — map the plan before editing code", "/plan migrate testing-setup into automation-testing"),
    ("/boost", "Hard debugging or architecture needing deep verification", "/boost audit our Supabase RLS policies"),
    ("/teamwork", "Large multi-file build suited for parallel agents", "/teamwork build Labs 06-11 in parallel"),
    ("/goal", "Long autonomous run with a clear finish condition", "/goal get all 27 QA suites passing"),
    ("/compact", "Chat is getting long — free up context window", "/compact"),
    ("/learn", "Save a hard-won fix or preference permanently", "/learn always use -gpu auto on Apple Silicon"),
    ("/schedule", "Set a timer or recurring cron prompt", "/schedule check build status in 20 minutes"),
    ("/update", "Update OKF knowledge/, log quota & sync Mac/Win", "/update"),
    ("/wrapup", "Verify build, document handover & sync to GitHub", "/wrapup"),
]

CATEGORY_RULES: list[tuple[str, list[str]]] = [
    ("Security & Cyber", [
        "security", "pentest", "red-team", "audit", "vuln", "xss", "sql-injection",
        "idor", "owasp", "threat", "malware", "reverse-engineer", "firmware",
        "ffuf", "burp", "metasploit", "shodan", "wireshark", "secrets", "gdpr",
        "pci", "compliance", "hardening", "privilege-escalation", "auth", "stride",
        "differential-review", "zeroize", "sast", "semgrep", "mitre", "cve"
    ]),
    ("Flutter & Mobile", [
        "flutter", "dart", "android", "ios", "swift", "xcode", "expo", "react-native",
        "mobile", "revenuecat", "rc-", "app-store", "play-billing", "kotlin", "hig-",
        "adb", "emulator"
    ]),
    ("Cloud, DevOps & Containers", [
        "docker", "podman", "k8s", "kubernetes", "terraform", "aws", "azure", "gcp",
        "cloud", "helm", "istio", "linkerd", "gitops", "prometheus", "grafana",
        "ci-cd", "cicd", "github-actions", "gitlab", "vercel", "cloudflare", "vps",
        "linux", "bash", "powershell", "windows", "tmux", "ssh", "deploy", "devops",
        "observability", "tracing", "nginx", "container"
    ]),
    ("Web & Frontend", [
        "react", "nextjs", "next.js", "svelte", "vue", "angular", "tailwind", "css",
        "html", "frontend", "ui-", "ux-", "shadcn", "radix", "design", "glassmorphism",
        "threejs", "d3", "animation", "gsap", "bento", "a11y", "accessibility",
        "stitch", "figma", "astro", "shopify", "wordpress", "web-", "chrome", "browser"
    ]),
    ("AI, Agents & Prompts", [
        "agent", "llm", "prompt", "rag", "embedding", "vector", "mcp", "claude",
        "gemini", "openai", "huggingface", "hf-", "langchain", "langgraph", "crewai",
        "swarm", "subagent", "memory", "context", "token", "skill", "fal-", "imagen",
        "voice", "eval", "fine-tun", "ml-", "ai-", "deep-research", "notebooklm"
    ]),
    ("Marketing, YouTube & Writing", [
        "marketing", "youtube", "seo", "copy", "blog", "content", "social", "fb-",
        "facebook", "twitter", "linkedin", "instagram", "tiktok", "email", "newsletter",
        "cro", "headline", "pitch", "brand", "writing", "prose", "slide", "ppt",
        "video", "podcast", "remotion", "thumbnail", "geo-", "aeo"
    ]),
    ("Data, Backend & Databases", [
        "sql", "postgres", "supabase", "database", "db", "redis", "mongo", "prisma",
        "drizzle", "graphql", "api", "fastapi", "django", "rails", "dotnet", "golang",
        "rust", "python", "node", "typescript", "java", "kafka", "event", "bigquery",
        "snowflake", "dbt", "airflow", "pandas", "polars", "matplotlib", "warehouse",
        "stripe", "payment", "backend"
    ]),
    ("Testing & QA", [
        "test", "tdd", "playwright", "cypress", "selenium", "pytest", "jest", "vitest",
        "qa", "debug", "e2e", "load-test", "k6", "fuzz", "verification", "benchmark",
        "performance", "profil"
    ]),
    ("Workflow, Git & Docs", [
        "git", "github", "pr-", "commit", "merge", "okf", "doc", "readme", "wiki",
        "plan", "review", "refactor", "clean", "wrapup", "changelog", "issue",
        "jira", "linear", "notion", "obsidian", "slack", "diary", "conductor"
    ]),
]


def parse_skill_md(path: Path) -> tuple[dict[str, str], str]:
    """Parse YAML frontmatter (lightweight, zero-dependency) and return (meta, body)."""
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except Exception:
        return {}, ""

    text = text.lstrip("\ufeff")
    meta: dict[str, str] = {}
    body = text

    if text.startswith("---"):
        lines = text.splitlines()
        end_idx = None
        for i in range(1, min(len(lines), 80)):
            if lines[i].strip() == "---":
                end_idx = i
                break
        if end_idx is not None:
            fm_lines = lines[1:end_idx]
            body = "\n".join(lines[end_idx + 1 :]).strip()
            current_key = None
            current_vals: list[str] = []
            for raw in fm_lines:
                m = re.match(r"^([A-Za-z0-9_-]+)\s*:\s*(.*)$", raw)
                if m and not raw.startswith((" ", "\t")):
                    if current_key:
                        meta[current_key] = " ".join(current_vals).strip().strip('"').strip("'")
                    current_key = m.group(1).lower()
                    val = m.group(2).strip()
                    if val in ("|", ">", "|-", ">-"):
                        current_vals = []
                    else:
                        current_vals = [val]
                elif current_key and raw.startswith((" ", "\t")):
                    current_vals.append(raw.strip())
            if current_key:
                meta[current_key] = " ".join(current_vals).strip().strip('"').strip("'")

    return meta, body


def extract_headings(body: str) -> list[str]:
    headings: list[str] = []
    for line in body.splitlines():
        m = re.match(r"^#{1,3}\s+(.+)$", line.strip())
        if m:
            h = re.sub(r"[`*_\[\]]", "", m.group(1)).strip()
            if h and len(h) <= 70 and h not in headings:
                headings.append(h)
        if len(headings) >= 8:
            break
    return headings


def extract_preview(body: str, max_chars: int = 850) -> str:
    # Remove fenced code blocks if very long, keep concise readable excerpt
    cleaned = re.sub(r"\n{3,}", "\n\n", body.strip())
    if len(cleaned) > max_chars:
        cleaned = cleaned[:max_chars].rsplit(" ", 1)[0] + "..."
    return cleaned


def categorize(name: str, desc: str, plugin: str = "") -> str:
    haystack = f"{name} {desc} {plugin}".lower()
    for cat, keywords in CATEGORY_RULES:
        for kw in keywords:
            if kw in haystack:
                return cat
    return "Other"


def collect_skills() -> list[dict[str, Any]]:
    sources: list[tuple[str, int, Path, str]] = [
        ("Personal", 1, HOME / ".gemini" / "config" / "skills", "flat"),
        ("Plugin", 2, HOME / ".gemini" / "config" / "plugins", "plugin"),
        ("Curated CLI", 3, HOME / ".gemini" / "antigravity-cli" / "skills", "flat"),
        ("Community Pack", 4, HOME / ".gemini" / "skills", "flat"),
    ]

    by_id: dict[str, dict[str, Any]] = {}

    for source_label, priority, base_dir, mode in sources:
        if not base_dir.exists():
            continue

        skill_files: list[tuple[Path, str]] = []
        if mode == "flat":
            for child in sorted(base_dir.iterdir()):
                if child.is_dir():
                    md = child / "SKILL.md"
                    if md.exists():
                        skill_files.append((md, ""))
        elif mode == "plugin":
            for plugin_dir in sorted(base_dir.iterdir()):
                if not plugin_dir.is_dir():
                    continue
                skills_sub = plugin_dir / "skills"
                if skills_sub.exists():
                    for child in sorted(skills_sub.iterdir()):
                        if child.is_dir():
                            md = child / "SKILL.md"
                            if md.exists():
                                skill_files.append((md, plugin_dir.name))
                # Also check direct SKILL.md inside plugin root
                root_md = plugin_dir / "SKILL.md"
                if root_md.exists():
                    skill_files.append((root_md, plugin_dir.name))

        for md_path, plugin_name in skill_files:
            folder_name = md_path.parent.name
            meta, body = parse_skill_md(md_path)
            skill_name = meta.get("name") or folder_name
            slug = folder_name.lower()
            desc = meta.get("description", "").strip()
            if not desc:
                # Fall back to first non-heading paragraph
                for para in body.split("\n\n"):
                    p = para.strip()
                    if p and not p.startswith("#") and not p.startswith("```"):
                        desc = re.sub(r"\s+", " ", p)[:220]
                        break
            if not desc:
                desc = "No description provided in SKILL.md."

            is_top = (
                slug in TOP_PICKS
                or skill_name.lower() in TOP_PICKS
                or source_label == "Personal"
            )
            recommended = source_label in ("Personal", "Plugin", "Curated CLI") or is_top

            record = {
                "id": folder_name,
                "name": skill_name,
                "desc": desc,
                "source": source_label,
                "plugin": plugin_name,
                "priority": priority,
                "top": is_top,
                "recommended": recommended,
                "category": categorize(skill_name, desc, plugin_name),
                "headings": extract_headings(body),
                "preview": extract_preview(body),
                "path": str(md_path).replace("\\", "/"),
                "also_in": [],
            }

            if slug in by_id:
                existing = by_id[slug]
                if source_label not in existing["also_in"] and source_label != existing["source"]:
                    existing["also_in"].append(source_label)
            else:
                by_id[slug] = record

    items = list(by_id.values())
    items.sort(key=lambda x: (0 if x["top"] else 1, x["priority"], x["name"].lower()))
    return items


HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Antigravity Skills Explorer — Ben's Installed Skills</title>
<style>
  :root[data-theme="dark"] {
    --bg: #0d1117;
    --bg-elev: #161b22;
    --bg-card: #161b22;
    --bg-hover: #1f2630;
    --border: #30363d;
    --text: #e6edf3;
    --text-muted: #8b949e;
    --accent: #58a6ff;
    --accent-soft: rgba(88, 166, 255, 0.14);
    --green: #3fb950;
    --green-soft: rgba(63, 185, 80, 0.14);
    --purple: #bc8cff;
    --purple-soft: rgba(188, 140, 255, 0.14);
    --amber: #d29922;
    --amber-soft: rgba(210, 153, 34, 0.15);
    --pink: #f778ba;
    --pink-soft: rgba(247, 120, 186, 0.14);
    --code-bg: #0b0f14;
    --shadow: 0 12px 32px rgba(0, 0, 0, 0.45);
  }
  :root[data-theme="light"] {
    --bg: #f6f8fa;
    --bg-elev: #ffffff;
    --bg-card: #ffffff;
    --bg-hover: #f3f4f6;
    --border: #d0d7de;
    --text: #1f2328;
    --text-muted: #656d76;
    --accent: #0969da;
    --accent-soft: rgba(9, 105, 218, 0.1);
    --green: #1a7f37;
    --green-soft: rgba(26, 127, 55, 0.1);
    --purple: #8250df;
    --purple-soft: rgba(130, 80, 223, 0.1);
    --amber: #9a6700;
    --amber-soft: rgba(154, 103, 0, 0.12);
    --pink: #bf3989;
    --pink-soft: rgba(191, 57, 137, 0.1);
    --code-bg: #f0f2f5;
    --shadow: 0 12px 32px rgba(31, 35, 40, 0.12);
  }

  * { box-sizing: border-box; }
  body {
    margin: 0;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Inter, sans-serif;
    background: var(--bg);
    color: var(--text);
    line-height: 1.5;
  }

  .container {
    max-width: 1320px;
    margin: 0 auto;
    padding: 24px 20px 64px;
  }

  /* Header */
  header {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 16px;
    margin-bottom: 20px;
  }
  .brand h1 {
    margin: 0;
    font-size: 1.65rem;
    letter-spacing: -0.02em;
    display: flex;
    align-items: center;
    gap: 10px;
  }
  .brand p {
    margin: 4px 0 0;
    color: var(--text-muted);
    font-size: 0.92rem;
  }
  .header-actions {
    display: flex;
    gap: 8px;
    align-items: center;
  }
  .btn {
    background: var(--bg-elev);
    border: 1px solid var(--border);
    color: var(--text);
    padding: 7px 12px;
    border-radius: 8px;
    font-size: 0.85rem;
    cursor: pointer;
    display: inline-flex;
    align-items: center;
    gap: 6px;
    transition: background 0.15s, border-color 0.15s;
  }
  .btn:hover { background: var(--bg-hover); border-color: var(--accent); }
  .btn-primary {
    background: var(--accent);
    border-color: var(--accent);
    color: #fff;
    font-weight: 600;
  }
  .btn-primary:hover { opacity: 0.9; background: var(--accent); }

  /* How to use banner */
  .howto {
    background: var(--bg-elev);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 16px 18px;
    margin-bottom: 18px;
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
    gap: 14px;
  }
  .howto-item {
    display: flex;
    gap: 10px;
    align-items: flex-start;
  }
  .howto-num {
    width: 24px;
    height: 24px;
    border-radius: 50%;
    background: var(--accent-soft);
    color: var(--accent);
    font-weight: 700;
    font-size: 0.8rem;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
    margin-top: 2px;
  }
  .howto-item strong { display: block; font-size: 0.9rem; margin-bottom: 2px; }
  .howto-item span { font-size: 0.83rem; color: var(--text-muted); }
  code {
    background: var(--code-bg);
    border: 1px solid var(--border);
    padding: 1px 6px;
    border-radius: 5px;
    font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
    font-size: 0.82em;
  }

  /* Collapsible slash commands */
  details.slash-panel {
    background: var(--bg-elev);
    border: 1px solid var(--border);
    border-radius: 12px;
    margin-bottom: 18px;
    overflow: hidden;
  }
  details.slash-panel summary {
    padding: 12px 18px;
    cursor: pointer;
    font-weight: 600;
    font-size: 0.93rem;
    list-style: none;
    display: flex;
    align-items: center;
    justify-content: space-between;
  }
  details.slash-panel summary::-webkit-details-marker { display: none; }
  .slash-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(290px, 1fr));
    gap: 10px;
    padding: 0 18px 16px;
  }
  .slash-card {
    background: var(--bg);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 10px 12px;
    display: flex;
    flex-direction: column;
    gap: 4px;
  }
  .slash-top {
    display: flex;
    justify-content: space-between;
    align-items: center;
  }
  .slash-cmd {
    font-weight: 700;
    color: var(--accent);
    font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
    font-size: 0.9rem;
  }
  .slash-desc { font-size: 0.82rem; color: var(--text-muted); }
  .slash-ex { font-size: 0.78rem; color: var(--text-muted); font-family: ui-monospace, monospace; opacity: 0.85; }

  /* Controls */
  .controls {
    position: sticky;
    top: 0;
    z-index: 20;
    background: var(--bg);
    padding: 10px 0 14px;
    border-bottom: 1px solid var(--border);
    margin-bottom: 18px;
  }
  .search-row {
    display: flex;
    gap: 10px;
    flex-wrap: wrap;
    margin-bottom: 12px;
  }
  .search-wrap {
    position: relative;
    flex: 1;
    min-width: 260px;
  }
  .search-wrap input {
    width: 100%;
    padding: 11px 40px 11px 14px;
    border-radius: 10px;
    border: 1px solid var(--border);
    background: var(--bg-elev);
    color: var(--text);
    font-size: 0.95rem;
    outline: none;
  }
  .search-wrap input:focus { border-color: var(--accent); box-shadow: 0 0 0 3px var(--accent-soft); }
  .clear-btn {
    position: absolute;
    right: 10px;
    top: 50%;
    transform: translateY(-50%);
    background: none;
    border: none;
    color: var(--text-muted);
    cursor: pointer;
    font-size: 1rem;
    display: none;
  }

  /* Tabs & Pills */
  .tabs, .cats {
    display: flex;
    gap: 6px;
    flex-wrap: wrap;
    align-items: center;
  }
  .tabs { margin-bottom: 10px; }
  .tab {
    background: var(--bg-elev);
    border: 1px solid var(--border);
    color: var(--text-muted);
    padding: 6px 12px;
    border-radius: 999px;
    font-size: 0.84rem;
    font-weight: 500;
    cursor: pointer;
    display: inline-flex;
    align-items: center;
    gap: 6px;
    transition: all 0.15s;
  }
  .tab:hover { color: var(--text); border-color: var(--accent); }
  .tab.active {
    background: var(--accent-soft);
    border-color: var(--accent);
    color: var(--accent);
    font-weight: 600;
  }
  .tab .cnt {
    font-size: 0.76rem;
    opacity: 0.85;
  }

  .cat-pill {
    background: transparent;
    border: 1px solid var(--border);
    color: var(--text-muted);
    padding: 4px 10px;
    border-radius: 6px;
    font-size: 0.78rem;
    cursor: pointer;
  }
  .cat-pill:hover { color: var(--text); border-color: var(--text-muted); }
  .cat-pill.active {
    background: var(--text);
    color: var(--bg);
    border-color: var(--text);
    font-weight: 600;
  }

  .status-bar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 10px;
    margin-bottom: 14px;
    font-size: 0.85rem;
    color: var(--text-muted);
  }
  .hint-banner {
    background: var(--amber-soft);
    border: 1px solid var(--amber);
    color: var(--text);
    padding: 6px 12px;
    border-radius: 8px;
    font-size: 0.83rem;
    display: none;
    align-items: center;
    gap: 10px;
  }

  /* Grid */
  .grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(310px, 1fr));
    gap: 14px;
  }
  .card {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 15px 16px;
    display: flex;
    flex-direction: column;
    gap: 8px;
    cursor: pointer;
    transition: transform 0.12s, border-color 0.15s, background 0.15s;
  }
  .card:hover {
    border-color: var(--accent);
    background: var(--bg-hover);
    transform: translateY(-1px);
  }
  .card-head {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    gap: 8px;
  }
  .card-title {
    font-weight: 700;
    font-size: 0.98rem;
    color: var(--text);
    word-break: break-word;
    font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  }
  .star-btn {
    background: none;
    border: none;
    font-size: 1.05rem;
    cursor: pointer;
    color: var(--text-muted);
    padding: 0 2px;
    line-height: 1;
  }
  .star-btn.starred { color: #f5b942; }
  .card-desc {
    font-size: 0.86rem;
    color: var(--text-muted);
    display: -webkit-box;
    -webkit-line-clamp: 3;
    -webkit-box-orient: vertical;
    overflow: hidden;
    flex: 1;
  }
  .badges {
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
    align-items: center;
    margin-top: 2px;
  }
  .badge {
    font-size: 0.72rem;
    padding: 2px 8px;
    border-radius: 999px;
    font-weight: 600;
  }
  .b-personal { background: var(--green-soft); color: var(--green); }
  .b-plugin { background: var(--purple-soft); color: var(--purple); }
  .b-cli { background: var(--accent-soft); color: var(--accent); }
  .b-community { background: rgba(139, 148, 158, 0.16); color: var(--text-muted); }
  .b-top { background: var(--amber-soft); color: var(--amber); }
  .b-cat { background: var(--code-bg); color: var(--text-muted); border: 1px solid var(--border); font-weight: 500; }

  .card-foot {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding-top: 8px;
    border-top: 1px solid var(--border);
    margin-top: 4px;
  }
  .copy-mini {
    background: var(--code-bg);
    border: 1px solid var(--border);
    color: var(--text);
    font-size: 0.76rem;
    padding: 4px 8px;
    border-radius: 6px;
    cursor: pointer;
    font-family: ui-monospace, monospace;
  }
  .copy-mini:hover { border-color: var(--accent); color: var(--accent); }
  .inspect-lbl { font-size: 0.78rem; color: var(--accent); font-weight: 500; }

  .load-more-wrap {
    text-align: center;
    margin-top: 24px;
  }

  /* Modal */
  .modal-backdrop {
    position: fixed;
    inset: 0;
    background: rgba(0, 0, 0, 0.65);
    display: none;
    align-items: center;
    justify-content: center;
    padding: 20px;
    z-index: 100;
  }
  .modal-backdrop.open { display: flex; }
  .modal {
    background: var(--bg-elev);
    border: 1px solid var(--border);
    border-radius: 14px;
    max-width: 760px;
    width: 100%;
    max-height: 88vh;
    overflow-y: auto;
    box-shadow: var(--shadow);
    padding: 22px 24px;
  }
  .modal-header {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    gap: 12px;
    margin-bottom: 12px;
  }
  .modal-header h2 {
    margin: 0;
    font-size: 1.35rem;
    font-family: ui-monospace, monospace;
  }
  .close-modal {
    background: none;
    border: 1px solid var(--border);
    color: var(--text);
    border-radius: 8px;
    width: 32px;
    height: 32px;
    font-size: 1.1rem;
    cursor: pointer;
  }
  .modal-section {
    margin-top: 16px;
  }
  .modal-section h3 {
    margin: 0 0 8px;
    font-size: 0.82rem;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: var(--text-muted);
  }
  .prompt-box {
    display: flex;
    gap: 8px;
    align-items: center;
    background: var(--code-bg);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 10px 12px;
    font-family: ui-monospace, monospace;
    font-size: 0.88rem;
  }
  .prompt-box span { flex: 1; word-break: break-all; }
  .headings-list {
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
  }
  .heading-chip {
    background: var(--bg);
    border: 1px solid var(--border);
    border-radius: 6px;
    padding: 3px 9px;
    font-size: 0.8rem;
    color: var(--text);
  }
  .preview-box {
    background: var(--code-bg);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 12px 14px;
    font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
    font-size: 0.8rem;
    white-space: pre-wrap;
    color: var(--text-muted);
    max-height: 260px;
    overflow-y: auto;
  }

  .toast {
    position: fixed;
    bottom: 22px;
    right: 22px;
    background: var(--accent);
    color: #fff;
    padding: 9px 15px;
    border-radius: 8px;
    font-size: 0.85rem;
    font-weight: 600;
    opacity: 0;
    transform: translateY(10px);
    transition: all 0.2s;
    pointer-events: none;
    z-index: 200;
  }
  .toast.show { opacity: 1; transform: translateY(0); }

  .empty {
    text-align: center;
    padding: 48px 20px;
    color: var(--text-muted);
  }
</style>
</head>
<body>
<div class="container">
  <header>
    <div class="brand">
      <h1>🧭 Antigravity Skills Explorer</h1>
      <p id="subtitle">Generated __GENERATED_AT__ · __TOTAL_COUNT__ installed skills across 4 sources</p>
    </div>
    <div class="header-actions">
      <button class="btn" id="themeToggle">☀️ Light Mode</button>
    </div>
  </header>

  <section class="howto">
    <div class="howto-item">
      <div class="howto-num">1</div>
      <div>
        <strong>Plain English auto-loads skills</strong>
        <span>You don't need to memorize names. Just describe what you want and the agent loads the best match automatically.</span>
      </div>
    </div>
    <div class="howto-item">
      <div class="howto-num">2</div>
      <div>
        <strong>Force a specific skill anytime</strong>
        <span>Type <code>/skill-name your request</code> in chat. Click <b>Copy</b> on any card below to grab its slash trigger.</span>
      </div>
    </div>
    <div class="howto-item">
      <div class="howto-num">3</div>
      <div>
        <strong>Start in "My Stack"</strong>
        <span>Your personal, plugin, and curated skills are front and center. Switch tabs or search to explore all __TOTAL_COUNT__ skills.</span>
      </div>
    </div>
  </section>

  <details class="slash-panel">
    <summary>
      <span>⚡ Everyday Workflow Slash Commands (Core 10)</span>
      <span style="font-size:0.8rem;color:var(--text-muted);font-weight:400;">Click to expand</span>
    </summary>
    <div class="slash-grid" id="slashGrid"></div>
  </details>

  <div class="controls">
    <div class="search-row">
      <div class="search-wrap">
        <input type="text" id="searchInput" placeholder="Search skills by name, topic, or description (e.g. docker, flutter, security, youtube)..." autocomplete="off" />
        <button class="clear-btn" id="clearSearch" title="Clear search">✕</button>
      </div>
    </div>
    <div class="tabs" id="sourceTabs"></div>
    <div class="cats" id="catPills"></div>
  </div>

  <div class="status-bar">
    <span id="resultCount">Loading...</span>
    <div class="hint-banner" id="allHint">
      <span id="allHintText"></span>
      <button class="btn btn-primary" style="padding:4px 10px;font-size:0.78rem;" id="switchAllBtn">Show All Matches</button>
    </div>
  </div>

  <div class="grid" id="cardsGrid"></div>
  <div class="load-more-wrap" id="loadMoreWrap" style="display:none;">
    <button class="btn" id="loadMoreBtn">Load More Skills</button>
  </div>
</div>

<!-- Detail Modal -->
<div class="modal-backdrop" id="modalBackdrop">
  <div class="modal" role="dialog" aria-modal="true">
    <div class="modal-header">
      <div>
        <h2 id="mTitle"></h2>
        <div class="badges" id="mBadges" style="margin-top:6px;"></div>
      </div>
      <div style="display:flex;gap:8px;align-items:center;">
        <button class="btn" id="mStarBtn">☆ Star</button>
        <button class="close-modal" id="closeModal" title="Close">✕</button>
      </div>
    </div>
    <p id="mDesc" style="margin:8px 0 0;font-size:0.95rem;"></p>

    <div class="modal-section">
      <h3>How to Trigger in Chat</h3>
      <div class="prompt-box">
        <span id="mPrompt"></span>
        <button class="btn btn-primary" id="mCopyPrompt">Copy</button>
      </div>
    </div>

    <div class="modal-section" id="mHeadingsWrap">
      <h3>What This Skill Covers</h3>
      <div class="headings-list" id="mHeadings"></div>
    </div>

    <div class="modal-section">
      <h3>SKILL.md Preview</h3>
      <div class="preview-box" id="mPreview"></div>
    </div>

    <div class="modal-section">
      <h3>File Location</h3>
      <div class="prompt-box">
        <span id="mPath" style="font-size:0.8rem;color:var(--text-muted);"></span>
        <button class="btn" id="mCopyPath">Copy Path</button>
      </div>
    </div>
  </div>
</div>

<div class="toast" id="toast">Copied!</div>

<script>
const SKILLS = __SKILLS_JSON__;
const SLASH_COMMANDS = __SLASH_JSON__;

const PAGE_SIZE = 60;
let activeTab = "recommended";
let activeCat = "All";
let searchQuery = "";
let visibleLimit = PAGE_SIZE;
let currentModalSkill = null;

// Starred skills in localStorage
const STAR_KEY = "agy_skills_explorer_stars_v1";
let starred = new Set(JSON.parse(localStorage.getItem(STAR_KEY) || "[]"));

function saveStars() {
  localStorage.setItem(STAR_KEY, JSON.stringify([...starred]));
}

function showToast(msg) {
  const t = document.getElementById("toast");
  t.textContent = msg;
  t.classList.add("show");
  clearTimeout(showToast._t);
  showToast._t = setTimeout(() => t.classList.remove("show"), 1800);
}

function copyText(text, msg = "Copied!") {
  navigator.clipboard.writeText(text).then(() => showToast(msg)).catch(() => {
    const ta = document.createElement("textarea");
    ta.value = text;
    document.body.appendChild(ta);
    ta.select();
    document.execCommand("copy");
    ta.remove();
    showToast(msg);
  });
}

function esc(s) {
  return String(s)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function sourceBadgeClass(src) {
  if (src === "Personal") return "b-personal";
  if (src === "Plugin") return "b-plugin";
  if (src === "Curated CLI") return "b-cli";
  return "b-community";
}

function renderSlashCommands() {
  const el = document.getElementById("slashGrid");
  el.innerHTML = SLASH_COMMANDS.map(([cmd, desc, ex]) => `
    <div class="slash-card">
      <div class="slash-top">
        <span class="slash-cmd">${esc(cmd)}</span>
        <button class="copy-mini" onclick="copyText('${esc(cmd)} ', 'Copied ${esc(cmd)}')">Copy</button>
      </div>
      <div class="slash-desc">${esc(desc)}</div>
      <div class="slash-ex">${esc(ex)}</div>
    </div>
  `).join("");
}

function matchesTab(s, tab) {
  if (tab === "all") return true;
  if (tab === "recommended") return s.recommended;
  if (tab === "top") return s.top;
  if (tab === "starred") return starred.has(s.id);
  if (tab === "personal") return s.source === "Personal";
  if (tab === "plugin") return s.source === "Plugin";
  if (tab === "cli") return s.source === "Curated CLI";
  if (tab === "community") return s.source === "Community Pack";
  return true;
}

function matchesQuery(s, q) {
  if (!q) return true;
  const terms = q.toLowerCase().split(/\s+/).filter(Boolean);
  const hay = `${s.name} ${s.id} ${s.desc} ${s.category} ${s.plugin} ${s.source} ${s.headings.join(" ")}`.toLowerCase();
  return terms.every(t => hay.includes(t));
}

function renderTabs() {
  const counts = {
    recommended: SKILLS.filter(s => s.recommended).length,
    top: SKILLS.filter(s => s.top).length,
    starred: SKILLS.filter(s => starred.has(s.id)).length,
    personal: SKILLS.filter(s => s.source === "Personal").length,
    plugin: SKILLS.filter(s => s.source === "Plugin").length,
    cli: SKILLS.filter(s => s.source === "Curated CLI").length,
    community: SKILLS.filter(s => s.source === "Community Pack").length,
    all: SKILLS.length,
  };
  const defs = [
    ["recommended", "✨ My Stack", counts.recommended],
    ["top", "⭐ Top Picks", counts.top],
    ["starred", "★ Starred", counts.starred],
    ["personal", "👤 Personal", counts.personal],
    ["plugin", "🧩 Plugins", counts.plugin],
    ["cli", "⚡ Curated CLI", counts.cli],
    ["community", "📦 Community Pack", counts.community],
    ["all", "🌐 All Skills", counts.all],
  ];
  document.getElementById("sourceTabs").innerHTML = defs.map(([id, label, cnt]) => `
    <button class="tab ${activeTab === id ? "active" : ""}" data-tab="${id}">
      ${label} <span class="cnt">(${cnt})</span>
    </button>
  `).join("");
  document.querySelectorAll(".tab").forEach(btn => {
    btn.addEventListener("click", () => {
      activeTab = btn.dataset.tab;
      activeCat = "All";
      visibleLimit = PAGE_SIZE;
      renderAll();
    });
  });
}

function renderCategories(tabItems) {
  const catCounts = {};
  tabItems.forEach(s => { catCounts[s.category] = (catCounts[s.category] || 0) + 1; });
  const sortedCats = Object.entries(catCounts).sort((a, b) => b[1] - a[1]);
  const pills = [["All", tabItems.length], ...sortedCats];
  document.getElementById("catPills").innerHTML = pills.map(([cat, cnt]) => `
    <button class="cat-pill ${activeCat === cat ? "active" : ""}" data-cat="${esc(cat)}">
      ${esc(cat)} (${cnt})
    </button>
  `).join("");
  document.querySelectorAll(".cat-pill").forEach(btn => {
    btn.addEventListener("click", () => {
      activeCat = btn.dataset.cat;
      visibleLimit = PAGE_SIZE;
      renderGrid();
      renderCategories(tabItems);
    });
  });
}

function renderGrid() {
  const q = searchQuery.trim();
  const inTab = SKILLS.filter(s => matchesTab(s, activeTab) && matchesQuery(s, q));
  const filtered = activeCat === "All" ? inTab : inTab.filter(s => s.category === activeCat);

  const countEl = document.getElementById("resultCount");
  countEl.textContent = `Showing ${Math.min(filtered.length, visibleLimit)} of ${filtered.length} skills`;

  // Hint if searching in a restricted tab and more matches exist in All
  const hintEl = document.getElementById("allHint");
  if (q && activeTab !== "all") {
    const allMatches = SKILLS.filter(s => matchesQuery(s, q)).length;
    if (allMatches > filtered.length) {
      document.getElementById("allHintText").textContent =
        `Found ${allMatches - filtered.length} more match(es) in the Community Pack`;
      hintEl.style.display = "inline-flex";
    } else {
      hintEl.style.display = "none";
    }
  } else {
    hintEl.style.display = "none";
  }

  const grid = document.getElementById("cardsGrid");
  if (filtered.length === 0) {
    grid.innerHTML = `<div class="empty" style="grid-column:1/-1;">
      <p style="font-size:1.05rem;margin-bottom:6px;">No skills matched your filter.</p>
      <p style="font-size:0.86rem;">Try switching to <b>🌐 All Skills</b> or clearing your search.</p>
    </div>`;
    document.getElementById("loadMoreWrap").style.display = "none";
    return;
  }

  const slice = filtered.slice(0, visibleLimit);
  grid.innerHTML = slice.map(s => {
    const isStarred = starred.has(s.id);
    const pluginTag = s.plugin ? ` · ${s.plugin}` : "";
    return `
      <article class="card" data-id="${esc(s.id)}">
        <div class="card-head">
          <div class="card-title">/${esc(s.id)}</div>
          <button class="star-btn ${isStarred ? "starred" : ""}" data-star="${esc(s.id)}" title="Star / Bookmark">${isStarred ? "★" : "☆"}</button>
        </div>
        <div class="card-desc">${esc(s.desc)}</div>
        <div class="badges">
          <span class="badge ${sourceBadgeClass(s.source)}">${esc(s.source)}${esc(pluginTag)}</span>
          ${s.top ? `<span class="badge b-top">Top Pick</span>` : ""}
          <span class="badge b-cat">${esc(s.category)}</span>
        </div>
        <div class="card-foot">
          <button class="copy-mini" data-copy="/${esc(s.id)} ">Copy /${esc(s.id)}</button>
          <span class="inspect-lbl">Details →</span>
        </div>
      </article>
    `;
  }).join("");

  // Card events
  grid.querySelectorAll(".card").forEach(card => {
    card.addEventListener("click", (e) => {
      if (e.target.closest(".star-btn") || e.target.closest(".copy-mini")) return;
      const skill = SKILLS.find(x => x.id === card.dataset.id);
      if (skill) openModal(skill);
    });
  });
  grid.querySelectorAll(".copy-mini").forEach(btn => {
    btn.addEventListener("click", (e) => {
      e.stopPropagation();
      copyText(btn.dataset.copy, `Copied ${btn.dataset.copy.trim()}`);
    });
  });
  grid.querySelectorAll(".star-btn").forEach(btn => {
    btn.addEventListener("click", (e) => {
      e.stopPropagation();
      toggleStar(btn.dataset.star);
    });
  });

  const moreWrap = document.getElementById("loadMoreWrap");
  if (filtered.length > visibleLimit) {
    moreWrap.style.display = "block";
    document.getElementById("loadMoreBtn").textContent =
      `Load More (${filtered.length - visibleLimit} remaining)`;
  } else {
    moreWrap.style.display = "none";
  }
}

function toggleStar(id) {
  if (starred.has(id)) starred.delete(id);
  else starred.add(id);
  saveStars();
  renderAll();
  if (currentModalSkill && currentModalSkill.id === id) {
    updateModalStar(id);
  }
}

function updateModalStar(id) {
  const btn = document.getElementById("mStarBtn");
  const on = starred.has(id);
  btn.textContent = on ? "★ Starred" : "☆ Star";
}

function openModal(s) {
  currentModalSkill = s;
  document.getElementById("mTitle").textContent = `/${s.id}`;
  document.getElementById("mDesc").textContent = s.desc;
  const pluginTag = s.plugin ? ` · ${s.plugin}` : "";
  document.getElementById("mBadges").innerHTML = `
    <span class="badge ${sourceBadgeClass(s.source)}">${esc(s.source)}${esc(pluginTag)}</span>
    ${s.top ? `<span class="badge b-top">Top Pick</span>` : ""}
    <span class="badge b-cat">${esc(s.category)}</span>
    ${s.also_in.length ? `<span class="badge b-community">Also in: ${esc(s.also_in.join(", "))}</span>` : ""}
  `;
  const promptText = `/${s.id} help me with `;
  document.getElementById("mPrompt").textContent = promptText + "<your request here>";
  document.getElementById("mCopyPrompt").onclick = () => copyText(promptText, `Copied /${s.id}`);

  const hWrap = document.getElementById("mHeadingsWrap");
  if (s.headings && s.headings.length) {
    hWrap.style.display = "block";
    document.getElementById("mHeadings").innerHTML =
      s.headings.map(h => `<span class="heading-chip">${esc(h)}</span>`).join("");
  } else {
    hWrap.style.display = "none";
  }

  document.getElementById("mPreview").textContent = s.preview || "(No preview available)";
  document.getElementById("mPath").textContent = s.path;
  document.getElementById("mCopyPath").onclick = () => copyText(s.path, "Copied file path");
  document.getElementById("mStarBtn").onclick = () => toggleStar(s.id);
  updateModalStar(s.id);

  document.getElementById("modalBackdrop").classList.add("open");
}

function closeModal() {
  document.getElementById("modalBackdrop").classList.remove("open");
  currentModalSkill = null;
}

function renderAll() {
  renderTabs();
  const tabItems = SKILLS.filter(s => matchesTab(s, activeTab) && matchesQuery(s, searchQuery.trim()));
  renderCategories(tabItems);
  renderGrid();
}

// Event listeners
const searchInput = document.getElementById("searchInput");
const clearBtn = document.getElementById("clearSearch");
searchInput.addEventListener("input", () => {
  searchQuery = searchInput.value;
  clearBtn.style.display = searchQuery ? "block" : "none";
  visibleLimit = PAGE_SIZE;
  renderAll();
});
clearBtn.addEventListener("click", () => {
  searchInput.value = "";
  searchQuery = "";
  clearBtn.style.display = "none";
  visibleLimit = PAGE_SIZE;
  renderAll();
  searchInput.focus();
});

document.getElementById("switchAllBtn").addEventListener("click", () => {
  activeTab = "all";
  activeCat = "All";
  visibleLimit = PAGE_SIZE;
  renderAll();
});

document.getElementById("loadMoreBtn").addEventListener("click", () => {
  visibleLimit += PAGE_SIZE;
  renderGrid();
});

document.getElementById("closeModal").addEventListener("click", closeModal);
document.getElementById("modalBackdrop").addEventListener("click", (e) => {
  if (e.target.id === "modalBackdrop") closeModal();
});
document.addEventListener("keydown", (e) => {
  if (e.key === "Escape") closeModal();
  if (e.key === "/" && document.activeElement !== searchInput) {
    e.preventDefault();
    searchInput.focus();
  }
});

// Theme toggle
const themeBtn = document.getElementById("themeToggle");
const savedTheme = localStorage.getItem("agy_skills_theme") || "dark";
document.documentElement.setAttribute("data-theme", savedTheme);
themeBtn.textContent = savedTheme === "dark" ? "☀️ Light Mode" : "🌙 Dark Mode";
themeBtn.addEventListener("click", () => {
  const cur = document.documentElement.getAttribute("data-theme");
  const nxt = cur === "dark" ? "light" : "dark";
  document.documentElement.setAttribute("data-theme", nxt);
  localStorage.setItem("agy_skills_theme", nxt);
  themeBtn.textContent = nxt === "dark" ? "☀️ Light Mode" : "🌙 Dark Mode";
});

renderSlashCommands();
renderAll();
</script>
</body>
</html>
"""


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate interactive HTML Skills Explorer.")
    parser.add_argument("--out", type=Path, default=OUTPUT_HTML, help="Output HTML path")
    parser.add_argument("--open", action="store_true", help="Open generated HTML in default browser")
    args = parser.parse_args()

    skills = collect_skills()
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")

    # Escape </script> safely inside embedded JSON
    skills_json = json.dumps(skills, ensure_ascii=False).replace("</", "<\\/")
    slash_json = json.dumps(SLASH_COMMANDS, ensure_ascii=False).replace("</", "<\\/")

    page = (
        HTML_TEMPLATE
        .replace("__GENERATED_AT__", html.escape(now_str))
        .replace("__TOTAL_COUNT__", f"{len(skills):,}")
        .replace("__SKILLS_JSON__", skills_json)
        .replace("__SLASH_JSON__", slash_json)
    )

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(page, encoding="utf-8")

    by_src: dict[str, int] = {}
    for s in skills:
        by_src[s["source"]] = by_src.get(s["source"], 0) + 1

    print(f"Generated: {args.out} ({args.out.stat().st_size / 1024:.1f} KB)")
    print(f"Total unique skills: {len(skills):,}")
    for k, v in by_src.items():
        print(f"  - {k}: {v}")

    if args.open:
        webbrowser.open(args.out.resolve().as_uri())

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
