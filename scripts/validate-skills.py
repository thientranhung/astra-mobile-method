#!/usr/bin/env python3
"""Static validator for the mobile-pm plugin's skills and commands.

Skills are prompts, not code, so nothing here executes them. What this catches is
the class of defect that silently degrades a skill at runtime: a tool name that
no connected MCP server exposes, a `/slash-command` that resolves to nothing, or
a data-source skill that never loads the app's project context.

Usage:  python3 scripts/validate-skills.py [--quiet]
Exit:   0 = no errors, 1 = at least one error
"""
from __future__ import annotations

import difflib
from collections import Counter
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugins" / "astra-mobile-method"
SKILLS_DIR = PLUGIN / "skills"
COMMANDS_DIR = PLUGIN / "commands"

# ---------------------------------------------------------------- tool registry
# Verifiable servers: we have the source or the live schema for these, so an
# unknown name here is a hard error.
def _bundled_server_tools() -> set[str]:
    """Tool names of the bundled astraler-pm server, read from its source: every function under @mcp.tool()."""
    src = PLUGIN / "astraler-pm-server" / "src" / "pm_assistant" / "tools"
    names: set[str] = set()
    for f in src.glob("*.py"):
        names |= set(re.findall(r"@mcp\.tool\([^)]*\)\s*\n\s*(?:async\s+)?def\s+(\w+)", f.read_text(encoding="utf-8")))
    if not names:
        sys.exit(f"validate-skills: found no @mcp.tool functions under {src}")
    return names


# Bundled in this plugin (astraler-pm-server/): read from source, so it cannot drift.
PM_ASSISTANT = _bundled_server_tools()

# Knowledge tools (search_knowledge, get_section, …) come from the astraler-knowledge plugin's MCP
# `astraler-knowledge` (2026-11-14; same names as the old PM KB). scripts/knowledge-tools.json lists them.
import json as _json
KB = set(_json.loads((ROOT / "scripts" / "knowledge-tools.json").read_text(encoding="utf-8"))["tools"])

AMPLITUDE = {
    # The connector's unified surface, as listed in a live session on 2026-10-08.
    # The older per-operation names (get_events, get_properties, get_cohorts,
    # get_dashboard, get_experiments, query_experiment, query_charts, query_dataset,
    # search, get_feedback_*, list_guides_surveys, ...) were folded into these and
    # are no longer exposed — keeping them here let skills call tools that did not
    # exist without a single error. When the connector renames again, update this
    # set from a live tool list, not from tool descriptions: the descriptions still
    # mention the old names.
    "get_amplitude_context", "get_from_url", "get_amplitude_charts",
    "query_amplitude_data", "render_amplitude_chart", "search_amp_entities",
    "search_amp_data_taxonomy", "get_amp_taxonomy", "get_amp_user_data",
    "get_amp_session_replay_info", "render_amp_session_replay",
    "use_amp_experiments", "use_amp_flags", "use_amp_dashboards",
    "use_amp_notebooks", "use_amp_guides_surveys", "use_amplitude_cohorts",
    "use_amplitude_metrics", "use_amplitude_ai_feedback", "use_amplitude_chart_monitors",
    "manage_amp_events", "manage_amp_taxonomy", "manage_amp_entities",
}

# Self-hosted, source available at ~/Workspace/VibeCoding/figma-astraler-mcp.
FIGMA_ASTRALER = {
    "add_page", "add_variable_mode", "create_component", "create_effect_style",
    "create_ellipse", "create_frame", "create_grid_style", "create_paint_style",
    "create_rectangle", "create_section", "create_text", "create_text_style",
    "create_variable", "create_variable_collection", "export_frames_to_pdf",
    "export_tokens", "get_annotations", "get_design_context", "get_document",
    "get_fonts", "get_local_components", "get_metadata", "get_node",
    "get_nodes_info", "get_pages", "get_reactions", "get_screenshot",
    "get_selection", "get_styles", "get_variable_defs", "get_viewport",
    "search_nodes",
}

VERIFIABLE = PM_ASSISTANT | KB | AMPLITUDE | FIGMA_ASTRALER

# Bundled external servers whose schema we cannot read from this repo. Referenced
# names are reported as INFO so they stay visible without failing the build.
EXTERNAL = {
    # apple-docs (@kimsungwhee/apple-docs-mcp)
    "search_apple_docs", "get_documentation_updates", "get_platform_compatibility",
    "search_wwdc_videos", "list_technologies", "get_api_reference",
    "get_sample_code", "get_release_notes",
    # android-docs (android-docs-mcp)
    "search_android_docs", "list_android_packages",
}

# Skills whose Step 0 pulls app-level analytics data. Each must load the manifest
# so it knows which project to query instead of asking the PM.
# The Anthropic `design` and `data` plugins may be installed alongside this one,
# so their commands are valid targets even though they live outside this repo.
# This list is what the repo actually references; it is not their full catalog,
# which is why an unrecognised slash is a WARN and never an ERROR. Deleting a
# reference because this file didn't recognise it is how working functionality
# got removed once already.
EXTERNAL_COMMANDS = {
    "design-critique", "ux-copy", "accessibility-review",   # design plugin
    "build-dashboard", "write-query", "analyze", "create-viz",  # data plugin
    "astra-knowledge-init", "astra-knowledge-search", "astra-knowledge-project", "astra-knowledge-ingest",  # astraler-knowledge plugin
    "exit", "clear", "plugin", "mcp",                       # Claude Code built-ins
}

NEEDS_PROJECT_CONTEXT = {
    "astra-mobile-ab-test-analysis", "astra-mobile-activation-audit", "astra-mobile-experiment-analysis",
    "astra-mobile-feature-health-check", "astra-mobile-first-product-analysis", "astra-mobile-metric-investigation",
    "astra-mobile-metrics-review", "astra-mobile-retention-deep-dive", "astra-mobile-weekly-report",
}

# ProjectContext manifest shape, mirrored from astraler-pm-server/src/pm_assistant/models/schemas.py. A skill that reads a field the manifest doesn't have gets
# silence at runtime, not an error — so the drift has to be caught here.
MANIFEST = {
    "schema_version": (), "notes_markdown": (),
    "blocked_analyses": ("missing", "question", "blocked_skills", "hit_count",
                         "first_seen", "last_seen", "notes"),
    "app": ("slug", "name", "bundle_id_ios", "bundle_id_android", "platforms",
            "category", "target_markets", "app_store_url", "play_store_url"),
    "figma": ("files", "last_refreshed_at"),
    "analytics": ("amplitude", "bigquery", "ga4", "migration"),
    "team": ("jira_project", "jira_project_url", "confluence_space",
             "confluence_space_url", "pm", "north_star", "size",
             "sprint_duration_weeks", "sprint_cadence", "velocity_points",
             "estimation_scale"),
    "okrs": ("quarter", "okrs"),
    "metrics_targets": ("d1_retention", "d7_retention", "d30_retention",
                        "crash_free_rate", "app_store_rating", "activation_rate"),
    "competitors": ("competitors", "main_differentiator"),
    "monetization": ("primary_model", "price_points", "currency", "arppu_monthly",
                     "arpu_monthly", "subscriber_churn_monthly", "trial_to_paid_rate",
                     "store_commission"),
    "tech_stack": ("frontend", "backend", "analytics", "crash_reporting",
                   "aso_tool", "ci_cd", "messaging", "messaging_spec"),
    "comm_preferences": ("primary_language", "standup_format", "slack_channels"),
    "flows": ("page", "node_id", "category", "is_key_event", "key_event",
              "screens", "status", "notes", "screens_cached_at"),
}
# Skills refer to a single element of a list with the singular: `flow.screens[]`
# reads better than `flows[].screens[]`. Both forms are valid and validate
# against the same field set.
ELEMENT_ALIASES = {"flow": "flows"}

MANIFEST_NESTED = {
    "analytics.amplitude": ("project_id", "api_key", "org_slug", "revenue", "outcomes"),
    "analytics.amplitude.revenue": ("events", "refund_events", "refund_sign",
                                    "revenue_property",
                                    "net_revenue_property", "currency_property",
                                    "currency_filter", "period_property", "source"),
    "analytics.amplitude.outcomes": ("name", "event", "status_property",
                                     "success_values", "failure_values",
                                     "entity_dimensions", "min_volume",
                                     "value_aliases", "notes", "known_entities",
                                     "market_absent"),
    "analytics.bigquery": ("project", "dataset", "events_table"),
    "analytics.ga4": ("property_id",),
    "analytics.migration": ("from_stack", "to_stack", "client_start",
                            "client_plateau", "server_complete", "status", "notes"),
    "figma.files": ("label", "file_url", "file_key", "is_branch", "branch_key"),
    "competitors.competitors": ("name", "differentiator", "app_store_url",
                                "play_store_url"),
    "flows.screens": ("name", "node_id", "summary", "user_actions"),
    "flows.key_event": ("event", "filter"),
}
# Segments allow upper case so a camelCase typo (`analytics.ga4.propertyId`)
# still enters the check instead of silently failing to match.
# Accepts the `flows[].is_key_event` list notation the skills actually use, not
# just dotted paths; the [] is stripped before lookup.
# A bare `flows[]` carries no dot, so MANIFEST_RE never sees it — yet it is the
# most common way skills name a manifest list. The [] makes it unambiguous
# enough to fuzzy-check on its own.
BARE_LIST_RE = re.compile(r"`([a-z_]+)\[\]`")

MANIFEST_RE = re.compile(r"`(?:project_context\.)?([a-z_]+(?:\[\])?(?:\.[A-Za-z_0-9]+(?:\[\])?)+)`")

CALL_RE = re.compile(r"`([a-z][a-z0-9_]{2,})\s*\(")
# Tool names are also written as bare backticks (`get_feedback_insights`), which is
# how the original bad names hid. Anchor on the verb prefixes every MCP tool here
# uses, so event/property names in backticks (`trial_started`, `revenue_est`) don't
# get mistaken for tools.
TOOL_PREFIXES = (
    "get_", "query_", "list_", "search_", "save_", "analyze_", "export_", "plan_",
    "sync_", "index_", "remove_", "create_", "update_", "render_", "verify_",
    "generate_", "ga4_", "use_amplitude_",
    # No tool here starts with these, which is the point: a skill that invents
    # `calculate_ab_test` for the real `analyze_ab_test` matches no prefix above
    # and was waved through in silence. Plausible verbs a writer might reach for
    # belong in the net, not outside it.
    "calculate_", "compute_", "fetch_", "run_", "build_", "check_", "measure_",
)
BARE_RE = re.compile(r"`([a-z][a-z0-9_]{4,})`")
MCP_RE = re.compile(r"`(mcp__[a-z0-9_-]+__[a-z0-9_]+)`")
SLASH_RE = re.compile(r"`/([a-z][a-z0-9-]+)`")
FM_NAME_RE = re.compile(r"^name:\s*(.+?)\s*$", re.M)
FM_DESC_RE = re.compile(r"^description:\s*", re.M)

errors: list[str] = []
warnings: list[str] = []
infos: list[str] = []


def _usage_modes(text: str) -> set[str]:
    """Literal mode phrases in the Usage block, e.g. `refresh`, `audit data`.

    One usage LINE is one mode, so the whole argument phrase is kept together.
    Splitting it into words made `audit spec` look like two modes and reported
    `spec` as unimplemented — a false positive that would train a reader to
    ignore this check. Placeholders (`$ARGUMENTS`, `<slug>`, `[optional]`) are
    what the PM fills in, not modes to implement.
    """
    m = re.search(r"## Usage\n(.*?)\n## ", text, re.S)
    if not m:
        return set()
    block = "\n".join(re.findall(r"```\n(.*?)```", m.group(1), re.S))
    modes = set()
    for line in block.splitlines():
        line = line.split("#")[0].strip()
        if not line.startswith("/"):
            continue
        words = [w for w in line.split()[1:]
                 if not w.startswith(("$", "<", "[")) and w.isalpha()]
        if words:
            modes.add(" ".join(words))
    return modes


def main(quiet: bool = False) -> int:
    if not SKILLS_DIR.is_dir():
        print(f"ERROR: {SKILLS_DIR} not found", file=sys.stderr)
        return 1

    skill_names = sorted(d.name for d in SKILLS_DIR.iterdir() if (d / "SKILL.md").is_file())
    command_names = sorted(f.stem for f in COMMANDS_DIR.glob("*.md")) if COMMANDS_DIR.is_dir() else []
    # The plugin's agents and the project-KB template ship in the plugin too.
    agents = sorted((PLUGIN / "agents").glob("*.md")) if (PLUGIN / "agents").is_dir() else []
    known_slash = set(skill_names) | set(command_names)

    docs = [(n, SKILLS_DIR / n / "SKILL.md") for n in skill_names]
    docs += [(f"commands/{n}", COMMANDS_DIR / f"{n}.md") for n in command_names]
    docs += [(f"agents/{f.stem}", f) for f in agents]
    # Shared docs sixteen skills link to and nothing was checking. A corrupted
    # MEASURING-REVENUE.md shipped at 98,000 lines precisely because the sweep
    # stopped at the skill files.
    docs += [(f"shared/{f.stem}", f)
             for f in sorted(PLUGIN.glob("*.md")) if f.name != "README.md"]
    docs += [("shared/setup-help", PLUGIN / "setup" / "help.md")]
    # references/ files, which the sweep also stopped short of. weekly-report's
    # 468-line html-template.md renders every number the skill reports, and it
    # kept instructing "Key Event users / total active users" for a day after
    # the skill was corrected to forbid exactly that ratio. A fix in a SKILL.md
    # is worth nothing if the file that renders the output contradicts it.
    docs += [(f"{ref.parent.parent.name}/references/{ref.stem}", ref)
             for ref in sorted(SKILLS_DIR.glob("*/references/*.md"))]
    docs += [(f"standards/references/{ref.parent.name}-{ref.stem}", ref)
             for ref in sorted((PLUGIN / "standards").glob("*/*.md"))]

    for name, path in docs:
        # References are not skills: no frontmatter, and an HTML template
        # repeats markup by design. They still get the checks that matter —
        # tool names, /slash targets, and manifest field paths — because those
        # are exactly what drifts when a skill is corrected and its template
        # is not.
        is_reference = "/references/" in name
        text = path.read_text(encoding="utf-8")
        rel = path.relative_to(ROOT)
        lines = text.splitlines()

        # 0. corruption. A bad string replacement shipped a 98,000-line
        # MEASURING-REVENUE.md in which one paragraph repeated 12,217 times:
        # `old = s[s.index(A):s.index(B)]` where B preceded A yields "", and
        # str.replace("", new) inserts new between every character. Nothing
        # else here would have noticed — the frontmatter was fine, the tool
        # names were fine, and sixteen skills linked to it.
        # Its own variable: this used to reassign `lines`, so every check below
        # scanned only lines over 60 characters, with line numbers off by however
        # many short lines came first. A short `get_events(...)` bullet passed.
        long_lines = [l.strip() for l in text.splitlines() if len(l.strip()) > 60]
        if long_lines:
            counts = Counter(long_lines)
            worst, n = counts.most_common(1)[0]
            # A template legitimately repeats a styled container; prose does not.
            if n > (40 if is_reference else 3):
                errors.append(
                    f"{rel}: a line repeats {n} times — the file looks corrupted "
                    f"by a bad edit. First 60 chars: {worst[:60]!r}")

        # 1. frontmatter (skills and commands only — shared docs have none)
        if name.startswith("shared/"):
            pass
        elif not text.startswith("---\n"):
            if not is_reference:
                errors.append(f"{rel}: missing YAML frontmatter")
        else:
            fm = text.split("---", 2)[1]
            m = FM_NAME_RE.search(fm)
            if name.startswith(("commands/", "agents/")):
                # Commands take their name from the filename; `name:` is optional.
                if m and m.group(1) != name.split("/")[-1]:
                    errors.append(f"{rel}: frontmatter name '{m.group(1)}' != filename '{name.split('/')[-1]}'")
            elif not m:
                errors.append(f"{rel}: frontmatter has no `name:`")
            elif m.group(1) != name:
                errors.append(f"{rel}: frontmatter name '{m.group(1)}' != directory '{name}'")
            if not FM_DESC_RE.search(fm):
                errors.append(f"{rel}: frontmatter has no `description:`")

        # 2. tool names + 3. slash references, reported with line numbers
        for i, line in enumerate(lines, 1):
            bare = [t for t in BARE_RE.findall(line) if t.startswith(TOOL_PREFIXES)]
            certain = set(CALL_RE.findall(line)) | set(MCP_RE.findall(line))
            for tool in certain | set(bare):
                if tool.startswith("mcp__"):
                    continue  # fully-qualified: server named explicitly, trust it
                if tool in VERIFIABLE:
                    continue
                if tool in EXTERNAL:
                    infos.append(f"{rel}:{i}: `{tool}` — external MCP, schema not verifiable here")
                    continue
                if tool in certain:
                    errors.append(f"{rel}:{i}: unknown tool `{tool}(` — not exposed by any verifiable MCP server")
                else:
                    warnings.append(
                        f"{rel}:{i}: `{tool}` looks like a tool name but matches no known server — "
                        f"if it is an event or property name, ignore this")

            for key in BARE_LIST_RE.findall(line):
                key = ELEMENT_ALIASES.get(key, key)
                if key in MANIFEST:
                    continue
                near = difflib.get_close_matches(key, MANIFEST, n=1, cutoff=0.8)
                if near:
                    warnings.append(
                        f"{rel}:{i}: `{key}[]` — no manifest key `{key}`; "
                        f"did you mean `{near[0]}`?")

            for path_ref in MANIFEST_RE.findall(line):
                parts = [seg.replace("[]", "") for seg in path_ref.split(".")]
                parts[0] = ELEMENT_ALIASES.get(parts[0], parts[0])
                if parts[0] not in MANIFEST:
                    near = difflib.get_close_matches(parts[0], MANIFEST, n=1, cutoff=0.8)
                    if near:
                        warnings.append(
                            f"{rel}:{i}: `{path_ref}` — no manifest key `{parts[0]}`; "
                            f"did you mean `{near[0]}`?")
                    continue  # not a manifest path
                if len(parts) == 2:
                    valid = parts[1] in MANIFEST[parts[0]]
                else:
                    # Walk the whole dotted parent, so a four-segment path like
                    # `analytics.amplitude.revenue.events` is checked rather than
                    # waved through the way an `else: valid = True` arm did.
                    parent = ".".join(parts[:-1])
                    valid = parent in MANIFEST_NESTED and parts[-1] in MANIFEST_NESTED[parent]
                if not valid:
                    errors.append(f"{rel}:{i}: `{path_ref}` is not a field in the ProjectContext manifest")

            for ref in SLASH_RE.findall(line):
                if ref in known_slash or ref in EXTERNAL_COMMANDS:
                    continue
                if ref.startswith("astra-mobile-"):
                    # Our own prefix: no other plugin can supply it, so it is a typo or a rename.
                    near = difflib.get_close_matches(ref, known_slash, n=1, cutoff=0.6)
                    errors.append(f"{rel}:{i}: `/{ref}` does not exist"
                                  + (f"; did you mean `/{near[0]}`?" if near else ""))
                    continue
                warnings.append(
                    f"{rel}:{i}: `/{ref}` is not a mobile-pm command — confirm it "
                    f"comes from a co-installed plugin before removing it")

        # 4. project context
        base = name.split("/")[-1]
        if not name.startswith("shared/") and base in NEEDS_PROJECT_CONTEXT and "get_project_context" not in text:
            warnings.append(f"{rel}: pulls app analytics but never calls `get_project_context`")

        # 5b. the inverse: a mode implemented in the Workflow must be reachable
        # from Usage. /astra-mobile-data-taxonomy grew a fourth mode whose only trace above
        # the Workflow was the word "audit", which already meant a different
        # mode — so the new one existed and no PM could ask for it.
        #
        # Matching on words in the mode's title is too weak to catch exactly
        # that case: "Audit Live Data" matched a Usage line reading "audit
        # spec". So a mode section may declare its own trigger, and when it
        # does that string is what has to appear in Usage.
        if "## Workflow" in text and "## Usage" in text:
            body = text.split("## Workflow", 1)[1]
            usage = text.split("## Usage", 1)[1].split("\n## ")[0].lower()
            sections = re.split(r"^#{3,4}\s+Mode\s+[A-Z]:\s*", body, flags=re.M)[1:]
            for sec in sections:
                title = sec.split("\n", 1)[0].strip()
                trig = re.search(r"\*\*Trigger:\*\*\s*`([^`]+)`", sec)
                if trig:
                    ok = trig.group(1).strip().lower() in usage
                    want = f"trigger `{trig.group(1).strip()}`"
                else:
                    key = [w for w in re.findall(r"[A-Za-z]{4,}", title)
                           if w.lower() not in ("existing", "taxonomy")]
                    ok = any(w.lower() in usage for w in key)
                    want = "its name"
                if not ok:
                    warnings.append(
                        f"{rel}: Workflow implements \"Mode: {title}\" but Usage does not "
                        f"name {want} — a PM cannot ask for a mode they cannot see")

        # 5. a mode advertised in Usage must have a procedure behind it.
        # /astra-mobile-init documented a `fill` mode for four versions with no step
        # implementing it: the model improvised each run, and one of those runs
        # asked the PM for values and then never called save_project_context.
        # Nothing errored — the manifest simply didn't change. A prose mention
        # below ## Workflow is not implementation, so this looks for a step
        # heading or a bolded mode-branch label specifically.
        if "## Workflow" in text:
            body = text.split("## Workflow", 1)[1]
            for mode in sorted(_usage_modes(text)):
                # a mode is implemented if its phrase, or any distinctive word
                # in it, names a step heading or a mode-branch label
                forms = [mode] + [w for w in mode.split() if len(w) > 3]
                heading = any(re.search(rf"^#{{3,4}} .*\b{re.escape(f)}\b", body, re.M | re.I)
                              for f in forms)
                branch = any(re.search(rf"\*\*`?{re.escape(f)}`?( mode)?\*\*", body, re.I)
                             or re.search(rf"\*\*Trigger:\*\*[^\n]*\b{re.escape(f)}\b", body, re.I)
                             for f in forms)
                if not heading and not branch:
                    warnings.append(
                        f"{rel}: Usage advertises `{mode}` but no Workflow step or "
                        f"mode-branch implements it — a run in that mode has no "
                        f"defined path to its save/output step")

    # 7. the stage map. Every skill and command has a place the guide can route to (a stage, an
    # on-ramp, anytime, or maintainers), and every name the map routes to exists. Matt Pocock's
    # router drifted from his skills four times because nothing checked this.
    stages_file = PLUGIN / "setup" / "stages.json"
    try:
        smap = json.loads(stages_file.read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        errors.append(f"{stages_file.relative_to(ROOT)}: cannot read ({e})")
        smap = {}
    placed: dict[str, str] = {}
    for key, st in (smap.get("stages") or {}).items():
        for n in st.get("skills") or []:
            placed.setdefault(n, f"stage {key}")
        for doc in st.get("documents") or []:
            if doc.get("skill"):
                placed.setdefault(doc["skill"], f"stage {key} documents")
    for r in smap.get("on_ramps") or []:
        for n in (r.get("skill"), r.get("then")):
            if n:
                placed.setdefault(n, "on_ramps")
    for group in ("anytime", "maintainers"):
        for n in smap.get(group) or []:
            placed.setdefault(n, group)
    for n, where in sorted(placed.items()):
        if n not in known_slash:
            errors.append(f"{stages_file.relative_to(ROOT)}: {where} routes to `{n}`, which does not exist")
    for n in sorted(known_slash - set(placed)):
        errors.append(f"{stages_file.relative_to(ROOT)}: `{n}` is in no stage, on-ramp, anytime or maintainers list, so the guide never routes to it")

    # 6. retired names (2026-11-13 rename, kb -> knowledge). A name people type or read must not
    # come back in the plugins. Technical names that stay (server `astraler-pm`, `.claude/astraler-pm.json`,
    # the old workers.dev host in the hook) are not on this list.
    retired = {
        "astra-mobile-project-kb": "astra-mobile-project-knowledge",
        "astra-mobile-kb-keeper": "astra-mobile-knowledge-keeper",
        "astraler-mobile-pm": "astra-mobile-method",
        "astraler-mobile-team": "astraler-knowledge (astra-mobile-team was retired 2026-11-14)",
        "kb-template": "project-knowledge",
        "kb-tools.json": "knowledge-tools.json",
        "/kb-update": "/knowledge-update",
        "marketplace update astraler-pm": "marketplace update astraler-plugins",
        "@astraler-pm": "@astraler-plugins",
    }
    # 2026-11-14: the knowledge skills moved to the astraler-knowledge plugin; astra-mobile-team was retired.
    retired |= {
        "astra-mobile-team": "astraler-knowledge (plugin)",
        "astra-mobile-ask": "/astra-knowledge-search",
        "astra-mobile-knowledge": "astraler-knowledge (MCP of the astraler-knowledge plugin)",
        "astra-mobile-knowledge-search": "/astra-knowledge-search",
        "astra-mobile-project-knowledge": "/astra-knowledge-project",
        "astra-mobile-knowledge-ingest": "/astra-knowledge-ingest",
        "astra-mobile-knowledge-keeper": "astra-knowledge-keeper",
        "pm.kb.astraler.com": "knowledge.astraler.com",
    }
    # 3.0.0: the setup command got a name PMs can guess.
    retired |= {"astra-mobile-project-init": "/astra-mobile-init",
                "marketplace update astra-mobile": "marketplace update astraler-plugins",
                "astra-mobile-method@astra-mobile": "astra-mobile-method@astraler-plugins",
                # astraler-knowledge 0.4.0 renamed its skills (2026-11-16).
                **{f"astraler-knowledge-{n}": f"astra-knowledge-{n}"
                   for n in ("init", "search", "project", "ingest", "keeper")}}
    # 3.0.1: setup is `init`, like /astra-knowledge-init.
    retired |= {"astra-mobile-setup": "/astra-mobile-init"}
    for f in sorted((ROOT / "plugins").rglob("*")):
        if not f.is_file() or f.suffix not in (".md", ".py", ".json", ".yaml") or "node_modules" in f.parts:
            continue
        for i, line in enumerate(f.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            for old, new in retired.items():
                if re.search(rf"(?<![\w-]){re.escape(old)}(?![\w-])", line):
                    errors.append(f"{f.relative_to(ROOT)}:{i}: retired name `{old}`, now `{new}`")

    # --quiet drops INFO/WARN noise but never errors: a failing run must always
    # say which file and line failed.
    groups = (("ERROR", errors),) if quiet else (("ERROR", errors), ("WARN", warnings), ("INFO", infos))
    for label, items in groups:
        for item in items:
            print(f"{label}  {item}")
    if not quiet:
        print()
        print(f"Checked {len(docs)} docs ({len(skill_names)} skills, {len(command_names)} commands)")
        print(f"{len(errors)} errors, {len(warnings)} warnings, {len(infos)} info")

    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(quiet="--quiet" in sys.argv))
