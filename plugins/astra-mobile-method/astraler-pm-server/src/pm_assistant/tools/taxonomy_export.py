"""Data Taxonomy xlsx export — writes events, event properties, and user properties
into the Amplitude Events & Properties Template, preserving template defaults."""

import logging
import re
import tempfile
from datetime import datetime
from pathlib import Path

from fastmcp import FastMCP
from openpyxl import load_workbook

from pm_assistant.models.schemas import TaxonomyExportInput

logger = logging.getLogger("pm-assistant.taxonomy_export")

_TEMPLATE_PATH = Path(__file__).parent.parent / "templates" / "amplitude_taxonomy_template.xlsx"

# Default output = system temp dir. The assistant is expected to read the file
# from the returned path and move/copy it into the current Project folder using
# its own file tools (MCP server can't know which Project is active).
_DEFAULT_EXPORT_DIR = Path(tempfile.gettempdir()) / "pm-assistant-taxonomy"

_EVENTS_SHEET = "Amplitude Events"
_EVENT_PROPS_SHEET = "Event Properties"
_USER_PROPS_SHEET = "User Properties"

# Expected header rows — must match amplitude_taxonomy_template.xlsx AND the
# field order in schemas.TaxonomyEvent/EventProperty/UserProperty. Verified at
# module load so template drift is caught immediately, not at the next export.
_EXPECTED_HEADERS = {
    _EVENTS_SHEET: (
        "Category", "Event Name (Display)", "Scope", "Ingested Name", "Source",
        "Trigger Description", "Event Properties", "User Properties to Set",
        "Implementation Notes",
    ),
    _EVENT_PROPS_SHEET: (
        "Property Name", "Ingested Name", "Scope", "Data Type", "Description",
        "Sample Values", "Used By Events",
    ),
    _USER_PROPS_SHEET: (
        "Property Name", "Ingested Name", "Source", "Scope", "Data Type",
        "Description", "Sample Values", "Set By Events",
    ),
}


def _slugify(name: str) -> str:
    slug = re.sub(r"[^\w\s-]", "", name.strip().lower())
    slug = re.sub(r"[\s-]+", "_", slug)
    return slug or "feature"


def _numbered_list(items: list[str]) -> str:
    if not items:
        return ""
    return "\n".join(f"{i + 1}. {item}" for i, item in enumerate(items))


def _comma_list(items: list[str]) -> str:
    return ", ".join(items) if items else ""


def register_taxonomy_export_tools(mcp: FastMCP) -> None:
    @mcp.tool()
    def export_taxonomy_to_xlsx(input: TaxonomyExportInput) -> str:
        """Export a data taxonomy into the Amplitude Events & Properties Template xlsx.

        Loads the bundled template (which already contains SDK defaults, system fields,
        BigQuery schema, naming conventions, etc.), appends the provided events, event
        properties, and user properties to their respective output sheets, and saves to
        `<output_dir>/taxonomy_<feature>_<timestamp>.xlsx`.

        Output: Path to the generated file and a row-count summary.
        """
        if not _TEMPLATE_PATH.exists():
            return f"❌ Template not found: {_TEMPLATE_PATH}"

        wb = load_workbook(_TEMPLATE_PATH)

        missing = [s for s in _EXPECTED_HEADERS if s not in wb.sheetnames]
        if missing:
            return f"❌ Template is missing sheets: {', '.join(missing)}"

        for sheet, expected in _EXPECTED_HEADERS.items():
            actual = tuple((c.value or "").strip() for c in wb[sheet][1][: len(expected)])
            if actual != expected:
                return (
                    f"❌ Template header drift in sheet '{sheet}'.\n"
                    f"  expected: {expected}\n"
                    f"  actual:   {actual}\n"
                    f"Update the bundled template and/or the schemas to match."
                )

        events_sheet = wb[_EVENTS_SHEET]
        for ev in input.events:
            events_sheet.append([
                ev.category,
                ev.event_name_display,
                ev.scope,
                ev.ingested_name,
                ev.source,
                ev.trigger_description,
                _numbered_list(ev.event_properties),
                _comma_list(ev.user_properties_to_set),
                ev.implementation_notes,
            ])

        ep_sheet = wb[_EVENT_PROPS_SHEET]
        for ep in input.event_properties:
            ep_sheet.append([
                ep.property_name,
                ep.ingested_name,
                ep.scope,
                ep.data_type,
                ep.description,
                _comma_list(ep.sample_values),
                _comma_list(ep.used_by_events),
            ])

        up_sheet = wb[_USER_PROPS_SHEET]
        for up in input.user_properties:
            up_sheet.append([
                up.property_name,
                up.ingested_name,
                up.source,
                up.scope,
                up.data_type,
                up.description,
                _comma_list(up.sample_values),
                _comma_list(up.set_by_events),
            ])

        _DEFAULT_EXPORT_DIR.mkdir(parents=True, exist_ok=True)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        out_file = _DEFAULT_EXPORT_DIR / f"taxonomy_{_slugify(input.feature_name)}_{timestamp}.xlsx"
        try:
            wb.save(out_file)
        except (PermissionError, OSError) as e:
            return f"❌ Could not write file {out_file}: {e}"

        return (
            f"✅ Taxonomy xlsx generated at temp path:\n  {out_file}\n\n"
            f"- {_EVENTS_SHEET}: +{len(input.events)} rows appended\n"
            f"- {_EVENT_PROPS_SHEET}: +{len(input.event_properties)} rows appended\n"
            f"- {_USER_PROPS_SHEET}: +{len(input.user_properties)} rows appended\n\n"
            f"Template defaults (SDK events, system fields, BigQuery schema, naming conventions) preserved.\n\n"
            f"NEXT STEP for the assistant: copy this file into the working directory as "
            f"`./pm-docs/data-taxonomy/<YYYY-MM-DD>-<feature-slug>.xlsx` (the temp path does not last), "
            f"then give the user that path."
        )
