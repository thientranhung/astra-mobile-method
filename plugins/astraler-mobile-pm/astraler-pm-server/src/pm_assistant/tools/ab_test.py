"""A/B Test Analyzer tool — statistical significance analysis for A/B test results."""

import json
import logging
import math

from fastmcp import FastMCP

from pm_assistant.template_engine import get_template
from pm_assistant.models.schemas import ABTestInput

logger = logging.getLogger("pm-assistant.ab_test")


def _calculate_stats(test_data: dict) -> dict:
    """Calculate basic statistics from A/B test data."""
    stats = {}

    control = test_data.get("control", {})
    variant = test_data.get("variant", {})

    control_users = max(control.get("users", 0), 0)
    variant_users = max(variant.get("users", 0), 0)
    control_conversions = max(control.get("conversions", 0), 0)
    variant_conversions = max(variant.get("conversions", 0), 0)

    # Guard against impossible data
    control_conversions = min(control_conversions, control_users)
    variant_conversions = min(variant_conversions, variant_users)

    control_rate = (control_conversions / control_users) if control_users > 0 else 0
    variant_rate = (variant_conversions / variant_users) if variant_users > 0 else 0

    relative_lift = 0.0
    if control_rate > 0:
        relative_lift = ((variant_rate - control_rate) / control_rate) * 100

    # Z-score for two proportions
    z_score = 0.0
    if control_users > 0 and variant_users > 0:
        total = control_conversions + variant_conversions
        total_users = control_users + variant_users
        p_pooled = total / total_users if total_users > 0 else 0

        # Guard: p_pooled at 0 or 1 means no variance — can't compute significance
        if 0 < p_pooled < 1:
            se = math.sqrt(p_pooled * (1 - p_pooled) * (1 / control_users + 1 / variant_users))
            if se > 0:
                z_score = abs(variant_rate - control_rate) / se

    stats["control_rate"] = round(control_rate * 100, 2)
    stats["variant_rate"] = round(variant_rate * 100, 2)
    stats["relative_lift"] = round(relative_lift, 2)
    stats["z_score"] = round(z_score, 3)
    stats["control_users"] = control_users
    stats["variant_users"] = variant_users
    stats["control_conversions"] = control_conversions
    stats["variant_conversions"] = variant_conversions
    stats["is_positive"] = variant_rate >= control_rate

    return stats


def register_ab_test_tools(mcp: FastMCP) -> None:
    """Register A/B test analysis tools."""

    @mcp.tool()
    def analyze_ab_test(input: ABTestInput) -> str:
        """Analyze A/B test results and provide a data-driven decision.

        Accepts test data from Firebase A/B Testing or similar tools,
        calculates statistical significance, and provides a clear
        recommendation: ship variant, keep control, or collect more data.

        Input:
        - test_data: JSON with control/variant users and conversions
        - primary_metric: Primary metric for winner decision
        - secondary_metrics: Additional metrics to monitor
        - confidence_threshold: Confidence threshold % (default 95%)

        Output: Markdown report with comparison table, significance analysis,
        and final recommendation.
        """
        template = get_template("ab_test_report.md.j2")

        test_parsed = None
        parse_error = None
        stats = {}

        try:
            test_parsed = json.loads(input.test_data)
            stats = _calculate_stats(test_parsed)
        except (json.JSONDecodeError, ValueError) as e:
            parse_error = str(e)
            test_parsed = None
            logger.warning("Failed to parse test data for '%s': %s", input.test_name, e)

        # Determine significance based on z-score vs confidence threshold
        # 95% confidence ~ z=1.96, 90% ~ z=1.645, 99% ~ z=2.576
        threshold_map = {90.0: 1.645, 95.0: 1.96, 99.0: 2.576}
        z_threshold = threshold_map.get(input.confidence_threshold, 1.96)
        is_significant = stats.get("z_score", 0) >= z_threshold

        context = {
            "test_name": input.test_name,
            "test_data": test_parsed,
            "primary_metric": input.primary_metric,
            "secondary_metrics": input.secondary_metrics,
            "confidence_threshold": input.confidence_threshold,
            "stats": stats,
            "is_significant": is_significant,
            "z_threshold": z_threshold,
            "parse_error": parse_error,
            "has_data": test_parsed is not None,
        }

        return template.render(**context)
