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
MODEL_STUDY_JSONL = os.path.join(HOME, "knowledge", "model_study.jsonl")
QUOTA_STATE_JSON = os.path.join(HOME, "knowledge", "scripts", "quota_budget_config.json")

# Relative credit weights per 10K tokens across tiers:
TIER_WEIGHTS = {
    "Argon (Pro)": 1.00,
    "Carbon (Flash)": 0.25,
    "Hydrogen (Flash-Lite)": 0.08,
    "Claude Opus": 1.00,
    "Claude Sonnet": 0.40,
    "GPT-OSS": 0.25,
    "Image-Gen": 0.50,
}

TASK_CATEGORIES = [
    "audit",
    "bugfix",
    "feature",
    "e2e-test",
    "refactor",
    "marketing",
    "docs",
    "multimodal",
    "general",
]

TASK_OUTCOMES = ["1-shot", "minor-fix", "rework", "in-progress"]

DEFAULT_QUOTA_CONFIG = {
    "rolling_5h_credit_limit": 22.03,
    "daily_24h_credit_limit": 90.63,
    "weekly_7d_credit_limit": 634.40,
    "warn_threshold_pct": 70.0,
    "critical_threshold_pct": 85.0,
    "pools": {
        "GEMINI": {
            "week_end_utc": "",
            "last_remaining_pct": None,
            "last_reset_utc": "",
            "last_checked_utc": "",
        },
        "CLAUDE/GPT": {
            "week_end_utc": "2026-11-27T19:41:42Z",
            "last_remaining_pct": 49.0,
            "last_reset_utc": "2026-11-27T19:41:42Z",
            "last_checked_utc": "2026-11-21T00:56:17Z",
        },
    },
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


def detect_active_top_model(conv_id: str = "") -> str:
    # 1) Ground truth: read exact 'model' field from the latest PLANNER_RESPONSE in transcript.jsonl
    if conv_id:
        for fname in ("transcript.jsonl", "transcript_full.jsonl"):
            tp = os.path.join(BRAIN_DIR, conv_id, ".system_generated", "logs", fname)
            if os.path.exists(tp):
                try:
                    with open(tp, "r", encoding="utf-8", errors="ignore") as f:
                        for line in reversed(f.readlines()):
                            if '"PLANNER_RESPONSE"' in line and '"model"' in line:
                                obj = json.loads(line)
                                m_id = str(obj.get("model", "")).strip()
                                if m_id:
                                    return m_id
                except Exception:
                    pass
    # 2) Fallback: CLI log outside sandbox
    try:
        logs = sorted(glob.glob(os.path.join(CLI_LOG_DIR, "cli-*.log")), key=os.path.getmtime, reverse=True)
        for lp in logs[:2]:
            with open(lp, "r", encoding="utf-8", errors="ignore") as f:
                for line in reversed(f.readlines()):
                    m = re.search(r'Propagating selected model override to backend: label="([^"]+)"', line)
                    if m:
                        return m.group(1)
    except Exception:
        pass
    return "gemini-4-carbon-medium"


def map_label_to_pool(label: str) -> str:
    low = (label or "").lower()
    if "claude" in low or "opus" in low or "sonnet" in low or "gpt" in low:
        return "CLAUDE/GPT"
    return "GEMINI"


def map_label_to_tier(label: str) -> str:
    low = (label or "").lower()
    if "opus" in low:
        return "Claude Opus"
    if "sonnet" in low:
        return "Claude Sonnet"
    if "gpt" in low:
        return "GPT-OSS"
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


def compute_rolling_window_usage(model_label: str, fallback_conv_id: str = "", qcfg: dict | None = None) -> dict:
    """Scans all conversation transcripts modified in the last 7 days to compute real rolling 5h, 24h, and 7d usage."""
    now_utc = datetime.datetime.now(datetime.timezone.utc)
    cutoff_5h = now_utc - datetime.timedelta(hours=5)
    if qcfg:
        pool_key = map_label_to_pool(model_label)
        rst_dt = parse_iso_ts(qcfg.get("pools", {}).get(pool_key, {}).get("last_reset_utc", ""))
        if rst_dt and 0 < (rst_dt - now_utc).total_seconds() <= 5.5 * 3600:
            cutoff_5h = rst_dt - datetime.timedelta(hours=5)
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

    try:
        brain_entries = os.listdir(BRAIN_DIR)
    except PermissionError:
        brain_entries = []
        last_c = fallback_conv_id or get_latest_conv_id()
        if last_c:
            brain_entries = [last_c]

    for d in brain_entries:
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

                    step_model = str(obj.get("model") or model_label)
                    step_pool = map_label_to_pool(step_model)
                    if step_pool != map_label_to_pool(model_label):
                        continue
                    step_weight = TIER_WEIGHTS.get(map_label_to_tier(step_model), base_weight)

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
                    creds = (toks / 10_000.0) * step_weight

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

    # If sandbox hid older brain directories, include logged 7d history credits for GEMINI so weekly totals stay accurate:
    if len(brain_entries) <= 1 and os.path.exists(QUOTA_STATE_JSON):
        try:
            qdata = json.load(open(QUOTA_STATE_JSON, "r", encoding="utf-8"))
            hist_7d = 0.0
            for row in qdata.get("history", []):
                m_ts = re.search(r"`(\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2})`", row)
                m_cr = re.search(r"\*\*`([\d.]+)\s*cr`\*\*", row)
                if m_ts and m_cr and "Claude" not in row and "CLAUDE" not in row:
                    dt_local = datetime.datetime.strptime(m_ts.group(1), "%Y-%m-%d %H:%M").astimezone()
                    if dt_local.astimezone(datetime.timezone.utc) >= cutoff_7d:
                        hist_7d += float(m_cr.group(1))
            windows["7d"]["credits"] = max(windows["7d"]["credits"], round(hist_7d, 2))
        except Exception:
            pass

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

    tokens_in = int(chars_in / 4)
    tokens_out = int(chars_out / 4)
    tokens_think = int(chars_think / 4)
    est_tokens = tokens_in + tokens_out + tokens_think
    tokens_per_turn = int(est_tokens / max(1, turns)) if turns else 0
    tier = map_label_to_tier(model_label)
    pool = map_label_to_pool(model_label)
    weight = TIER_WEIGHTS.get(tier, 1.0)
    est_credits = round((est_tokens / 10_000.0) * weight, 2)

    return {
        "conv_id": conv_id,
        "model_label": model_label,
        "pool": pool,
        "tier": tier,
        "turns": turns,
        "tool_calls": tool_calls_count,
        "tokens_in": tokens_in,
        "tokens_out": tokens_out,
        "tokens_think": tokens_think,
        "tokens_per_turn": tokens_per_turn,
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
    try:
        dirs = [
            d for d in os.listdir(BRAIN_DIR)
            if os.path.isdir(os.path.join(BRAIN_DIR, d)) and len(d) == 36
        ]
        dirs.sort(key=lambda d: os.path.getmtime(os.path.join(BRAIN_DIR, d)), reverse=True)
        return dirs[0] if dirs else ""
    except PermissionError:
        return ""


def progress_bar(used: float, limit: float, width: int = 12) -> tuple[str, float, str]:
    pct = min(999.0, round((used / max(0.01, limit)) * 100.0, 1))
    filled = min(width, max(0, int(round((min(100.0, pct) / 100.0) * width))))
    bar = "█" * filled + "░" * (width - filled)
    if pct >= 95.0:
        status = "🔴 95%+ RESERVE (Wrapup/Commit Only)"
    elif pct >= 75.0:
        status = "🟠 75%+ POOL-SWAP GATE (Flip Pool or Downshift)"
    elif pct >= 50.0:
        status = "🟡 50%+ HALFWAY (Check Pace / Compact)"
    elif pct >= 25.0:
        status = "🟢 25%+ PACE CHECK (Cruising)"
    else:
        status = "🟢 <25% CRUISE"
    return f"`[{bar}] {pct}%`", pct, status


def guard_rail_zone(pct: float) -> str:
    if pct >= 95.0:
        return "95%+ RESERVE"
    if pct >= 75.0:
        return "75%+ POOL-SWAP"
    if pct >= 50.0:
        return "50%+ HALFWAY"
    if pct >= 25.0:
        return "25%+ PACE"
    return "<25% CRUISE"


def compute_pool_weekly_pace(qcfg: dict, pool_name: str, rolling_7d_credits: float = 0.0) -> dict:
    """
    Computes 7-Day Weekly Start, End, Days Elapsed/Remaining, Used/Day, Baseline/Day (14.3%),
    and Recommended Safe Daily Allocation (Remaining / Days Remaining) for a pool.
    """
    now_utc = datetime.datetime.now(datetime.timezone.utc)
    local_tz = datetime.datetime.now().astimezone().tzinfo
    pools = qcfg.setdefault("pools", {})
    p = pools.setdefault(pool_name, {})

    week_end_dt = parse_iso_ts(p.get("week_end_utc", ""))
    if week_end_dt and week_end_dt <= now_utc:
        while week_end_dt <= now_utc:
            week_end_dt += datetime.timedelta(days=7)
        p["week_end_utc"] = week_end_dt.isoformat().replace("+00:00", "Z")

    if week_end_dt:
        week_start_dt = week_end_dt - datetime.timedelta(days=7)
        anchored = True
    else:
        week_start_dt = now_utc - datetime.timedelta(days=7)
        week_end_dt = now_utc + datetime.timedelta(days=7)
        anchored = False

    elapsed_days = max(0.05, (now_utc - week_start_dt).total_seconds() / 86400.0)
    rem_days = max(0.05, (week_end_dt - now_utc).total_seconds() / 86400.0)

    last_reset_dt = parse_iso_ts(p.get("last_reset_utc", ""))
    last_rem = p.get("last_remaining_pct")

    # If the live server reset is >6h out, last_remaining_pct IS the exact server weekly remaining %!
    if last_rem is not None and last_reset_dt and (last_reset_dt - now_utc).total_seconds() > 6 * 3600:
        rem_pct = float(last_rem)
        used_pct = round(100.0 - rem_pct, 1)
    elif pool_name == "GEMINI":
        w_lim = max(1.0, float(qcfg.get("weekly_7d_credit_limit", 634.4)))
        used_pct = min(100.0, round((rolling_7d_credits / w_lim) * 100.0, 1))
        rem_pct = round(100.0 - used_pct, 1)
    else:
        rem_pct = float(last_rem) if last_rem is not None else 100.0
        used_pct = round(100.0 - rem_pct, 1)

    baseline_daily_pct = round(100.0 / 7.0, 1)  # 14.3% / day
    used_per_day_pct = round(used_pct / max(1.0, elapsed_days), 1)
    safe_daily_pct = round(rem_pct / rem_days, 1) if anchored else baseline_daily_pct

    fmt = "%a %b %d %I:%M %p"
    start_str = week_start_dt.astimezone(local_tz).strftime(fmt) if anchored else "Rolling 7d (awaiting >6h idle check)"
    end_str = week_end_dt.astimezone(local_tz).strftime(fmt) if anchored else "Rolling 7d"

    if safe_daily_pct < 8.0:
        pace_note = "🔴 OVER WEEKLY PACE — Park 1.00x models / swap pool"
    elif safe_daily_pct < 12.5:
        pace_note = "🟡 SLIGHTLY AHEAD — Stick to 0.25x (Carbon/Sonnet)"
    else:
        pace_note = "🟢 ON / UNDER PACE — Healthy daily runway"

    return {
        "pool": pool_name,
        "anchored": anchored,
        "start_str": start_str,
        "end_str": end_str,
        "elapsed_days": round(elapsed_days, 2),
        "rem_days": round(rem_days, 2),
        "used_pct": used_pct,
        "rem_pct": rem_pct,
        "used_per_day_pct": used_per_day_pct,
        "baseline_daily_pct": baseline_daily_pct,
        "safe_daily_pct": safe_daily_pct,
        "pace_note": pace_note,
    }


def render_markdown_dashboard(qcfg: dict, active_model: str, rolling: dict):
    b_5h, pct_5h, st_5h = progress_bar(rolling["5h"]["credits"], qcfg["rolling_5h_credit_limit"])
    b_24h, pct_24h, st_24h = progress_bar(rolling["24h"]["credits"], qcfg["daily_24h_credit_limit"])
    b_7d, pct_7d, st_7d = progress_bar(rolling["7d"]["credits"], qcfg["weekly_7d_credit_limit"])
    gem_wk = compute_pool_weekly_pace(qcfg, "GEMINI", rolling["7d"]["credits"])
    cl_wk = compute_pool_weekly_pace(qcfg, "CLAUDE/GPT", 0.0)
    gem_safe_cr = round((gem_wk["safe_daily_pct"] / 100.0) * qcfg["weekly_7d_credit_limit"], 1)

    if pct_5h >= 95.0:
        routing_advice = (
            "🔴 **GUARD RAIL >=95% (HARD RESERVE)**: Stop heavy work on this pool. "
            "Reserve the final ~5% strictly for OKF checkpointing, `/wrapup`, and `git push` (or switch pools)."
        )
    elif pct_5h >= 75.0:
        routing_advice = (
            "🟠 **GUARD RAIL >=75% (POOL-SWAP GATE)**: Do not start a new heavy sprint on this pool if >45 min left before reset. "
            "Flip pools (`Gemini` ↔ `Claude/GPT`) or downshift to **`Carbon` / `Sonnet`**."
        )
    elif pct_5h >= 50.0:
        routing_advice = (
            "🟡 **GUARD RAIL >=50% (HALFWAY CHECKPOINT)**: Check burn rate vs. time left. "
            "Run `/compact` to curb tokens/turn and route research to **`flash_lite` (`Hydrogen`)** / **`flash` (`Carbon`)**."
        )
    elif pct_5h >= 25.0:
        routing_advice = (
            "🟢 **GUARD RAIL >=25% (PACE CHECK)**: Cruising. Only compact/downshift if you burned 25% in under 30 min."
        )
    else:
        routing_advice = (
            "🟢 **GUARD RAIL <25% (CRUISE)**: Plenty of headroom — use the best model for the task."
        )

    rows_md = "\n".join(qcfg.get("history", [])[-30:])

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

### 1B. 7-Day Weekly Cycle & Recommended Daily Allocation (Per Pool)

| Quota Pool | Week Start (Local) | Week End / Reset (Local) | Days Left | Weekly Used / Rem | Avg Burn / Day | Baseline / Day | **Recommended Safe / Day** | Weekly Pacing Status |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **`GEMINI MODELS`** | `{gem_wk['start_str']}` | `{gem_wk['end_str']}` | `{gem_wk['rem_days']}d` | `{gem_wk['used_pct']}%` used / **`{gem_wk['rem_pct']}%` rem** | `{gem_wk['used_per_day_pct']}%/d` | `14.3%/d` (`90.6 cr/d`) | **`{gem_wk['safe_daily_pct']}%/d` (`{gem_safe_cr} cr/d`)** | {gem_wk['pace_note']} |
| **`CLAUDE & GPT`** | `{cl_wk['start_str']}` | `{cl_wk['end_str']}` | `{cl_wk['rem_days']}d` | `{cl_wk['used_pct']}%` used / **`{cl_wk['rem_pct']}%` rem** | `{cl_wk['used_per_day_pct']}%/d` | `14.3%/d` | **`{cl_wk['safe_daily_pct']}%/d`** | {cl_wk['pace_note']} |

---

## 2. Per-Task & Milestone Credit Log

| Timestamp | Task / Milestone | Primary Model | Tier | Turns | Tool Calls | Est. Tokens | Est. Credit Units | Subagents Invoked |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
{rows_md}
"""
    os.makedirs(os.path.dirname(OUT_LOG_MD), exist_ok=True)
    with open(OUT_LOG_MD, "w", encoding="utf-8") as f:
        f.write(md)


def print_study_summary():
    if not os.path.exists(MODEL_STUDY_JSONL):
        print("No model study records yet. Log tasks with --task and --category.")
        return
    buckets: dict[tuple[str, str], dict] = {}
    with open(MODEL_STUDY_JSONL, "r", encoding="utf-8") as f:
        for line in f:
            if not line.strip():
                continue
            try:
                rec = json.loads(line)
            except Exception:
                continue
            key = (rec.get("category", "general"), rec.get("model_label", "unknown"))
            b = buckets.setdefault(key, {"n": 0, "tokens": 0, "turns": 0, "credits": 0.0, "one_shot": 0})
            b["n"] += 1
            b["tokens"] += int(rec.get("est_tokens", 0))
            b["turns"] += int(rec.get("turns", 0))
            b["credits"] += float(rec.get("est_credits", 0.0))
            if rec.get("outcome") == "1-shot":
                b["one_shot"] += 1
    print("=== Model-vs-Task Study Summary ===")
    print(f"{'Category':<12} | {'Model':<26} | {'Tasks':>5} | {'Avg Tok':>9} | {'Tok/Turn':>8} | {'1-Shot':>6}")
    print("-" * 82)
    for (cat, model), b in sorted(buckets.items()):
        avg_tok = int(b["tokens"] / max(1, b["n"]))
        tpt = int(b["tokens"] / max(1, b["turns"]))
        one_shot_pct = f"{int(round(100 * b['one_shot'] / max(1, b['n'])))}%"
        print(f"{cat:<12} | {model[:26]:<26} | {b['n']:>5} | {avg_tok:>9,} | {tpt:>8,} | {one_shot_pct:>6}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--task", default="", help="Task description to append to history")
    ap.add_argument("--category", default="general", choices=TASK_CATEGORIES, help="Task category for model study")
    ap.add_argument("--outcome", default="1-shot", choices=TASK_OUTCOMES, help="Task outcome quality rating")
    ap.add_argument("--study-summary", action="store_true", help="Print aggregated Model-vs-Task study table")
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
        "--update-pool",
        nargs=3,
        action="append",
        metavar=("POOL", "REM_PCT", "RESET_UTC"),
        help="Record live swarm(action='models') pool snapshot, e.g. --update-pool CLAUDE/GPT 49 2026-11-27T19:41:42Z",
    )
    args = ap.parse_args()

    if args.study_summary:
        print_study_summary()
        return

    qcfg = load_quota_config()
    if args.update_pool:
        now_u = datetime.datetime.now(datetime.timezone.utc)
        pools = qcfg.setdefault("pools", {})
        for pname, rpct, rst in args.update_pool:
            p = pools.setdefault(pname, {})
            p["last_remaining_pct"] = float(str(rpct).replace("%", ""))
            p["last_reset_utc"] = rst
            p["last_checked_utc"] = now_u.isoformat().replace("+00:00", "Z")
            rdt = parse_iso_ts(rst)
            if rdt and (rdt - now_u).total_seconds() > 6 * 3600:
                p["week_end_utc"] = rst
    if args.set_5h_budget is not None:
        qcfg["rolling_5h_credit_limit"] = args.set_5h_budget
    if args.set_daily_budget is not None:
        qcfg["daily_24h_credit_limit"] = args.set_daily_budget
    if args.set_weekly_budget is not None:
        qcfg["weekly_7d_credit_limit"] = args.set_weekly_budget

    conv_id = args.conv_id or get_latest_conv_id()
    active_model = detect_active_top_model(conv_id)
    rolling = compute_rolling_window_usage(active_model, fallback_conv_id=conv_id, qcfg=qcfg)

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
        pct_5h_now = round((rolling["5h"]["credits"] / max(0.01, qcfg["rolling_5h_credit_limit"])) * 100.0, 1)
        zone = guard_rail_zone(pct_5h_now)
        sub_summary = (
            ", ".join(f"{s['role']} ({s['type']}:{s['model']})" for s in stats["subagents"][-5:])
            if stats["subagents"]
            else "None (Direct)"
        )
        row = (
            f"| `{now_str}` | [{args.category}] {args.task} (`{args.outcome}`) | `{stats['model_label']}` | "
            f"**{stats['tier']}** ({stats['pool']}) | `{stats['turns']}` | `{stats['tool_calls']}` | "
            f"`{stats['est_tokens']:,}` ({stats['tokens_per_turn']:,}/t) | "
            f"**`{stats['est_credits']:.2f} cr`** | {sub_summary} |"
        )
        qcfg.setdefault("history", []).append(row)

        study_rec = {
            "timestamp": datetime.datetime.now(datetime.timezone.utc).isoformat(),
            "conv_id": stats["conv_id"],
            "task": args.task,
            "category": args.category,
            "outcome": args.outcome,
            "model_label": stats["model_label"],
            "pool": stats["pool"],
            "tier": stats["tier"],
            "turns": stats["turns"],
            "tool_calls": stats["tool_calls"],
            "tokens_in": stats["tokens_in"],
            "tokens_out": stats["tokens_out"],
            "tokens_think": stats["tokens_think"],
            "est_tokens": stats["est_tokens"],
            "tokens_per_turn": stats["tokens_per_turn"],
            "est_credits": stats["est_credits"],
            "guard_rail_zone": zone,
            "subagents": stats["subagents"],
        }
        os.makedirs(os.path.dirname(MODEL_STUDY_JSONL), exist_ok=True)
        with open(MODEL_STUDY_JSONL, "a", encoding="utf-8") as sf:
            sf.write(json.dumps(study_rec) + "\n")

    save_quota_config(qcfg)
    render_markdown_dashboard(qcfg, active_model, rolling)

    gem_wk = compute_pool_weekly_pace(qcfg, "GEMINI", rolling["7d"]["credits"])
    cl_wk = compute_pool_weekly_pace(qcfg, "CLAUDE/GPT", 0.0)
    print(f"=== Antigravity Quota Monitor ({active_model}) ===")
    print(
        f"  • 5-Hour Burst : {rolling['5h']['credits']:.2f} / {qcfg['rolling_5h_credit_limit']:.0f} cr "
        f"({(rolling['5h']['credits']/qcfg['rolling_5h_credit_limit'])*100:.1f}%)"
    )
    print(
        f"  • GEMINI Weekly: {gem_wk['start_str']} -> {gem_wk['end_str']} | "
        f"{gem_wk['used_pct']}% used ({gem_wk['used_per_day_pct']}%/d) | "
        f"Safe Alloc: {gem_wk['safe_daily_pct']}%/d (Baseline 14.3%/d)"
    )
    print(
        f"  • CLAUDE Weekly: {cl_wk['start_str']} -> {cl_wk['end_str']} ({cl_wk['rem_days']}d left) | "
        f"{cl_wk['used_pct']}% used ({cl_wk['used_per_day_pct']}%/d) | "
        f"Safe Alloc: {cl_wk['safe_daily_pct']}%/d (Baseline 14.3%/d)"
    )


if __name__ == "__main__":
    main()
