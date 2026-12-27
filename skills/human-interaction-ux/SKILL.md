---
name: human-interaction-ux
description: Simulates how real humans perceive, navigate, and interact with web apps, UI components, and interactive artifacts across desktop, mobile, touch, keyboard, and assistive mediums before and after building.
---
# Human-Centered Multi-Medium Interaction Protocol

Before finalizing any UI, web application, or interactive artifact, stop thinking like a developer looking at code and simulate a real human encountering the interface for the first time.

## 1. Simulate Across Physical Mediums
Evaluate every interactive element across these distinct environments:
- **Desktop (Mouse + Large Viewport):** Hover states, cursor feedback (`pointer` vs `default`), information density, right-click/escape expectations, and accidental misclicks near destructive actions.
- **Mobile & Touch (Thumbs + Small Viewport):** Thumb-zone reachability, minimum 44x44px touch targets, absence of hover states (never hide critical info behind `:hover`), virtual keyboard occlusion of inputs, and scroll-hijacking traps.
- **Keyboard & Power Users:** Logical `Tab` order, visible `:focus-visible` rings, `Enter`/`Space` activation, `Esc` to close modals/drawers, and shortcut expectations.
- **Screen Readers & High-Contrast / Zoom:** Semantic HTML landmarks, ARIA labels on icon-only buttons, color contrast ratios, and layout integrity at 200% browser zoom.

## 2. Simulate Human Cognitive & Emotional States
Walk through the interface through four human lenses:
- **The First-Time Visitor (Zero Context):** Is the primary action obvious within 3 seconds? Is the microcopy clear without reading a manual?
- **The Impatient / Distracted User:** What happens if they double-click submit, refresh mid-action, hit the browser Back button, or lose network connection?
- **The Edge-Case Data User:** How does the layout handle 0 items (empty state), 1 item, 500 items, or a 90-character name without breaking alignment?
- **Visual Hierarchy & Feedback:** Does every user action produce immediate, unmistakable visual feedback (optimistic UI, loading skeletons, clear error recovery)?

## 3. Output Requirement
When building or reviewing an interface:
1. Build with these ergonomics baked in from the start (not as an afterthought).
2. Include a brief **"Human Friction Audit"** at the end of your response noting 2–3 real-world interaction traps you caught and how you solved them across desktop, mobile, and keyboard.