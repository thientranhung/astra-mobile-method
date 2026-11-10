#!/usr/bin/env python3
"""SessionStart hook: print the PM Assistant rules and the active app pointer.

Claude Code adds a SessionStart hook's stdout to the session context. This replaces
the Claude Desktop step where /project-init made the PM paste a system prompt into
Custom Instructions.

Only the sections every session needs are injected, to keep the startup cost low;
the full prompt stays at setup/pm-assistant.md and is linked from the output.
Never fails the session: any error degrades to a short notice.
"""
from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(os.environ.get("CLAUDE_PLUGIN_ROOT", Path(__file__).resolve().parent.parent))
PROMPT = ROOT / "setup" / "pm-assistant.md"
INJECT = ("MANDATORY RULES", "SKILL vs TOOL", "KNOWLEDGE BASE")
POINTER = ".claude/astraler-pm.json"


def sections(text: str) -> str:
    """Keep the preamble and the top-level (# ) sections whose title starts with INJECT."""
    parts = re.split(r"(?m)^(?=# )", text)
    keep = [parts[0]] if not parts[0].startswith("# ") else []
    keep += [p for p in parts if p.startswith("# ") and p[2:].startswith(INJECT)]
    return "".join(keep).strip()


def active_app() -> tuple[str | None, str]:
    project = Path(os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd())
    f = project / POINTER
    if not f.is_file():
        return None, f"no {POINTER} in {project}"
    try:
        slug = json.loads(f.read_text(encoding="utf-8")).get("active_app")
    except (OSError, ValueError) as e:
        return None, f"{f} is not valid JSON ({e})"
    return (slug or None), str(f)


def main() -> None:
    try:
        sys.stdin.read()  # hook input; unused
    except OSError:
        pass
    try:
        body = sections(PROMPT.read_text(encoding="utf-8"))
    except OSError as e:
        print(f"[astraler-mobile-pm] Could not read {PROMPT}: {e}")
        return
    slug, where = active_app()
    print("<astraler-mobile-pm>")
    print(body)
    print()
    print(f"Full PM Assistant prompt (tool list, quick commands, workflow): {PROMPT}")
    print(f"Team document standards: {ROOT / 'standards' / 'registry.yaml'}")
    if slug:
        print(f"\nactive_app: {slug}   (from {where})")
    else:
        print(f"\nactive_app: (none — {where}). If the PM asks about an app, call "
              "`list_project_contexts` and ask which one, or suggest `/project-init <slug>`.")
    print("</astraler-mobile-pm>")


if __name__ == "__main__":
    main()
