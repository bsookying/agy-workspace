#!/usr/bin/env python3
"""
Antigravity Model, Credit & Quota Monitor
Inspects conversation transcripts (`transcript_full.jsonl`) across the workspace,
computes per-task and rolling window (5-Hour, 24-Hour, 7-Day) token & credit usage
against configurable quota budgets per tier (Argon / Carbon / Hydrogen), and updates
`~/knowledge/model_usage_log.md` with a live Quota Utilization Dashboard & Alerts.

Usage:
  python3 ~/knowledge/scripts/log_model_usage.py [--task "Task description"] [--start-step <N>]
  python3 ~/knowledge/scripts/log_model_usage.py --set-daily-budget 150 --set-5h-budget 60
"""
from __future__ import annotations

import argparse
import datetime
import glob
import json
import os
import re

HOME = os.path.expanduser("~")
BRAIN_DIR = os.path.join(HOME, ".gemini", "antigravity-cli", "brain")
CLI_LOG_DIR = os.path.join(HOME, ".gemini", "antigravity-cli", "log")
OUT_LOG_MD = os.path.join(HOME, "knowledge", "model_usage_log.md")
QUOTA_STATE_JSON = os.path.join(HOME, "knowledge", "scripts", "quota_budget_config.json")

# Relative credit weights per 10K tokens across tiers:
# Argon (Frontier Pro) = 1.0x | Carbon (Balanced Flash) = 0.25x | Hydrogen (Fast Flash-Lite) = 0.08x
TIER_WEIGHTS = {
    "Argon (Pro)": 1.00,
    "Carbon (Flash)": 0.25,
    "Hydrogen (Flash-Lite)": 0.08,
    "Image-Gen": 0.50,
}

DEFAULT_QUOTA_CONFIG = {
    "rolling_5h_credit_limit": 60.0,
    "daily_24h_credit_limit": 150.0,
    "weekly_7d_credit_limit": 750.0,
    "warn_threshold_pct": 70.0,
    "critical_threshold_pct": 85.0,
    "history": [],
}


def load_quota_config() -> dict:
    if os.path.exists(QUOTA_STATE_JSON):
        try:
            with open(QUOTA_STATE_JSON, "r", encoding="utf-8") as f:
                data = json.load(f)
            for k, v in DEFAULT_QUOTA_CONFIG.items():
                data.setdefault(k, v)
            return data
        except Exception:
            pass
    return dict(DEFAULT_QUOTA_CONFIG)


def save_quota_config(cfg: dict):
    os.makedirs(os.path.dirname(QUOTA_STATE_JSON), exist_ok=True)
    with open(QUOTA_STATE_JSON, "w", encoding="utf-8") as f:
        json.dump(cfg, f, indent=2)


def detect_active_top_model() -> str:
    logs = sorted(glob.glob(os.path.join(CLI_LOG_DIR, "cli-*.log")), key=os.path.getmtime, reverse=True)
    for lp in logs[:2]:
        try:
            with open(lp, "r", encoding="utf-8", errors="ignore") as f:
                lines = f.readlines()
            for line in reversed(lines):
                m = re.search(r'Propagating selected model override to backend: label="([^"]+)"', line)
                if m:
                    return m.group(1)
        except Exception:
            pass
    return "Gemini 4 Argon (Medium)"


def map_label_to_tier(label: str) -> str:
    low = (label or "").lower()
    if "hydrogen" in low or "flash_lite" in low or "flash-lite" in low:
        return "Hydrogen (Flash-Lite)"
    if "carbon" in low or ("flash" in low and "lite" not in low):
        return "Carbon (Flash)"
    if "image" in low:
        return "Image-Gen"
    return "Argon (Pro)"


def parse_iso_ts(ts_str: str) -> datetime.datetime | None:
    if not ts_str:
        return None
    try:
        s = ts_str.replace("Z", "+00:00")
        dt = datetime.datetime.fromisoformat(s)
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=datetime.timezone.utc)
        return dt.astimezone(datetime.timezone.utc)
    except Exception:
        return None


def compute_rolling_window_usage(model_label: str) -> dict:
    """Scans all conversation transcripts modified in the last 7 days to compute real rolling 5h, 24h, and 7d usage."""
    now_utc = datetime.datetime.now(datetime.timezone.utc)
    cutoff_5h = now_utc - datetime.timedelta(hours=5)
    cutoff_24h = now_utc - datetime.timedelta(hours=24)
    cutoff_7d = now_utc - datetime.timedelta(days=7)

    tier = map_label_to_tier(model_label)
    base_weight = TIER_WEIGHTS.get(tier, 1.0)

    windows = {
        "5h": {"turns": 0, "tokens": 0, "credits": 0.0},
        "24h": {"turns": 0, "tokens": 0, "credits": 0.0},
        "7d": {"turns": 0, "tokens": 0, "credits": 0.0},
    }

    if not os.path.exists(BRAIN_DIR):
        return windows

    for d in os.listdir(BRAIN_DIR):
        cdir = os.path.join(BRAIN_DIR, d)
        if not os.path.isdir(cdir) or len(d) != 36:
            continue
        t_path = os.path.join(cdir, ".system_generated", "logs", "transcript_full.jsonl")
        if not os.path.exists(t_path):
            t_path = os.path.join(cdir, ".system_generated", "logs", "transcript.jsonl")
        if not os.path.exists(t_path):
            continue
        if datetime.datetime.fromtimestamp(os.path.getmtime(t_path), tz=datetime.timezone.utc) < cutoff_7d:
            continue

        try:
            with open(t_path, "r", encoding="utf-8", errors="ignore") as f:
                for line in f:
                    if not line.strip():
                        continue
                    try:
                        obj = json.loads(line)
                    except Exception:
                        continue
                    dt = parse_iso_ts(str(obj.get("created_at", "")))
                    if not dt or dt < cutoff_7d:
                        continue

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

                    windows["7d"]["turns"] += is_turn
                    windows["7d"]["tokens"] += toks
                    windows["7d"]["credits"] += creds
                    if dt >= cutoff_24h:
                        windows["24h"]["turns"] += is_turn
                        windows["24h"]["tokens"] += toks
                        windows["24h"]["credits"] += creds
                    if dt >= cutoff_5h:
                        windows["5h"]["turns"] += is_turn
                        windows["5h"]["tokens"] += toks
                        windows["5h"]["credits"] += creds
        except Exception:
            continue

    for k in windows:
        windows[k]["credits"] = round(windows[k]["credits"], 2)
    return windows


def analyze_transcript(conv_id: str, model_label: str, start_step: int = 0) -> dict:
    t_path = os.path.join(BRAIN_DIR, conv_id, ".system_generated", "logs", "transcript_full.jsonl")
    if not os.path.exists(t_path):
        t_path = os.path.join(BRAIN_DIR, conv_id, ".system_generated", "logs", "transcript.jsonl")
    if not os.path.exists(t_path):
        return {
            "conv_id": conv_id,
            "model_label": model_label,
            "tier": map_label_to_tier(model_label),
            "turns": 0,
            "tool_calls": 0,
            "est_tokens": 0,
            "est_credits": 0.0,
            "subagents": [],
        }

    turns = 0
    tool_calls_count = 0
    chars_in = 0
    chars_out = 0
    chars_think = 0
    subagents = []

    with open(t_path, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                obj = json.loads(line)
            except Exception:
                continue
            idx = int(obj.get("step_index", 0))
            if idx < start_step:
                continue

            stype = obj.get("type", "")
            content = str(obj.get("content", "") or "")
            thinking = str(obj.get("thinking", "") or "")
            tcalls = obj.get("tool_calls") or []

            if stype == "USER_INPUT":
                chars_in += len(content)
            elif stype == "PLANNER_RESPONSE":
                turns += 1
                chars_out += len(content) + len(json.dumps(tcalls))
                chars_think += len(thinking)
                tool_calls_count += len(tcalls)
                for tc in tcalls:
                    fn = tc.get("name") or tc.get("function", {}).get("name") or ""
                    args = tc.get("args") or tc.get("arguments") or {}
                    if isinstance(args, str):
                        try:
                            args = json.loads(args)
                        except Exception:
                            args = {}
                    if fn == "invoke_subagent":
                        sub_model = args.get("Model", "inherit")
                        sub_type = args.get("TypeName", "self")
                        sub_role = args.get("Role", "Subagent")
                        subagents.append({"model": sub_model, "type": sub_type, "role": sub_role})
            else:
                chars_in += min(len(content), 8000)

    est_tokens = int((chars_in + chars_out + chars_think) / 4)
    tier = map_label_to_tier(model_label)
    weight = TIER_WEIGHTS.get(tier, 1.0)
    est_credits = round((est_tokens / 10_000.0) * weight, 2)

    return {
        "conv_id": conv_id,
        "model_label": model_label,
        "tier": tier,
        "turns": turns,
        "tool_calls": tool_calls_count,
        "est_tokens": est_tokens,
        "est_credits": est_credits,
        "subagents": subagents,
    }


def get_latest_conv_id() -> str:
    last_p = os.path.join(HOME, ".gemini", "antigravity-cli", "cache", "last_conversations.json")
    if os.path.exists(last_p):
        try:
            with open(last_p, "r", encoding="utf-8") as f:
                data = json.load(f)
            for v in data.values():
                if isinstance(v, str) and len(v) > 20:
                    return v
        except Exception:
            pass
    dirs = [
        d for d in os.listdir(BRAIN_DIR)
        if os.path.isdir(os.path.join(BRAIN_DIR, d)) and len(d) == 36
    ]
    dirs.sort(key=lambda d: os.path.getmtime(os.path.join(BRAIN_DIR, d)), reverse=True)
    return dirs[0] if dirs else ""


def infer_recommended_model(task: str, stats: dict) -> str:
    """Suggest the best-suited / most token-efficient model for a completed task."""
    t = (task or "").lower()
    tokens = stats.get("est_tokens", 0)
    tier = stats.get("tier", "Argon (Pro)")

    if any(k in t for k in ("video", "mp4", "audio", "storyboard", "thumbnail", "visual", "playwright", "b-roll", "ep0", "ep 0")):
        if any(k in t for k in ("curriculum", "docs", "bootcamp", "sprint", "readme", "script", "consolidation")):
            return "Gemini 4 Carbon (4x lighter for docs/scripts; Argon/Neon for visual checks)"
        return "Gemini 4 Argon (optimal — multimodal video/visual review)"
    if any(k in t for k in ("sync", "wrapup", "wrap-up", "log", "catch-up", "catch up")) and tokens < 45_000:
        return "Gemini 4 Hydrogen (12x lighter — quick sync/ops)"
    if any(k in t for k in ("flutter", "dart", "refactor", "e2e", "qa", "test", "rls", "sql", "security", "audit", "fix", "backend", "api")):
        return "Claude Sonnet 5.5 (separate pool — pure coding/QA)"
    if any(k in t for k in ("docs", "playbook", "curriculum", "guide", "template", "readme", "obsidian", "okf", "markdown")):
        return "Gemini 4 Carbon (4x lighter — docs & scaffolding)"
    if tier == "Argon (Pro)" and tokens > 80_000:
        return "Gemini 4 Carbon or Claude Sonnet 5.5 (stretch 5h Gemini burst)"
    return f"{stats.get('model_label', 'Active Model')} (good fit)"


def progress_bar(used: float, limit: float, width: int = 12) -> tuple[str, float, str]:
    pct = min(999.0, round((used / max(0.01, limit)) * 100.0, 1))
    filled = min(width, max(0, int(round((min(100.0, pct) / 100.0) * width))))
    bar = "█" * filled + "░" * (width - filled)
    if pct >= 85.0:
        status = "🔴 CRITICAL (Switch to Carbon/Hydrogen)"
    elif pct >= 70.0:
        status = "🟡 HIGH (Delegate via Carbon/Hydrogen)"
    else:
        status = "🟢 HEALTHY"
    return f"`[{bar}] {pct}%`", pct, status


def render_markdown_dashboard(qcfg: dict, active_model: str, rolling: dict):
    b_5h, pct_5h, st_5h = progress_bar(rolling["5h"]["credits"], qcfg["rolling_5h_credit_limit"])
    b_24h, pct_24h, st_24h = progress_bar(rolling["24h"]["credits"], qcfg["daily_24h_credit_limit"])
    b_7d, pct_7d, st_7d = progress_bar(rolling["7d"]["credits"], qcfg["weekly_7d_credit_limit"])

    max_pct = max(pct_5h, pct_24h)
    if max_pct >= qcfg["critical_threshold_pct"]:
        routing_advice = (
            "🚨 **QUOTA ALERT (>=85%)**: Rolling Argon quota is running hot. "
            "Automatically route subagents to **`flash` (`Carbon` · 0.25x)** and **`flash_lite` (`Hydrogen` · 0.08x)**, "
            "or switch top-level selector to **`Gemini 4 Carbon`** for non-visual tasks."
        )
    elif max_pct >= qcfg["warn_threshold_pct"]:
        routing_advice = (
            "⚠️ **QUOTA NOTICE (>=70%)**: Rolling usage is above 70%. "
            "Prefer **`flash` (`Carbon`)** and **`flash_lite` (`Hydrogen`)** for file searches, test runs, and UI edits."
        )
    else:
        routing_advice = (
            "✅ **QUOTA HEALTHY (<70%)**: Safe to keep top-level model on **`Gemini 4 Argon (Medium/High)`** "
            "while delegating searches/edits to **`Carbon`** and **`Hydrogen`** subagents."
        )

    normalized_rows = []
    for r in qcfg.get("history", [])[-30:]:
        # Ensure legacy 9-column rows align cleanly with the 10-column table
        if r.count("|") == 10:
            normalized_rows.append(r.rstrip() + " — |")
        else:
            normalized_rows.append(r)
    rows_md = "\n".join(normalized_rows)

    md = f"""---
okf_version: "0.2"
type: Telemetry & Quota Monitor
title: Antigravity Model, Credit & Quota Monitor
description: Live rolling quota monitor (5-Hour, 24-Hour, 7-Day) and per-task credit log across Argon, Carbon, and Hydrogen.
tags: [telemetry, quota, models, credits, argon, carbon, hydrogen]
status: active
---

# Antigravity Model, Credit & Quota Monitor

Tracks real-time rolling quota utilization and per-task credit spend across **Argon (`Pro` · `1.00x`)**, **Carbon (`Flash` · `0.25x`)**, and **Hydrogen (`Flash-Lite` · `0.08x`)**.

> **Quick Commands**:
> - Check quota & log task: `python3 ~/knowledge/scripts/log_model_usage.py --task "Task name" --start-step <N>`
> - Adjust quota budgets: `python3 ~/knowledge/scripts/log_model_usage.py --set-5h-budget 60 --set-daily-budget 150 --set-weekly-budget 750`

---

## 1. Live Quota Utilization Dashboard (Active Model: `{active_model}`)

{routing_advice}

| Quota Window | Used Credits | Quota Budget | Remaining | Utilization | Status & Auto-Routing Recommendation |
| :--- | :---: | :---: | :---: | :--- | :--- |
| **Rolling 5-Hour Window** *(Burst Quota)* | **`{rolling['5h']['credits']:.2f} cr`** (`{rolling['5h']['turns']}` turns · `{rolling['5h']['tokens']:,}` tok) | `{qcfg['rolling_5h_credit_limit']:.0f} cr` | `{max(0.0, qcfg['rolling_5h_credit_limit'] - rolling['5h']['credits']):.2f} cr` | {b_5h} | {st_5h} |
| **Rolling 24-Hour Window** *(Daily Quota)* | **`{rolling['24h']['credits']:.2f} cr`** (`{rolling['24h']['turns']}` turns · `{rolling['24h']['tokens']:,}` tok) | `{qcfg['daily_24h_credit_limit']:.0f} cr` | `{max(0.0, qcfg['daily_24h_credit_limit'] - rolling['24h']['credits']):.2f} cr` | {b_24h} | {st_24h} |
| **Rolling 7-Day Window** *(Weekly Quota)* | **`{rolling['7d']['credits']:.2f} cr`** (`{rolling['7d']['turns']}` turns · `{rolling['7d']['tokens']:,}` tok) | `{qcfg['weekly_7d_credit_limit']:.0f} cr` | `{max(0.0, qcfg['weekly_7d_credit_limit'] - rolling['7d']['credits']):.2f} cr` | {b_7d} | {st_7d} |

---

## 2. Per-Task & Milestone Credit Log

| Timestamp | Task / Milestone | Primary Model | Tier | Turns | Tool Calls | Est. Tokens | Est. Credit Units | Subagents Invoked | Recommended Model |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- | :--- |
{rows_md}
"""
    os.makedirs(os.path.dirname(OUT_LOG_MD), exist_ok=True)
    with open(OUT_LOG_MD, "w", encoding="utf-8") as f:
        f.write(md)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--task", default="", help="Task description to append to history")
    ap.add_argument("--recommended-model", default="", help="Optional recommended model & efficiency note for this task")
    ap.add_argument("--conv-id", default="", help="Conversation UUID")
    ap.add_argument("--start-step", type=int, default=0, help="Optional starting step_index for delta logging")
    ap.add_argument("--set-5h-budget", type=float, default=None, help="Set rolling 5-hour credit quota")
    ap.add_argument("--set-daily-budget", type=float, default=None, help="Set rolling 24-hour credit quota")
    ap.add_argument("--set-weekly-budget", type=float, default=None, help="Set rolling 7-day credit quota")
    ap.add_argument(
        "--calibrate-remaining-pct",
        type=float,
        default=None,
        help="Calibrate the 5h/24h quota ceiling from the remaining %% shown in the Antigravity UI (e.g. 80 for 80%% remaining)",
    )
    ap.add_argument(
        "--check",
        action="store_true",
        help="Read-only traffic-light quota check and model-switching recommendation (does not write files)",
    )
    args = ap.parse_args()

    qcfg = load_quota_config()
    if args.set_5h_budget is not None:
        qcfg["rolling_5h_credit_limit"] = args.set_5h_budget
    if args.set_daily_budget is not None:
        qcfg["daily_24h_credit_limit"] = args.set_daily_budget
    if args.set_weekly_budget is not None:
        qcfg["weekly_7d_credit_limit"] = args.set_weekly_budget

    conv_id = args.conv_id or get_latest_conv_id()
    active_model = detect_active_top_model()
    rolling = compute_rolling_window_usage(active_model)

    if args.check:
        pct_5h = round((rolling["5h"]["credits"] / max(0.01, qcfg["rolling_5h_credit_limit"])) * 100.0, 1)
        pct_7d = round((rolling["7d"]["credits"] / max(0.01, qcfg["weekly_7d_credit_limit"])) * 100.0, 1)
        if pct_5h >= 85.0:
            badge = "🔴 CRITICAL"
            advice = "Switch selector NOW to Claude Sonnet 5.5 / Opus 5.5 (separate pool) until 5h resets."
        elif pct_5h >= 70.0:
            badge = "🟡 HIGH"
            advice = "Switch selector to Claude Sonnet 5.5 (separate pool) or Gemini 4 Carbon (0.25x, 4x lighter)."
        elif pct_5h >= 55.0:
            badge = "🟡 WATCH"
            advice = "Use Gemini 4 Carbon (0.25x) for docs/scripts & Hydrogen (0.08x) for chores; save Neon for multimodal/heavy builds."
        else:
            badge = "🟢 HEALTHY"
            advice = "Default: Carbon (0.25x) · Chores: Hydrogen (0.08x) · Multimodal/Heavy: Neon (1.0x) · Heavy Code: Claude Sonnet 5.5."
        print(f"{badge} | Active: {active_model} | 5h: {rolling['5h']['credits']:.2f}/{qcfg['rolling_5h_credit_limit']:.0f} cr ({pct_5h}%) | 7d: {pct_7d}%")
        print(f"  → {advice}")
        return

    if args.calibrate_remaining_pct is not None:
        used_pct = max(1.0, 100.0 - float(args.calibrate_remaining_pct))
        used_24h = max(0.5, rolling["24h"]["credits"])
        inferred_daily = round(used_24h / (used_pct / 100.0), 1)
        qcfg["daily_24h_credit_limit"] = inferred_daily
        qcfg["rolling_5h_credit_limit"] = round(inferred_daily * 0.4, 1)
        qcfg["weekly_7d_credit_limit"] = round(inferred_daily * 5.0, 1)

    if args.task:
        stats = analyze_transcript(conv_id, active_model, start_step=args.start_step)
        now_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
        sub_summary = (
            ", ".join(f"{s['role']} ({s['type']}:{s['model']})" for s in stats["subagents"][-5:])
            if stats["subagents"]
            else "None (Direct)"
        )
        rec_model = args.recommended_model.strip() or infer_recommended_model(args.task, stats)
        row = (
            f"| `{now_str}` | {args.task} | `{stats['model_label']}` | **{stats['tier']}** | "
            f"`{stats['turns']}` | `{stats['tool_calls']}` | `{stats['est_tokens']:,}` | "
            f"**`{stats['est_credits']:.2f} cr`** | {sub_summary} | {rec_model} |"
        )
        qcfg.setdefault("history", []).append(row)

    save_quota_config(qcfg)
    render_markdown_dashboard(qcfg, active_model, rolling)

    print(f"=== Antigravity Quota Monitor ({active_model}) ===")
    print(
        f"  • 5-Hour Burst : {rolling['5h']['credits']:.2f} / {qcfg['rolling_5h_credit_limit']:.0f} cr "
        f"({(rolling['5h']['credits']/qcfg['rolling_5h_credit_limit'])*100:.1f}%)"
    )
    print(
        f"  • 24-Hour Daily: {rolling['24h']['credits']:.2f} / {qcfg['daily_24h_credit_limit']:.0f} cr "
        f"({(rolling['24h']['credits']/qcfg['daily_24h_credit_limit'])*100:.1f}%)"
    )
    print(
        f"  • 7-Day Weekly : {rolling['7d']['credits']:.2f} / {qcfg['weekly_7d_credit_limit']:.0f} cr "
        f"({(rolling['7d']['credits']/qcfg['weekly_7d_credit_limit'])*100:.1f}%)"
    )


if __name__ == "__main__":
    main()
