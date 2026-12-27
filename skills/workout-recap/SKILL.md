---
name: workout-recap
description: Strictly read-only post-workout diagnostic debrief for Keaton Kechter's Garmin activities. Pulls live Garmin Connect activity telemetry, HR zones, biomechanics, and readiness context, then renders a 30-second scannable interactive HTML debrief app with Actual/GAP pace toggle, clickable Z1–Z5 HR zone inspector, 3 diagnostic cards, and an interactive next-time focus checklist.
---
# On-Demand `@workout-recap` — Read-Only Diagnostic Debrief

Generate a crisp, 30-second scannable post-workout diagnostic debrief for Keaton Kechter's latest (or specified) Garmin Connect activity.

## Strict Safety Boundary
- **Read-Only:** NEVER mutate the backend Google Sheet (`1p2A0KG4TIAymiUndjDKuDL66Xvg_jkVKzTZtJl-HA7U`) or Garmin Connect workouts/schedule during `/workout-recap` unless Keaton explicitly asks afterward.

## Data Collection Steps
1. Call `lookup_skill("garmin-hub")` and `lookup_skill("generative_ui")`.
2. Ensure `/tmp/garmin_hub_cli.py` is available (fetch via `get_skill_resources(name="garmin-hub", filenames=["scripts/garmin_hub_cli.py"])` if needed).
3. Fetch live Garmin data for the target activity (default: most recent running or strength session):
   - `garmin_list_activities` (to get `hrTimeInZone_1..5`, cadence, power, GCT, stride length, vertical oscillation, GAP speed, temperature, load, training effect)
   - `garmin_get_activity_detail` (splits, stamina, active sets/reps, weather/elevation)
   - `garmin_daily_briefing` (readiness context: HRV, RHR, Body Battery, sleep)
   - `garmin_get_fitness_metrics` (VO2 max & exact Garmin HR zones: Z1 `104–123`, Z2 `124–144`, Z3 `145–163`, Z4 `164–185`, Z5 `186–207`)
4. Optionally read the matching day's planned target from Google Sheet `1p2A0KG4TIAymiUndjDKuDL66Xvg_jkVKzTZtJl-HA7U` (`'Training Plan'!A22:M106`, readonly) to compare actual vs. planned.

## Interactive HTML Deliverable (`workout_recap.html`)
Deliver as a **standalone `.html` artifact** (`UserFacing: true`, `RequestFeedback: false`, no `<agent-embed>`) adhering to strict AGY CSP & theming rules:
- **Allowed external script:** ONLY `https://www.gstatic.com/antigravity/web/dev/tailwindcss.min.js`. **NEVER** include Chart.js CDN, Lucide CDN, or Google Fonts. Build all charts/icons with pure inline SVG + vanilla JS.
- **Semantic theme tokens only:** `var(--background)`, `var(--card)`, `var(--content)`, `var(--border)`, `var(--card-border)`, `var(--foreground)`, `var(--muted-foreground)`, `var(--primary)`, `var(--success)`, `var(--warning)`, `var(--error)`, `var(--chart-1..6)`. Never hardcode `:root` overrides or lock light/dark mode.
- **Units:** US Imperial (`mi`, `ft`, `min/mi`, `°F`).
- **JS Verification:** Always run `node --check` on extracted inline `<script>` before replying.

### Required 4-Section Layout
1. **Hero Verdict Header:**
   - Activity title, date/time, modality badge, and a sharp 1-sentence coaching verdict.
   - Controls: **`30-Sec Glance` / `Deep Dive` toggle** + **`Copy Recap`** button (copies structured markdown summary + selected Feel + checked focus items).
   - **4 KPI Tiles**, including an interactive **`Actual` / `GAP` pace lens toggle** (for runs) or **Active Time / Total Time** toggle (for strength), plus Distance/Volume, Avg/Max HR, and Training Load / Aerobic-Anaerobic TE.
2. **Interactive Clickable Z1–Z5 HR Zone Split:**
   - Color-coded segmented bar (Z1–Z5) with clickable segments + live inspector card displaying exact BPM range, duration, % of session, and coaching interpretation (highlighting gray-zone Z3–Z4 drift on easy runs or crisp Z4 work on threshold days).
3. **3 Color-Coded "Why Pace & HR Went This Way" Diagnostic Cards:**
   - **Card 1 — Terrain & Temp:** Elevation gain/loss (`ft`), grade-adjusted delta, and ambient/watch temperature (`°F`).
   - **Card 2 — Readiness & Gap:** Days since last run, HRV/RHR/Body Battery delta, stamina drop, and Training Load impact.
   - **Card 3 — Cadence & Mechanics (or Strength Structure):** Cadence (`spm`) vs. `168–172 spm` target, GCT (`ms`), Vertical Oscillation/Ratio, Running Power (`W`) — or sets/reps/rest ratio & HR recovery for strength.
4. **"One Focus for Next Time" Action Card:**
   - Single bold, actionable coaching cue for the next session.
   - Interactive **3-item checkable execution checklist** with live completion state.
   - Interactive **Subjective Feel Selector** (`Rough`, `Grind`, `Solid`, `Dialed`, `Flying`) wired into `Copy Recap`.
5. **`Deep Dive` Panel (visible when toggled to `Deep Dive`):**
   - Pure inline SVG visual breakdown of biomechanics / splits / stamina / Training Effect vs. planned target.