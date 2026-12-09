---
type: "Architecture Specification"
title: "Scoresheet Architecture & Sensory Models"
description: "Detailed architecture of Pro-Eval (50-point BJCP 5-tab breakdown) and EZ-Eval (1-5 star sensory rating) in Beer Judge Mobile."
resource: "lib/new_u_i/pages/p_r_oeval/feedback_summary_pro/feedback_summary_pro_widget.dart"
tags: [scoresheet, bjcp, pro-eval, ez-eval, sensory, pdf]
status: "stable"
generated:
  by: "antigravity"
  at: "2026-10-11T17:15:00Z"
---

# Scoresheet Architecture & Sensory Models

In Beer Judge Mobile, evaluating beers and examining scoresheets is partitioned into two distinct paradigms: **Pro-Eval (Full BJCP Competition Standard)** and **EZ-Eval (Community Sensory Feedback)**.

```mermaid
flowchart TD
    A["Evaluation History Screen<br/>(history_widget.dart)"] -->|User taps evaluation item| B{"item.evaluationStyle"}
    
    B -->|'PRO'| C["FeedbackSummaryProWidget<br/>(50-pt BJCP Competition Rubric)"]
    B -->|'EZ'| D["FeedbackSummaryEZWidget<br/>(1-5 Star Sensory Feedback)"]

    subgraph Pro Scoresheet
        C --> C1["Total Score out of 50 & BJCP Tier Badge"]
        C --> C2["5 Interactive Category Tabs:<br/>1. Aroma (/12)<br/>2. Appearance (/3)<br/>3. Flavor (/20)<br/>4. Mouthfeel (/5)<br/>5. Overall Impression (/10)"]
        C --> C3["Sensory Off-Flavour Descriptors & Fault Tags"]
        C --> C4["Edge Function PDF Generation & Storage Download"]
    end

    subgraph EZ Scoresheet
        D --> D1["Aggregate 1-5 Star Visual Rating"]
        D --> D2["Tasting Notes & Qualitative Feedback"]
        D --> D3["Quick Off-Flavor Checklist"]
        D --> D4["Streamlined PDF Summary"]
    end
```

---

## 1. Pro Scoresheet Architecture (`FeedbackSummaryProWidget`)

- **Widget Path**: `lib/new_u_i/pages/p_r_oeval/feedback_summary_pro/feedback_summary_pro_widget.dart`
- **Route**: `feedbackSummaryPro/:evaluationId`

### 1.1 The 50-Point BJCP Scoring Rubric
The Pro scoresheet strictly adheres to the official Beer Judge Certification Program (BJCP) scoring rubric:

| Category | Point Weight | Key Sensory Factors |
| :--- | :--- | :--- |
| **Aroma** | `/ 12` | Malt, hops, fermentation characteristics, esters, alcohol, and aromatics |
| **Appearance** | `/ 3` | Color, clarity, head retention, color, and texture |
| **Flavor** | `/ 20` | Malt-hop balance, bitterness, finish, aftertaste, and fermentation flaws |
| **Mouthfeel** | `/ 5` | Body, carbonation, warmth, astringency, and creaminess |
| **Overall Impression** | `/ 10` | Stylistic accuracy, drinkability, and overall execution |
| **TOTAL** | **`/ 50`** | Sum of all 5 categories |

### 1.2 Official BJCP Rank Badges
The total calculated score is matched against official BJCP tiers:
- **45 – 50**: *World-Class*
- **38 – 44**: *Outstanding* (e.g. Steve Sarkisian's 42 & 46 pt scoresheets)
- **30 – 37**: *Very Good*
- **21 – 29**: *Good*
- **14 – 20**: *Fair*
- **0 – 13**: *Problematic*

### 1.3 Faults & Off-Flavors Matrix
Judges tag specific biochemical or procedural defects:
- Diacetyl (buttery/butterscotch)
- Dimethyl Sulfide / DMS (cooked corn/vegetal)
- Acetaldehyde (green apple)
- Oxidation (cardboard, stale paper)
- Astringency, Phenolic, Alcoholic, Sour/Acidic, Metallic

### 1.4 PDF Scoresheet Generation
Tapping the download/share button triggers the Supabase Edge Function to generate the official printable BJCP scoresheet PDF, persisted in Supabase Storage under:
`https://<project-ref>.supabase.co/storage/v1/object/public/PDF/output/evaluation_<id>.pdf`

---

## 2. EZ Scoresheet Architecture (`FeedbackSummaryEZWidget`)

- **Widget Path**: `lib/new_u_i/pages/e_zeval/feedback_summary_e_z/feedback_summary_e_z_widget.dart`
- **Route**: `feedbackSummaryEZ/:evaluationId`

Designed for rapid, casual peer reviews between club members and homebrewers:
- **1–5 Star Rating**: Quick qualitative assessment rendered via solid star icons (`FontAwesomeIcons.solidStar`).
- **Freeform Tasting Comments**: Formatted display of reviewer impressions.
- **Quick Off-Flavor Tags**: Simple checkboxes for noticeable flaws without needing numerical penalties.
- **Multi-Review Aggregation**: When multiple EZ evaluations exist for the same batch (e.g., *Czech Trail Boss*), the app calculates and displays the aggregate star rating.
