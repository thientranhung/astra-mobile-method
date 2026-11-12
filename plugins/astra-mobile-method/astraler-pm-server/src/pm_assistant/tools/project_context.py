"""Project context manifest tool.

Reads/writes one manifest per project at `~/.claude-astraler-pm/<slug>/project.json` (plain JSON,
see pm_assistant/storage.py). Skills call these tools to load Figma flows, analytics IDs, team
info, etc. without re-asking the PM or re-running Figma discovery on every invocation.

Design notes:
  - Manifest = ProjectContext dumped as JSON; "$schema" points at _shared/project.schema.json.
  - Schema versioned (`schema_version`); a file newer than this server is refused, never parsed.
  - Legacy pm-assistant-mcp manifests (<slug>.md, YAML frontmatter) are still parsed, only to
    copy them over on first start.
  - Staleness is surfaced (staleness_days in response), not enforced.
  - Slug collisions rejected by save_project_context.
"""

import logging
import os
import re
from datetime import date, datetime
from pathlib import Path
from typing import Any

import json

import yaml
from fastmcp import FastMCP
from pydantic import BaseModel, ValidationError

from pm_assistant import storage
from pm_assistant.models.schemas import (
    PRE_LAUNCH_STAGES,
    PROJECT_CONTEXT_SCHEMA_VERSION,
    GetProjectContextInput,
    ProjectContext,
    ProjectFlow,
    SaveProjectContextInput,
)

logger = logging.getLogger("pm-assistant.project_context")

# Data location lives in pm_assistant.storage: ~/.claude-astraler-pm/<slug>/project.json.
# The old "source checkout" branch is gone: inside the plugin, pyproject.toml sits right above
# src/, and manifests would have been written into the plugin folder, which every update replaces.


_FRONTMATTER_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n?(.*)$", re.DOTALL)
_FLOWS_HEADING_RE = re.compile(r"^##\s+Flows.*$", re.MULTILINE)
_NOTES_HEADING_RE = re.compile(r"^##\s+Notes.*$", re.MULTILINE)
_NEXT_HEADING_RE = re.compile(r"^##\s+", re.MULTILINE)


def _normalize_col(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", name.strip().lower()).strip("_")


def _slug_is_valid(slug: str) -> bool:
    return bool(re.fullmatch(r"[a-z0-9][a-z0-9\-]{0,63}", slug))


def _manifest_path(slug: str) -> Path:
    return storage.manifest_path(slug)


def _extract_section(body: str, heading_re: re.Pattern[str]) -> str:
    """Return the text of the section whose heading matches `heading_re`, stripped.
    A section ends at the next `##` heading or EOF. Returns empty string if not found."""
    match = heading_re.search(body)
    if not match:
        return ""
    rest = body[match.end():]
    next_h = _NEXT_HEADING_RE.search(rest)
    section = rest[: next_h.start()] if next_h else rest
    return section.strip()


def _extract_notes(body: str) -> str:
    """Everything after the `## Notes` heading, to EOF.

    Notes are the last section `_render_manifest_file` writes, so they run to
    the end of the file by construction. They must NOT be cut at the next `##`
    the way `_extract_section` cuts the Flows table: PMs structure their notes
    with their own `##` sub-headings, and stopping at the first one captured an
    empty string and silently dropped the rest on the next save. One real
    manifest lost ~55 lines of notes that way — an undecided Key Event, the
    Figma page-layout guide, and an open bug writeup — with the save reporting
    success and the flow count unchanged.
    """
    match = _NOTES_HEADING_RE.search(body)
    if not match:
        return ""
    return body[match.end():].strip()


def _parse_flows_section(section: str) -> list[ProjectFlow]:
    """Parse a markdown table from the `## Flows` section text into ProjectFlow objects."""
    flows: list[ProjectFlow] = []
    lines = [ln.strip() for ln in section.splitlines() if ln.strip().startswith("|")]
    if len(lines) < 2:
        return flows
    header = [_normalize_col(h) for h in lines[0].strip("|").split("|")]
    col = {name: idx for idx, name in enumerate(header)}
    page_idx = col.get("page", 0)
    node_idx = col.get("node_id", 1)
    cat_idx = col.get("category", 2)
    status_idx = col.get("status")
    key_idx = col.get("key_event")
    notes_idx = col.get("notes")

    def _cell(cells: list[str], idx: int | None, default: str = "") -> str:
        if idx is None or idx >= len(cells):
            return default
        return cells[idx]

    for line in lines[2:]:  # skip header + separator row
        cells = [c.strip() for c in line.strip("|").split("|")]
        page = _cell(cells, page_idx)
        if not page:
            continue
        try:
            status_val = _cell(cells, status_idx, "fresh").lower() or "fresh"
            key_raw = _cell(cells, key_idx).lower()
            flow = ProjectFlow(
                page=page,
                node_id=_cell(cells, node_idx),
                category=_cell(cells, cat_idx),
                status=status_val,
                is_key_event=key_raw in {"yes", "true", "x", "✓", "⭐"},
                notes=_cell(cells, notes_idx),
            )
            flows.append(flow)
        except ValidationError as e:
            logger.warning("skipping malformed flow row %r: %s", line, e)
    return flows


def _check_version(fm: dict, name: str) -> dict:
    schema_version = fm.get("schema_version", 1)
    if schema_version < PROJECT_CONTEXT_SCHEMA_VERSION:
        fm["schema_version"] = PROJECT_CONTEXT_SCHEMA_VERSION
    if schema_version > PROJECT_CONTEXT_SCHEMA_VERSION:
        raise ValueError(
            f"{name} has schema_version={schema_version}, newer than the "
            f"{PROJECT_CONTEXT_SCHEMA_VERSION} this server supports. Refusing to read it: "
            f"parsing would silently drop the fields this server does not know and write "
            f"that loss back. Update the astra-mobile-method plugin."
        )
    return fm


def _parse_manifest_file(path: Path) -> ProjectContext:
    """project.json (current) or <slug>.md with YAML frontmatter (pm-assistant-mcp, read for migration)."""
    if path.suffix == ".json":
        fm = json.loads(path.read_text(encoding="utf-8"))
        fm.pop("$schema", None)
        return ProjectContext.model_validate(_check_version(fm, f"{path.parent.name}/{path.name}"))
    return _parse_legacy_markdown(path)


def _parse_legacy_markdown(path: Path) -> ProjectContext:
    raw = path.read_text(encoding="utf-8")
    m = _FRONTMATTER_RE.match(raw)
    if not m:
        raise ValueError(f"{path} has no YAML frontmatter")
    fm_text, body = m.group(1), m.group(2)
    fm = yaml.safe_load(fm_text) or {}

    schema_version = fm.get("schema_version", 1)
    # v3 -> v4 turned flows[].key_event from one event name into a list, because
    # the Key Event is often a union of paths and the single field could not hold
    # one — a skill that found the union cleared the field rather than write it
    # wrong. v2 -> v3 added analytics.migration, analytics.amplitude.{revenue, outcomes,
    # org_slug}, monetization revenue figures and tech_stack.messaging. Every one
    # is optional, so an older file needs no rewriting — only the stamp moves, so
    # that a server too old to know these fields refuses the file instead of
    # parsing it, dropping them, and writing the loss back.
    if schema_version < PROJECT_CONTEXT_SCHEMA_VERSION:
        fm["schema_version"] = PROJECT_CONTEXT_SCHEMA_VERSION
        schema_version = PROJECT_CONTEXT_SCHEMA_VERSION
    if schema_version > PROJECT_CONTEXT_SCHEMA_VERSION:
        raise ValueError(
            f"{path.name} has schema_version={schema_version}, newer than the "
            f"{PROJECT_CONTEXT_SCHEMA_VERSION} this server supports. Refusing to read it: "
            f"parsing would silently drop the fields this server does not know and write "
            f"that loss back. Update the astra-mobile-method plugin."
        )

    notes_section = _extract_notes(body)
    # Flows: YAML frontmatter is authoritative (supports nested `screens`).
    # Fall back to parsing the markdown table for legacy manifests written
    # before v0.3.3 that stored flows only as a table.
    if not fm.get("flows"):
        flows_section = _extract_section(body, _FLOWS_HEADING_RE)
        fm["flows"] = [f.model_dump() for f in _parse_flows_section(flows_section)]
    fm["notes_markdown"] = notes_section

    return ProjectContext.model_validate(fm)


def _render_manifest_file(ctx: ProjectContext) -> dict[str, Any]:
    """ProjectContext -> the dict written to project.json.

    Derived from the model, never hand-listed: a hand-written key list silently drops any field
    added later (that happened twice in pm-assistant-mcp). "$schema" points at the JSON Schema
    written next to the data, so an agent opening the file can look up what each field means.
    """
    data: dict[str, Any] = {"$schema": f"../{storage.SHARED}/{storage.SCHEMA_FILE}"}
    data.update(ctx.model_dump(mode="json", exclude_none=True))
    return data


def _write_manifest(path: Path, ctx: ProjectContext) -> None:
    storage.write_json_atomic(path, _render_manifest_file(ctx))
    try:
        storage.write_json_atomic(storage.shared_dir() / storage.SCHEMA_FILE, ProjectContext.model_json_schema())
    except OSError:  # the schema is a convenience; never fail a save over it
        pass


def _staleness_days(ctx: ProjectContext) -> int | None:
    ts = ctx.figma.last_refreshed_at
    if not ts:
        return None
    try:
        d = datetime.fromisoformat(ts).date() if "T" in ts else date.fromisoformat(ts)
    except ValueError:
        return None
    return (date.today() - d).days


def register_project_context_tools(mcp: FastMCP) -> None:
    try:
        copied = storage.migrate_legacy(_parse_legacy_markdown, _render_manifest_file)
        if copied:
            logger.info("migrated from ~/.claude-pm-data: %s", copied)
    except Exception as e:  # migration problems must never stop the server
        logger.warning("legacy migration skipped: %s", e)

    @mcp.tool()
    def list_project_contexts() -> str:
        """List all project context manifests in `~/.claude-astraler-pm/` (one folder per project).

        Returns a markdown list: slug, app name, staleness (days since last Figma refresh),
        and the manifest file path. Use this at session start to know which apps have context.
        """
        slugs = storage.project_slugs()
        if not slugs:
            return (
                f"No projects yet in `{storage.data_root()}`.\n"
                f"Run `/astra-mobile-project-init <app>` to create the first one."
            )
        files = [_manifest_path(x) for x in slugs]
        lines = [f"Available project contexts ({len(files)}):\n"]
        for f in files:
            try:
                ctx = _parse_manifest_file(f)
                stale = _staleness_days(ctx)
                stale_str = f"{stale}d" if stale is not None else "never"
                lines.append(f"- **{ctx.app.slug}** — {ctx.app.name} (last refreshed: {stale_str}) → `{f}`")
            except Exception as e:
                lines.append(f"- ⚠️  `{f.parent.name}/{f.name}` — could not parse: {e}")
        return "\n".join(lines)

    @mcp.tool()
    def get_project_context(input: GetProjectContextInput) -> str:
        """Load an app's project context manifest from `~/.claude-astraler-pm/<slug>/project.json`.

        Returns the full manifest as a structured markdown summary: every frontmatter
        section (app, figma, analytics incl. revenue config, monetization, team, OKRs,
        metrics targets, competitors, tech stack), the Flows table, and staleness in
        days since last Figma refresh. **Call this at session start whenever the PM mentions an app** —
        it replaces ad-hoc re-reading of Figma, re-asking for BigQuery datasets, etc.

        If the slug is missing, returns an error message instructing the PM to run
        `/astra-mobile-project-init <slug>`. If staleness > 30 days, emits a staleness warning
        in the output so the skill can proactively suggest `refresh`.
        """
        slug = input.slug.strip().lower()
        if not _slug_is_valid(slug):
            return f"❌ Invalid slug '{input.slug}'. Use lowercase letters, digits, hyphens."

        path = _manifest_path(slug)
        if not path.exists():
            return (
                f"❌ No project context for slug '{slug}' at `{path}`.\n"
                f"Available: call `list_project_contexts` to see what's there.\n"
                f"Create it: run `/astra-mobile-project-init {slug}`."
            )
        try:
            ctx = _parse_manifest_file(path)
        except Exception as e:
            return f"❌ Failed to parse `{path}`: {e}"

        stale = _staleness_days(ctx)
        stale_line = f"{stale} days" if stale is not None else "never refreshed"
        staleness_warning = ""
        if stale is not None and stale > 30:
            staleness_warning = (
                f"\n\n⚠️  **Stale:** last Figma refresh was {stale} days ago. "
                f"Suggest `/astra-mobile-project-init {slug} refresh` before trusting node IDs."
            )

        figma_block = ""
        if ctx.figma.files:
            figma_block = "\n".join(
                f"  - **{f.label}** ({'branch: ' + (f.branch_key or '') if f.is_branch else f.file_key}): {f.file_url}"
                for f in ctx.figma.files
            )
        else:
            figma_block = "  _(no Figma files configured)_"

        analytics_lines = []
        if ctx.analytics.amplitude and ctx.analytics.amplitude.project_id:
            analytics_lines.append(f"  - Amplitude project: `{ctx.analytics.amplitude.project_id}`")
        if ctx.analytics.bigquery and ctx.analytics.bigquery.dataset:
            bq = ctx.analytics.bigquery
            analytics_lines.append(
                f"  - BigQuery: `{bq.project or '<project?>'}.{bq.dataset}`"
                + (f" (events: `{bq.events_table}`)" if bq.events_table else "")
            )
        if ctx.analytics.ga4 and ctx.analytics.ga4.property_id:
            analytics_lines.append(f"  - GA4 property: `{ctx.analytics.ga4.property_id}`")
        rev = ctx.analytics.amplitude.revenue if ctx.analytics.amplitude else None
        if rev and rev.events:
            analytics_lines.append(
                f"  - Revenue events: {', '.join('`' + e + '`' for e in rev.events)}"
                + (f" — gross `{rev.revenue_property}`" if rev.revenue_property else "")
                + (f", net `{rev.net_revenue_property}`" if rev.net_revenue_property else "")
                + (f", filter `{rev.currency_property}` = {rev.currency_filter}" if rev.currency_filter else "")
                + (f", plan mix `{rev.period_property}`" if rev.period_property else "")
            )
            analytics_lines.append(
                "  - **Revenue is measurable — compute ARPPU / churn / trial-to-paid from these events "
                "for the period you are analysing. Do not use the static figures under Monetization.**"
            )
            if rev.refund_events:
                _how = (
                    "already negative — sum them straight" if rev.refund_sign == "negative"
                    else "positive — SUBTRACT them" if rev.refund_sign == "positive"
                    else "sign untested — test it with one query before summing"
                )
                analytics_lines.append(
                    f"  - Refund events: {', '.join('`' + e + '`' for e in rev.refund_events)} ({_how})"
                )
            else:
                analytics_lines.append(
                    "  - **No refund events configured.** Check `get_events` for refunds, chargebacks and "
                    "revocations before quoting any revenue figure — if none exist, record that; if some do, "
                    "every figure here is gross of refunds and must say so. See MEASURING-REVENUE.md Step 1."
                )
        mig = ctx.analytics.migration
        if mig and (mig.client_plateau or mig.client_start):
            analytics_lines.append(
                f"  - **Tracking migration ({mig.status or 'status unset'}):** "
                f"{mig.from_stack or '?'} → {mig.to_stack or '?'}"
            )
            if mig.client_start:
                analytics_lines.append(f"    - client SDK data starts `{mig.client_start}` — nothing exists before it")
            if mig.server_complete:
                analytics_lines.append(f"    - server-side events complete `{mig.server_complete}`")
            if mig.client_plateau:
                analytics_lines.append(
                    f"    - **client coverage plateaued `{mig.client_plateau}` — do NOT compare across this "
                    f"date, and read any step change before it as migration, not as a finding.** A ratio "
                    f"mixing server-side and client-side events before it measures SDK adoption, not behaviour."
                )
            if mig.notes:
                analytics_lines.append(f"    - {mig.notes}")
        for oc in (ctx.analytics.amplitude.outcomes if ctx.analytics.amplitude else []):
            analytics_lines.append(
                f"  - **Outcome — {oc.name}:** `{oc.event}` · `{oc.status_property}` "
                f"success={oc.success_values} failure={oc.failure_values} · "
                f"by {', '.join('`' + d + '`' for d in oc.entity_dimensions)}"
                + (f" · floor {oc.min_volume} attempts" if oc.min_volume else "")
            )
            if oc.value_aliases:
                analytics_lines.append(
                    f"    - **Merge these before ranking** ({len(oc.value_aliases)} aliases): "
                    + ", ".join(f"`{k}`→`{v}`" for k, v in list(oc.value_aliases.items())[:6])
                    + (" …" if len(oc.value_aliases) > 6 else "")
                )
            if oc.known_entities:
                analytics_lines.append(f"    - {len(oc.known_entities)} entities known, first-seen dates recorded (basis for \"new this month\")")
            if oc.market_absent:
                analytics_lines.append(f"    - **Absent from our data entirely:** {', '.join(oc.market_absent)}")
            if oc.notes:
                analytics_lines.append(f"    - {oc.notes}")
        analytics_block = "\n".join(analytics_lines) or "  _(no analytics configured)_"

        mon = ctx.monetization
        mon_lines = []
        if mon.primary_model:
            mon_lines.append(f"  - Model: {mon.primary_model}")
        if mon.price_points:
            mon_lines.append(f"  - Prices: {', '.join(mon.price_points)}")
        if mon.store_commission:
            mon_lines.append(f"  - Store commission: {mon.store_commission} (gross x (1 - this) = net)")
        measured = bool(rev and rev.events)
        static_figures = [
            ("ARPPU/month", mon.arppu_monthly),
            ("ARPU/month", mon.arpu_monthly),
            ("Subscriber churn/month", mon.subscriber_churn_monthly),
            ("Trial to paid", mon.trial_to_paid_rate),
        ]
        for label, value in static_figures:
            if value:
                suffix = " _(superseded — measure it)_" if measured else ""
                mon_lines.append(f"  - {label}: {value}{suffix}")
        if not measured and not any(v for _, v in static_figures):
            mon_lines.append(
                "  - _(no revenue figures, and no revenue events configured — anything "
                "priced off ARPPU can only be given as a break-even range)_"
            )
        mon_block = "\n".join(mon_lines) or "  _(no monetization configured)_"

        t = ctx.team
        team_lines = []
        if t.north_star:
            team_lines.append(f"  - North star: {t.north_star}")
        if t.pm:
            team_lines.append(f"  - PM: {t.pm}" + (f" — team of {t.size}" if t.size else ""))
        if t.jira_project:
            team_lines.append(f"  - Jira: `{t.jira_project}`" + (f" — {t.jira_project_url}" if t.jira_project_url else ""))
        if t.confluence_space:
            team_lines.append(f"  - Confluence: `{t.confluence_space}`" + (f" — {t.confluence_space_url}" if t.confluence_space_url else ""))
        if t.sprint_duration_weeks:
            team_lines.append(
                f"  - Sprint: {t.sprint_duration_weeks}w"
                + (f", {t.sprint_cadence}" if t.sprint_cadence else "")
                + (f", velocity {t.velocity_points}pt" if t.velocity_points else "")
                + (f", {t.estimation_scale}" if t.estimation_scale else "")
            )
        if ctx.okrs.okrs:
            team_lines.append(f"  - OKRs ({ctx.okrs.quarter or 'no quarter'}):")
            for o in ctx.okrs.okrs:
                team_lines.append(f"    - {o.objective}" + (f" — KRs: {'; '.join(o.key_results)}" if o.key_results else ""))
        team_block = "\n".join(team_lines) or "  _(no team context configured)_"

        mt = ctx.metrics_targets
        target_lines = [
            f"  - {label}: {value}"
            for label, value in (
                ("D1 retention", mt.d1_retention),
                ("D7 retention", mt.d7_retention),
                ("D30 retention", mt.d30_retention),
                ("Activation", mt.activation_rate),
                ("Crash-free", mt.crash_free_rate),
                ("Store rating", mt.app_store_rating),
            )
            if value
        ]
        targets_block = "\n".join(target_lines) or "  _(no targets set — a gate with no threshold cannot fail)_"

        comp_lines = []
        for c in ctx.competitors.competitors:
            comp_lines.append(f"  - **{c.name}**" + (f" — {c.differentiator}" if c.differentiator else ""))
            store = " · ".join(u for u in (c.app_store_url, c.play_store_url) if u)
            if store:
                comp_lines.append(f"    - {store}")
        if ctx.competitors.main_differentiator:
            comp_lines.append(f"  - _Ours:_ {ctx.competitors.main_differentiator}")
        comp_block = "\n".join(comp_lines) or "  _(no competitors tracked)_"

        ts = ctx.tech_stack
        stack_lines = [
            f"  - {label}: {value}"
            for label, value in (
                ("Frontend", ts.frontend),
                ("Backend", ts.backend),
                ("Analytics", ts.analytics),
                ("Messaging / campaigns", ts.messaging),
                ("Campaign spec", ts.messaging_spec),
                ("CI/CD", ts.ci_cd),
                ("Crash reporting", ts.crash_reporting),
            )
            if value
        ]
        stack_block = "\n".join(stack_lines) or "  _(no tech stack recorded)_"

        flow_rows = []
        for f in ctx.flows:
            key_mark = ""
            if f.is_key_event:
                if f.key_event:
                    parts = " OR ".join(
                        f"`{k.event}`" + (f" where {k.filter}" if k.filter else "")
                        for k in f.key_event
                    )
                    key_mark = f" ⭐ KEY EVENT: {parts}"
                else:
                    key_mark = " ⭐ KEY EVENT — **but no event name recorded, so nothing can query it**"
            stale_mark = "" if f.status == "fresh" else f" _({f.status})_"
            flow_rows.append(
                f"  - **{f.page}** [{f.category}] → `{f.node_id}`{key_mark}{stale_mark}"
                + (f" — {f.notes}" if f.notes else "")
            )
        flows_block = "\n".join(flow_rows) or "  _(no flows discovered — run `/astra-mobile-project-init {slug} refresh`)_"

        if ctx.blocked_analyses:
            _ba = sorted(ctx.blocked_analyses, key=lambda b: (-b.hit_count, b.missing))
            blocked_block = "\n".join(
                f"  - **{b.missing}** — blocked {b.hit_count}x"
                + (f" ({', '.join(b.blocked_skills)})" if b.blocked_skills else "")
                + (f"\n    - question: {b.question}" if b.question else "")
                + (f"\n    - {b.notes}" if b.notes else "")
                + (f"\n    - first seen {b.first_seen}" if b.first_seen else "")
                for b in _ba
            )
        else:
            blocked_block = "  _(none recorded)_"

        if ctx.stage in PRE_LAUNCH_STAGES:
            stage_line = (
                f"\n**Stage:** {ctx.stage} (pre-launch). Missing Figma, analytics or a tracker is "
                "expected at this stage: say it once if it limits the answer, don't flag it as a gap "
                "or ask for it."
            )
        elif ctx.stage:
            stage_line = f"\n**Stage:** {ctx.stage}"
        else:
            stage_line = "\n**Stage:** not set (treated as growth, a live app)"
        today = date.today().isoformat()
        if ctx.waiting_on:
            waiting_block = "\n".join(
                f"  - **{w.what}**"
                + (f" (from {w.who})" if w.who else "")
                + (f", since {w.since}" if w.since else "")
                + (f", expected {w.expected}" if w.expected else "")
                + (" ⚠️ overdue" if w.expected and w.expected < today else "")
                + (f"\n    - {w.notes}" if w.notes else "")
                for w in ctx.waiting_on
            )
        else:
            waiting_block = "  _(nothing)_"

        return (
            f"# Project Context: {ctx.app.name} (`{ctx.app.slug}`)\n"
            + stage_line + "\n\n"
            f"**Platforms:** {', '.join(ctx.app.platforms) or '?'}"
            + (f" — iOS: `{ctx.app.bundle_id_ios}`" if ctx.app.bundle_id_ios else "")
            + (f" — Android: `{ctx.app.bundle_id_android}`" if ctx.app.bundle_id_android else "")
            + (f"\n**Category:** {ctx.app.category}" if ctx.app.category else "")
            + f"\n**Last Figma refresh:** {stale_line}\n\n"
            f"## Waiting On ({len(ctx.waiting_on)})\n{waiting_block}\n\n"
            f"## Figma Files\n{figma_block}\n\n"
            f"## Analytics\n{analytics_block}\n\n"
            f"## Monetization\n{mon_block}\n\n"
            f"## Team & OKRs\n{team_block}\n\n"
            f"## Metrics Targets\n{targets_block}\n\n"
            f"## Competitors\n{comp_block}\n\n"
            f"## Tech Stack\n{stack_block}\n\n"
            f"## Flows ({len(ctx.flows)})\n{flows_block}\n\n"
            f"## Blocked Analyses ({len(ctx.blocked_analyses)})\n{blocked_block}\n\n"
            f"## PM Notes\n{ctx.notes_markdown or '_(empty)_'}"
            f"{staleness_warning}\n\n"
            f"---\n_Source: `{path}` (schema_version={ctx.schema_version})_"
        )

    def _list_matches(items: list, criteria: Any) -> list[int]:
        """Indices of list elements matching `criteria`.

        A dict matches element-wise against the element's fields; strings match
        case-insensitively on substring, so a caller can name an entry by a
        recognisable phrase instead of reproducing a paragraph verbatim.
        Anything else matches the element directly, for lists of scalars.
        """
        out: list[int] = []
        for i, item in enumerate(items):
            if not isinstance(criteria, dict):
                if isinstance(item, str) and isinstance(criteria, str):
                    if criteria.lower() in item.lower():
                        out.append(i)
                elif item == criteria:
                    out.append(i)
                continue
            if isinstance(item, BaseModel):
                d = item.model_dump(warnings=False)
            elif isinstance(item, dict):
                d = item
            else:
                continue
            ok = True
            for k, v in criteria.items():
                if k not in d:
                    ok = False
                    break
                cur = d[k]
                if isinstance(cur, str) and isinstance(v, str):
                    if v.lower() not in cur.lower():
                        ok = False
                        break
                elif cur != v:
                    ok = False
                    break
            if ok:
                out.append(i)
        return out

    @mcp.tool()
    def update_project_context(slug: str, updates: dict[str, Any]) -> str:
        """Change specific fields in a manifest without rewriting the whole thing.

        `save_project_context` takes a complete ProjectContext and replaces the
        file, so a caller wanting to add one field must load, reconstruct and
        write back everything else — and anything it fails to carry through is
        lost silently. That is a real deterrent: a skill that had found seven
        new value aliases declined to save them rather than risk a manifest
        holding pages of hand-written context.

        `updates` maps dotted paths to values, and only those paths change:

            {"analytics.amplitude.org_slug": "kainsuite"}
            {"analytics.amplitude.outcomes[0].value_aliases": {"X series": "X"}}
            {"competitors.competitors[2].last_observed": "2026-08-20: ..."}

        A dict value on a dict field MERGES into it, so adding aliases keeps the
        existing ones. Everything else replaces. List elements are addressed by
        index.

        `path[+]` APPENDS to a list instead of replacing it:

            {"blocked_analyses[+]": {"missing": "...", "hit_count": 1}}
            {"blocked_analyses[+]": [{...}, {...}]}
            {"analytics.amplitude.revenue.refund_events[+]": "Chargeback"}

        Prefer it to rewriting a whole list. Rewriting clobbers anything another
        run added in between — `blocked_analyses` in particular accumulates across
        runs, so a full-list write is the one operation guaranteed to lose the
        entries it exists to collect. Appending only adds, so a concurrent write
        elsewhere in the list survives.

        `path[=]` UPDATES one list element selected by CONTENT, and `path[-]`
        REMOVES one:

            {"blocked_analyses[=]": {"where": {"missing": "print SUCCEEDED"},
                                     "set": {"hit_count": 5}}}
            {"blocked_analyses[-]": {"missing": "no control arm on the paywall"}}

        `where` matches field-by-field; strings match case-insensitively on
        substring, so name an entry by a recognisable phrase rather than
        reproducing it. Both refuse unless EXACTLY ONE element matches — an
        ambiguous or stale selector errors and nothing is written.

        Prefer these to `path[N]`. Indices shift as other runs append, so an
        index captured a moment ago can address a different entry by the time
        it is used, and the write lands on a neighbour with no error.

        Appending does not deduplicate: read the list first to decide between
        appending a new entry, updating an existing one with `[=]`, and removing
        a superseded one with `[-]`. A correction that leaves the wrong entry in
        place is not a correction — the list ends up asserting both.
        """
        slug = slug.strip().lower()
        if not _slug_is_valid(slug):
            return f"❌ Invalid slug '{slug}'."
        path = _manifest_path(slug)
        if not path.exists():
            return f"❌ No project context for '{slug}' at `{path}`. Run `/astra-mobile-project-init {slug}`."
        try:
            ctx = _parse_manifest_file(path)
        except Exception as e:
            return f"❌ Failed to parse `{path}`: {e}"

        applied, failed = [], []
        for dotted, value in updates.items():
            target = ctx
            try:
                parts = dotted.split(".")
                for seg in parts[:-1]:
                    m = re.fullmatch(r"([A-Za-z_][A-Za-z0-9_]*)\[(\d+)\]", seg)
                    target = getattr(target, m.group(1))[int(m.group(2))] if m else getattr(target, seg)
                    if target is None:
                        raise ValueError(f"`{seg}` is not set — create it with save_project_context first")
                last = parts[-1]
                app = re.fullmatch(r"([A-Za-z_][A-Za-z0-9_]*)\[\+\]", last)
                if app:
                    current = getattr(target, app.group(1))
                    if not isinstance(current, list):
                        raise ValueError(f"`{app.group(1)}` is not a list — [+] only appends to lists")
                    items = value if isinstance(value, list) else [value]
                    setattr(target, app.group(1), current + items)
                    applied.append(f"{dotted} (+{len(items)}, {len(current) + len(items)} total)")
                    continue
                # Addressing a list element by INDEX is how this manifest got a
                # block blanked once already: indices shift as runs append, and
                # the wrong neighbour is overwritten silently. `[=]` and `[-]`
                # address by content and refuse unless exactly one element
                # matches, so an ambiguous or stale selector errors instead of
                # hitting something else.
                sel = re.fullmatch(r"([A-Za-z_][A-Za-z0-9_]*)\[([=-])\]", last)
                if sel:
                    name, op = sel.group(1), sel.group(2)
                    current = getattr(target, name)
                    if not isinstance(current, list):
                        raise ValueError(f"`{name}` is not a list — [{op}] only works on lists")
                    criteria = value.get("where") if (op == "=" and isinstance(value, dict)) else value
                    if op == "=" and not (isinstance(value, dict) and "where" in value and "set" in value):
                        raise ValueError(
                            f"`{name}[=]` needs {{'where': {{...}}, 'set': {{...}}}} — "
                            f"`where` selects exactly one element, `set` merges into it"
                        )
                    hits = _list_matches(current, criteria)
                    if len(hits) != 1:
                        preview = ", ".join(str(h) for h in hits[:8]) or "none"
                        raise ValueError(
                            f"`{name}[{op}]` needs exactly one match, found {len(hits)} "
                            f"(indices: {preview}). Narrow the selector; nothing was written."
                        )
                    i = hits[0]
                    if op == "-":
                        setattr(target, name, [e for j, e in enumerate(current) if j != i])
                        applied.append(f"{dotted} (removed 1, {len(current) - 1} left)")
                    else:
                        elem = current[i]
                        base = elem.model_dump(warnings=False) if isinstance(elem, BaseModel) else dict(elem)
                        merged = {**base, **value["set"]}
                        new_elem = type(elem).model_validate(merged) if isinstance(elem, BaseModel) else merged
                        setattr(target, name, [new_elem if j == i else e for j, e in enumerate(current)])
                        applied.append(f"{dotted} (updated index {i}, {len(value['set'])} field(s))")
                    continue
                m = re.fullmatch(r"([A-Za-z_][A-Za-z0-9_]*)\[(\d+)\]", last)
                if m:
                    getattr(target, m.group(1))[int(m.group(2))] = value
                else:
                    current = getattr(target, last)
                    if isinstance(current, dict) and isinstance(value, dict):
                        merged = {**current, **value}
                        setattr(target, last, merged)
                        applied.append(f"{dotted} (+{len(set(value) - set(current))} new, {len(merged)} total)")
                        continue
                    # A dict written onto a MODEL-typed field used to replace the
                    # model wholesale. Every field the caller did not mention became
                    # None, validation passed because they are all Optional, and the
                    # block rendered as `{}` — silent total loss reported as success.
                    # It destroyed a migration block holding client_plateau, the
                    # boundary every comparison guard reads, plus the notes that
                    # carried two hard-won measurement rules. Merge instead, and
                    # refuse keys the model does not define so an invented
                    # sub-field errors here rather than vanishing in validation.
                    if isinstance(current, BaseModel) and isinstance(value, dict):
                        known = set(type(current).model_fields)
                        unknown = [k for k in value if k not in known]
                        if unknown:
                            raise ValueError(
                                f"`{type(current).__name__}` has no field(s) "
                                f"{', '.join(sorted(unknown))}. Known fields: "
                                f"{', '.join(sorted(known))}. Nothing was written to `{dotted}`."
                            )
                        merged_model = type(current).model_validate(
                            {**current.model_dump(warnings=False), **value}
                        )
                        setattr(target, last, merged_model)
                        applied.append(f"{dotted} ({len(value)} field(s) merged, {len(known)} kept)")
                        continue
                    setattr(target, last, value)
                applied.append(dotted)
            except Exception as e:
                failed.append(f"{dotted} — {e}")

        if not applied:
            return "❌ Nothing applied.\n" + "\n".join(f"  - {f}" for f in failed)

        # Re-validate and keep the coerced result. setattr accepts a raw dict on a
        # model-typed field, which round-trips by luck and warns on serialize;
        # validating back into a ProjectContext turns those into real objects
        # before anything is rendered.
        try:
            ctx = ProjectContext.model_validate(ctx.model_dump(warnings=False))
        except ValidationError as e:
            return f"❌ Update would make the manifest invalid, nothing written:\n{e}"

        _write_manifest(path, ctx)
        out = [f"✅ Updated `{path}`", ""] + [f"  - {a}" for a in applied]
        if failed:
            out += ["", "⚠️  Not applied:"] + [f"  - {f}" for f in failed]
        out += ["", f"Untouched: {len(ctx.flows)} flows, {len(ctx.notes_markdown)} chars of notes."]
        return "\n".join(out)

    @mcp.tool()
    def save_project_context(input: SaveProjectContextInput) -> str:
        """Save or update a project context manifest. Writes to `~/.claude-astraler-pm/<slug>/project.json`.

        Use this from the `/astra-mobile-project-init` skill after discovering Figma flows and collecting
        app info from the PM. Pass `overwrite=True` to replace an existing manifest.

        If the target file exists and `overwrite=False`, returns an error without touching
        the file. Always writes atomically (tmp file + rename). Returns the final path on
        success so the skill can surface it to the PM.
        """
        ctx = input.context
        slug = ctx.app.slug
        if not _slug_is_valid(slug):
            return f"❌ Invalid slug '{slug}'. Use lowercase letters, digits, hyphens (max 64 chars)."

        path = _manifest_path(slug)
        if path.exists() and not input.overwrite:
            return (
                f"❌ Manifest already exists at `{path}`. "
                f"Pass `overwrite=true` to replace, or choose a different slug."
            )

        # Refuse to blank out notes that exist on disk. The PM's notes are the
        # one part of the manifest no tool can regenerate, and the failure mode
        # is silent: a parse bug returns an empty string, the save reports
        # success with the right flow count, and the loss is invisible until
        # someone goes looking for a note that is no longer there.
        if path.exists() and not (ctx.notes_markdown or "").strip():
            try:
                existing_notes = json.loads(path.read_text(encoding="utf-8")).get("notes_markdown", "")
            except Exception:
                existing_notes = ""
            if existing_notes.strip():
                return (
                    f"❌ Refusing to save: `{path}` has {len(existing_notes.splitlines())} lines "
                    f"of PM Notes and the context being saved has none. Load the manifest with "
                    f"`get_project_context` first and carry `notes_markdown` through, or edit the "
                    f"file directly if you really mean to clear the notes."
                )

        if not ctx.figma.last_refreshed_at:
            ctx.figma.last_refreshed_at = date.today().isoformat()

        try:
            _write_manifest(path, ctx)
        except OSError as e:
            return f"❌ Could not write `{path}`: {e}"

        action = "Updated" if input.overwrite else "Created"
        return (
            f"✅ {action} project context at `{path}`\n\n"
            f"- App: {ctx.app.name} (`{slug}`)\n"
            f"- Figma files: {len(ctx.figma.files)}\n"
            f"- Flows: {len(ctx.flows)}\n"
            f"- Schema version: {ctx.schema_version}"
        )
