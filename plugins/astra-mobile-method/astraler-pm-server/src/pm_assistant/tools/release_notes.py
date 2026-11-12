"""Release Notes Generator tool — multi-audience release notes for mobile apps."""

import logging

from fastmcp import FastMCP

from pm_assistant.template_engine import get_template
from pm_assistant.models.schemas import ReleaseNotesInput

logger = logging.getLogger("pm-assistant.release_notes")


def register_release_notes_tools(mcp: FastMCP) -> None:
    """Register release notes generation tools."""

    @mcp.tool()
    def generate_release_notes(input: ReleaseNotesInput) -> str:
        """Generate release notes for a mobile app version.

        Produces release notes tailored to the target audience:
        - app_store: Concise, user-friendly, suitable for App Store / Play Store
        - internal: Technical details for the internal team and QA
        - public: Public changelog for blog or website

        Output: Markdown release notes ready to publish or share internally.
        """
        template = get_template("release_notes.md.j2")

        features = [c for c in input.changes if c.type == "feature"]
        fixes = [c for c in input.changes if c.type == "fix"]
        improvements = [c for c in input.changes if c.type == "improvement"]

        context = {
            "version": input.version,
            "platform": input.platform,
            "changes": input.changes,
            "features": features,
            "fixes": fixes,
            "improvements": improvements,
            "audience": input.audience,
            "total_changes": len(input.changes),
        }

        return template.render(**context)
