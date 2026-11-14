#!/usr/bin/env python3
"""SessionStart hook: print the PM Assistant rules and the active app pointer.

Claude Code adds a SessionStart hook's stdout to the session context. This replaces
the Claude Desktop step where /astra-mobile-project-init made the PM paste a system prompt into
Custom Instructions.

Only the sections every session needs are injected, to keep the startup cost low;
the full prompt stays at setup/pm-assistant.md and is linked from the output.
Never fails the session: any error degrades to a short notice.
"""
from __future__ import annotations

import json
import os
import re
import shutil
import sys
from datetime import date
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


LANGUAGES = {"vi": "Vietnamese", "en": "English"}


def pm_language(pointer: Path) -> str | None:
    """The PM's own working language, set by /astra-mobile-project-init (Step 0) in the pointer file."""
    try:
        code = json.loads(pointer.read_text(encoding="utf-8")).get("language")
    except (OSError, ValueError, AttributeError):
        return None
    return LANGUAGES.get(str(code).strip().lower()) if code else None


BROWSER_INSTALL = "https://raw.githubusercontent.com/Tencent/BrowserSkill/main/AGENT_INSTALL.md"


def browser_skill_installed() -> bool:
    """BrowserSkill (Tencent, MIT): the `bsk` CLI plus its `browser-skill` skill for Claude Code."""
    home = Path(os.environ.get("CLAUDE_CONFIG_DIR", Path.home() / ".claude"))
    return bool(shutil.which("bsk")) and (home / "skills" / "browser-skill" / "SKILL.md").is_file()


def data_root() -> Path:
    """Same lookup as pm_assistant.storage.data_root (the hook can't import the server)."""
    for var in ("ASTRALER_PM_HOME", "PM_DATA_DIR"):
        if os.environ.get(var):
            return Path(os.environ[var]).expanduser()
    return Path.home() / ".claude-astraler-pm"


def stage_lines(slug: str) -> list[str]:
    """The app's stage, what it suggests, and what the project is waiting on. Empty on any error."""
    try:
        m = json.loads((data_root() / slug / "project.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return []
    out: list[str] = []
    stage = m.get("stage")
    try:
        stages = json.loads((ROOT / "setup" / "stages.json").read_text(encoding="utf-8"))["stages"]
    except (OSError, ValueError, KeyError):
        stages = {}
    s = stages.get(stage or "", {})
    if not stage:
        out.append("stage: not set (treated as growth, a live app). Set it with `/astra-mobile-project-init "
                   f"{slug} fill` if the app has not launched yet.")
    elif s.get("pre_launch"):
        missing = ", ".join(s.get("not_yet") or []) or "live data"
        out.append(f"stage: {stage} (pre-launch). {s.get('goal', '')}")
        out.append(f"At this stage, having no {missing} yet is EXPECTED: never flag it as a gap, warn that "
                   "skills degrade, or ask the PM for it. If it limits an answer, say so in one line and work "
                   "with what exists.")
    else:
        out.append(f"stage: {stage}. {s.get('goal', '')}")
    if s.get("skills"):
        out.append("Skills that fit this stage: " + ", ".join("/" + k for k in s["skills"]) + ".")
    if s.get("exit"):
        out.append(f"Stage is done when: {s['exit']}")
    waits = [w for w in (m.get("waiting_on") or []) if isinstance(w, dict) and w.get("what")]
    if waits:
        today = date.today().isoformat()
        out.append("Waiting on:")
        for w in waits:
            line = f"  - {w['what']}" + (f" (from {w['who']})" if w.get("who") else "")
            line += f", since {w['since']}" if w.get("since") else ""
            if w.get("expected"):
                line += f", expected {w['expected']}" + (" — OVERDUE: mention it to the PM once" if w["expected"] < today else "")
            out.append(line)
    return out


def main() -> None:
    try:
        sys.stdin.read()  # hook input; unused
    except OSError:
        pass
    slug, where = active_app()
    if not slug:
        # Not a mobile PM folder: stay out of the way. One line instead of ~8 KB of rules, so a
        # plugin installed for the whole machine costs almost nothing in unrelated projects.
        print("[astra-mobile-method] This folder is not set up for an app yet (no .claude/astraler-pm.json), "
              "so the PM rules are not loaded. If the user is a PM starting out here, or asks how to begin, "
              "call the astra-mobile-help skill: it checks the PM knowledge base sign-in first, then sets up "
              "the app with /astra-mobile-project-init.")
        return
    try:
        body = sections(PROMPT.read_text(encoding="utf-8"))
    except OSError as e:
        print(f"[astra-mobile-method] Could not read {PROMPT}: {e}")
        return
    print("<astra-mobile-method>")
    print(body)
    print()
    print(f"Full PM Assistant prompt (tool list, quick commands, workflow): {PROMPT}")
    print(f"Team document standards: {ROOT / 'standards' / 'registry.yaml'}")
    print(f"\nactive_app: {slug}   (from {where})")
    lang = pm_language(Path(where))
    if lang:
        print(f"PM language: {lang}. Reply to this PM in {lang} all the way through, hints included, "
              "whatever language a pasted source is in. Documents for the knowledge base and Confluence stay English.")
    for line in stage_lines(slug):
        print(line)
    print("When the PM asks what to do next, where to start, or which skill to use, call the astra-mobile-help "
          "skill instead of answering from memory; it reads the stage map and the project's documents.")
    if not os.environ.get("ASTRALER_PM_NO_BROWSER_HINT") and not browser_skill_installed():
        print("\nBROWSER AUTOMATION NOT INSTALLED: BrowserSkill (the `bsk` CLI, its `browser-skill` skill and "
              "the Chrome or Edge extension) is the team's tool for working in the PM's own logged-in browser: "
              "store pages, competitor apps, dashboards without an API. In your first reply, tell the PM once, "
              "in their language, and offer to set it up by following\n    " + BROWSER_INSTALL + "\n"
              "The PM installs the browser extension themselves. Do not repeat this later in the session.")
    print("</astra-mobile-method>")


if __name__ == "__main__":
    main()
