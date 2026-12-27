#!/usr/bin/env python3
"""Zero-dependency CLI client for calling the user's Personal AI Hub Garmin MCP over HTTPS."""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

DEFAULT_CONFIG_PATH = Path("~/.config/personal-ai-hub/config.json").expanduser()
DEFAULT_TIMEOUT_SECONDS = 45.0


def load_config(config_path: Path = DEFAULT_CONFIG_PATH) -> tuple[str, str]:
    """Load (mcp_url, access_key) from env vars first, then 0600 local config file."""
    url = os.environ.get("PERSONAL_AI_MCP_URL", "").strip()
    key = os.environ.get("PERSONAL_AI_ACCESS_KEY", "").strip()
    if url and key:
        return _normalize_mcp_url(url), key

    if config_path.is_file():
        try:
            data = json.loads(config_path.read_text(encoding="utf-8"))
            url = url or str(data.get("mcp_url", "")).strip()
            key = key or str(data.get("access_key", "")).strip()
        except Exception as exc:
            raise RuntimeError(f"Failed to read {config_path}: {exc}") from exc

    if not url or not key:
        raise RuntimeError(
            "Personal AI Hub credentials are not configured yet.\n"
            "Set PERSONAL_AI_MCP_URL and PERSONAL_AI_ACCESS_KEY, or save them to "
            f"{config_path} (mode 0600) via:\n"
            "  python3 garmin_hub_cli.py configure --url https://<your-cloud-run-url>/mcp --key-stdin"
        )
    return _normalize_mcp_url(url), key


def _normalize_mcp_url(url: str) -> str:
    clean = url.strip().rstrip("/")
    if not clean.endswith("/mcp"):
        clean = f"{clean}/mcp"
    return clean


def save_config(mcp_url: str, access_key: str, config_path: Path = DEFAULT_CONFIG_PATH) -> Path:
    """Persist mcp_url and access_key to a 0600 JSON file inside a 0700 directory."""
    clean_url = _normalize_mcp_url(mcp_url)
    clean_key = access_key.strip()
    if not clean_url.startswith("https://") and not clean_url.startswith("http://127.0.0.1") and not clean_url.startswith("http://localhost"):
        raise ValueError("MCP URL must start with https:// (or http://localhost for local testing).")
    if not clean_key:
        raise ValueError("Access key cannot be empty.")

    config_path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    if os.name == "posix":
        os.chmod(config_path.parent, 0o700)
    fd = os.open(config_path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as fh:
        json.dump({"mcp_url": clean_url, "access_key": clean_key}, fh, indent=2)
        fh.write("\n")
    if os.name == "posix":
        os.chmod(config_path, 0o600)
    return config_path


def mcp_request(
    method: str,
    params: dict[str, Any] | None = None,
    *,
    mcp_url: str,
    access_key: str,
    timeout: float = DEFAULT_TIMEOUT_SECONDS,
) -> dict[str, Any]:
    """Send a JSON-RPC 2.0 request to the Streamable HTTP MCP endpoint."""
    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": method,
        "params": params or {},
    }
    body = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        mcp_url,
        data=body,
        method="POST",
        headers={
            "Authorization": f"Bearer {access_key}",
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read().decode("utf-8")
    except urllib.error.HTTPError as exc:
        err_body = exc.read().decode("utf-8", errors="replace").replace(access_key, "[REDACTED]")
        raise RuntimeError(f"HTTP {exc.code} from {mcp_url}: {err_body[:500]}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Network error calling {mcp_url}: {exc.reason}") from exc

    parsed = json.loads(raw)
    if "error" in parsed:
        raise RuntimeError(f"MCP JSON-RPC error: {json.dumps(parsed['error'])}")
    return parsed.get("result", {})


def call_tool(
    tool_name: str,
    arguments: dict[str, Any] | None = None,
    *,
    config_path: Path = DEFAULT_CONFIG_PATH,
) -> Any:
    """Invoke a named MCP tool and unpack its JSON text payload when available."""
    mcp_url, access_key = load_config(config_path)
    result = mcp_request(
        "tools/call",
        {"name": tool_name, "arguments": arguments or {}},
        mcp_url=mcp_url,
        access_key=access_key,
    )
    content = result.get("content")
    if isinstance(content, list) and content:
        first = content[0]
        if isinstance(first, dict) and first.get("type") == "text":
            text = first.get("text", "")
            try:
                return json.loads(text)
            except ValueError:
                return {"text": text}
    return result


def list_tools(*, config_path: Path = DEFAULT_CONFIG_PATH) -> list[dict[str, Any]]:
    mcp_url, access_key = load_config(config_path)
    result = mcp_request("tools/list", {}, mcp_url=mcp_url, access_key=access_key)
    return list(result.get("tools", []))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="garmin-hub",
        description="CLI client for Personal AI Hub Garmin MCP (Cloud Run Streamable HTTP).",
    )
    parser.add_argument(
        "--config",
        default=str(DEFAULT_CONFIG_PATH),
        help=f"Path to config JSON (default: {DEFAULT_CONFIG_PATH})",
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_cfg = sub.add_parser("configure", help="Save Cloud Run MCP URL and ACCESS_KEY (0600).")
    p_cfg.add_argument("--url", required=True, help="Cloud Run MCP URL (https://.../mcp)")
    p_cfg.add_argument(
        "--key-stdin",
        action="store_true",
        help="Read ACCESS_KEY from stdin (avoids exposing key in shell history/process args).",
    )

    sub.add_parser("tools", help="List all available tools exposed by Personal AI Hub.")

    p_status = sub.add_parser("status", help="Check Garmin read/write and Personal AI Hub health.")
    p_status.add_argument("--hub", action="store_true", help="Call hub_status instead of garmin_server_status.")

    p_brief = sub.add_parser("briefing", help="Get Garmin daily readiness/recovery briefing.")
    p_brief.add_argument("--date", default=None, help="Target date YYYY-MM-DD (defaults to today).")
    p_brief.add_argument("--recent-days", type=int, default=7, help="Days of HRV/activity context (1-28).")

    p_act = sub.add_parser("activities", help="List recent Garmin activities.")
    p_act.add_argument("--limit", type=int, default=15)
    p_act.add_argument("--start-date", default=None)
    p_act.add_argument("--end-date", default=None)
    p_act.add_argument("--type", dest="activity_type", default=None)

    p_wk = sub.add_parser("workouts", help="List saved structured workouts in Garmin Connect.")
    p_wk.add_argument("--limit", type=int, default=50)

    p_call = sub.add_parser("call", help="Call any MCP tool by name with JSON arguments.")
    p_call.add_argument("tool_name", help="Exact MCP tool name (e.g., garmin_create_workout).")
    p_call.add_argument("args_json", nargs="?", default="{}", help="JSON object of tool arguments.")
    p_call.add_argument("--args-file", default=None, help="Read tool arguments JSON from a file.")

    args = parser.parse_args(argv)
    config_path = Path(args.config).expanduser()

    try:
        if args.cmd == "configure":
            if args.key_stdin:
                access_key = sys.stdin.read().strip()
            else:
                import getpass

                access_key = getpass.getpass("Personal AI Hub ACCESS_KEY: ").strip()
            saved = save_config(args.url, access_key, config_path=config_path)
            print(json.dumps({"ok": True, "config_path": str(saved), "mcp_url": _normalize_mcp_url(args.url)}))
            return 0

        if args.cmd == "tools":
            tools = list_tools(config_path=config_path)
            compact = [
                {
                    "name": t.get("name"),
                    "read_only": (t.get("annotations") or {}).get("readOnlyHint"),
                    "destructive": (t.get("annotations") or {}).get("destructiveHint"),
                    "description": t.get("description", ""),
                }
                for t in tools
            ]
            print(json.dumps(compact, indent=2))
            return 0

        if args.cmd == "status":
            tool = "hub_status" if args.hub else "garmin_server_status"
            tool_args = {"live_check": True} if args.hub else {}
            print(json.dumps(call_tool(tool, tool_args, config_path=config_path), indent=2))
            return 0

        if args.cmd == "briefing":
            tool_args = {"recent_days": args.recent_days}
            if args.date:
                tool_args["date"] = args.date
            print(json.dumps(call_tool("garmin_daily_briefing", tool_args, config_path=config_path), indent=2))
            return 0

        if args.cmd == "activities":
            tool_args = {"limit": args.limit}
            if args.start_date:
                tool_args["start_date"] = args.start_date
            if args.end_date:
                tool_args["end_date"] = args.end_date
            if args.activity_type:
                tool_args["activity_type"] = args.activity_type
            print(json.dumps(call_tool("garmin_list_activities", tool_args, config_path=config_path), indent=2))
            return 0

        if args.cmd == "workouts":
            print(
                json.dumps(
                    call_tool("garmin_list_workouts", {"limit": args.limit}, config_path=config_path),
                    indent=2,
                )
            )
            return 0

        if args.cmd == "call":
            if args.args_file:
                raw_json = Path(args.args_file).read_text(encoding="utf-8")
            else:
                raw_json = args.args_json
            tool_args = json.loads(raw_json)
            if not isinstance(tool_args, dict):
                raise ValueError("Tool arguments must be a JSON object.")
            print(json.dumps(call_tool(args.tool_name, tool_args, config_path=config_path), indent=2))
            return 0

    except Exception as exc:
        print(json.dumps({"error": True, "message": str(exc)}), file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
