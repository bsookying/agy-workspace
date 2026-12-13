---
title: "Second Brain Command Center"
description: "Dark-mode graphical Dataview & Tasks dashboard spanning ~/knowledge and all linked project OKF repositories."
cssclasses:
  - dashboard
tags:
  - dashboard
  - okf
  - command-center
status: active
---

<div class="bjm-hero">
  <h1>Unified OKF Command Center</h1>
  <p>AGY CLI + Free Obsidian ($0) · Live Dataview across ~/knowledge &amp; 4 linked Git repositories</p>
</div>

<div class="bjm-kpi-grid">
  <div class="bjm-kpi kpi-violet">
    <div class="bjm-kpi-label">Total Vault Notes</div>
    <div class="bjm-kpi-val">`$= dv.pages().length`</div>
  </div>
  <div class="bjm-kpi kpi-emerald">
    <div class="bjm-kpi-label">Linked Git Repos</div>
    <div class="bjm-kpi-val">5</div>
  </div>
  <div class="bjm-kpi kpi-amber">
    <div class="bjm-kpi-label">Learn AI with Happy</div>
    <div class="bjm-kpi-val">`$= dv.pages('"learn-ai-with-happy"').length`</div>
  </div>
  <div class="bjm-kpi kpi-sky">
    <div class="bjm-kpi-label">Open Tasks</div>
    <div class="bjm-kpi-val">`$= dv.pages().file.tasks.where(t => !t.completed).length`</div>
  </div>
</div>

## Active Workspaces & Visual Boards

<div class="bjm-card-grid">
  <div class="bjm-card c-amber">
    <div class="bjm-card-title">Learn AI with Happy</div>
    <div class="bjm-card-sub">YouTube series, labs &amp; Obsidian Killer Setup</div>
    <div class="bjm-card-links">
      <a class="internal-link" data-href="projects/learn-ai-with-happy/docs/index.md" href="projects/learn-ai-with-happy/docs/index.md">Repo Docs</a>
      <a class="internal-link" data-href="projects/learn-ai-with-happy/docs/log.md" href="projects/learn-ai-with-happy/docs/log.md">Changelog</a>
      <a class="internal-link" data-href="projects/learn-ai-with-happy/episodes/my-killer-ai-setup/ep01_google_ai_pro_5_tools_script_draft.md" href="projects/learn-ai-with-happy/episodes/my-killer-ai-setup/ep01_google_ai_pro_5_tools_script_draft.md">Ep 1 Script</a>
      <a class="internal-link" data-href="projects/learn-ai-with-happy/episodes/my-killer-ai-setup/agy_ecosystem_exhaustive_capabilities_catalog.md" href="projects/learn-ai-with-happy/episodes/my-killer-ai-setup/agy_ecosystem_exhaustive_capabilities_catalog.md">Capabilities</a>
    </div>
  </div>

  <div class="bjm-card c-coral">
    <div class="bjm-card-title">Beer Judge Mobile App</div>
    <div class="bjm-card-sub">Flutter iOS/Android · Supabase · RevenueCat</div>
    <div class="bjm-card-links">
      <a class="internal-link" data-href="projects/beerjudgemobilev1/index.md" href="projects/beerjudgemobilev1/index.md">Index</a>
      <a class="internal-link" data-href="projects/beerjudgemobilev1/log.md" href="projects/beerjudgemobilev1/log.md">Changelog</a>
      <a class="internal-link" data-href="projects/beerjudgemobilev1/app/monetization.md" href="projects/beerjudgemobilev1/app/monetization.md">Monetization</a>
    </div>
  </div>

  <div class="bjm-card c-sky">
    <div class="bjm-card-title">Marketing &amp; Studio</div>
    <div class="bjm-card-sub">Facebook 4:5 ads, Veo 3 cuts &amp; YouTube @beer-iq</div>
    <div class="bjm-card-links">
      <a class="internal-link" data-href="projects/marketing/index.md" href="projects/marketing/index.md">Index</a>
      <a class="internal-link" data-href="projects/marketing/log.md" href="projects/marketing/log.md">Changelog</a>
    </div>
  </div>

  <div class="bjm-card c-violet">
    <div class="bjm-card-title">Website (beerjudgemobile.com)</div>
    <div class="bjm-card-sub">WordPress + Elementor Pro + Draft-First CI</div>
    <div class="bjm-card-links">
      <a class="internal-link" data-href="projects/website/index.md" href="projects/website/index.md">Index</a>
      <a class="internal-link" data-href="projects/website/log.md" href="projects/website/log.md">Changelog</a>
    </div>
  </div>

  <div class="bjm-card c-emerald">
    <div class="bjm-card-title">QA Automation</div>
    <div class="bjm-card-sub">29 cross-platform Android, iOS &amp; RLS E2E suites</div>
    <div class="bjm-card-links">
      <a class="internal-link" data-href="projects/automation-testing/index.md" href="projects/automation-testing/index.md">Index</a>
      <a class="internal-link" data-href="projects/automation-testing/log.md" href="projects/automation-testing/log.md">Changelog</a>
    </div>
  </div>

  <div class="bjm-card">
    <div class="bjm-card-title">Global AGY Brain</div>
    <div class="bjm-card-sub">Portfolio catalog, playbooks &amp; AI credit usage</div>
    <div class="bjm-card-links">
      <a class="internal-link" data-href="index.md" href="index.md">Portfolio</a>
      <a class="internal-link" data-href="log.md" href="log.md">Global Log</a>
      <a class="internal-link" data-href="model_usage_log.md" href="model_usage_log.md">Quota Log</a>
    </div>
  </div>
</div>

## Recently Updated Across All Repos

```dataview
TABLE
  file.folder AS "Repo / Folder",
  status AS "Status",
  dateformat(file.mtime, "yyyy-MM-dd HH:mm") AS "Last Modified"
FROM ""
WHERE !contains(file.path, "scripts/") AND file.name != "Dashboard"
SORT file.mtime DESC
LIMIT 10
```

## Open Tasks Across Vault

```tasks
not done
limit 12
```
