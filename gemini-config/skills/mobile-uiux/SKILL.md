---
name: mobile-uiux
description: >-
  Mobile UI/UX design system principles, touch ergonomics, responsive layout patterns,
  modal/sheet ergonomics, accessibility (WCAG), and interaction design for Flutter and mobile applications.
  Use whenever designing, refactoring, evaluating, or polishing mobile user interfaces, navigation flows, forms, or animations.
---

# Mobile UI/UX Design & Ergonomics Guide

Comprehensive design principles, touch ergonomics, layout patterns, and interaction standards for building intuitive, accessible, and polished mobile applications.

---

## 1. Core Mobile Ergonomics & Thumb Zone

### The Thumb Zone Principle
Most mobile users interact with one hand. Design layouts around physical reachability:
* **Natural Reach Zone (Bottom 40-50% of screen)**: Primary actions, bottom navigation bars, floating buttons, bottom sheets, form submission buttons.
* **Stretch Zone (Middle 30% of screen)**: Content feed, scrollable cards, secondary controls.
* **Hard-to-Reach Zone (Top 20% of screen)**: Static titles, search bar, auxiliary settings, avatar icons.

### Minimum Touch Targets
* **Touch Target Size**: Minimum **48 × 48 dp** for all interactive elements (buttons, icons, checkboxes, toggles).
* **Hit Slop**: If an icon is 24 × 24 dp, wrap it in a `Padding` or `IconButton` to ensure the bounding box satisfies the 48dp minimum.
* **Separation**: Maintain at least **8 dp** spacing between adjacent clickable targets to prevent accidental mis-taps.

### Safe Areas & Insets
* Always wrap screens in `SafeArea(top: true, bottom: true)` or handle system window insets (`MediaQuery.of(context).padding`).
* Prevent keyboard overflow: Wrap input forms in `SingleChildScrollView(physics: BouncingScrollPhysics())` or `ListView` to prevent the yellow-and-black striped pixel overflow when the soft keyboard rises.

---

## 2. Modal Sheets vs. Dialogs

| Pattern | Best Used For | Ergonomic Rules |
| :--- | :--- | :--- |
| **Modal Bottom Sheet** (`showModalBottomSheet`) | Selections, lists, filters, secondary forms, multi-step actions | Opens from bottom (natural thumb reach); must have a drag handle or top Close (`X`), rounded top corners (16-24dp), and background scrim. |
| **Confirmation Dialog** (`showDialog`) | Destructive actions, irreversible changes, critical alerts | Reserved only for high-consequence actions (e.g. Delete Account, Disconnect Service). Limit to title, short explanation, distinct `Cancel` (neutral) and destructive (red) buttons. |
| **Full Screen Modal** | Complex standalone tasks (e.g. Recipe Import Wizard) | Requires explicit top Close (`X`) and bottom `Cancel` to prevent users from feeling trapped. |

### The "Zero Trap" Rule
> [!IMPORTANT]
> Every modal, bottom sheet, and secondary screen MUST provide at least **two obvious exit routes**:
> 1. Top navigation Close icon (`Icons.close`) or back chevron (`Icons.arrow_back`).
> 2. Bottom explicit action button (`Cancel` or `Dismiss`).
> Never rely solely on system back buttons or tapping the outside barrier.

---

## 3. Form Design & Input Ergonomics

1. **Obfuscation & Visibility Toggles**:
   - Password and API key fields must feature an interactive toggle (`Icons.visibility` / `Icons.visibility_off`) positioned as `suffixIcon`.
2. **Predictive Keyboards**:
   - Set appropriate `TextInputType`: `emailAddress`, `number`, `phone`, `url`, or `text`.
   - Set `TextInputAction`: `next` for sequential fields, `done` for the final field.
3. **Inline Validation**:
   - Validate on blur or form submission, not on every initial keystroke (avoids premature error shaming).
   - Display error messages directly underneath the offending input field in distinct, high-contrast red (`#D32F2F`).
4. **Clear Hierarchy**:
   - Distinct visual contrast between Primary CTA (solid fill, high contrast), Secondary Action (outlined or tonal), and Tertiary Action (text only).

---

## 4. Visual Hierarchy & Spacing System (8pt Grid)

Use an 8-point spatial grid for consistent, balanced layouts:
* **Micro Spacing**: 4 dp (badge padding, tight icon-to-label gaps)
* **Standard Spacing**: 8 dp (between elements inside a card)
* **Section Spacing**: 16 dp (screen horizontal margins, card-to-card gaps)
* **Major Spacing**: 24 dp (between distinct thematic groups or headers)
* **Screen Padding**: 16 dp to 20 dp standard horizontal margins on phones.

### Elevation & Card Styling
* **Corner Radius**: Standardize on **12 dp to 16 dp** for cards, **8 dp** for buttons and text inputs.
* **Subtle Borders**: Pair subtle box shadows with a thin border (`1px solid color.withValues(alpha: 0.1)`) to ensure crisp card separation on both dark and light modes.

---

## 5. Feedback, Micro-Interactions & States

Every asynchronous or dynamic view must account for the **4 UI States**:

```mermaid
flowchart LR
    Loading["1. Loading State\n(Shimmer / Spinner)"] --> Success["2. Success State\n(Content Populated)"]
    Loading --> Empty["3. Empty State\n(Friendly Help + CTA)"]
    Loading --> Error["4. Error State\n(Human Explanation + Retry)"]
```

1. **Empty States**:
   - Never show a blank screen.
   - Display a relevant icon, a clear heading (e.g. *"No Batches Found"*), empathetic subtext, and an actionable button (e.g. *"Import from Recipes"*).
2. **Loading States**:
   - Prefer skeleton loaders / shimmer effects over raw centered spinners for main feeds.
   - Disable submit buttons and show an inline mini-spinner during async network requests to prevent double-submitting.
3. **Status Badges**:
   - Combine color with an explicit icon and text label (e.g. `✔ Connected` in green, `✖ Error` in red) to satisfy accessibility standards for color-blind users.
4. **Transient Feedback (SnackBars / Toasts)**:
   - Use floating SnackBars with rounded corners (`margin: EdgeInsets.all(16)`).
   - Limit display duration to 2.5–3.5 seconds.
   - Provide an optional `action` button (e.g. "Undo") for non-destructive actions.

---

## 6. Accessibility & Contrast Checklist (WCAG 2.1 AA)

- [ ] **Contrast Ratio**: Minimum **4.5:1** for regular text, **3:1** for large text (18pt+ or 14pt bold) against its background.
- [ ] **No Color-Only Information**: Never rely solely on color to communicate state; always include an icon or text label.
- [ ] **Dynamic Type**: Use `GoogleFonts` or `Theme.of(context).textTheme` rather than hardcoded pixel sizes to respect user system font scaling.
- [ ] **Semantics & Screen Readers**: Add `tooltip` to all icon-only buttons (`IconButton(tooltip: 'Close', icon: Icon(Icons.close))`).
