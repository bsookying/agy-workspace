#!/usr/bin/env python3
"""
Antigravity (AGY) Personal Command Center Dashboard
Combines:
  1. Live Usage & Quota Stats (5h / 24h / 7d rolling windows, 7-day daily chart, milestone log)
  2. Skills Explorer (all installed skills across Personal, Plugins, Curated CLI, Community Pack)
  3. MCP Servers & Plugins inventory (sanitized — zero secrets/tokens ever read or displayed)
  4. Active Projects & Playbooks registry (from ~/knowledge/index.md & ~/knowledge/playbooks/)

Usage:
  python ~/knowledge/scripts/agy_dashboard.py                  # Generate static HTML snapshot
  python ~/knowledge/scripts/agy_dashboard.py --serve          # Run live local server on :8765
  python ~/knowledge/scripts/agy_dashboard.py --serve --open   # Start server & open in browser
"""

from __future__ import annotations

import argparse
import datetime
import html
import json
import os
import re
import sys
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import build_skills_explorer as skills_mod  # noqa: E402
import log_model_usage as usage_mod  # noqa: E402

HOME = Path.home()
KNOWLEDGE_DIR = HOME / "knowledge"
OUT_HTML = KNOWLEDGE_DIR / "agy_dashboard.html"
BRAIN_DIR = HOME / ".gemini" / "antigravity-cli" / "brain"
MCP_CONFIG_PATH = HOME / ".gemini" / "config" / "mcp_config.json"
PLUGINS_DIR = HOME / ".gemini" / "config" / "plugins"


def compute_daily_7d_breakdown(model_label: str) -> tuple[list[dict[str, Any]], int]:
    """Compute per-day credits & turns over the last 7 local days + active conversation count."""
    now_local = datetime.datetime.now().astimezone()
    today = now_local.date()
    days: dict[str, dict[str, Any]] = {}
    for offset in range(6, -1, -1):
        d = today - datetime.timedelta(days=offset)
        key = d.isoformat()
        days[key] = {
            "date": key,
            "label": d.strftime("%a %m/%d"),
            "turns": 0,
            "tokens": 0,
            "credits": 0.0,
        }

    cutoff_utc = datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=7)
    tier = usage_mod.map_label_to_tier(model_label)
    base_weight = usage_mod.TIER_WEIGHTS.get(tier, 1.0)
    active_convs = 0

    if BRAIN_DIR.exists():
        for entry in BRAIN_DIR.iterdir():
            if not entry.is_dir() or len(entry.name) != 36:
                continue
            t_path = entry / ".system_generated" / "logs" / "transcript_full.jsonl"
            if not t_path.exists():
                t_path = entry / ".system_generated" / "logs" / "transcript.jsonl"
            if not t_path.exists():
                continue
            try:
                mtime = datetime.datetime.fromtimestamp(t_path.stat().st_mtime, tz=datetime.timezone.utc)
            except Exception:
                continue
            if mtime < cutoff_utc:
                continue

            conv_had_activity = False
            try:
                with t_path.open("r", encoding="utf-8", errors="ignore") as f:
                    for line in f:
                        if not line.strip():
                            continue
                        try:
                            obj = json.loads(line)
                        except Exception:
                            continue
                        dt = usage_mod.parse_iso_ts(str(obj.get("created_at", "")))
                        if not dt or dt < cutoff_utc:
                            continue
                        local_key = dt.astimezone().date().isoformat()
                        if local_key not in days:
                            continue
                        conv_had_activity = True
                        stype = obj.get("type", "")
                        content = str(obj.get("content", "") or "")
                        thinking = str(obj.get("thinking", "") or "")
                        tcalls = obj.get("tool_calls") or []
                        if stype == "USER_INPUT":
                            chars = len(content)
                            is_turn = 0
                        elif stype == "PLANNER_RESPONSE":
                            chars = len(content) + len(thinking) + len(json.dumps(tcalls))
                            is_turn = 1
                        else:
                            chars = min(len(content), 8000)
                            is_turn = 0
                        toks = int(chars / 4)
                        creds = (toks / 10_000.0) * base_weight
                        days[local_key]["turns"] += is_turn
                        days[local_key]["tokens"] += toks
                        days[local_key]["credits"] += creds
            except Exception:
                continue
            if conv_had_activity:
                active_convs += 1

    result = []
    for d in days.values():
        d["credits"] = round(d["credits"], 2)
        result.append(d)
    return result, active_convs


def parse_history_rows(raw_rows: list[str]) -> list[dict[str, Any]]:
    """Parse markdown table rows from quota_budget_config.json history."""
    parsed: list[dict[str, Any]] = []
    for row in raw_rows:
        parts = [p.strip() for p in row.strip().strip("|").split("|")]
        if len(parts) < 8:
            continue
        def clean(s: str) -> str:
            return re.sub(r"[`*]", "", s).strip()

        credits_str = clean(parts[7])
        m_cr = re.search(r"([0-9]+(?:\.[0-9]+)?)", credits_str)
        credits_val = float(m_cr.group(1)) if m_cr else 0.0
        turns_val = int(re.sub(r"[^0-9]", "", clean(parts[4])) or "0")
        tools_val = int(re.sub(r"[^0-9]", "", clean(parts[5])) or "0")
        tokens_val = int(re.sub(r"[^0-9]", "", clean(parts[6])) or "0")

        parsed.append({
            "timestamp": clean(parts[0]),
            "task": clean(parts[1]),
            "model": clean(parts[2]),
            "tier": clean(parts[3]),
            "turns": turns_val,
            "tools": tools_val,
            "tokens": tokens_val,
            "credits": credits_val,
            "subagents": clean(parts[8]) if len(parts) > 8 else "None",
            "recommended": clean(parts[9]) if len(parts) > 9 else "",
        })
    parsed.reverse()
    return parsed


def collect_usage_data() -> dict[str, Any]:
    cfg = usage_mod.load_quota_config()
    active_model = usage_mod.detect_active_top_model()
    active_tier = usage_mod.map_label_to_tier(active_model)
    windows = usage_mod.compute_rolling_window_usage(active_model)
    daily_7d, active_convs_7d = compute_daily_7d_breakdown(active_model)
    history = parse_history_rows(cfg.get("history", []))

    limits = {
        "5h": float(cfg.get("rolling_5h_credit_limit", 22.03)),
        "24h": float(cfg.get("daily_24h_credit_limit", 88.12)),
        "7d": float(cfg.get("weekly_7d_credit_limit", 634.4)),
    }
    warn_pct = float(cfg.get("warn_threshold_pct", 70.0))
    crit_pct = float(cfg.get("critical_threshold_pct", 85.0))

    window_cards = []
    for key, label, sub in [
        ("5h", "Rolling 5-Hour Window", "Burst Quota"),
        ("24h", "Rolling 24-Hour Window", "Daily Quota"),
        ("7d", "Rolling 7-Day Window", "Weekly Quota"),
    ]:
        used = float(windows[key]["credits"])
        lim = limits[key]
        pct = round((used / lim) * 100.0, 1) if lim > 0 else 0.0
        status = "critical" if pct >= crit_pct else ("warn" if pct >= warn_pct else "healthy")
        window_cards.append({
            "key": key,
            "label": label,
            "sub": sub,
            "used": round(used, 2),
            "limit": round(lim, 2),
            "remaining": round(max(0.0, lim - used), 2),
            "pct": pct,
            "turns": windows[key]["turns"],
            "tokens": windows[key]["tokens"],
            "status": status,
        })

    # Totals from history
    total_logged_credits = round(sum(h["credits"] for h in history), 1)
    total_logged_turns = sum(h["turns"] for h in history)
    total_logged_tasks = len(history)

    return {
        "active_model": active_model,
        "active_tier": active_tier,
        "warn_pct": warn_pct,
        "crit_pct": crit_pct,
        "windows": window_cards,
        "daily_7d": daily_7d,
        "active_convs_7d": active_convs_7d,
        "history": history,
        "totals": {
            "credits": total_logged_credits,
            "turns": total_logged_turns,
            "tasks": total_logged_tasks,
        },
    }


def collect_mcp_and_plugins() -> dict[str, Any]:
    """Read MCP server names/status (NEVER secrets/headers/env) and installed plugins."""
    mcp_servers: list[dict[str, Any]] = []
    if MCP_CONFIG_PATH.exists():
        try:
            data = json.loads(MCP_CONFIG_PATH.read_text(encoding="utf-8", errors="replace"))
            servers = data.get("mcpServers", {})
            for name, cfg in sorted(servers.items()):
                if not isinstance(cfg, dict):
                    continue
                disabled = bool(cfg.get("disabled", False))
                if "url" in cfg or "serverUrl" in cfg:
                    transport = "HTTP / Remote MCP"
                elif "command" in cfg:
                    cmd = str(cfg.get("command", ""))
                    transport = f"Local CLI ({Path(cmd).name})"
                else:
                    transport = "Configured"
                mcp_servers.append({
                    "name": name,
                    "enabled": not disabled,
                    "transport": transport,
                })
        except Exception:
            pass

    plugins: list[dict[str, Any]] = []
    if PLUGINS_DIR.exists():
        for pdir in sorted(PLUGINS_DIR.iterdir()):
            if not pdir.is_dir():
                continue
            skill_cnt = 0
            skills_sub = pdir / "skills"
            if skills_sub.exists():
                skill_cnt = sum(1 for c in skills_sub.iterdir() if c.is_dir() and (c / "SKILL.md").exists())
            if (pdir / "SKILL.md").exists():
                skill_cnt += 1
            has_rules = (pdir / "rules").exists()
            plugins.append({
                "name": pdir.name,
                "skills": skill_cnt,
                "has_rules": has_rules,
                "path": str(pdir).replace("\\", "/"),
            })

    return {"mcp_servers": mcp_servers, "plugins": plugins}


def collect_projects_and_playbooks() -> dict[str, Any]:
    """Parse active projects from ~/knowledge/index.md and list playbooks."""
    projects: list[dict[str, str]] = []
    idx_path = KNOWLEDGE_DIR / "index.md"
    if idx_path.exists():
        text = idx_path.read_text(encoding="utf-8", errors="replace")
        blocks = re.split(r"\n###\s+\d+\.\s+", text)
        for blk in blocks[1:]:
            lines = blk.strip().splitlines()
            if not lines:
                continue
            title_raw = lines[0].strip()
            m_title = re.match(r"\[([^\]]+)\]", title_raw)
            title = m_title.group(1) if m_title else title_raw
            body = "\n".join(lines[1:])

            def field(label: str) -> str:
                m = re.search(rf"\*\*{label}\*\*:\s*(.+)", body)
                if not m:
                    return ""
                val = re.sub(r"\[([^\]]+)\]\([^\)]+\)", r"\1", m.group(1))
                return re.sub(r"[`*]", "", val).strip()

            projects.append({
                "title": title,
                "path": field("Path"),
                "repo": field("Repository"),
                "branch": field("Active Branch"),
                "domain": field("Domain")[:220],
                "stack": field("Tech Stack")[:200],
            })

    playbooks: list[dict[str, str]] = []
    pb_dir = KNOWLEDGE_DIR / "playbooks"
    if pb_dir.exists():
        for md in sorted(pb_dir.glob("*.md")):
            if md.name == "index.md":
                continue
            meta, _ = skills_mod.parse_skill_md(md)
            playbooks.append({
                "file": md.name,
                "title": meta.get("title") or md.stem.replace("_", " ").title(),
                "desc": meta.get("description") or "Global workspace playbook.",
                "path": str(md).replace("\\", "/"),
            })

    return {"projects": projects, "playbooks": playbooks}


def build_payload() -> dict[str, Any]:
    skills = skills_mod.collect_skills()
    usage = collect_usage_data()
    mcp_plugins = collect_mcp_and_plugins()
    workspace = collect_projects_and_playbooks()
    return {
        "generated_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "skills": skills,
        "slash_commands": skills_mod.SLASH_COMMANDS,
        "usage": usage,
        "mcp_servers": mcp_plugins["mcp_servers"],
        "plugins": mcp_plugins["plugins"],
        "projects": workspace["projects"],
        "playbooks": workspace["playbooks"],
    }


HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>AGY Dashboard — Usage, Skills, MCP & Workspace</title>
<style>
  :root[data-theme="dark"] {
    --bg: #0b0f14;
    --bg-elev: #131922;
    --bg-card: #161d27;
    --bg-hover: #1d2634;
    --border: #2a3442;
    --text: #e6edf3;
    --text-muted: #8b98a8;
    --accent: #58a6ff;
    --accent-soft: rgba(88, 166, 255, 0.14);
    --green: #3fb950;
    --green-soft: rgba(63, 185, 80, 0.15);
    --purple: #bc8cff;
    --purple-soft: rgba(188, 140, 255, 0.15);
    --amber: #e3a008;
    --amber-soft: rgba(227, 160, 8, 0.15);
    --red: #f85149;
    --red-soft: rgba(248, 81, 73, 0.15);
    --code-bg: #090d12;
    --shadow: 0 14px 36px rgba(0, 0, 0, 0.5);
  }
  :root[data-theme="light"] {
    --bg: #f5f7fa;
    --bg-elev: #ffffff;
    --bg-card: #ffffff;
    --bg-hover: #f0f3f7;
    --border: #d0d7de;
    --text: #1f2328;
    --text-muted: #59636e;
    --accent: #0969da;
    --accent-soft: rgba(9, 105, 218, 0.1);
    --green: #1a7f37;
    --green-soft: rgba(26, 127, 55, 0.11);
    --purple: #8250df;
    --purple-soft: rgba(130, 80, 223, 0.11);
    --amber: #9a6700;
    --amber-soft: rgba(154, 103, 0, 0.12);
    --red: #cf222e;
    --red-soft: rgba(207, 34, 46, 0.12);
    --code-bg: #eef1f5;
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
  .container { max-width: 1360px; margin: 0 auto; padding: 20px 20px 64px; }

  /* Top Bar */
  .topbar {
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: center;
    gap: 14px;
    margin-bottom: 18px;
  }
  .brand h1 { margin: 0; font-size: 1.55rem; letter-spacing: -0.02em; display: flex; align-items: center; gap: 10px; }
  .brand p { margin: 3px 0 0; font-size: 0.86rem; color: var(--text-muted); }
  .top-actions { display: flex; gap: 8px; flex-wrap: wrap; align-items: center; }

  .btn {
    background: var(--bg-elev);
    border: 1px solid var(--border);
    color: var(--text);
    padding: 7px 12px;
    border-radius: 8px;
    font-size: 0.84rem;
    cursor: pointer;
    display: inline-flex;
    align-items: center;
    gap: 6px;
    transition: background 0.15s, border-color 0.15s;
  }
  .btn:hover { background: var(--bg-hover); border-color: var(--accent); }
  .btn-primary { background: var(--accent); border-color: var(--accent); color: #fff; font-weight: 600; }
  .btn-primary:hover { opacity: 0.92; background: var(--accent); }

  /* Main Navigation */
  .nav-tabs {
    display: flex;
    gap: 6px;
    border-bottom: 1px solid var(--border);
    margin-bottom: 20px;
    overflow-x: auto;
  }
  .nav-tab {
    background: none;
    border: none;
    border-bottom: 2px solid transparent;
    color: var(--text-muted);
    padding: 10px 16px;
    font-size: 0.93rem;
    font-weight: 600;
    cursor: pointer;
    display: inline-flex;
    align-items: center;
    gap: 7px;
    white-space: nowrap;
  }
  .nav-tab:hover { color: var(--text); }
  .nav-tab.active { color: var(--accent); border-bottom-color: var(--accent); }
  .nav-pill {
    font-size: 0.74rem;
    padding: 1px 7px;
    border-radius: 999px;
    background: var(--bg-card);
    border: 1px solid var(--border);
    color: var(--text-muted);
  }
  .nav-tab.active .nav-pill { background: var(--accent-soft); border-color: var(--accent); color: var(--accent); }

  .view { display: none; }
  .view.active { display: block; }

  /* Cards & KPI Grid */
  .kpi-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
    gap: 14px;
    margin-bottom: 18px;
  }
  .panel {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 16px 18px;
  }
  .kpi-head { display: flex; justify-content: space-between; align-items: flex-start; gap: 8px; }
  .kpi-title { font-size: 0.88rem; font-weight: 600; color: var(--text); }
  .kpi-sub { font-size: 0.76rem; color: var(--text-muted); }
  .kpi-val { font-size: 1.65rem; font-weight: 700; margin: 10px 0 4px; letter-spacing: -0.02em; }
  .kpi-meta { font-size: 0.8rem; color: var(--text-muted); display: flex; justify-content: space-between; margin-bottom: 8px; }

  .bar-track {
    width: 100%;
    height: 9px;
    border-radius: 999px;
    background: var(--code-bg);
    border: 1px solid var(--border);
    overflow: hidden;
  }
  .bar-fill { height: 100%; border-radius: 999px; transition: width 0.35s ease; }
  .fill-healthy { background: var(--green); }
  .fill-warn { background: var(--amber); }
  .fill-critical { background: var(--red); }

  .status-chip {
    font-size: 0.72rem;
    font-weight: 700;
    padding: 2px 8px;
    border-radius: 999px;
    text-transform: uppercase;
  }
  .st-healthy { background: var(--green-soft); color: var(--green); }
  .st-warn { background: var(--amber-soft); color: var(--amber); }
  .st-critical { background: var(--red-soft); color: var(--red); }

  /* Two-column usage layout */
  .two-col {
    display: grid;
    grid-template-columns: 1.45fr 1fr;
    gap: 14px;
    margin-bottom: 18px;
  }
  @media (max-width: 900px) { .two-col { grid-template-columns: 1fr; } }

  .panel h2 {
    margin: 0 0 12px;
    font-size: 1rem;
    display: flex;
    justify-content: space-between;
    align-items: center;
  }
  .panel h2 span.sub { font-size: 0.78rem; color: var(--text-muted); font-weight: 400; }

  /* 7-day SVG bar chart */
  .chart-bars {
    display: grid;
    grid-template-columns: repeat(7, 1fr);
    gap: 10px;
    align-items: end;
    height: 170px;
    padding-top: 22px;
  }
  .chart-col {
    display: flex;
    flex-direction: column;
    align-items: center;
    height: 100%;
    justify-content: flex-end;
    gap: 6px;
  }
  .chart-val { font-size: 0.74rem; color: var(--text-muted); font-family: ui-monospace, monospace; }
  .chart-bar-wrap {
    width: 100%;
    max-width: 46px;
    height: 110px;
    display: flex;
    align-items: flex-end;
    background: var(--code-bg);
    border: 1px solid var(--border);
    border-radius: 7px;
    overflow: hidden;
  }
  .chart-bar {
    width: 100%;
    background: linear-gradient(180deg, var(--accent), rgba(88, 166, 255, 0.55));
    border-radius: 5px 5px 0 0;
    min-height: 3px;
    transition: height 0.3s;
  }
  .chart-lbl { font-size: 0.74rem; color: var(--text-muted); text-align: center; }

  /* Model & Pool Card */
  .pool-list { display: flex; flex-direction: column; gap: 10px; }
  .pool-item {
    background: var(--bg);
    border: 1px solid var(--border);
    border-radius: 9px;
    padding: 10px 12px;
  }
  .pool-item strong { font-size: 0.88rem; display: block; margin-bottom: 3px; }
  .pool-item p { margin: 0; font-size: 0.8rem; color: var(--text-muted); }

  /* Table */
  .table-wrap { overflow-x: auto; }
  table { width: 100%; border-collapse: collapse; font-size: 0.84rem; }
  th, td { text-align: left; padding: 9px 10px; border-bottom: 1px solid var(--border); vertical-align: top; }
  th { font-size: 0.76rem; text-transform: uppercase; letter-spacing: 0.04em; color: var(--text-muted); background: var(--bg); }
  tr:hover td { background: var(--bg-hover); }
  .mono { font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 0.8rem; }

  /* Skills Explorer styles */
  .howto {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 14px 16px;
    margin-bottom: 14px;
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
    gap: 12px;
  }
  .howto-item { display: flex; gap: 10px; align-items: flex-start; }
  .howto-num {
    width: 22px; height: 22px; border-radius: 50%;
    background: var(--accent-soft); color: var(--accent);
    font-weight: 700; font-size: 0.78rem;
    display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0; margin-top: 2px;
  }
  .howto-item strong { display: block; font-size: 0.88rem; }
  .howto-item span { font-size: 0.8rem; color: var(--text-muted); }
  code {
    background: var(--code-bg);
    border: 1px solid var(--border);
    padding: 1px 5px;
    border-radius: 5px;
    font-family: ui-monospace, monospace;
    font-size: 0.82em;
  }

  details.slash-panel {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 12px;
    margin-bottom: 14px;
    overflow: hidden;
  }
  details.slash-panel summary {
    padding: 11px 16px;
    cursor: pointer;
    font-weight: 600;
    font-size: 0.9rem;
    list-style: none;
    display: flex;
    justify-content: space-between;
  }
  details.slash-panel summary::-webkit-details-marker { display: none; }
  .slash-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
    gap: 9px;
    padding: 0 16px 14px;
  }
  .slash-card { background: var(--bg); border: 1px solid var(--border); border-radius: 8px; padding: 9px 11px; }
  .slash-top { display: flex; justify-content: space-between; align-items: center; }
  .slash-cmd { font-weight: 700; color: var(--accent); font-family: ui-monospace, monospace; font-size: 0.88rem; }
  .slash-desc { font-size: 0.8rem; color: var(--text-muted); margin-top: 3px; }
  .slash-ex { font-size: 0.76rem; color: var(--text-muted); font-family: ui-monospace, monospace; opacity: 0.85; margin-top: 3px; }

  .controls {
    position: sticky;
    top: 0;
    z-index: 20;
    background: var(--bg);
    padding: 8px 0 12px;
    border-bottom: 1px solid var(--border);
    margin-bottom: 14px;
  }
  .search-wrap { position: relative; margin-bottom: 10px; }
  .search-wrap input {
    width: 100%;
    padding: 10px 38px 10px 14px;
    border-radius: 10px;
    border: 1px solid var(--border);
    background: var(--bg-elev);
    color: var(--text);
    font-size: 0.93rem;
    outline: none;
  }
  .search-wrap input:focus { border-color: var(--accent); box-shadow: 0 0 0 3px var(--accent-soft); }
  .clear-btn {
    position: absolute; right: 10px; top: 50%; transform: translateY(-50%);
    background: none; border: none; color: var(--text-muted); cursor: pointer; font-size: 1rem; display: none;
  }
  .tabs, .cats { display: flex; gap: 6px; flex-wrap: wrap; align-items: center; }
  .tabs { margin-bottom: 9px; }
  .tab {
    background: var(--bg-elev); border: 1px solid var(--border); color: var(--text-muted);
    padding: 5px 11px; border-radius: 999px; font-size: 0.82rem; font-weight: 500; cursor: pointer;
    display: inline-flex; align-items: center; gap: 5px;
  }
  .tab:hover { color: var(--text); border-color: var(--accent); }
  .tab.active { background: var(--accent-soft); border-color: var(--accent); color: var(--accent); font-weight: 600; }
  .cat-pill {
    background: transparent; border: 1px solid var(--border); color: var(--text-muted);
    padding: 3px 9px; border-radius: 6px; font-size: 0.77rem; cursor: pointer;
  }
  .cat-pill.active { background: var(--text); color: var(--bg); border-color: var(--text); font-weight: 600; }

  .status-bar { display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 10px; margin-bottom: 12px; font-size: 0.84rem; color: var(--text-muted); }
  .hint-banner { background: var(--amber-soft); border: 1px solid var(--amber); color: var(--text); padding: 5px 11px; border-radius: 8px; font-size: 0.82rem; display: none; align-items: center; gap: 9px; }

  .grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(305px, 1fr)); gap: 13px; }
  .card {
    background: var(--bg-card); border: 1px solid var(--border); border-radius: 12px;
    padding: 14px 15px; display: flex; flex-direction: column; gap: 8px;
    cursor: pointer; transition: transform 0.12s, border-color 0.15s, background 0.15s;
  }
  .card:hover { border-color: var(--accent); background: var(--bg-hover); transform: translateY(-1px); }
  .card-head { display: flex; justify-content: space-between; align-items: flex-start; gap: 8px; }
  .card-title { font-weight: 700; font-size: 0.95rem; font-family: ui-monospace, monospace; word-break: break-word; }
  .star-btn { background: none; border: none; font-size: 1.05rem; cursor: pointer; color: var(--text-muted); padding: 0 2px; line-height: 1; }
  .star-btn.starred { color: #f5b942; }
  .card-desc {
    font-size: 0.84rem; color: var(--text-muted);
    display: -webkit-box; -webkit-line-clamp: 3; -webkit-box-orient: vertical; overflow: hidden; flex: 1;
  }
  .badges { display: flex; flex-wrap: wrap; gap: 5px; align-items: center; }
  .badge { font-size: 0.71rem; padding: 2px 8px; border-radius: 999px; font-weight: 600; }
  .b-personal { background: var(--green-soft); color: var(--green); }
  .b-plugin { background: var(--purple-soft); color: var(--purple); }
  .b-cli { background: var(--accent-soft); color: var(--accent); }
  .b-community { background: rgba(139, 148, 158, 0.16); color: var(--text-muted); }
  .b-top { background: var(--amber-soft); color: var(--amber); }
  .b-cat { background: var(--code-bg); color: var(--text-muted); border: 1px solid var(--border); font-weight: 500; }
  .b-off { background: var(--red-soft); color: var(--red); }

  .card-foot { display: flex; justify-content: space-between; align-items: center; padding-top: 8px; border-top: 1px solid var(--border); margin-top: 2px; }
  .copy-mini { background: var(--code-bg); border: 1px solid var(--border); color: var(--text); font-size: 0.75rem; padding: 4px 8px; border-radius: 6px; cursor: pointer; font-family: ui-monospace, monospace; }
  .copy-mini:hover { border-color: var(--accent); color: var(--accent); }
  .inspect-lbl { font-size: 0.77rem; color: var(--accent); font-weight: 500; }

  /* Modal */
  .modal-backdrop { position: fixed; inset: 0; background: rgba(0,0,0,0.65); display: none; align-items: center; justify-content: center; padding: 20px; z-index: 100; }
  .modal-backdrop.open { display: flex; }
  .modal { background: var(--bg-elev); border: 1px solid var(--border); border-radius: 14px; max-width: 760px; width: 100%; max-height: 88vh; overflow-y: auto; box-shadow: var(--shadow); padding: 22px 24px; }
  .modal-header { display: flex; justify-content: space-between; align-items: flex-start; gap: 12px; margin-bottom: 10px; }
  .modal-header h2 { margin: 0; font-size: 1.3rem; font-family: ui-monospace, monospace; }
  .close-modal { background: none; border: 1px solid var(--border); color: var(--text); border-radius: 8px; width: 32px; height: 32px; font-size: 1.1rem; cursor: pointer; }
  .modal-section { margin-top: 14px; }
  .modal-section h3 { margin: 0 0 7px; font-size: 0.78rem; text-transform: uppercase; letter-spacing: 0.05em; color: var(--text-muted); }
  .prompt-box { display: flex; gap: 8px; align-items: center; background: var(--code-bg); border: 1px solid var(--border); border-radius: 8px; padding: 9px 12px; font-family: ui-monospace, monospace; font-size: 0.85rem; }
  .prompt-box span { flex: 1; word-break: break-all; }
  .headings-list { display: flex; flex-wrap: wrap; gap: 6px; }
  .heading-chip { background: var(--bg); border: 1px solid var(--border); border-radius: 6px; padding: 3px 9px; font-size: 0.79rem; }
  .preview-box { background: var(--code-bg); border: 1px solid var(--border); border-radius: 8px; padding: 12px 14px; font-family: ui-monospace, monospace; font-size: 0.79rem; white-space: pre-wrap; color: var(--text-muted); max-height: 250px; overflow-y: auto; }

  .toast { position: fixed; bottom: 22px; right: 22px; background: var(--accent); color: #fff; padding: 9px 15px; border-radius: 8px; font-size: 0.85rem; font-weight: 600; opacity: 0; transform: translateY(10px); transition: all 0.2s; pointer-events: none; z-index: 200; }
  .toast.show { opacity: 1; transform: translateY(0); }
</style>
</head>
<body>
<div class="container">
  <header class="topbar">
    <div class="brand">
      <h1>⚡ Antigravity (AGY) Dashboard</h1>
      <p id="subtitle">Updated <span id="genTime"></span> · Active Model: <b id="activeModelTop"></b></p>
    </div>
    <div class="top-actions">
      <button class="btn btn-primary" id="refreshBtn" title="Re-scan live transcripts, quota & skills">🔄 Refresh Live Stats</button>
      <button class="btn" id="themeToggle">☀️ Light Mode</button>
    </div>
  </header>

  <nav class="nav-tabs" id="mainNav">
    <button class="nav-tab active" data-view="usage">📊 Usage & Quota <span class="nav-pill" id="navQuotaPill"></span></button>
    <button class="nav-tab" data-view="skills">🧭 Skills Explorer <span class="nav-pill" id="navSkillsPill"></span></button>
    <button class="nav-tab" data-view="mcp">🔌 MCP & Plugins <span class="nav-pill" id="navMcpPill"></span></button>
    <button class="nav-tab" data-view="workspace">📁 Projects & Playbooks <span class="nav-pill" id="navProjPill"></span></button>
  </nav>

  <!-- VIEW 1: USAGE & QUOTA -->
  <section class="view active" id="view-usage">
    <div class="kpi-grid" id="quotaCards"></div>

    <div class="two-col">
      <div class="panel">
        <h2>
          <span>📈 7-Day Daily Credit Spend</span>
          <span class="sub" id="convs7d"></span>
        </h2>
        <div class="chart-bars" id="dailyChart"></div>
      </div>

      <div class="panel">
        <h2>
          <span>🧠 Quota Pools & Routing Guide</span>
          <span class="sub" id="loggedTotals"></span>
        </h2>
        <div class="pool-list" id="poolGuide"></div>
      </div>
    </div>

    <div class="panel">
      <h2>
        <span>🧾 Per-Task Milestone Credit Log</span>
        <input type="text" id="historySearch" placeholder="Filter tasks..." style="padding:5px 10px;border-radius:7px;border:1px solid var(--border);background:var(--bg);color:var(--text);font-size:0.82rem;width:220px;" />
      </h2>
      <div class="table-wrap">
        <table>
          <thead>
            <tr>
              <th>Timestamp</th>
              <th>Task / Milestone</th>
              <th>Model & Tier</th>
              <th>Turns / Tools</th>
              <th>Credits</th>
              <th>Recommended Model</th>
            </tr>
          </thead>
          <tbody id="historyBody"></tbody>
        </table>
      </div>
    </div>
  </section>

  <!-- VIEW 2: SKILLS EXPLORER -->
  <section class="view" id="view-skills">
    <div class="howto">
      <div class="howto-item">
        <div class="howto-num">1</div>
        <div><strong>Plain English auto-loads skills</strong><span>Just describe your task — the agent automatically matches and loads the best skill.</span></div>
      </div>
      <div class="howto-item">
        <div class="howto-num">2</div>
        <div><strong>Force a skill with /skill-name</strong><span>Click <b>Copy</b> on any card to grab its slash trigger, then type your request after it.</span></div>
      </div>
      <div class="howto-item">
        <div class="howto-num">3</div>
        <div><strong>Start in "My Stack"</strong><span>Shows your Personal, Plugin, Curated CLI & Top Pick skills first. Switch tabs to browse all.</span></div>
      </div>
    </div>

    <details class="slash-panel">
      <summary>
        <span>⚡ Everyday Workflow Slash Commands (Core 10)</span>
        <span style="font-size:0.78rem;color:var(--text-muted);font-weight:400;">Click to expand</span>
      </summary>
      <div class="slash-grid" id="slashGrid"></div>
    </details>

    <div class="controls">
      <div class="search-wrap">
        <input type="text" id="searchInput" placeholder="Search skills by name, topic, or description (press / to focus)..." autocomplete="off" />
        <button class="clear-btn" id="clearSearch" title="Clear">✕</button>
      </div>
      <div class="tabs" id="sourceTabs"></div>
      <div class="cats" id="catPills"></div>
    </div>

    <div class="status-bar">
      <span id="resultCount"></span>
      <div class="hint-banner" id="allHint">
        <span id="allHintText"></span>
        <button class="btn btn-primary" style="padding:3px 9px;font-size:0.77rem;" id="switchAllBtn">Show All Matches</button>
      </div>
    </div>

    <div class="grid" id="cardsGrid"></div>
    <div style="text-align:center;margin-top:20px;" id="loadMoreWrap">
      <button class="btn" id="loadMoreBtn">Load More</button>
    </div>
  </section>

  <!-- VIEW 3: MCP & PLUGINS -->
  <section class="view" id="view-mcp">
    <div class="two-col">
      <div class="panel">
        <h2><span>🔌 Configured MCP Servers</span><span class="sub">Sanitized (secrets hidden)</span></h2>
        <div class="grid" style="grid-template-columns:repeat(auto-fill,minmax(230px,1fr));" id="mcpGrid"></div>
      </div>
      <div class="panel">
        <h2><span>🧩 Installed Plugins</span><span class="sub">~/.gemini/config/plugins</span></h2>
        <div class="grid" style="grid-template-columns:repeat(auto-fill,minmax(230px,1fr));" id="pluginsGrid"></div>
      </div>
    </div>
  </section>

  <!-- VIEW 4: PROJECTS & PLAYBOOKS -->
  <section class="view" id="view-workspace">
    <div class="panel" style="margin-bottom:16px;">
      <h2><span>📁 Registered Projects</span><span class="sub">~/knowledge/index.md</span></h2>
      <div class="grid" id="projectsGrid"></div>
    </div>
    <div class="panel">
      <h2><span>📘 Global Playbooks</span><span class="sub">~/knowledge/playbooks/</span></h2>
      <div class="grid" id="playbooksGrid"></div>
    </div>
  </section>
</div>

<!-- Skill Detail Modal -->
<div class="modal-backdrop" id="modalBackdrop">
  <div class="modal" role="dialog" aria-modal="true">
    <div class="modal-header">
      <div>
        <h2 id="mTitle"></h2>
        <div class="badges" id="mBadges" style="margin-top:6px;"></div>
      </div>
      <div style="display:flex;gap:8px;align-items:center;">
        <button class="btn" id="mStarBtn">☆ Star</button>
        <button class="close-modal" id="closeModal">✕</button>
      </div>
    </div>
    <p id="mDesc" style="margin:8px 0 0;font-size:0.93rem;"></p>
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
        <span id="mPath" style="font-size:0.79rem;color:var(--text-muted);"></span>
        <button class="btn" id="mCopyPath">Copy Path</button>
      </div>
    </div>
  </div>
</div>

<div class="toast" id="toast">Copied!</div>

<script>
let DATA = __DATA_JSON__;

const PAGE_SIZE = 60;
let activeView = "usage";
let activeTab = "recommended";
let activeCat = "All";
let searchQuery = "";
let visibleLimit = PAGE_SIZE;
let currentModalSkill = null;

const STAR_KEY = "agy_skills_explorer_stars_v1";
let starred = new Set(JSON.parse(localStorage.getItem(STAR_KEY) || "[]"));

function saveStars() { localStorage.setItem(STAR_KEY, JSON.stringify([...starred])); }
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
  return String(s ?? "").replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;");
}
function fmtNum(n) { return Number(n || 0).toLocaleString(); }

/* ---- USAGE VIEW ---- */
function renderUsage() {
  const u = DATA.usage;
  document.getElementById("genTime").textContent = DATA.generated_at;
  document.getElementById("activeModelTop").textContent = u.active_model;

  const w5 = u.windows[0];
  document.getElementById("navQuotaPill").textContent = `${w5.pct}% (5h)`;
  document.getElementById("navSkillsPill").textContent = fmtNum(DATA.skills.length);
  document.getElementById("navMcpPill").textContent = `${DATA.mcp_servers.length} / ${DATA.plugins.length}`;
  document.getElementById("navProjPill").textContent = `${DATA.projects.length}`;

  document.getElementById("quotaCards").innerHTML = u.windows.map(w => {
    const barW = Math.min(100, Math.max(2, w.pct));
    const stLabel = w.status === "critical" ? "Critical" : (w.status === "warn" ? "Warning" : "Healthy");
    return `
      <div class="panel">
        <div class="kpi-head">
          <div>
            <div class="kpi-title">${esc(w.label)}</div>
            <div class="kpi-sub">${esc(w.sub)}</div>
          </div>
          <span class="status-chip st-${w.status}">${stLabel} · ${w.pct}%</span>
        </div>
        <div class="kpi-val">${w.used.toFixed(2)} <span style="font-size:0.95rem;font-weight:500;color:var(--text-muted);">/ ${w.limit.toFixed(1)} cr</span></div>
        <div class="kpi-meta">
          <span>${fmtNum(w.turns)} turns · ${fmtNum(w.tokens)} tok</span>
          <span>${w.remaining.toFixed(2)} cr left</span>
        </div>
        <div class="bar-track"><div class="bar-fill fill-${w.status}" style="width:${barW}%"></div></div>
      </div>
    `;
  }).join("");

  // 7-day chart
  const maxCr = Math.max(1, ...u.daily_7d.map(d => d.credits));
  document.getElementById("convs7d").textContent = `${u.active_convs_7d} active chats (last 7d)`;
  document.getElementById("dailyChart").innerHTML = u.daily_7d.map(d => {
    const h = Math.round((d.credits / maxCr) * 100);
    return `
      <div class="chart-col" title="${esc(d.label)}: ${d.credits} cr · ${fmtNum(d.turns)} turns · ${fmtNum(d.tokens)} tok">
        <div class="chart-val">${d.credits.toFixed(1)}</div>
        <div class="chart-bar-wrap"><div class="chart-bar" style="height:${d.credits > 0 ? Math.max(4, h) : 0}%"></div></div>
        <div class="chart-lbl">${esc(d.label)}</div>
      </div>
    `;
  }).join("");

  // Pool Guide
  document.getElementById("loggedTotals").textContent = `${u.totals.tasks} milestones · ${fmtNum(u.totals.credits)} cr logged`;
  const overWarn = w5.pct >= u.warn_pct;
  document.getElementById("poolGuide").innerHTML = `
    <div class="pool-item" style="${overWarn ? 'border-color:var(--amber);background:var(--amber-soft);' : ''}">
      <strong>${overWarn ? '⚠️ Burst Quota ≥ 70% — Consider Switching Pool' : '✅ GEMINI MODELS Pool Healthy'}</strong>
      <p>Active: <code>${esc(u.active_model)}</code> (${esc(u.active_tier)}). Argon = 1.0x, Carbon = 0.25x (4× lighter), Hydrogen = 0.08x (12× lighter).</p>
    </div>
    <div class="pool-item">
      <strong>🔀 Separate CLAUDE & GPT Pool</strong>
      <p>Switch top-level selector to <code>Claude Sonnet 5.5</code> or <code>Claude Opus 5.5</code> for heavy pure-code sprints to tap an independent 5h/weekly pool.</p>
    </div>
    <div class="pool-item">
      <strong>🎥 Multimodal Video / Visual QA</strong>
      <p>Use <code>Gemini 4 Argon</code> for MP4, audio, or storyboard inspection; delegate codebase searches to <code>research</code> subagents on <code>flash_lite</code>.</p>
    </div>
  `;

  renderHistoryTable();
}

function renderHistoryTable() {
  const q = (document.getElementById("historySearch").value || "").toLowerCase().trim();
  const rows = DATA.usage.history.filter(r =>
    !q || `${r.task} ${r.model} ${r.tier} ${r.recommended} ${r.timestamp}`.toLowerCase().includes(q)
  );
  document.getElementById("historyBody").innerHTML = rows.map(r => `
    <tr>
      <td class="mono" style="white-space:nowrap;color:var(--text-muted);">${esc(r.timestamp)}</td>
      <td style="font-weight:500;">${esc(r.task)}</td>
      <td class="mono">${esc(r.model)}<div style="color:var(--text-muted);font-size:0.74rem;">${esc(r.tier)}</div></td>
      <td class="mono" style="white-space:nowrap;">${fmtNum(r.turns)} / ${fmtNum(r.tools)}</td>
      <td class="mono" style="font-weight:700;white-space:nowrap;">${r.credits.toFixed(2)} cr</td>
      <td style="color:var(--text-muted);font-size:0.8rem;">${esc(r.recommended || "—")}</td>
    </tr>
  `).join("") || `<tr><td colspan="6" style="text-align:center;color:var(--text-muted);padding:24px;">No matching tasks.</td></tr>`;
}

/* ---- SKILLS VIEW ---- */
function sourceBadgeClass(src) {
  if (src === "Personal") return "b-personal";
  if (src === "Plugin") return "b-plugin";
  if (src === "Curated CLI") return "b-cli";
  return "b-community";
}
function renderSlashCommands() {
  document.getElementById("slashGrid").innerHTML = DATA.slash_commands.map(([cmd, desc, ex]) => `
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
function renderSkills() {
  const S = DATA.skills;
  const defs = [
    ["recommended", "✨ My Stack", S.filter(s => s.recommended).length],
    ["top", "⭐ Top Picks", S.filter(s => s.top).length],
    ["starred", "★ Starred", S.filter(s => starred.has(s.id)).length],
    ["personal", "👤 Personal", S.filter(s => s.source === "Personal").length],
    ["plugin", "🧩 Plugins", S.filter(s => s.source === "Plugin").length],
    ["cli", "⚡ Curated CLI", S.filter(s => s.source === "Curated CLI").length],
    ["community", "📦 Community Pack", S.filter(s => s.source === "Community Pack").length],
    ["all", "🌐 All Skills", S.length],
  ];
  document.getElementById("sourceTabs").innerHTML = defs.map(([id, label, cnt]) => `
    <button class="tab ${activeTab === id ? "active" : ""}" data-tab="${id}">${label} <span>(${cnt})</span></button>
  `).join("");
  document.querySelectorAll("#sourceTabs .tab").forEach(btn => {
    btn.onclick = () => { activeTab = btn.dataset.tab; activeCat = "All"; visibleLimit = PAGE_SIZE; renderSkills(); };
  });

  const q = searchQuery.trim();
  const inTab = S.filter(s => matchesTab(s, activeTab) && matchesQuery(s, q));
  const catCounts = {};
  inTab.forEach(s => { catCounts[s.category] = (catCounts[s.category] || 0) + 1; });
  const pills = [["All", inTab.length], ...Object.entries(catCounts).sort((a,b) => b[1] - a[1])];
  document.getElementById("catPills").innerHTML = pills.map(([cat, cnt]) => `
    <button class="cat-pill ${activeCat === cat ? "active" : ""}" data-cat="${esc(cat)}">${esc(cat)} (${cnt})</button>
  `).join("");
  document.querySelectorAll("#catPills .cat-pill").forEach(btn => {
    btn.onclick = () => { activeCat = btn.dataset.cat; visibleLimit = PAGE_SIZE; renderSkills(); };
  });

  const filtered = activeCat === "All" ? inTab : inTab.filter(s => s.category === activeCat);
  document.getElementById("resultCount").textContent = `Showing ${Math.min(filtered.length, visibleLimit)} of ${filtered.length} skills`;

  const hintEl = document.getElementById("allHint");
  if (q && activeTab !== "all") {
    const allMatches = S.filter(s => matchesQuery(s, q)).length;
    if (allMatches > filtered.length) {
      document.getElementById("allHintText").textContent = `Found ${allMatches - filtered.length} more match(es) in Community Pack`;
      hintEl.style.display = "inline-flex";
    } else hintEl.style.display = "none";
  } else hintEl.style.display = "none";

  const grid = document.getElementById("cardsGrid");
  if (!filtered.length) {
    grid.innerHTML = `<div style="grid-column:1/-1;text-align:center;padding:42px;color:var(--text-muted);">No matching skills. Try <b>🌐 All Skills</b>.</div>`;
    document.getElementById("loadMoreWrap").style.display = "none";
    return;
  }

  grid.innerHTML = filtered.slice(0, visibleLimit).map(s => {
    const isSt = starred.has(s.id);
    const pTag = s.plugin ? ` · ${s.plugin}` : "";
    return `
      <article class="card" data-id="${esc(s.id)}">
        <div class="card-head">
          <div class="card-title">/${esc(s.id)}</div>
          <button class="star-btn ${isSt ? "starred" : ""}" data-star="${esc(s.id)}">${isSt ? "★" : "☆"}</button>
        </div>
        <div class="card-desc">${esc(s.desc)}</div>
        <div class="badges">
          <span class="badge ${sourceBadgeClass(s.source)}">${esc(s.source)}${esc(pTag)}</span>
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

  grid.querySelectorAll(".card").forEach(c => {
    c.onclick = (e) => {
      if (e.target.closest(".star-btn") || e.target.closest(".copy-mini")) return;
      const sk = DATA.skills.find(x => x.id === c.dataset.id);
      if (sk) openModal(sk);
    };
  });
  grid.querySelectorAll(".copy-mini").forEach(b => {
    b.onclick = (e) => { e.stopPropagation(); copyText(b.dataset.copy, `Copied ${b.dataset.copy.trim()}`); };
  });
  grid.querySelectorAll(".star-btn").forEach(b => {
    b.onclick = (e) => { e.stopPropagation(); toggleStar(b.dataset.star); };
  });

  const moreWrap = document.getElementById("loadMoreWrap");
  if (filtered.length > visibleLimit) {
    moreWrap.style.display = "block";
    document.getElementById("loadMoreBtn").textContent = `Load More (${filtered.length - visibleLimit} remaining)`;
  } else moreWrap.style.display = "none";
}

function toggleStar(id) {
  if (starred.has(id)) starred.delete(id); else starred.add(id);
  saveStars();
  renderSkills();
  if (currentModalSkill && currentModalSkill.id === id) {
    document.getElementById("mStarBtn").textContent = starred.has(id) ? "★ Starred" : "☆ Star";
  }
}

function openModal(s) {
  currentModalSkill = s;
  document.getElementById("mTitle").textContent = `/${s.id}`;
  document.getElementById("mDesc").textContent = s.desc;
  const pTag = s.plugin ? ` · ${s.plugin}` : "";
  document.getElementById("mBadges").innerHTML = `
    <span class="badge ${sourceBadgeClass(s.source)}">${esc(s.source)}${esc(pTag)}</span>
    ${s.top ? `<span class="badge b-top">Top Pick</span>` : ""}
    <span class="badge b-cat">${esc(s.category)}</span>
  `;
  const promptText = `/${s.id} help me with `;
  document.getElementById("mPrompt").textContent = promptText + "<your request here>";
  document.getElementById("mCopyPrompt").onclick = () => copyText(promptText, `Copied /${s.id}`);
  const hWrap = document.getElementById("mHeadingsWrap");
  if (s.headings && s.headings.length) {
    hWrap.style.display = "block";
    document.getElementById("mHeadings").innerHTML = s.headings.map(h => `<span class="heading-chip">${esc(h)}</span>`).join("");
  } else hWrap.style.display = "none";
  document.getElementById("mPreview").textContent = s.preview || "(No preview)";
  document.getElementById("mPath").textContent = s.path;
  document.getElementById("mCopyPath").onclick = () => copyText(s.path, "Copied file path");
  document.getElementById("mStarBtn").onclick = () => toggleStar(s.id);
  document.getElementById("mStarBtn").textContent = starred.has(s.id) ? "★ Starred" : "☆ Star";
  document.getElementById("modalBackdrop").classList.add("open");
}

/* ---- MCP & PLUGINS VIEW ---- */
function renderMcpAndPlugins() {
  document.getElementById("mcpGrid").innerHTML = DATA.mcp_servers.map(m => `
    <div class="panel" style="padding:12px 14px;">
      <div style="display:flex;justify-content:space-between;align-items:center;gap:6px;margin-bottom:6px;">
        <strong class="mono">${esc(m.name)}</strong>
        <span class="badge ${m.enabled ? "b-personal" : "b-off"}">${m.enabled ? "Enabled" : "Disabled"}</span>
      </div>
      <div style="font-size:0.8rem;color:var(--text-muted);">${esc(m.transport)}</div>
    </div>
  `).join("") || `<p style="color:var(--text-muted);">No MCP servers found.</p>`;

  document.getElementById("pluginsGrid").innerHTML = DATA.plugins.map(p => `
    <div class="panel" style="padding:12px 14px;">
      <div style="display:flex;justify-content:space-between;align-items:center;gap:6px;margin-bottom:6px;">
        <strong class="mono">${esc(p.name)}</strong>
        <span class="badge b-plugin">${p.skills} skill${p.skills === 1 ? "" : "s"}</span>
      </div>
      <div style="font-size:0.78rem;color:var(--text-muted);">${p.has_rules ? "Includes custom rules · " : ""}Installed plugin</div>
    </div>
  `).join("");
}

/* ---- WORKSPACE VIEW ---- */
function renderWorkspace() {
  document.getElementById("projectsGrid").innerHTML = DATA.projects.map(p => `
    <div class="panel" style="display:flex;flex-direction:column;gap:6px;">
      <div style="font-weight:700;font-size:0.98rem;">${esc(p.title)}</div>
      <div style="font-size:0.82rem;color:var(--text-muted);">${esc(p.domain)}</div>
      ${p.branch ? `<div class="mono" style="font-size:0.76rem;color:var(--accent);">Branch: ${esc(p.branch.slice(0,90))}</div>` : ""}
      ${p.path ? `<div class="mono" style="font-size:0.75rem;color:var(--text-muted);">${esc(p.path)}</div>` : ""}
    </div>
  `).join("");

  document.getElementById("playbooksGrid").innerHTML = DATA.playbooks.map(pb => `
    <div class="panel" style="display:flex;flex-direction:column;gap:6px;">
      <div style="font-weight:700;font-size:0.95rem;">${esc(pb.title)}</div>
      <div style="font-size:0.82rem;color:var(--text-muted);flex:1;">${esc(pb.desc)}</div>
      <div style="display:flex;justify-content:space-between;align-items:center;padding-top:6px;border-top:1px solid var(--border);">
        <span class="mono" style="font-size:0.75rem;color:var(--text-muted);">${esc(pb.file)}</span>
        <button class="copy-mini" onclick="copyText('${esc(pb.path)}', 'Copied playbook path')">Copy Path</button>
      </div>
    </div>
  `).join("");
}

function renderEverything() {
  renderUsage();
  renderSlashCommands();
  renderSkills();
  renderMcpAndPlugins();
  renderWorkspace();
}

/* ---- NAV & CONTROLS ---- */
document.querySelectorAll("#mainNav .nav-tab").forEach(btn => {
  btn.onclick = () => {
    activeView = btn.dataset.view;
    document.querySelectorAll("#mainNav .nav-tab").forEach(b => b.classList.toggle("active", b === btn));
    document.querySelectorAll(".view").forEach(v => v.classList.toggle("active", v.id === `view-${activeView}`));
  };
});

document.getElementById("historySearch").addEventListener("input", renderHistoryTable);
const searchInput = document.getElementById("searchInput");
const clearBtn = document.getElementById("clearSearch");
searchInput.addEventListener("input", () => {
  searchQuery = searchInput.value;
  clearBtn.style.display = searchQuery ? "block" : "none";
  visibleLimit = PAGE_SIZE;
  renderSkills();
});
clearBtn.onclick = () => { searchInput.value = ""; searchQuery = ""; clearBtn.style.display = "none"; visibleLimit = PAGE_SIZE; renderSkills(); };
document.getElementById("switchAllBtn").onclick = () => { activeTab = "all"; activeCat = "All"; visibleLimit = PAGE_SIZE; renderSkills(); };
document.getElementById("loadMoreBtn").onclick = () => { visibleLimit += PAGE_SIZE; renderSkills(); };
document.getElementById("closeModal").onclick = () => document.getElementById("modalBackdrop").classList.remove("open");
document.getElementById("modalBackdrop").onclick = (e) => { if (e.target.id === "modalBackdrop") document.getElementById("modalBackdrop").classList.remove("open"); };
document.addEventListener("keydown", (e) => {
  if (e.key === "Escape") document.getElementById("modalBackdrop").classList.remove("open");
  if (e.key === "/" && activeView === "skills" && document.activeElement !== searchInput) { e.preventDefault(); searchInput.focus(); }
});

/* ---- LIVE REFRESH ---- */
document.getElementById("refreshBtn").onclick = async () => {
  const btn = document.getElementById("refreshBtn");
  btn.disabled = true;
  btn.textContent = "⏳ Refreshing...";
  try {
    const res = await fetch("/api/refresh");
    if (!res.ok) throw new Error("Server refresh unavailable");
    DATA = await res.json();
    renderEverything();
    showToast("Live stats refreshed!");
  } catch (err) {
    showToast("Run agy_dashboard.py --serve for live refresh");
  } finally {
    btn.disabled = false;
    btn.textContent = "🔄 Refresh Live Stats";
  }
};

/* ---- THEME ---- */
const themeBtn = document.getElementById("themeToggle");
const savedTheme = localStorage.getItem("agy_skills_theme") || "dark";
document.documentElement.setAttribute("data-theme", savedTheme);
themeBtn.textContent = savedTheme === "dark" ? "☀️ Light Mode" : "🌙 Dark Mode";
themeBtn.onclick = () => {
  const nxt = document.documentElement.getAttribute("data-theme") === "dark" ? "light" : "dark";
  document.documentElement.setAttribute("data-theme", nxt);
  localStorage.setItem("agy_skills_theme", nxt);
  themeBtn.textContent = nxt === "dark" ? "☀️ Light Mode" : "🌙 Dark Mode";
};

renderEverything();
</script>
</body>
</html>
"""


def render_html(payload: dict[str, Any]) -> str:
    data_json = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")
    return HTML_TEMPLATE.replace("__DATA_JSON__", data_json)


def write_snapshot(payload: dict[str, Any], out_path: Path = OUT_HTML) -> Path:
    page = render_html(payload)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(page, encoding="utf-8")
    return out_path


def make_handler():
    class DashboardHandler(BaseHTTPRequestHandler):
        def log_message(self, fmt: str, *args: Any) -> None:
            pass  # keep console quiet

        def _send(self, code: int, ctype: str, body: bytes) -> None:
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self) -> None:
            path = self.path.split("?", 1)[0]
            if path == "/api/refresh":
                payload = build_payload()
                try:
                    write_snapshot(payload)
                except Exception:
                    pass
                body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
                self._send(200, "application/json; charset=utf-8", body)
                return

            if path in ("/", "/agy_dashboard.html", "/skills_explorer.html"):
                payload = build_payload()
                page = render_html(payload).encode("utf-8")
                self._send(200, "text/html; charset=utf-8", page)
                return

            self._send(404, "text/plain; charset=utf-8", b"Not Found")

    return DashboardHandler


def main() -> int:
    parser = argparse.ArgumentParser(description="Antigravity (AGY) Personal Command Center Dashboard")
    parser.add_argument("--serve", action="store_true", help="Run live HTTP server with /api/refresh")
    parser.add_argument("--port", type=int, default=8765, help="Server port (default: 8765)")
    parser.add_argument("--open", action="store_true", help="Open in default browser")
    args = parser.parse_args()

    payload = build_payload()
    out = write_snapshot(payload)
    print(f"Generated snapshot: {out} ({out.stat().st_size / 1024:.1f} KB)")
    print(f"Active model: {payload['usage']['active_model']} | Skills: {len(payload['skills'])} | MCP: {len(payload['mcp_servers'])} | Plugins: {len(payload['plugins'])}")

    if args.serve:
        url = f"http://127.0.0.1:{args.port}/"
        print(f"Serving live AGY Dashboard at {url}")
        if args.open:
            webbrowser.open(url)
        server = ThreadingHTTPServer(("127.0.0.1", args.port), make_handler())
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
        finally:
            server.server_close()
    elif args.open:
        webbrowser.open(out.resolve().as_uri())

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
