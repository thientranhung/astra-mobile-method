"""Sprint Planning tool — capacity-based sprint planning from backlog items."""

import logging

from fastmcp import FastMCP

from pm_assistant.template_engine import get_template
from pm_assistant.models.schemas import SprintPlanInput

logger = logging.getLogger("pm-assistant.sprint")




_PRIORITY_ORDER = {"high": 0, "medium": 1, "low": 2}


def register_sprint_tools(mcp: FastMCP) -> None:
    """Register sprint planning tools."""

    @mcp.tool()
    def plan_sprint(input: SprintPlanInput) -> str:
        """Plan a sprint from backlog items and team capacity.

        Sorts backlog by priority, selects items within capacity,
        calculates utilization %, flags dependency issues and
        high-priority items that don't fit.

        Output: Complete sprint plan with selected items, capacity breakdown,
        warnings, and deferred items list.
        """
        template = get_template("sprint_plan.md.j2")

        # Sort items by priority
        sorted_items = sorted(
            input.backlog_items,
            key=lambda x: _PRIORITY_ORDER.get(x.priority.lower(), 1),
        )

        # Select items until capacity is full
        selected = []
        deferred = []
        total_points = 0

        for item in sorted_items:
            if total_points + item.story_points <= input.team_capacity:
                selected.append(item)
                total_points += item.story_points
            else:
                deferred.append(item)

        # Calculate utilization
        utilization_pct = (
            round((total_points / input.team_capacity) * 100, 1)
            if input.team_capacity > 0
            else 0
        )

        # Flag dependency issues: check if any selected item depends on a deferred item
        deferred_titles = {item.title for item in deferred}
        dependency_warnings = []
        for item in selected:
            blocked_by = [dep for dep in item.dependencies if dep in deferred_titles]
            if blocked_by:
                dependency_warnings.append(
                    {"item": item.title, "blocked_by": blocked_by}
                )

        # Flag high-priority items that didn't fit
        unfit_high_priority = [
            item for item in deferred if item.priority.lower() == "high"
        ]

        # Build risk flags
        risk_flags = []
        if utilization_pct > 85:
            risk_flags.append(f"High utilization ({utilization_pct}%) — little buffer for unexpected work")
        for item in unfit_high_priority:
            risk_flags.append(f"High-priority item '{item.title}' ({item.story_points} SP) does not fit capacity")

        # Format dependency warnings as strings
        dep_warnings_str = []
        for w in dependency_warnings:
            dep_warnings_str.append(
                f"'{w['item']}' depends on '{', '.join(w['blocked_by'])}' (deferred)"
            )

        context = {
            "sprint_goal": input.sprint_goal,
            "sprint_duration_weeks": input.sprint_duration_weeks,
            "team_capacity": input.team_capacity,
            "selected_items": [
                {
                    "title": item.title,
                    "story_points": item.story_points,
                    "priority": item.priority,
                    "dependencies": item.dependencies,
                }
                for item in selected
            ],
            "excluded_items": [
                {
                    "title": item.title,
                    "story_points": item.story_points,
                    "priority": item.priority,
                }
                for item in deferred
            ],
            "total_points": total_points,
            "utilization": utilization_pct,
            "remaining": input.team_capacity - total_points,
            "risk_flags": risk_flags,
            "dependency_warnings": dep_warnings_str,
        }

        return template.render(**context)
