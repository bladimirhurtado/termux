#!/usr/bin/env python3
"""Read-only quality audit for the ECC-adapted Termux repository."""
from __future__ import annotations

import ast
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    errors: list[str] = []
    agent_path = ROOT / "scripts" / "termux_agent.py"
    if not agent_path.is_file():
        errors.append("Missing scripts/termux_agent.py")
    else:
        try:
            tree = ast.parse(agent_path.read_text(encoding="utf-8"))
            allowed = None
            for node in tree.body:
                if isinstance(node, ast.Assign) and any(
                    isinstance(target, ast.Name) and target.id == "ALLOWED_TASKS"
                    for target in node.targets
                ):
                    allowed = ast.literal_eval(node.value)
                    break
            if not isinstance(allowed, dict) or not allowed:
                errors.append("ALLOWED_TASKS is missing or invalid")
            else:
                for task, relative in allowed.items():
                    if not isinstance(task, str) or not isinstance(relative, str):
                        errors.append("Task names and paths must be strings")
                        continue
                    target = (ROOT / relative).resolve()
                    if ROOT.resolve() not in target.parents:
                        errors.append(f"Task escapes repository: {task}")
                    elif not target.is_file():
                        errors.append(f"Missing task script for {task}: {relative}")
            if "subprocess" in ast.unparse(tree) and "shell=True" in ast.unparse(tree):
                errors.append("Review shell=True usage in task agent")
        except (SyntaxError, ValueError) as exc:
            errors.append(f"Cannot inspect task agent: {exc}")

    for required in ("AGENTS.md", "docs/ECC_ADAPTACION.md", "tests/test_termux_agent.py"):
        if not (ROOT / required).is_file():
            errors.append(f"Missing required integration file: {required}")

    if errors:
        print("ECC-adapted quality audit: FAILED")
        for error in errors:
            print(f"- {error}")
        return 1

    print("ECC-adapted quality audit: PASS")
    print("Task allowlist paths are inside the repository and exist.")
    print("Required workflow and continuity files are present.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
