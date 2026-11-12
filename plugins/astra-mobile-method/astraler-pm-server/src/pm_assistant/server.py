"""PM Assistant MCP Server - Mobile PM tools that complement the product-management plugin.

Architecture:
  - FastMCP tools (this server): computation-heavy tasks (stats, parsing, vector search)
  - Plugin skills (/slash commands): workflow guides and frameworks for Claude

Tools provided:
  - plan_sprint: Sprint capacity planning with backlog prioritization
  - analyze_ab_test: A/B test statistical significance analysis
  - analyze_app_reviews: App Store review analysis framework
  - analyze_aso_keywords: ASO keyword gap analysis
  - generate_release_notes: Multi-audience release notes generation
  - export_taxonomy_to_xlsx: Data taxonomy export into Amplitude xlsx template
  - get_project_context / list_project_contexts / save_project_context: Per-app manifest
  - ga4_list_properties / ga4_run_report / ga4_run_realtime_report /
    ga4_get_property_details / ga4_get_custom_dimensions_and_metrics: GA4 Analytics API
    (replaces external analytics-mcp package — requires `gcloud auth application-default login`)
"""

import logging

from fastmcp import FastMCP

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(name)s] %(levelname)s: %(message)s",
)
logger = logging.getLogger("pm-assistant")

mcp = FastMCP("Astraler PM")

from pm_assistant.tools.sprint import register_sprint_tools
from pm_assistant.tools.app_reviews import register_app_review_tools
from pm_assistant.tools.release_notes import register_release_notes_tools
from pm_assistant.tools.aso import register_aso_tools
from pm_assistant.tools.ab_test import register_ab_test_tools
from pm_assistant.tools.taxonomy_export import register_taxonomy_export_tools
from pm_assistant.tools.project_context import register_project_context_tools
from pm_assistant.tools.ga4 import register_ga4_tools
from pm_assistant.tools.app_store_connect import register_app_store_connect_tools
from pm_assistant.tools.app_store_analytics import register_app_store_analytics_tools
from pm_assistant.tools.app_store_write import register_app_store_write_tools
from pm_assistant.tools.app_store_sales import register_app_store_sales_tools

register_sprint_tools(mcp)
register_app_review_tools(mcp)
register_release_notes_tools(mcp)
register_aso_tools(mcp)
register_ab_test_tools(mcp)
register_taxonomy_export_tools(mcp)
register_project_context_tools(mcp)
register_ga4_tools(mcp)
register_app_store_connect_tools(mcp)
register_app_store_analytics_tools(mcp)
register_app_store_write_tools(mcp)
register_app_store_sales_tools(mcp)

logger.info("PM Assistant MCP server initialized with %d tools", len(mcp._tool_manager._tools))


def main():
    mcp.run()


if __name__ == "__main__":
    main()
