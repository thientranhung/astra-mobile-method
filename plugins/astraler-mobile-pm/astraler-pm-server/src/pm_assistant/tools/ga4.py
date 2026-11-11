"""Google Analytics 4 (GA4) tools — direct integration via Google SDKs.

Replaces the separate `analytics-mcp` package (formerly spawned via `uvx
analytics-mcp` in the plugin's .mcp.json). Integrating here eliminates the
uvx/PATH reliability issues in Claude Desktop Cowork sandboxing and gives
team members one single `pm-assistant` MCP server for all tools.

Auth: Application Default Credentials (ADC). One-time setup per Mac:
    gcloud auth application-default login
    gcloud services enable analyticsadmin.googleapis.com analyticsdata.googleapis.com

Mirrors Google's official analytics-mcp tool surface (same tool names where
possible) so existing skills (weekly-report, first-product-analysis) work
unchanged — they just call `pm-assistant`'s tools instead of `uvx analytics-mcp`.
"""

from __future__ import annotations

import json
import logging
from typing import Any

from fastmcp import FastMCP
from google.analytics.admin_v1beta import AnalyticsAdminServiceClient
from google.analytics.data_v1beta import BetaAnalyticsDataClient
from google.analytics.data_v1beta.types import (
    DateRange,
    Dimension,
    Metric,
    RunReportRequest,
    RunRealtimeReportRequest,
)
from google.api_core.exceptions import GoogleAPIError
from google.protobuf.json_format import MessageToDict

logger = logging.getLogger("pm-assistant.ga4")


def _property_rn(property_id: str | int) -> str:
    """Normalize a GA4 property id to the API's resource-name form `properties/<id>`."""
    s = str(property_id).strip()
    if s.startswith("properties/"):
        return s
    return f"properties/{s}"


def _proto_to_dict(msg: Any) -> dict:
    return MessageToDict(msg._pb, preserving_proto_field_name=True) if hasattr(msg, "_pb") else dict(msg)


def _format_adc_error(e: Exception) -> str:
    hint = (
        "\n\n⚠️  Likely an Application Default Credentials (ADC) issue. Fix:\n"
        "  1. gcloud auth application-default login  (choose a GA4-authorized Google account)\n"
        "  2. gcloud services enable analyticsadmin.googleapis.com analyticsdata.googleapis.com\n"
        "  3. Restart Claude Code\n"
    )
    return f"❌ GA4 API error: {e}{hint}"


def register_ga4_tools(mcp: FastMCP) -> None:
    """Register GA4 tools with the MCP server."""

    @mcp.tool()
    def ga4_list_properties() -> str:
        """List all GA4 accounts and properties the authenticated user can access.

        Returns a JSON array of `{account: {name, display_name}, properties: [{name, display_name, property_id, ...}]}`.
        Call this first to pick a `property_id` for subsequent tools.
        """
        try:
            client = AnalyticsAdminServiceClient()
            result = []
            for summary in client.list_account_summaries():
                result.append(_proto_to_dict(summary))
            return json.dumps(result, indent=2, ensure_ascii=False)
        except GoogleAPIError as e:
            return _format_adc_error(e)

    @mcp.tool()
    def ga4_get_property_details(property_id: str) -> str:
        """Get configuration details for a single GA4 property.

        Args:
            property_id: Numeric property id (e.g. "314874425") or resource name ("properties/314874425").
        """
        try:
            client = AnalyticsAdminServiceClient()
            prop = client.get_property(name=_property_rn(property_id))
            return json.dumps(_proto_to_dict(prop), indent=2, ensure_ascii=False)
        except GoogleAPIError as e:
            return _format_adc_error(e)

    @mcp.tool()
    def ga4_get_custom_dimensions_and_metrics(property_id: str) -> str:
        """List custom dimensions + metrics defined on a GA4 property.

        Use this to discover `customEvent:*` and `customUser:*` dimensions before running a report.

        Args:
            property_id: Numeric id or resource name.
        """
        try:
            client = AnalyticsAdminServiceClient()
            parent = _property_rn(property_id)
            dims = [_proto_to_dict(d) for d in client.list_custom_dimensions(parent=parent)]
            mets = [_proto_to_dict(m) for m in client.list_custom_metrics(parent=parent)]
            return json.dumps({"custom_dimensions": dims, "custom_metrics": mets},
                              indent=2, ensure_ascii=False)
        except GoogleAPIError as e:
            return _format_adc_error(e)

    @mcp.tool()
    def ga4_run_report(
        property_id: str,
        dimensions: list[str],
        metrics: list[str],
        date_ranges: list[dict],
        limit: int = 100,
        offset: int = 0,
    ) -> str:
        """Run a GA4 core report (Analytics Data API).

        Args:
            property_id: Numeric id or resource name.
            dimensions: List of dimension API names. Examples: ["country", "deviceCategory", "customEvent:user_type"].
            metrics: List of metric API names. Examples: ["activeUsers", "sessions", "eventCount", "totalRevenue"].
            date_ranges: List of {start_date, end_date} dicts. Dates in "YYYY-MM-DD" or "NdaysAgo" / "today" / "yesterday".
                Example: [{"start_date": "7daysAgo", "end_date": "yesterday"}]
            limit: Max rows to return (default 100, max 100000 per API).
            offset: Row offset for pagination (default 0).
        """
        try:
            client = BetaAnalyticsDataClient()
            req = RunReportRequest(
                property=_property_rn(property_id),
                dimensions=[Dimension(name=d) for d in dimensions],
                metrics=[Metric(name=m) for m in metrics],
                date_ranges=[
                    DateRange(
                        start_date=dr.get("start_date", "7daysAgo"),
                        end_date=dr.get("end_date", "yesterday"),
                    )
                    for dr in date_ranges
                ],
                limit=limit,
                offset=offset,
            )
            resp = client.run_report(req)
            return json.dumps(_proto_to_dict(resp), indent=2, ensure_ascii=False)
        except GoogleAPIError as e:
            return _format_adc_error(e)

    @mcp.tool()
    def ga4_run_realtime_report(
        property_id: str,
        dimensions: list[str],
        metrics: list[str],
        limit: int = 100,
    ) -> str:
        """Run a GA4 realtime report (Analytics Data API, last 30 minutes).

        Args:
            property_id: Numeric id or resource name.
            dimensions: List of realtime dimension names. Examples: ["country", "deviceCategory", "unifiedScreenName"].
            metrics: List of realtime metric names. Examples: ["activeUsers", "screenPageViews"].
            limit: Max rows (default 100).
        """
        try:
            client = BetaAnalyticsDataClient()
            req = RunRealtimeReportRequest(
                property=_property_rn(property_id),
                dimensions=[Dimension(name=d) for d in dimensions],
                metrics=[Metric(name=m) for m in metrics],
                limit=limit,
            )
            resp = client.run_realtime_report(req)
            return json.dumps(_proto_to_dict(resp), indent=2, ensure_ascii=False)
        except GoogleAPIError as e:
            return _format_adc_error(e)
