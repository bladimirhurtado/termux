#!/usr/bin/env python3
"""Read-only discovery pilot for the guarded CLI-Anything bridge.

No installation, project writes, arbitrary executable paths, or remote arguments.
"""
from __future__ import annotations

import json
import os
from pathlib import Path
import platform
import re
import shutil
import subprocess
import sys
from datetime import datetime, timezone

# Reviewed candidate names only. A job manifest cannot add or override entries.
ALLOWED_CLI_TOOLS = {
    "python3": {"version": ["--version"], "help": ["--help"]},
    "git": {"version": ["--version"], "help": ["--help"]},
    "ffmpeg": {"version": ["-version"], "help": ["-h"]},
    "ffprobe": {"version": ["-version"], "help": ["-h"]},
    "jq": {"version": ["--version"], "help": ["--help"]},
    "magick": {"version": ["-version"], "help": ["-help"]},
    "convert": {"version": ["-version"], "help": ["-help"]},
    "blender": {"version": ["--version"], "help": ["--help"]},
    "gimp": {"version": ["--version"], "help": ["--help"]},
    "inkscape": {"version": ["--version"], "help": ["--help"]},
    "libreoffice": {"version": ["--version"], "help": ["--help"]},
    "krita": {"version": ["--version"], "help": ["--help"]},
    "kdenlive": {"version": ["--version"], "help": ["--help"]},
    "obs": {"version": ["--version"], "help": ["--help"]},
    "cli-hub": {"version": ["--version"], "help": ["--help"]},
    "cli-anything-blender": {"version": ["--version"], "help": ["--help"]},
    "cli-anything-gimp": {"version": ["--version"], "help": ["--help"]},
    "cli-anything-kdenlive": {"version": ["--version"], "help": ["--help"]},
    "cli-anything-inkscape": {"version": ["--version"], "help": ["--help"]},
    "cli-anything-libreoffice": {"version": ["--version"], "help": ["--help"]},
    "cli-anything-shotcut": {"version": ["--version"], "help": ["--help"]},
    "cli-anything-obs": {"version": ["--version"], "help": ["--help"]},
}
TIMEOUT_SECONDS = 3
OUTPUT_LIMIT = 4000
SECRET_PATTERNS = (
    re.compile(r"(?i)(token|password|passwd|secret|api[_-]?key)(\\s*[:=]\\s*)[^\\s,;]+"),
    re.compile(r"(?i)gh[pousr]_[A-Za-z0-9_]{20,}"),
)


def redact(value: str) -> str:
    for pattern in SECRET_PATTERNS:
        value = pattern.sub(lambda m: (m.group(1) + m.group(2) + "[REDACTED]") if m.lastindex and m.lastindex >= 2 else "[REDACTED]", value)
    return value[:OUTPUT_LIMIT]


def probe(executable: str, args: list[str]) -> dict:
    try:
        completed = subprocess.run(
            [executable, *args], shell=False, capture_output=True, text=True,
            timeout=TIMEOUT_SECONDS, check=False,
            env={"PATH": os.environ.get("PATH", ""), "LANG": "C", "LC_ALL": "C"},
        )
        output = (completed.stdout or "") + (completed.stderr or "")
        return {
            "exit_code": completed.returncode,
            "output": redact(output.strip()),
            "timed_out": False,
        }
    except subprocess.TimeoutExpired:
        return {"exit_code": None, "output": "", "timed_out": True}
    except OSError as exc:
        return {"exit_code": None, "output": redact(str(exc)), "timed_out": False}


def discover() -> dict:
    tools = []
    for name, commands in ALLOWED_CLI_TOOLS.items():
        executable = shutil.which(name)
        item = {"name": name, "available": bool(executable)}
        if executable:
            resolved = str(Path(executable).resolve())
            item["executable"] = resolved
            item["version"] = probe(resolved, commands["version"])
            item["help"] = probe(resolved, commands["help"])
        tools.append(item)
    return {
        "schema_version": 1,
        "task": "cli_bridge_discovery",
        "mode": "read_only",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "device": {
            "platform": platform.platform(),
            "architecture": platform.machine(),
            "python": sys.version.split()[0],
        },
        "policy": {
            "installations": False,
            "writes": False,
            "remote_arguments": False,
            "shell": False,
            "timeout_seconds": TIMEOUT_SECONDS,
            "output_limit_chars": OUTPUT_LIMIT,
        },
        "tools": tools,
        "summary": {
            "checked": len(tools),
            "available": sum(1 for item in tools if item["available"]),
        },
    }


def main() -> int:
    print(json.dumps(discover(), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
