---
okf_version: "0.2"
type: Concept
title: Four-Week Facebook Homebrew Group Re-Introduction Rollout
description: Narrative arc, weekly asset inventory, cross-platform choreography, and trademark compliance rules for Beer Judge Mobile's 4-week Facebook Homebrew Group campaign.
tags: [marketing, facebook, campaign, reintroduction, brewfather, beersmith, split-screen, blind-tasting]
status: stable
---

# Four-Week Facebook Homebrew Group Re-Introduction Rollout

## Campaign Narrative Arc

To re-introduce **Beer Judge Mobile** authentically in Facebook Homebrew Groups while spotlighting the newly shipped **Recipe Import** workflow, the rollout paces four distinct hooks across four consecutive weeks:

1. **Week 1 (`campaigns/week-01-meet-beer-judge-mobile/`) — *Beyond "Tastes Good, Man!"***
   * **Problem Hook**: Spending weeks brewing a batch only to hear *"Tastes good, man!"* at club night.
   * **Visual Proof**: Clean `DashboardWidget` → Batch QR Code → `BatchConsensusSummaryCard` (`PANEL CONSENSUS · 42.3 / 50 · Excellent`) → `FeedbackSummaryProWidget` (`43/50`) → `WelcomeAllowanceSheet` (*"Reviewing Others' Beer Is 100% Free Forever · 3 Free Batches on Us"*).
2. **Week 2 (`campaigns/week-02-recipe-import/`) — *Zero Double-Entry Recipe Import***
   * **Problem Hook**: Re-typing OG, IBU, batch numbers, and style codes before club night.
   * **Visual Proof**: 1-tap **Brewfather** 2-way cloud sync + zero-key **BeerSmith (`.bsmx`) / Universal BeerXML (`.xml`)** upload → scannable QR in 10 seconds.
3. **Week 3 (`campaigns/week-03-two-phones-one-pour/`) — *Two Phones, One Pour***
   * **Problem Hook**: Skepticism about whether club members have to pay or jump through hoops to score a beer.
   * **Visual Proof**: Synchronized `1080×1350` (`4:5`) **Dual-Phone Split-Screen Video** (`compose_dual_framed_mp4.swift`). Includes a signature **`cross_platform/`** edition (Left = `iPhone 18 Pro` Brewer displaying QR → live `4.7 ★ · Crowd Favorite` consensus; Right = `Google Pixel 8` Taster completing a 5-star EZ review for free), plus pure `ios/` and `android/` dual editions.
4. **Week 4 (`campaigns/week-04-blind-flights-and-modes/`) — *Blind Flights, EZ Stars & 50-Point Consensus***
   * **Problem Hook**: Club reputation bias and uncertainty over whether an off-flavor is one taster's palate or a real fermentation issue.
   * **Visual Proof**: Toggling `Anonymous Feedback Request` ON + `EZ Evaluation` vs `Pro Evaluation` → Blind QR (`Brewer anonymous` / `Location anonymous`) → `FeedbackSummaryEZWidget` (`1–5 ★`) → `BatchConsensusSummaryCard` flagging `Diacetyl (2)` & `Slight Oxidation (1)`.

## Guardrails Verified

* **Zero third-party certification Strings**: Verified via case-insensitive grep across all scripts, HTML templates, and Markdown copy files.
* **Muted-Feed Readability**: All `4:5` (`1080×1350` H.264) videos carry baked-in headline plates and high-contrast callout pills so silent mobile scrollers grasp the hook within 2 seconds.
* **Zero App-Repo Mutation**: Temporary integration choreography runs with mocked AdMob channels (`setMockMessageHandler`) and `WidgetsApp.debugAllowBannerOverride = false`, cleaning up all temporary Supabase showcase records and deleting its test file via `trap`.
