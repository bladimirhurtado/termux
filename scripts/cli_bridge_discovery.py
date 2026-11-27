#!/usr/bin/env python3
"""Read-only discovery pilot for the guarded CLI-Anything bridge."""
from __future__ import annotations

import json
import os
from pathlib import Path
import platform
import re
import selectors
import shutil
import subprocess
import sys
import time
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
    re.compile(r"(?i)(token|password|passwd|secret|api[_-]?key)(\s*[:=]\s*)[^\s,;]+"),
    re.compile(r"(?i)gh[pousr]_[A-Za-z0-9_]{20,}"),
)


def redact(value: str) -> str:
    for pattern in SECRET_PATTERNS:
        value = pattern.sub(
            lambda match: (
                match.group(1) + match.group(2) + "[REDACTED]"
                if match.lastindex and match.lastindex >= 2 else "[REDACTED]"
            ),
            value,
        )
    return value[:OUTPUT_LIMIT]


def probe(executable: str, args: list[str]) -> dict:
    """Run one fixed probe, enforcing both a wall-clock and pipe-output cap."""
    process = None
    selector = selectors.DefaultSelector()
    data = bytearray()
    timed_out = False
    truncated = False
    try:
        process = subprocess.Popen(
            [executable, *args],
            shell=False,
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            env={"PATH": os.environ.get("PATH", ""), "LANG": "C", "LC_ALL": "C"},
        )
        selector.register(process.stdout, selectors.EVENT_READ)
        deadline = time.monotonic() + TIMEOUT_SECONDS
        while selector.get_map():
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                timed_out = True
                process.kill()
                break
            events = selector.select(min(remaining, 0.1))
            if not events:
                if process.poll() is not None:
                    continue
                continue
            for key, _ in events:
                chunk = os.read(key.fd, min(1024, OUTPUT_LIMIT + 1 - len(data)))
                if not chunk:
                    selector.unregister(key.fileobj)
                    continue
                data.extend(chunk)
                if len(data) > OUTPUT_LIMIT:
                    truncated = True
                    process.kill()
                    break
            if timed_out or truncated:
                break
        try:
            return_code = process.wait(timeout=1)
        except subprocess.TimeoutExpired:
            process.kill()
            return_code = process.wait()
        output = data[:OUTPUT_LIMIT].decode("utf-8", errors="replace").strip()
        return {
            "exit_code": return_code,
            "output": redact(output),
            "timed_out": timed_out,
            "truncated": truncated,
        }
    except OSError as exc:
        return {
            "exit_code": None,
            "output": redact(str(exc)),
            "timed_out": False,
            "truncated": False,
        }
    finally:
        selector.close()
        if process and process.stdout:
            process.stdout.close()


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
