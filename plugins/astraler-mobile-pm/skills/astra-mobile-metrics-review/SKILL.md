---
name: astra-mobile-metrics-review
description: Review and analyze product metrics with trend analysis and actionable insights. Use when running a weekly, monthly, or quarterly metrics review, investigating a sudden spike or drop, comparing performance against targets, or turning raw numbers into a scorecard with recommended actions.
argument-hint: "<time period or metric focus>"
---

# Metrics Review

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Review and analyze product metrics, identify trends, and surface actionable insights.


> **Every number in this skill's output carries a link to the query that produced it, or a label saying it was assumed.** See [EVIDENCE.md](../../EVIDENCE.md).

## Usage

```
/astra-mobile-metrics-review $ARGUMENTS
```


**When not to use:** for a self-contained file to send the team, use `/astra-mobile-weekly-report`. For an app you have never analysed, start with `/astra-mobile-first-product-analysis`. To explain a decline this review surfaces, use `/astra-mobile-metric-investigation`. This skill judges the numbers against targets and OKRs; it does not produce an artifact to circulate.

## Workflow

### 0. Load context + data source (`~~product analytics` connector)

Call `get_project_context` first — it supplies the analytics handles you need (`analytics.amplitude.project_id`, `analytics.ga4.property_id`, `analytics.bigquery.dataset`), the `team.north_star`, and `metrics_targets` to compare against. Don't ask the PM for IDs or targets the manifest already has.

**If the manifest has no analytics section** — `get_project_context` renders `_(no analytics configured)_` — don't just ask and move on. Asking works for this session and leaves the next one identical.

1. Ask for only the id this skill needs (the Amplitude project id), not the whole set
2. Offer to persist it with `save_project_context` so it is asked once, not every session
3. If the PM declines or is unsure, proceed with the value they give for this run, and tell them `/astra-mobile-project-init <slug> fill` fixes it permanently without re-running Figma discovery

Team uses **Amplitude**. Add via Settings → Connectors: `https://mcp.amplitude.com/mcp` (EU: `https://mcp.eu.amplitude.com/mcp`), OAuth login. Respects your Amplitude permissions.

Tools for this skill:
- `search_amp_entities(queries=["<metric/dashboard name>"])` — find the L1 scorecard dashboard or individual metric charts
- `use_amp_dashboards(action="get")` — pull full metrics dashboard snapshot in one call (ideal for weekly/monthly review)
- `get_amplitude_charts(include="data")` — a saved chart's data; `query_amplitude_data(...)` for comparison periods, segments and breakdowns the saved chart doesn't have
- `use_amplitude_cohorts(...)` — segment breakdowns (power users, new vs returning, by plan)

If the review keeps surfacing "which of these actually moves the top line?", build the model once with `/astra-mobile-build-metric-tree` and review against it thereafter.

Fallback order if data isn't in Amplitude:
1. BigQuery via `project_context.analytics.bigquery.dataset` (SQL — for custom joins, revenue data, funnels not in Amplitude)
2. For an iOS app's revenue row: `fetch_app_store_sales_report` with the app's `app_id` — Apple's own units, proceeds and subscriptions, as a cross-check (MEASURING-REVENUE.md, *Cross-check*)
3. PM manual paste (tables, screenshots, exported CSV)

If Amplitude connector isn't enabled, remind the PM once then proceed with the user-provided data path below.

### 1. Gather Metrics Data

If the `~~product analytics` connector is enabled (Step 0): pull the metrics via `use_amp_dashboards(action="get")` + `get_amplitude_charts(include="data")`. Otherwise, ask the user to provide:
- The metrics and their values (paste a table, screenshot, or describe)
- Comparison data (previous period, targets)
- Any context on recent changes (launches, incidents, seasonality)

Ask the user:
- What time period to review? (last week, last month, last quarter)
- What metrics to focus on? Or should we review the full product metrics suite?
- Are there specific targets or goals to compare against? (default to the manifest's `metrics_targets` and `team.north_star`)
- Any known events that might explain changes (launches, outages, marketing campaigns, seasonality)?

Derive "last complete week" from today's date at the moment the review runs — not from when the question was posed and not from the newest report on disk. A dialog answered days after it was asked names a period that is no longer the last complete week; say so and offer the current one. *Seen: a review on 03/09 labelled 17–23/08 "last complete week", and it took another skill's run to point out that 24–30/08 had closed.*

**Reusing an existing report instead of querying.** If a `/astra-mobile-weekly-report` for the same period already exists and was re-run to zero drift, its numbers are acceptable and re-querying them is waste. But the report's coverage then becomes this review's coverage. Before writing the scorecard, walk the six L1 areas (acquisition, activation, engagement, retention, revenue, satisfaction) and for each one the report does not carry, either query it now or put a row in the scorecard saying it was not measured. A "full suite" review that silently inherits a weekly report's slice is the weekly report with a different heading — one run dropped retention entirely, with d1 and d7 baselines sitting in the manifest, because the report it copied from had none.

### 2. Organize the Metrics

Structure the review using a metrics hierarchy: North Star metric at the top, L1 health indicators (acquisition, activation, engagement, retention, revenue, satisfaction), and L2 diagnostic metrics for drill-down. See **Product Metrics Hierarchy** below for full definitions.

If the user has not defined their metrics hierarchy, help them identify their North Star and key L1 metrics before proceeding. If the manifest records that the PM has **declined** to set one, do not pick one and do not re-ask: say so in one line at the top of the review and run it as L1-only. Silently omitting the North Star reads as if the skill forgot it.

### 3. Analyze Trends

For each key metric:
- **Current value**: What is the metric today?
- **Trend**: Up, down, or flat compared to previous period? Over what timeframe?
- **vs Target**: How does it compare to the goal or target? A target is a number the team agreed to. A baseline the manifest labels `NOT A TARGET` is a reference point, and a band from a playbook (the 40-60% trial-to-paid range in `/astra-mobile-diagnose-monetization`, for example) is an industry benchmark — neither is a gate. If a Status cell judges a row against a benchmark, name the comparator in the cell (`below industry band`), not `alert`. A review that opens with "no targets set, nothing here is a gate" and then flags a row "below alert line" contradicts itself, and the reader keeps the flag.
- **Rate of change**: Is the trend accelerating or decelerating?
- **Anomalies**: Any sudden changes, spikes, or drops?

Identify correlations:
- Do changes in one metric correlate with changes in another?
- Are there leading indicators that predict lagging metric changes?
- Do segment breakdowns reveal that an aggregate trend is driven by a specific cohort?

### 4. Generate the Review

#### Summary
2-3 sentences: overall product health, most notable changes, key callout.

#### Metric Scorecard
Table format for quick scanning:

| Metric | Current | Previous | Change | Target | Status |
|--------|---------|----------|--------|--------|--------|
| [Metric] | [Value] | [Value] | [+/- %] | [Target] | [On track / At risk / Miss] |

#### Trend Analysis
For each metric worth discussing:
- What happened and how significant is the change
- Why it likely happened (attribution based on known events, correlated metrics, segment analysis)
- Whether this is a one-time event or a sustained trend

#### Bright Spots
What is going well:
- Metrics beating targets
- Positive trends to sustain
- Segments or features showing strong performance

#### Areas of Concern
What needs attention:
- Metrics missing targets or trending negatively
- Early warning signals before they become problems
- Metrics where we lack visibility or understanding

#### Recommended Actions
Specific next steps based on the analysis:
- Investigations to run (dig deeper into a concerning trend)
- Experiments to launch (test hypotheses about what could improve a metric)
- Investments to make (double down on what is working)
- Alerts to set (monitor a metric more closely)

#### Context and Caveats
- Known data quality issues
- Events that affect comparability (outages, holidays, launches)
- Metrics we should be tracking but are not yet

### 5. Follow Up

After generating the review:
- Ask if any metric needs deeper investigation
- Offer to create a dashboard spec for ongoing monitoring
- Offer to draft experiment proposals for areas of concern
- Offer to set up a metrics review template for recurring use

- A metric is off target and lifecycle messaging is meant to defend it → `/astra-mobile-campaign-audit`
- Actions agreed → `/astra-mobile-sprint-planning` to schedule them, or `/astra-mobile-roadmap-update` if they displace existing work
## Reference

The definitions and frameworks this skill leans on — the North Star / L1 / L2 hierarchy, DAU/WAU/MAU, OKR practice, cadences, dashboard design — were carried inline here and made up two thirds of the file. They are now in `references/metrics-reference.md`, because a skill's job is the procedure above and a reader looking for Step 3 should not have to scroll past a textbook to reach it.

Read it when you need a definition mid-review, or when onboarding someone to how this team frames metrics. Everything the workflow needs is in the workflow.

**Two rules from it that belong here, because the workflow breaks without them:**

- **One North Star, and it must be a number the team can move.** A review with two top-line metrics becomes a negotiation about which one counts.
- **Compare against the same period, not the previous one.** Most product metrics are seasonal at a weekly cadence, so week-over-week on a Monday-start week is comparing like with like while month-over-month usually is not.
