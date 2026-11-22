# One-Time WordPress Application Password Setup (`beerjudgemobile.com`)

1. Sign into **`https://beerjudgemobile.com/wp-admin`** with your admin account.
2. *(Only if Application Passwords aren't visible yet)*: Because **Wordfence** is active on `beerjudgemobile.com`, check **Wordfence → All Options → Brute Force Protection** and make sure **"Disable WordPress Application Passwords"** is **unchecked**, then click **Save Changes** in the top right.
3. Go to **Users → Profile** and scroll down to **Application Passwords**.
4. In **New Application Password Name**, type `Antigravity` and click **Add New Application Password**.
5. Copy the 24-character password (`xxxx xxxx xxxx xxxx xxxx xxxx`) and save it locally (`0600` permissions, never committed to Git):

```bash
python3 ~/.gemini/config/plugins/wp-site-manager/skills/wp-site/scripts/wp_site_cli.py save-auth \
  --username "<your-wp-username>" \
  --app-password "<xxxx xxxx xxxx xxxx xxxx xxxx>"
```
