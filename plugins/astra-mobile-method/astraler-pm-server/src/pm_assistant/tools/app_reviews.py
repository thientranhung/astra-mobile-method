"""App Review Analyzer tool — structured analysis of App Store / Play Console reviews."""

import logging

from fastmcp import FastMCP

from pm_assistant.template_engine import get_template
from pm_assistant.models.schemas import AppReviewInput

logger = logging.getLogger("pm-assistant.app_reviews")


def register_app_review_tools(mcp: FastMCP) -> None:
    """Register app review analysis tools."""

    @mcp.tool()
    def analyze_app_reviews(input: AppReviewInput) -> str:
        """Analyze app store reviews to extract PM insights.

        Structures review data and provides a framework for analysis:
        - Sentiment analysis (positive / negative / neutral)
        - Top pain points and frequently mentioned bugs
        - Feature requests from users
        - Common UX issues
        - iOS vs Android feedback comparison (if available)

        Focus: all, bugs, feature_requests, ux, or sentiment.

        Note: This tool structures data and provides the framework;
        Claude performs the actual analysis based on review content.
        """
        template = get_template("app_review_analysis.md.j2")

        context = {
            "reviews": input.reviews,
            "app_name": input.app_name or "App",
            "platform": input.platform,
            "focus": input.focus,
        }

        return template.render(**context)
