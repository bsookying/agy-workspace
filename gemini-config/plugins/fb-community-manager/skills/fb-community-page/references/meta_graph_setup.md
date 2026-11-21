# Meta Graph API Setup — Never-Expiring Facebook Page Access Token (~3 Minutes)

Store credentials locally in **`~/.gemini/config/.fb_page_secrets.json`** (gitignored, `0600` permissions—never committed to Git):

```json
{
  "page_id": "YOUR_NUMERIC_FB_PAGE_ID",
  "page_name": "Beer Judge Mobile",
  "page_access_token": "EAAB...",
  "graph_version": "v21.0"
}
```

Or save via the CLI helper:
```bash
python3 ~/.gemini/config/plugins/fb-community-manager/skills/fb-community-page/scripts/fb_page_cli.py auth-save \
  --page-id "<PAGE_ID>" \
  --token "<PAGE_ACCESS_TOKEN>"
```

---

## Step-by-Step: Getting a Permanent Page Access Token

1. **Create Your Meta App (`developers.facebook.com/apps`)**
   - Click **Create App**.
   - On **Use Cases**, select **"Manage everything on your Page"** *(or if shown classic types, pick **Other** → **Business**)*, and name it e.g. `Beer Judge Mobile Page Manager`.
   - *(Note: Because you are the App Admin managing your own Page, Standard Access works immediately—no Meta App Review submission is needed!)*
2. **Generate a Short-Lived User Token in Graph API Explorer**
   - Open [Meta Graph API Explorer](https://developers.facebook.com/tools/explorer/).
   - Select your new Meta App in the **Meta App** dropdown (top right).
   - Under **User or Page**, select **Get User Access Token** and add these **7 Page & Business Permissions**:
     - `business_management` *(required when your Page lives inside a Meta Business Portfolio)*
     - `pages_show_list` *(discover your Page ID & Page token)*
     - `pages_read_engagement` *(read Page posts, metrics, reactions)*
     - `pages_read_user_content` *(read visitor comments on your posts for comment triage)*
     - `pages_manage_posts` *(publish & schedule text, `4:5` photos, and `.mp4` videos)*
     - `pages_manage_engagement` *(reply to & like Page comments)*
     - `read_insights` *(pull Page & post reach/engagement analytics)*
   - Click **Generate Access Token** and in the Facebook popup select the **Beer Judge Mobile** Page.
3. **Exchange for a Never-Expiring Page Access Token**
   - Option A (Fastest UI path):
     1. Paste the short-lived User Token into [Access Token Debugger](https://developers.facebook.com/tools/debug/accesstoken/) → click **Extend Access Token** at the bottom (creates a 60-day User Token).
     2. Back in **Graph API Explorer**, paste that 60-day User Token into the Access Token box and run `GET /me/accounts?fields=id,name,access_token`.
     3. The `access_token` returned inside your Page's entry has **`Expires: Never`**!
   - Option B (Built-in CLI exchange):
     ```bash
     python3 ~/.gemini/config/plugins/fb-community-manager/skills/fb-community-page/scripts/fb_page_cli.py exchange-token \
       --app-id "<APP_ID>" \
       --app-secret "<APP_SECRET>" \
       --short-user-token "<SHORT_USER_TOKEN>"
     ```
     This exchanges the short user token → 60-day user token → fetches `/me/accounts` → saves the **never-expiring Page Access Token** and `page_id` straight to `~/.gemini/config/.fb_page_secrets.json` (`chmod 600`).

4. **Verify Connection**
   ```bash
   python3 ~/.gemini/config/plugins/fb-community-manager/skills/fb-community-page/scripts/fb_page_cli.py auth-check
   ```
