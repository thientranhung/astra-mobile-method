"""ASO Keywords Analysis tool — keyword gap analysis for App Store Optimization."""

import json
import logging

from fastmcp import FastMCP

from pm_assistant.template_engine import get_template
from pm_assistant.models.schemas import ASOInput

logger = logging.getLogger("pm-assistant.aso")


def register_aso_tools(mcp: FastMCP) -> None:
    """Register ASO keyword analysis tools."""

    @mcp.tool()
    def analyze_aso_keywords(input: ASOInput) -> str:
        """Analyze ASO keywords to optimize App Store and Google Play rankings.

        Compares current keywords with competitor keywords, identifies
        keyword gaps, and suggests ASO strategy per target market.

        Supports AppTweak JSON data import for deeper analysis of
        search volume, difficulty, and ranking potential.

        Output: Markdown report with keyword gaps, market-specific
        priorities, and ranking improvement recommendations.
        """
        template = get_template("aso_report.md.j2")

        current_set = set(kw.lower() for kw in input.current_keywords)
        competitor_set = set(kw.lower() for kw in input.competitor_keywords)

        keyword_gaps = sorted(competitor_set - current_set)
        unique_keywords = sorted(current_set - competitor_set)
        shared_keywords = sorted(current_set & competitor_set)

        # Parse apptweak_data JSON if provided
        apptweak_parsed = None
        if input.apptweak_data:
            try:
                apptweak_parsed = json.loads(input.apptweak_data)
            except (json.JSONDecodeError, ValueError):
                apptweak_parsed = None

        context = {
            "app_name": input.app_name,
            "current_keywords": input.current_keywords,
            "competitor_keywords": input.competitor_keywords,
            "target_markets": input.target_markets,
            "keyword_gaps": keyword_gaps,
            "unique_keywords": unique_keywords,
            "shared_keywords": shared_keywords,
            "apptweak_data": apptweak_parsed,
            "has_apptweak": apptweak_parsed is not None,
            "total_current": len(input.current_keywords),
            "total_competitor": len(input.competitor_keywords),
            "total_gaps": len(keyword_gaps),
        }

        return template.render(**context)
