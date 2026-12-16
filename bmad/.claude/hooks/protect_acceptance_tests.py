#!/usr/bin/env python3
"""Block edits to acceptance tests unless this session is the test author.

Claude Code runs this before Edit, Write, MultiEdit, NotebookEdit and Bash.
Acceptance tests live in any `tests/acceptance/` folder. Only a session started
with BMAD_ACCEPTANCE_AUTHOR=1 (the Test Architect's red mode) may change them.
"""

import json
import os
import re
import sys

PROTECTED = re.compile(r"(^|[\s/\\'\"=])tests[/\\]acceptance([/\\\s'\"]|$)")
BASH_WRITE = re.compile(
    r"(>|\btee\b|\brm\b|\bmv\b|\bcp\b|\bsed\s+-i|\bperl\s+-[a-z]*i|\btruncate\b|"
    r"\bgit\s+(checkout|restore|rm|mv|apply|reset|stash)\b|\bpatch\b|\bunlink\b|\bln\b)"
)


def blocked(tool: str, tool_input: dict) -> bool:
    if tool == "Bash":
        command = tool_input.get("command", "")
        return bool(PROTECTED.search(command)) and bool(BASH_WRITE.search(command))
    path = tool_input.get("file_path") or tool_input.get("notebook_path") or ""
    return bool(PROTECTED.search(path))


def main() -> int:
    if os.environ.get("BMAD_ACCEPTANCE_AUTHOR") == "1":
        return 0
    event = json.load(sys.stdin)
    if blocked(event.get("tool_name", ""), event.get("tool_input") or {}):
        print(
            "Acceptance tests under tests/acceptance/ are written by the Test Architect "
            "and must not be changed here. If a test looks wrong, stop and report it.",
            file=sys.stderr,
        )
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
