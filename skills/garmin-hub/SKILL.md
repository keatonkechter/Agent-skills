---
name: garmin-hub
description: Query Garmin Connect health, sleep, HRV, Body Battery, and activities, and create, schedule, list, or delete structured Garmin Connect workouts through the user's Personal AI Hub Cloud Run MCP server. Use whenever the user asks about Garmin recovery, sleep, HRV, steps, workouts, training plans, or pushing a structured workout to Garmin Connect.
---
# Garmin Hub (Personal AI Hub MCP Skill)

Call the user's hosted **Personal AI Hub MCP server** on Google Cloud Run directly via the bundled zero-dependency Python CLI (`scripts/garmin_hub_cli.py`), or via `garmin-hub` if installed on `PATH`.

## Setup Check (Run First)

The CLI reads credentials from environment variables (`PERSONAL_AI_MCP_URL`, `PERSONAL_AI_ACCESS_KEY`) or from `~/.config/personal-ai-hub/config.json` (mode `0600`).

- **Locating the CLI script:** If `/home/antigravity/personal-ai/skills/garmin-hub/scripts/garmin_hub_cli.py` exists, run it directly. On a fresh VM, fetch `scripts/garmin_hub_cli.py` via `get_skill_resources(name="garmin-hub", filenames=["scripts/garmin_hub_cli.py"])` and save it to `/tmp/garmin_hub_cli.py`.

1. Check connectivity without printing secrets:
   ```bash
   python3 /tmp/garmin_hub_cli.py status
   ```
2. If it reports credentials are not configured yet, ask the user for their Cloud Run MCP URL (`https://personal-ai-mcp-....run.app/mcp`) and `ACCESS_KEY`, then save them safely to `~/.config/personal-ai-hub/config.json` (mode `0600`) via `--key-stdin` (never echo the key or write it into skills/setup scripts):
   ```bash
   printf '%s' "$KEY" | python3 /tmp/garmin_hub_cli.py configure --url "https://<your-cloud-run-url>/mcp" --key-stdin
   ```

## Common Commands

```bash
# Discover all tools currently exposed by Personal AI Hub (including future connectors)
python3 <path/to/this/skill>/scripts/garmin_hub_cli.py tools

# Health check (Garmin Personal API reads + opt-in workout writes)
python3 <path/to/this/skill>/scripts/garmin_hub_cli.py status
python3 <path/to/this/skill>/scripts/garmin_hub_cli.py status --hub

# Morning recovery briefing (sleep, HRV + 7d trend, Body Battery, resting HR, stress, steps, recent activities)
python3 <path/to/this/skill>/scripts/garmin_hub_cli.py briefing
python3 <path/to/this/skill>/scripts/garmin_hub_cli.py briefing --date 2026-11-30 --recent-days 14

# Recent activities
python3 <path/to/this/skill>/scripts/garmin_hub_cli.py activities --limit 15 --type running

# Saved Garmin workouts (requires GARMIN_ALLOW_WRITES=true on Cloud Run)
python3 <path/to/this/skill>/scripts/garmin_hub_cli.py workouts

# Call ANY tool on Personal AI Hub by exact name + JSON args
python3 <path/to/this/skill>/scripts/garmin_hub_cli.py call garmin_get_sleep '{"start_date":"2026-11-20","end_date":"2026-11-30"}'
python3 <path/to/this/skill>/scripts/garmin_hub_cli.py call garmin_get_hrv '{"start_date":"2026-11-16","end_date":"2026-11-30"}'
python3 <path/to/this/skill>/scripts/garmin_hub_cli.py call garmin_get_body_battery '{"start_date":"2026-11-24","end_date":"2026-11-30"}'
python3 <path/to/this/skill>/scripts/garmin_hub_cli.py call garmin_get_activity_detail '{"activity_id":123456789}'
python3 <path/to/this/skill>/scripts/garmin_hub_cli.py call garmin_get_activity_gps '{"activity_id":123456789,"output_format":"points","max_points":4000}'
```

## Available Read-Only Tools (Garmin Personal API)
- `hub_status` — Hub + all connector health
- `garmin_server_status` — Live Garmin Personal API check + write status + key expiry
- `garmin_daily_briefing` — Aggregated readiness/recovery check-in (best first call for "How am I today?")
- `garmin_get_daily_summary`, `garmin_get_sleep`, `garmin_get_hrv`, `garmin_get_body_battery`, `garmin_get_heart_rate`, `garmin_get_stress_and_steps`
- `garmin_list_activities`, `garmin_get_activity_detail`, `garmin_get_activity_gps` (raw GPS points or GPX XML from original `.FIT`/`.GPX`/`.TCX` archive with automatic Garmin Connect GPX/details fallback)
- `garmin_get_fitness_metrics`, `garmin_get_weight_and_goals`, `garmin_get_nutrition`, `garmin_get_profile`

## Available Workout Write Tools (Opt-in `GARMIN_ALLOW_WRITES=true`)
- `garmin_create_workout` — Compile & upload a structured workout (and optionally schedule on `schedule_date`).
- `garmin_schedule_workout` — Schedule an existing `workout_id` on `date` (`YYYY-MM-DD`).
- `garmin_list_workouts` — List saved workouts with IDs and names.
- `garmin_unschedule_workout` — Remove a scheduled workout by `scheduled_workout_id`.
- `garmin_delete_workout` — Permanently delete a workout template by `workout_id`.

### Structured Workout Schema (`garmin_create_workout`)
Pass JSON via `--args-file /tmp/workout.json` for readability:
```json
{
  "name": "6x800m Threshold Intervals",
  "sport": "running",
  "schedule_date": "2026-12-01",
  "dry_run": true,
  "steps": [
    {
      "type": "warmup",
      "end_condition": {"type": "time", "value": 10, "unit": "minutes"},
      "target": {"type": "hr_zone", "zone": 2}
    },
    {
      "type": "repeat",
      "iterations": 6,
      "steps": [
        {
          "type": "active",
          "end_condition": {"type": "distance", "value": 800, "unit": "meters"},
          "target": {"type": "pace", "min": "7:00", "max": "7:20", "unit": "min_per_mile"}
        },
        {
          "type": "recovery",
          "end_condition": {"type": "time", "value": 90, "unit": "seconds"},
          "target": {"type": "none"}
        }
      ]
    },
    {
      "type": "cooldown",
      "end_condition": {"type": "distance", "value": 1, "unit": "miles"},
      "target": {"type": "bpm_range", "min_bpm": 125, "max_bpm": 145}
    }
  ]
}
```
Supported `sport` values: `running`, `cycling`, `swimming`, `strength_training`.
Supported `target` types: `none`, `hr_zone` (`zone: 1..5`), `bpm_range` (`min_bpm`, `max_bpm`), `pace` (`min`, `max`, `unit`: `min_per_mile` | `min_per_km` | `min_per_100m` | `m_per_s`).

## Safety Rules
- **Preview before writing:** For `garmin_create_workout`, run with `"dry_run": true` first (or show the exact workout plan to the user) and confirm before uploading/scheduling unless the user explicitly asked to push it immediately.
- **Always confirm before destructive actions:** Never run `garmin_delete_workout` or `garmin_unschedule_workout` without explicit user confirmation naming the workout/ID.
- **Never print secrets:** Never echo `PERSONAL_AI_ACCESS_KEY` or the contents of `~/.config/personal-ai-hub/config.json`.