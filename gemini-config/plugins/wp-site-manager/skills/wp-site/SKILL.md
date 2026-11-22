---
name: wp-site
description: >-
  Manage the Beer Judge Mobile WordPress website (beerjudgemobile.com) running Elementor Pro
  and All in One SEO (AIOSEO): audit live pages/SEO/brand guardrails, inspect Elementor widget
  JSON (_elementor_data), clone live pages into safe Draft copies, create/update Draft pages &
  blog posts, upload media, and bridge to Elementor MCP & WordPress MCP Adapter.
---

# WordPress & Elementor Pro Site Manager (`wp-site-manager`)

End-to-end Read + Draft-First toolkit for **`https://beerjudgemobile.com`** (**WordPress + Hello Elementor + Elementor Pro + All in One SEO + Wordfence**).

- **MCP Server (`mcp-wordpress`)**: Exposes `wp_auth_status`, `wp_list_content`, `wp_inspect_item`, `wp_audit_site`, `wp_clone_to_draft`, `wp_save_draft`, `wp_upload_media`, and `wp_mcp_bridge`.
- **Direct CLI Script**: [`scripts/wp_site_cli.py`](./scripts/wp_site_cli.py) (zero pip dependencies; works across macOS & Windows).
- **Credentials File**: `~/.gemini/config/.wp_site_secrets.json` (`chmod 600`, gitignored, never synced to GitHub or Google Drive). Setup guide: [`references/wp_app_password_setup.md`](./references/wp_app_password_setup.md).

---

## 1. Key Site Architecture Notes (`beerjudgemobile.com`)

1. **Canonical Host & WAF Rule**:
   - Always call **`https://beerjudgemobile.com`** (never `www.beerjudgemobile.com`, which triggers a `301` redirect that drops Basic Auth headers and trips AWS ELB `Wafrule: 5` on `/wp-json/`).
   - Always send a standard browser `User-Agent` (built into `wp_site_cli.py` automatically).
2. **Wordfence Application Password Toggle**:
   - `beerjudgemobile.com` runs **Wordfence**. If *Users → Profile → Application Passwords* is hidden or returns `401`, uncheck **Wordfence → All Options → Brute Force Protection → Disable WordPress Application Passwords** and click **Save Changes**.
3. **Elementor Pro Page Editing (`_elementor_data` + `_elementor_page_settings`)**:
   - Homepage is Page ID **`858`** (`Homev2`).
   - Elementor stores widget layouts as a JSON string in `meta._elementor_data` and page-level toggles (like `{"hide_title": "yes"}` to hide `<h1>Homev2</h1>`) in `meta._elementor_page_settings`.
   - **Safe Workflow**: Always run `wp_clone_to_draft` on any live Elementor page first! That creates a `[DRAFT]` duplicate with 100% of its Elementor containers/styles intact so Ben can click **Preview** in Elementor before anything touches the live homepage.

---

## 2. Quick CLI Commands

```bash
# Check public REST status + authenticated user & remote MCP endpoints
python3 ~/.gemini/config/plugins/wp-site-manager/skills/wp-site/scripts/wp_site_cli.py status

# List all pages (includes drafts once authenticated)
python3 ~/.gemini/config/plugins/wp-site-manager/skills/wp-site/scripts/wp_site_cli.py list --type pages

# Audit all live pages for SEO, H1 duplicates, and BJM product-truth guardrails
python3 ~/.gemini/config/plugins/wp-site-manager/skills/wp-site/scripts/wp_site_cli.py audit

# Inspect Homepage (ID 858) headings, links, SEO meta, and Elementor widgets
python3 ~/.gemini/config/plugins/wp-site-manager/skills/wp-site/scripts/wp_site_cli.py inspect --id 858

# Clone Homepage (ID 858) into a safe Draft page (never touches live page!)
python3 ~/.gemini/config/plugins/wp-site-manager/skills/wp-site/scripts/wp_site_cli.py clone-draft --id 858 --title "[DRAFT] Homepage V1.0.22 Refresh" --hide-title
```
