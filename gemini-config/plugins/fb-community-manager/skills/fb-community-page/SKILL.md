---
name: fb-community-page
description: >-
  Manage the Beer Judge Mobile Facebook Community Page end-to-end: plan the weekly content
  calendar & local post queue, publish or schedule text/4:5 image/MP4 video posts via Meta Graph API,
  triage & reply to community comments in founder voice, pull Page & boosted-post analytics, and
  adapt Page posts into non-promotional discussions for external Facebook Homebrew Groups.
---

# Facebook Community Page Manager (`fb-community-manager`)

End-to-end operating system for running the **Beer Judge Mobile** Facebook Community Page—combining local editorial planning (`post_queue.json`) with live **Meta Graph API (`v21.0`)** publishing, scheduling, comment triage, and insights.

- **MCP Server (`mcp-fb-page`)**: Exposes `fb_auth_status`, `fb_queue_manage`, `fb_publish_post`, `fb_publish_photo`, `fb_publish_video`, `fb_list_posts`, `fb_page_insights`, `fb_unanswered_comments`, and `fb_reply_comment`.
- **Direct CLI Script**: [`scripts/fb_page_cli.py`](./scripts/fb_page_cli.py) (zero pip dependencies; works immediately in any shell).
- **One-Time Token Setup**: [`references/meta_graph_setup.md`](./references/meta_graph_setup.md) (`~/.gemini/config/.fb_page_secrets.json`, `chmod 600`, never committed to Git).

---

## 1. Weekly Community Content Calendar (`70 / 30` Brewer Mix)

Keep the Page feeling like an active homebrewer bench, not a billboard. Store planned items in `/Users/happylife/marketing/campaigns/community-page/post_queue.json` via `fb_queue_manage` or `fb_page_cli.py queue`:

| Cadence | Pillar (`category`) | Goal & Format |
| :--- | :--- | :--- |
| **Mon / Tue** | `poll_question` | **Brewer Debate / Poll**: Short 2–3 line question homebrewers love chiming in on (*"When you re-brew an IPA, what do you tweak first—dry-hop timing, mash temp, or water chemistry?"*). |
| **Wed / Thu** | `troubleshooting_tip` | **Sensory / Process Tip**: Bite-sized off-flavor or fermentation takeaway (*"Why one friend smells butterscotch and two others don't—and why multi-taster consensus saves you chasing ghosts"*). |
| **Fri (Pre-Brew Weekend)** | `feature_drop` | **Product Walkthrough / Boosted `4:5` Card or MP4**: Highlight QR Request Labels, **NEW** Brewfather & BeerSmith Recipe Import, or History Batch Consensus (`concept01` / `concept02` MP4s). |
| **Sat / Sun** | `homebrew_share_prompt` | **Weekend Pour Check-In**: *"What's on tap or going into the fermenter this weekend? Drop a photo of your glass!"* |

### Queue Commands
```bash
# List queued / scheduled / published posts
python3 ~/.gemini/config/plugins/fb-community-manager/skills/fb-community-page/scripts/fb_page_cli.py queue-list

# Add a draft to the queue (always audit copy with marketing-copy guardrails!)
python3 ~/.gemini/config/plugins/fb-community-manager/skills/fb-community-page/scripts/fb_page_cli.py queue-add \
  --category poll_question \
  --scheduled-at "2026-11-23T09:00:00-08:00" \
  --message "Re-brewing Batch #2 this weekend? What's the ONE variable you changed—hop schedule, mash temp, or yeast?"
```

---

## 2. Direct Publishing & Scheduling (`text`, `4:5` PNG/JPG, `.mp4` Video)

> [!IMPORTANT]
> **Mandatory Approval Gate**: Always run without `--confirm-live` (`dry_run`) or show the exact caption, media path, and schedule time to Ben first. Only pass `--confirm-live` / `confirm_live=True` after explicit approval.
> *(Meta Graph API scheduling rule: `scheduled_at` must be between **10 minutes** and **30 days** in the future).*

```bash
# Publish or schedule a 4:5 PNG/JPG card
python3 ~/.gemini/config/plugins/fb-community-manager/skills/fb-community-page/scripts/fb_page_cli.py publish-photo \
  --photo "/Users/happylife/marketing/campaigns/week-02-recipe-import/ios/facebook_cards/fb_01_hero_zero_double_entry.png" \
  --caption "Your post caption..." \
  --scheduled-at "2026-11-21T10:00:00-08:00" \
  --confirm-live

# Publish or schedule a 4:5 MP4 video (e.g., Concept 1 or Concept 2)
python3 ~/.gemini/config/plugins/fb-community-manager/skills/fb-community-page/scripts/fb_page_cli.py publish-video \
  --video "/Users/happylife/marketing/campaigns/grain-to-glass-fb/concept02_recipe_tweak_4x5.mp4" \
  --title "Did Your Recipe Tweak Actually Work?" \
  --description "Tweaked hops, mash, or yeast on Batch #2?..." \
  --confirm-live
```

---

## 3. Comment Triage & Founder-Voice Replies

1. Run `fb_unanswered_comments` (`fb_page_cli.py comments-triage`) to pull recent comments across active posts and surface any comment that has **no reply from the Page yet**.
2. Draft warm, concise **fellow-brewer replies** (`1–3` sentences, zero SaaS/corporate stiffness):
   - **Feature question** (*"Does BeerSmith sync back too?"*): Be 100% transparent (*"BeerSmith imports your `.bsmx` or BeerXML recipe file right in with zero API keys! Auto-posting notes back is currently on Brewfather's cloud API, and your full consensus + reviews stay saved in your History page either way."*).
   - **Skeptical comment** (*"Why not just talk to friends?"*): Validate first (*"Talking over a pint is the best part—the QR label just helps buddies jot quick aroma/flavor ratings before the second pour so you remember what changed on Batch #2."*).
3. Present the drafted replies as a numbered table for Ben's approval, then post approved replies with `fb_reply_comment` (`--confirm-live`).

---

## 4. Page & Boosted-Post Analytics

Run `fb_list_posts` (`posts-list --with-insights`) and `fb_page_insights` (`insights --period week`) to compare:
- **3-Line Fold Hook Stop Rate**: Video views / post clicks vs. unique reach (`page_impressions_unique`).
- **Discussion Multiplier**: Comments + shares per 1,000 impressions (signals which hook angle to double down on next week).

---

## 5. Adapting Page Posts for External Facebook Homebrew Groups

External Homebrew Groups ban sales pitches—use this 3-step transformation (`category: group_adaptation`):
1. **Strip all store links, prices, and `"Download today"` CTAs** from the post body.
2. **Open with a genuine brewer story or question** (*"Question for folks who re-brew house recipes—how do you keep honest notes from friends beyond a polite 'it's good'?"*).
3. **Only mention Beer Judge Mobile naturally if group rules allow Maker/Show-and-Tell posts** (or share the link in the comments *only* when a member asks *"What app is that?"*).
