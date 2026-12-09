---
type: Concept
title: Git <-> WordPress Sync, Drift Guard & Draft Workflow
description: Specification for version-controlling beerjudgemobile.com (WordPress + Elementor Pro + AIOSEO) in Git with drift detection, safe Draft previews, and instant rollbacks.
resource: scripts/wp_sync.py
tags: [wordpress, elementor, git, sync, staging, rollback]
status: stable
---

# Git ↔ WordPress Sync, Drift Guard & Draft Workflow

## 1. Live Platform Stack (`https://beerjudgemobile.com`)

- **Hosting / Edge**: Apache behind AWS ELB / Managed WordPress WAF (`www.beerjudgemobile.com` `301`-redirects to canonical `https://beerjudgemobile.com`; requests to `/wp-json/` must target non-`www` with a standard browser `User-Agent` to avoid `Wafrule: 5` blocks).
- **CMS & Builder**: WordPress `7.1.5` · Theme: `Hello Elementor` · Builder: `Elementor 4.2.3` + `Elementor Pro` (`Default Kit #7`).
- **SEO & Security**: All in One SEO (`AIOSEO 5.0.1.1`) + Wordfence Security (Application Passwords enabled for scoped `Antigravity` key stored locally at `~/.gemini/config/.wp_site_secrets.json`, `0600`).
- **Native Remote MCP Endpoints**: `/wp-json/elementor/mcp`, `/wp-json/mcp/mcp-adapter-default-server`, and `/wp-json/mcp/angie`.

---

## 2. Per-Page Bundle Representation (`site/pages/<id>-<slug>/`)

Each WordPress Page, Post, and Elementor Template is unpacked into four diff-friendly files:

1. **`meta.json`**: Canonical ID, slug, status, template, `modified_gmt`, SHA-256 content/Elementor hashes for drift detection, `_elementor_page_settings`, AIOSEO metadata, and `app_critical_route` lock metadata.
2. **`elementor.json`**: Formatted (`indent=2`) `_elementor_data` widget tree so every headline, copy edit, link, color, or container adjustment produces a clean line-by-line Git diff.
3. **`copy.md`**: Human-readable Markdown summary of SEO tags, `H1`–`H4` headings, Elementor widgets, and links for quick PR review.
4. **`content.html`**: Raw WordPress HTML/block content (used by non-Elementor pages such as `1008-app-download` and `0532-legal-and-affliations`).

### Hybrid Media Strategy (`Option C`)
- All site images (`png`, `jpg`, `webp`, `gif`, `svg` — `103` files, `~20 MB`) are mirrored under `site/media/uploads/` with `site/media/media_manifest.json` for full disaster-recovery backup.
- Heavy `.mp4`/`.mov` videos are excluded from Git (`.gitignore`) and hosted via YouTube (`@beer-iq`) or mirrored in Google Drive (`My Drive/BJM Marketing/2026 Studio & Campaigns/`).

---

## 3. Five-Step Change Lifecycle

```mermaid
flowchart LR
  A["1. Pull Latest\n./wp_sync.sh pull"] --> B["2. Branch & Edit\nfeat/... (never main)"]
  B --> C["3. Audit & Push Branch\n./wp_sync.sh audit + git push"]
  C --> D["4. Stage WP Draft\n./wp_sync.sh stage-draft --id 858"]
  D -->|"User Previews & Approves"| E["5. Merge PR + Publish Live\n./wp_sync.sh publish --id 858 --confirm-live"]
```

### Built-In Guardrails
- **Remote Drift Lock**: Before `stage-draft` or `publish`, `wp_sync.py` checks live WordPress `modified_gmt` + content/Elementor SHA-256 hashes. If someone edited the page in Elementor in the browser, execution stops so browser changes can be pulled into a branch first.
- **Draft-First Preview**: `stage-draft` writes exclusively to a paired `status="draft"` page on WordPress (tracked locally in `.wp_cache/staged_drafts.json`), returning a live browser Preview URL without touching the published page.
- **Pre-Publish Rollback Snapshot**: `publish --confirm-live` automatically saves the previous live state to `backups/backup_<type>_<id>_<timestamp>.json` before updating WordPress, enabling instant 1-command restoration via `./wp_sync.sh rollback --backup <file> --confirm-live`.
