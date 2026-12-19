---
name: founder-brief
description: Refresh the Beer Judge Mobile Founders Dashboard and generate a concise 1-page executive brief across Website, App Usage, RevenueCat, Meta Ads, and Social. Activate whenever the user asks for a founder brief, recurring report, live dashboard summary, or weekly pulse report.
---

# Beer Judge Mobile — Founder Brief Skill

## When to Use
Use this skill whenever the user asks for:
- a **1-page founder brief** or **recurring report**
- a **live status check** across Website, Facebook, Instagram, Meta Ads, Supabase, and RevenueCat

## Workflow
1. Run the brief generator (which refreshes `BJM_Founder_Pulse_Dashboard.html`, syncs Google Drive, and writes `reports/latest_founder_brief.md`):
   ```bash
   /Users/happylife/marketing/.venv/bin/python3 /Users/happylife/marketing/scripts/founder_brief.py
   ```
   *(Requires `BypassSandbox: true` after sandboxed try since it calls live APIs and reads `~/.gemini/config/` secrets.)*
2. Present the generated 1-page brief concisely, highlight any anomalies (e.g., `$0` ad spend, `0` paying/trials, or errors in `logs/scheduled_post_runner.log`), and link to [BJM_Founder_Pulse_Dashboard.html](file:///Users/happylife/marketing/BJM_Founder_Pulse_Dashboard.html) and [latest_founder_brief.md](file:///Users/happylife/marketing/reports/latest_founder_brief.md).
3. If the user wants this brief automatically at a set cadence (e.g., every Monday morning), recommend `/schedule`.
