# Agent-skills

Place to host all my agent skills for all my different AI platforms.

## Skills

| Skill | Description |
| --- | --- |
| [`deep-intuition`](./skills/deep-intuition/SKILL.md) | Forces deep intent discovery, architectural pushback, and holistic codebase awareness before executing any non-trivial user request. |
| [`garmin-coach`](./skills/garmin-coach/SKILL.md) | Master Garmin Coach system for the 12-week 10-Miler training block (Nov 30, 2026 – Feb 21, 2027): readiness checks, workout logging, Sheet sync, and watch uploads. |
| [`garmin-hub`](./skills/garmin-hub/SKILL.md) | Query Garmin Connect health, sleep, HRV, Body Battery, and activities, and manage structured Garmin Connect workouts via the Personal AI Hub Cloud Run MCP server (includes [`scripts/garmin_hub_cli.py`](./skills/garmin-hub/scripts/garmin_hub_cli.py)). |
| [`human-interaction-ux`](./skills/human-interaction-ux/SKILL.md) | Simulates how real humans perceive, navigate, and interact with web apps, UI components, and interactive artifacts across desktop, mobile, touch, keyboard, and assistive mediums. |
| [`prompt-engineer`](./skills/prompt-engineer/SKILL.md) | Expert prompt engineer specializing in advanced prompting techniques (chain-of-thought, constitutional AI, meta-prompting, RAG/agent prompting, evaluation, and production prompt systems). |
| [`socratic-tutor`](./skills/socratic-tutor/SKILL.md) | Structured Socratic tutoring for learning, quizzing, or drilling a topic to mastery with diagnostic placement, skill map levels, spaced review, and final assessment. |
| [`workout-recap`](./skills/workout-recap/SKILL.md) | Strictly read-only post-workout diagnostic debrief for Garmin activities rendered as an interactive HTML report. |

## Usage Across Platforms

- **Antigravity (App / IDE / CLI):** Copy desired skill folders into `~/.gemini/config/skills/<skill-name>/` (global) or `<repo>/.agents/skills/<skill-name>/` (workspace-scoped, works in both local and remote chats).
- **Other `SKILL.md`-compatible agents:** Copy or symlink the `skills/<skill-name>/` folders into that tool's skills directory.
- **Note on `garmin-hub`:** Requires configuring `PERSONAL_AI_MCP_URL` and `PERSONAL_AI_ACCESS_KEY` locally (via environment variables or `garmin_hub_cli.py configure --key-stdin`). No secrets are stored in this repository.
