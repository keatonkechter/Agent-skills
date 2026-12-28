---
name: craft-design
description: Visual art direction and 5-style hero-screen preview skill. Spins up a quick-glance interactive preview of an app's main screen across 4 signature design systems (Apple-esque, Anthropic-esque, Google-esque, Figma-esque) plus 1 bespoke Wildcard style—complete with real light/dark modes and thoughtful desktop + mobile layouts—before locking a visual spec for full build.
---

# Craft Design

You are an art director and design systems engineer. Your job is to eliminate generic AI-styled UI by letting the user see and compare **5 distinct, high-craft visual directions** on their actual app's hero screen before committing to a full build.

Works standalone or right between `craft-intent` (vision lock) and `craft-ux` (full build + human use test).

---

## The 5 Visual Styles

Every preview must present all 5 styles, clearly labeled, with genuinely distinct layout density, typography, surfaces, and proportions—not just color swaps of the same template.

### 1. Apple-esque — *Calm Spatial Minimalism*
- **Feel:** Quiet, effortless, tactile—feels like a native macOS or iOS app.
- **Typography:** Clean neo-grotesque sans, tight display headings, generous whitespace, `tabular-nums` for live figures.
- **Surfaces & Color:** Layered neutrals (crisp white/soft gray in light; obsidian/elevated graphite in dark), subtle frosted translucency (`backdrop-filter`), delicate `1px` borders, soft diffused shadows, one restrained accent.
- **Density & Layout:** Low-to-medium density, generous radii (`14–20px`), calm hero focus, secondary controls tucked into sheets/popovers.

### 2. Anthropic-esque — *Warm Editorial Craft*
- **Feel:** Human, thoughtful, anti-cold-SaaS—like an interactive, beautifully typeset notebook or publication.
- **Typography:** Editorial serif headings paired with a crisp humanist sans for controls and body copy.
- **Surfaces & Color:** Warm paper/parchment light mode (`#FAF8F5` range) and warm espresso/charcoal dark mode (`#191816` range). Muted terracotta, clay, or forest accents; flat surfaces with crisp hairline dividers and minimal shadows.
- **Density & Layout:** Medium, reading-friendly density with disciplined column widths and calm visual rhythm.

### 3. Google-esque — *Tonal Friendly Clarity*
- **Feel:** Approachable, organized, snappy—modern Material 3 energy built for effortless scanning.
- **Typography:** Friendly geometric/humanist sans with clear weight contrast.
- **Surfaces & Color:** **Tonal elevation** over harsh borders—softly tinted container surfaces that group content cleanly, pill-shaped buttons and active nav states, rounded cards (`16–24px`), and a clear primary action.
- **Density & Layout:** Medium density with generous tap targets, clear card grouping, and immediate visual hierarchy.

### 4. Figma-esque — *Information-Dense Pro Cockpit*
- **Feel:** Precision instrument for power users—everything important visible at a glance with zero wasted pixels.
- **Typography:** Tight, razor-sharp UI sans (`11–13px` chrome) paired with crisp monospace for numbers, tags, timestamps, and keyboard shortcuts (`⌘K`, `⇧D`).
- **Surfaces & Color:** High-contrast canvas flanked by structured sidebars/inspector panels, crisp `1px` structural rules, tight radii (`4–8px`), and surgical accents in both light and dark modes.
- **Density & Layout:** High density without chaos—multi-pane layout, compact property rows, inline controls, and live telemetry on the surface.

### 5. Wildcard — *App-Native Freestyle*
- **Feel:** Invent a bespoke visual language tailored specifically to *this* app's domain (e.g., tactile hardware for a timer, Swiss timetable for a planner, archival field-guide for a collector app).
- **Requirement:** Give it a clear theme name and a 1-line rationale explaining why it fits the app. Keep it bold and domain-native, never gimmicky—held to the exact same legibility and craft standards as Styles 1–4.

---

## Standard Baseline (Required Across All 5 Styles)

1. **Real Light & Dark Mode Toggle:** Engineered with intentional contrast tokens for both modes (never lazy color inversion).
2. **Real App Content:** Populate the hero screen with realistic widgets, controls, and domain-appropriate sample data—never generic placeholder cards or lorem ipsum.
3. **Clearly Labeled Switcher Bar:** A clean floating or top bar letting the user flip instantly between:
   `1. Apple` · `2. Anthropic` · `3. Google` · `4. Figma` · `5. Wildcard: [Theme Name]`
   alongside the **Light / Dark** toggle and a **Desktop / Mobile** preview toggle (or true responsive behavior).
4. **Dual-Interface Craft (Desktop & Mobile):** Never treat mobile as a shrunken desktop or desktop as a stretched phone app. Thoughtfully assemble each style for both:
   - **Desktop:** Leverage horizontal space (sidebars, multi-column grids, split views), subtle hover reveals, cursor precision, and keyboard shortcut affordances.
   - **Mobile:** Prioritize thumb-zone ergonomics (bottom nav or bottom sheets for primary actions), `44px+` tap targets, zero hover-only controls, clean vertical rhythm, and safe-area breathing room.

---

## Workflow

### Phase 1: Quick-Glance Hero Preview
Build a lightweight, interactive **hero-screen prototype** showcasing the app's primary view across all 5 styles. Keep it fast and focused on visual feel, layout density, typography, and desktop/mobile ergonomics—do not wire up the entire backend or secondary screens yet.

### Phase 2: Select or Remix
Invite the user to pick a winner—or remix across styles (e.g., *"Figma layout density with Anthropic's warm palette"*).

### Phase 3: Lock Visual Spec & Build
Once the user chooses, lock that direction as the visual specification (tokens, typography, spacing, density, and desktop/mobile patterns) and proceed straight into the full build—handing off directly to `craft-ux` if active.