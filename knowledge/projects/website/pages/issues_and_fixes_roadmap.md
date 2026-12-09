---
type: Playbook
title: Website Issues, Plain-English Context & Fixes Roadmap
description: Detailed plain-English guide explaining every issue found on beerjudgemobile.com, what is currently live, why it matters, and what each proposed fix addresses.
resource: site/pages/
tags: [roadmap, issues, homepage, app-download, header, footer, faq, contact, cleanup]
status: stable
generated:
  by: antigravity/v1.0
  at: 2026-11-21T17:32:00-08:00
---

# Website Issues, Plain-English Context & Fixes Roadmap

This document explains **every issue found across `https://beerjudgemobile.com` in plain English**: what each page/component is, what visitors currently see on the live site today, why it is a problem, and what our planned fix will change.

Every fix will follow our safe workflow: **dedicated Git branch → local audit → WordPress `[DRAFT PREVIEW]` link for review → live publish only after explicit approval**.

### Locked `/grill-me` Alignment Decisions (`2026-11-21`)
1. **Local QA Dashboard + Hidden WP Drafts**: Use `./test_site.sh` / `test_site.bat` -> local Chrome `testing/results/dashboard.html` (showing Pass/Fail checks + side-by-side Phone `390px`, iPad `768px`, and Desktop `1440px` Before/After screenshots) with zero Docker/MySQL overhead.
2. **Git & Co-Founder Sharing**: Store `testing/` + `LATEST_TEST_REPORT.md` in Git on `fix/website-v1-updates` (so Steve can read pass/fail status on GitHub) while gitignoring heavy PNG screenshots (`testing/results/screenshots/`).
3. **Site-Wide Craft Malt & Hop Unification**: Unify **all** public pages (`Homepage`, `Header/Footer`, `/app-download/`, `FAQ`, `Contact`, `Confirmed`, and `Resources`) onto the Craft Malt & Hop palette (`#F4E9D3` Warm Malt Cream, `#2D1807` Stout Brown, accessible Copper & Hop Sage, `Montserrat` + `Roboto`).
4. **Global Top Navbar (`Header #9`)**: `[Logo -> /]  |  Features (/#features) · Resources · FAQ · Contact  |  [Get the App CTA]` (keep 2025 blog posts out of top nav).
5. **Homepage (`#858`) Structure**: Homebrewer-first positioning + **4 Feature Cards** (*QR Labels & Blind Flights*, *EZ & Pro Guided Wizards*, *Batch Consensus & Off-Flavor Radar*, *2-Way Brewfather + BeerSmith Sync*) + **"The first few are on us! · Simple Brewer Plans"** pricing strip (`2 EZ + 1 Pro + 2 Imports` starter allowance, `$0.99` Beer Credits, `$4.99/mo` or `$39.99/yr` Pro; never claim "zero paywalls") + paired App Store & Google Play buttons + real V1.0.22 app screenshot.
6. **Homepage Video (`#56e0549`)**: Keep existing `youtu.be/V84DNsN3aa0` embedded temporarily until swapped with one of the new `@beer-iq` marketing videos.
7. **`/app-download/` (`#1008`) UX**: Keep the reliable 2-choice card (*"Already have the app? [Open in Beer Judge Mobile]"* + *"New to Beer Judge Mobile? The first few are on us! Cheers. [App Store] [Google Play]"*) styled in Craft Malt & Hop with the Android Play Store fallback JS fixed.
8. **`Contact` (`#59`) & Footer Socials**: Contact form + clickable `mailto:info@beerjudgemobile.com` + active socials (`Facebook`, `Instagram`, `YouTube @beer-iq`); remove `"Address/Phone: Coming Soon"`, unlinked Twitter/LinkedIn icons, and the Anaheim street map.
9. **Stray Page Cleanup**: Move all 4 obsolete/test pages (`#929` `"Bee"`, `#545` `/beta-sign-up-2/`, `#534` `/beta-sign-up/`, and `#15` `/home/`) from `publish` back to `draft` upon approved publish.
10. **Execution Cadence**: Step-by-step (one workstream at a time), pausing after each workstream so Ben can inspect Before/After in Chrome (`dashboard.html`) before moving to the next.

### Live Workstream Tracker (`fix/website-v1-updates` · QA Scorecard: `11/17` Passing ✅)

| Workstream | Target Page(s) / Template(s) | Status | Staged WP Draft / Artifact |
| :--- | :--- | :--- | :--- |
| **Workstream 1** | `/app-download/` QR Router (`#1008`) | 🟡 **Staged Draft (Parked for Ben & Steve)** | WordPress Draft **`#1164`** (`preview-1008.html`) + [qr_deep_links_and_steve_summary.md](../architecture/qr_deep_links_and_steve_summary.md) |
| **Workstream 2** | Live Homepage (`#858`) Refresh | 🟢 **Built, Verified (`11/17` ✅) & Staged — Ready for Review** | WordPress Draft **`#1170`** (`preview-858.html`, `dashboard.html`) |
| **Workstream 3** | Global Header (`#9`) & Footer (`#110`) | ⏳ **Next Up** *(after `#858` review)* | Flips `C06` ✅ (`12/17`) |
| **Workstream 4** | Inner Pages Refresh (`#53`, `#59`, `#889`, `#528`, `#530`, `#532`, `#575`, `#3`, `#729`) | ⏳ **Pending** | Flips `C04`, `C05`, `C07`, `A04` ✅ (`16/17`) |
| **Workstream 5** | Stray Page Cleanup (`#929`, `#545`, `#534`, `#15`) & `--confirm-live` Publish | ⏳ **Pending** | Flips `R04` ✅ (`17/17`) + Tier 3 live smoke |

---

## Workstream 1: `/app-download/` QR Bottle Label & Invite Router (`#1008`) — 🟡 Staged Draft `#1164`

* **URL**: `https://beerjudgemobile.com/app-download/` ([`site/pages/1008-app-download/content.html`](../../site/pages/1008-app-download/content.html))
* **What It Is**:
  Whenever a brewer prints a QR code bottle label or shares a tasting link from the Beer Judge Mobile app, that QR code opens `https://beerjudgemobile.com/app-download/?id=<requestId>&type=EZ|PRO`. The page shows:
  1. **"Already Have the App? → [Open App Now]"** (a JavaScript button that jumps straight into that specific beer evaluation inside the mobile app).
  2. **"New User → [App Store] [Google Play]"** (store download badges).
* **What the Issue Is**:
  1. **Broken Android Fallback When Tapping "Open App Now"**:
     In `content.html` (lines 172–185), when an **Android** user taps **Open App Now** *without* having the app installed yet, Chrome is supposed to automatically redirect them to Google Play. Because line 180 uses regular double quotes (`"..."`) instead of JavaScript backticks (`` `...` ``) and misspells `marketUrl` vs. `marketURL`:
     ```javascript
     var marketURL = getFallbackUrl();
     ...
     "S.browser_fallback_url=${encodeURIComponent(marketUrl)};end";
     ```
     Chrome receives the literal broken text `${encodeURIComponent(marketUrl)}` instead of the Google Play Store URL, so the fallback fails silently.
  2. **Unstyled 1990s Table Layout**:
     The page uses raw `<table>` HTML in plain `Arial` font on a stark white screen, and hovering over the copper button turns it bright Bootstrap blue (`#0056b3`).
* **What the Fix Addresses**:
  Fixes line 180 (`S.browser_fallback_url=${encodeURIComponent(marketURL)};end`) so Android tasters without the app land cleanly on Google Play, and styles the card cleanly in our Warm Malt Cream & Copper brand palette while keeping the `/app-download/` URL and `?id=&type=` parameters 100% untouched.

---

## Workstream 2: Live Homepage (`#858` `Homev2`) — Copy, Store Links & Visual Polish — 🟢 Staged Draft `#1170` (`11/17` QA ✅)

* **URL**: `https://beerjudgemobile.com/` ([`site/pages/0858-elementor-858/`](../../site/pages/0858-elementor-858/))
* **What It Is**:
  Your main public front page (`Homev2`), built in Aug–Sep 2026 using Elementor's AI page builder. Its color scheme (Warm Malt Cream `#F4E9D3`, Roasted Stout `#2D1807`, Copper `#E78455`, Hop Sage `#627B72`) looks great and matches your bottle-cap logo—**however, Elementor's AI wrote placeholder text describing features the app does not have, left out your real V1 features, omitted Android/Google Play, and left unedited placeholder bullets at the bottom.**

### All 6 Specific Issues on the Current Homepage:

| # | Where on Homepage | What Visitors Currently See Live | Why It Is an Issue | What the Fix Will Do |
| :---: | :--- | :--- | :--- | :--- |
| **2A** | **Hero & 3 Feature Cards** (`QR Code Printing`, `Instant AI Feedback`, `Recipe Perfection`) | • *"Get real-time AI-guided sensory feedback, scan QR codes instantly at your local taproom, and log world-class tasting profiles directly to your BJCP dashboard."*<br>• Card 2 (**🤖 Instant AI Feedback**): *"Our smart AI aggregates reviews to provide precise BJCP scoring..."*<br>• Card 3 (**Recipe Perfection**): *"Adjust malts, hops, and yeast profiles on the fly. Real-time ABV, SRM, and IBU calculations..."*<br>• Bottom CTA: *"tracking fermentation, and scanning recipe kits..."* | 1. **Inaccurate product claims**: Beer Judge Mobile is **not** a brewing calculator (it doesn't calculate ABV/SRM/IBU or track fermentation), doesn't scan commercial taprooms or recipe kits, and AI does **not** score beers—**real people/judges** evaluate your beer through guided sensory wizards.<br>2. **Trademark risk**: Uses `"BJCP dashboard"` and `"BJCP scoring"` (third-party certification trademark).<br>3. **Missing real V1 features**: Never mentions **Guided EZ & Pro Sensory Wizards**, **Batch Consensus & Off-Flavor Radar**, **2-Way Brewfather Sync**, or **Zero-Key BeerSmith Import**! | Rewrites the headline/subcopy and the 3 feature cards to accurately showcase your real V1 app:<br>1. **Printable QR Bottle Labels & Share Links**<br>2. **Guided EZ & Pro Sensory Wizards** (structured tasting + voice-to-text, zero trademark misuse)<br>3. **Batch Consensus + Brewfather & BeerSmith Sync** |
| **2B** | **All 3 Download Buttons** (Top Nav, Hero, Final CTA) | Every `"Download"` / `"Download Now"` / `"Download the App"` button links **only** to the Apple App Store (`apps.apple.com/.../id6499091510`). | **Android users have nowhere to click** on the entire homepage to get the app on Google Play (`com.mycompany.beerjudge`). | Provides side-by-side **Download on the App Store** and **Get it on Google Play** buttons/badges in both the Hero and Final CTA. |
| **2C** | **Bottom Link Row** (`#widget_hab8n74z7` under Final CTA) | Displays three horizontal items:<br>1. `✔ List Item`<br>2. `🍎 App Store`<br>3. `▶️ FAQs` *(Google Play triangle icon next to the word "FAQs", linking to `/faqs`)* | 1. `"List Item"` is raw unedited Elementor placeholder text.<br>2. The Google Play icon is mislabeled `"FAQs"`.<br>3. `/faqs` (plural) doesn't match your real FAQ URL (`/faq/`). | Removes `"List Item"`, sets the Google Play icon to `"Google Play"` (linking to Play Store), and adds a clean `"FAQs"` icon linking to `/faq/`. |
| **2D** | **Hero Phone Mockup** (`#widget_4yzbb2406`) | Shows an Aug 2026 prototype screen (`ALL \| BEER \| MEAD \| CIDER` pills and `[Sample] Summer Pe... Fruit Cider`). | Doesn't look like the real shipping V1.0.22 app (`Dashboard`, QR Labels, EZ/Pro Wizards, Batch Consensus). | Replaces with a crisp, real V1.0.22 app screenshot from `~/marketing`. |
| **2E** | **Intro Video** (`#56e0549`) | Embeds older YouTube link `https://youtu.be/V84DNsN3aa0`. | Older video prior to V1.0.22 UI & Brewfather/BeerSmith launch. | Ready to swap to the new `@beer-iq` website intro video whenever you're ready. |
| **2F** | **Page Title & Tablet Spacing** (`meta.json` + Hero `H1`) | WordPress page is titled `Homev2` without `hide_title: "yes"`, and tablet `H1` line-height is `0.9775em`. | Leaks `"Homev2"` into page markup/tabs, and multi-line headlines overlap on iPads (`< 1.0em` line height). | Sets clean title + `hide_title: "yes"` and restores `1.15em` tablet line-height; darkens button text/fill contrast to pass WCAG AA. |

---

## Workstream 3: Global Header (`#9`) & Global Footer (`#110`) — Site-Wide Navigation

* **Templates**: [`site/templates/0009-header-2/`](../../site/templates/0009-header-2/) & [`site/templates/0110-footer-2/`](../../site/templates/0110-footer-2/)
* **What They Are**: The shared top navigation bar and bottom dark footer that wrap pages across the site.
* **What the Issue Is**:
  1. **Inner Pages Are "Dead Ends" With No Top Navbar**:
     Global Header `#9` currently contains 3 empty columns. Because `Homev2` (`#858`) put its white logo/download bar inside the homepage itself rather than in the Global Header, visiting `/faq/`, `/contact/`, `/privacy-policy/`, `/terms-of-service/`, or any `/...-resources/` page shows **no Beer Judge Mobile logo and no top menu bar** to return to the Homepage!
  2. **Incomplete & Dated Footer (`#110`)**:
     - Copyright reads `"Copyright © 2024. All Rights Reserved."`
     - `Quick Links` omits **Privacy Policy** (`/privacy-policy/`), **Terms of Service** (`/terms-of-service/`), and **Contact** (`/contact/`), and uses `/index.php/faq/` instead of `/faq/`.
     - `info@beerjudgemobile.com` is plain text rather than a clickable `mailto:` link.
* **What the Fix Addresses**:
  Places a unified, responsive Branding Header (Logo -> `/`, `FAQ`, `Contact`, and App Store / Google Play CTA) into Global Header `#9` (and removes the duplicate inline bar from `#858` so it doesn't show twice), and updates Footer `#110` with `© 2026`, `Privacy Policy`, `Terms of Service`, `Contact`, and clickable email/social links.

---

## Workstream 4: Outdated Pre-Launch Inner Pages (`FAQ`, `Contact`, `Resources`)

* **What They Are**: Public support and educational pages linked from your website footer and from inside the mobile app's **Resources** screen.
* **Page-by-Page Issues & Fixes**:
  1. **`FAQ` (`/faq/` — `#53`)**:
     * *Currently live*: Says *"more will be added as we approach launch"*, *"When do you launch the app? Targeting Fall of 2024"*, *"How do I Sign up for Beta?"* (links to a 2024 Google Form), embeds a tiny blurry Aug 2024 screenshot for *"Free vs Subscription Features?"*, and loads a CSS link from a raw AWS IP (`https://44.242.75.64:443/...`).
     * *Planned fix*: Refresh FAQs to reflect live V1.0.22 availability on iOS & Android, the free starter allowance (`2 EZ + 1 Pro + 2 Imports`, 100% free judging & History), Beer Credits & Pro subscriptions, 2-Way Brewfather Sync, and Zero-Key BeerSmith Import, styled in our Craft Malt & Hop palette.
  2. **`Contact` (`/contact/` — `#59`)**:
     * *Currently live*: Says *"Our contact information will be updated as we get closer to launch"*, shows two duplicate `"Address: Coming Soon"` cards + `"Phone!: Coming Soon!"`, has 5 social icons (`Facebook-f`, `Twitter`, `Instagram`, `Linkedin-in`, `Youtube`) with **no links attached** (clicking does nothing), and embeds a street map of downtown Anaheim, CA.
     * *Planned fix*: Remove `"Coming Soon"` / pre-launch placeholders and unlinked social icons, keep the clean contact form + `info@beerjudgemobile.com`, and link your real active channels (Facebook Page, Instagram, `@beer-iq` YouTube).
  3. **`Beer Evaluation Resources` (`/beer-evaluation-resources/` — `#889`, 🔒 App-Locked URL)**:
     * *Currently live*: Browser tab title literally says **`"Elementor #889 - Beer Judge Mobile"`**, and its body text is an accidental duplicate of *Homebrew Competition Resources* instead of beer evaluation / sensory tasting resources!
     * *Planned fix*: Keep the locked `/beer-evaluation-resources/` URL untouched, rename the page title to **Beer Evaluation Resources**, and populate genuine sensory evaluation & off-flavor tasting resources.
  4. **`Legal and Affliations` (`/legal-and-affliations/` — `#532`, 🔒 App-Locked URL)**:
     * *Currently live*: Missing AIOSEO meta description and uses plain unstyled text.
     * *Planned fix*: Add clean SEO metadata and align visual typography while preserving the locked `/legal-and-affliations` slug.

---

## Workstream 5: Stray Published Test & Duplicate Pages (`#929`, `#545`, `#534`, `#15`)

* **What They Are**: Old test or pre-launch pages that are still set to `status: "publish"` (publicly live on the internet and visible to search engines):
  * **`#929` (`/beer-evaluation-resources-2/`)**: Titled **`"Bee"`** — an accidental 1-word test page.
  * **`#545` (`/beta-sign-up-2/`)**: Duplicate page containing only `"Loading…"`.
  * **`#534` (`/beta-sign-up/`)**: Pre-launch *"Join the Beer Judge Beta — Limited cohort spots"* signup page (superseded now that the app is publicly live on the App Store & Google Play).
  * **`#15` (`/home/`)**: Old Oct 2024 homepage containing the *"Brewing for Gold"* blog intro (duplicates published blog post `#976` `/brewing-for-gold/`).
* **What the Fix Addresses**:
  Switches stray test/duplicate pages from `publish` back to `draft` (starting with obvious test duplicates `#929` and `#545`, and `#534`/`#15` if you approve) so visitors and Google never land on broken test URLs—while keeping all **8 Mobile-App Locked Routes** 100% live.
