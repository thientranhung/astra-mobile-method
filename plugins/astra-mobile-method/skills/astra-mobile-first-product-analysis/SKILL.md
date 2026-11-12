---
name: astra-mobile-first-product-analysis
description: Comprehensive first-time analysis of a product — baseline metrics, funnel health, retention shape, monetization, and improvement opportunities. Use when analyzing an app for the first time, after initial launch, after acquisition, after adding analytics, or when launching in a new market.
argument-hint: "<app name or context>"
---

# First Product Analysis

> Based on team playbook: First Product Analysis. Uses `search_knowledge` for team standards.
>
> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Quickly understand overall product performance and identify top improvement opportunities.


> **Every number in this skill's output carries a link to the query that produced it, or a label saying it was assumed.** See [EVIDENCE.md](../../EVIDENCE.md).

## Usage

```
/astra-mobile-first-product-analysis $ARGUMENTS
```

## When to Use

1. Analyzing an app for the first time
2. Launching a new major release with multiple features
3. Launching the app in a new country/market
4. After acquisition of a new app
5. After initial product instrumentation setup


**When not to use:** once this app has a baseline, use `/astra-mobile-metrics-review` for the recurring read against targets, or `/astra-mobile-weekly-report` for a dashboard you can send. To explain one specific decline, use `/astra-mobile-metric-investigation`. This is the one-time establishing shot — run it once per app, then let the others carry the rhythm.

## Preparation

### Step 0: Load Project Context (required)

Before any analysis, call `get_project_context(slug=<active_app>)` (slug comes from the `active_app:` pointer the plugin loads at session start from `.claude/astraler-pm.json`). The manifest provides:
- `analytics.amplitude.project_id` / `analytics.bigquery.dataset` / `analytics.ga4.property_id` — needed to query the right data source
- `flows[]` with categories — needed to map funnel steps to real screens
- `team.north_star` — anchors the activation / engagement analysis
- `staleness_days` — warn if > 30

**If the manifest is missing:** stop and ask the PM to run `/astra-mobile-project-init <slug>` first. First-product-analysis is cross-cutting (funnel + retention + monetization + Aha) and each section depends on knowing which Amplitude project, BigQuery dataset, and flow set to reference. Without it, every step degrades into "ask the PM for IDs" — unreliable and slow. Only proceed without context if the PM explicitly says "proceed without project context" (and accept the output will be generic).

**If the manifest exists but `staleness_days > 30`:** call out the stale date and ask whether to refresh via `/astra-mobile-project-init <slug> refresh` before proceeding.

### Step 0.5: Data Source (`~~product analytics` connector)

First product analysis is the most data-heavy skill — pulls metrics across acquisition, activation, engagement, retention, monetization. Team uses **Amplitude** (add via Settings → Connectors: `https://mcp.amplitude.com/mcp`). Use it for every section where possible.

Tools most-used for this skill:
- `search_amp_entities(...)` + `use_amp_dashboards(action="get")` → team's North Star dashboard (one call → scorecard view)
- `query_amplitude_data(...)` → per-metric drilldown (funnel, retention curve, feature adoption)
- `use_amplitude_cohorts(...)` → segment analysis (iOS vs Android, paid vs organic, by country)
- `search_amp_entities(entityTypes=["EXPERIMENT"])` + `use_amp_experiments(action="get")` → any active experiments overlapping the analysis window (mentions in Context/Caveats)

Sections of this skill that still need **BigQuery fallback**: acquisition cost data (ad spend not in Amplitude), revenue reconciliation (subscription_events source-of-truth), LTV calculations. Cross-reference `project_context.analytics.bigquery.dataset`.

### Data Taxonomy Check
Ensure tracking is correct before analyzing:
- All core events tracked correctly
- Event properties and user properties populated
- Events follow naming conventions
- Use `search_knowledge("data taxonomy")` for team standards

### Key Metrics Baseline
Establish baseline of metrics from business reviews. Benchmark against other apps in portfolio.

## Analysis Workflow

### Step 1: Natural Usage Frequency (usage interval)

**Do this first.** Every analysis below is read at the app's natural interval — daily retention is the wrong lens for a weekly-frequency app, and the Engagement Matrix in Step 5 must be set to the same interval.

Your product instinct suggests the frequency (social / media / casual gaming / productivity tend to be daily; on-demand, ecommerce, expense reporting are less frequent), but validate it against data:

1. Open a retention chart, measured as **Usage Interval**
2. Set the app's key event as the Repeat Event
3. Look at the last 15 days, or 8 weeks for a lower-frequency product *(the First Product Analysis playbook's own wording: "the last 15 days or 8 weeks depending on your product intuition of whether the app should have a daily or weekly frequency")*
4. Find where the curve **begins to flatten** — that point is the natural usage frequency

Reading it: if daily retention collapses right after Day 0, the app is very likely not daily. Step up to weekly; some products (Airbnb-like) only show a realistic pattern monthly.

Record the result in the report — every retention, engagement, and funnel number that follows should state the interval it was measured at.

### Step 2: Acquisition Overview

Analyze how users find the app:

```
Questions:
- Where do installs come from? (organic vs paid, by channel)
- What's the install trend? (growing, flat, declining)
- Cost per install by channel?
- App Store/Play Store conversion rate (page view → install)?
```

Acquisition data comes from `~~attribution` — the attribution platform is what knows where an install came from and what it cost, which is the pair this step needs. Fall back to `analytics.bigquery.dataset` where spend is warehoused.

GA4 (`ga4_run_report`) is a legacy third option and usually the worst of the three here: it reports sessions rather than attributed installs, and a property covering one platform silently halves a multi-platform app. Use it only where neither of the others is connected, and say in the output that you did.

### Step 3: Onboarding Funnel

Map and measure the new user journey:

```
Install → Open app → [Onboarding steps] → Activation event

For each step:
- How many users reach it? (absolute + %)
- Where's the biggest drop-off?
- How long does each step take?
- iOS vs Android differences?
```

### Step 4: Activation

Define and measure activation (use `/astra-mobile-activation-audit` for deep dive):

```
Questions:
- What is the activation event? (use Aha Moment from team framework)
- What % of new users activate within Day 1? Day 7?
- Which user segments activate best/worst?
```

### Step 5: Engagement

Understand how active users behave:

```
Questions:
- DAU / WAU / MAU and DAU/MAU ratio (stickiness)
  - **Count these on the Key Event, not on app opens.** The Data Taxonomy Governance Playbook
    is explicit: *"only users who have performed the Key Event in a week are considered as
    weekly active user… We do not calculate active users or retention purely based on opening
    the app."* Amplitude's `_active` is every user who fired anything, including server-side
    events from people who never opened the app — measured on one project, 44.0% of `_active`
    never fired an app open at all. State which basis you used next to the number.
- Sessions per user per day
- Average session duration
- Top screens / features by usage
- Power User Curve shape (use /astra-mobile-retention-deep-dive)
```

**Engagement Matrix** — find which events actually represent core product value. The matrix plots each selected event on two axes:

- **Frequency** — average number of times the event fires per day/week/month
- **Adoption** — % of DAU/WAU/MAU who performed it

Set the chart to the interval established in Step 1: for a weekly-frequency app, read weekly data, not daily.

How to read it:
- **Top-right** (high frequency + high adoption) — heavily used. These are the Key Event candidates.
- **Bottom-left** (low on both) — barely used. If one of these is expensive to run or maintain (heavy content pipeline, high token cost), that is a decision point: drive usage up, or question whether it should exist.

Carry the top-right events forward — they anchor activation, retention, and the Key Event flag in the project manifest.

### Step 6: Retention

Measure if users come back (use `/astra-mobile-retention-deep-dive` for deep dive):

```
Questions:
- D1, D7, D30 retention rates
- Retention curve shape (concave? convex? flattening?)
- How do cohorts compare? (improving over time?)
- Segment retention: by source, by platform, by activation status
```

**The playbook names three charts here, not one.** The retention chart is the core, but two more
answer questions it cannot:

- **Compass chart** — a shortcut to finding retention drivers. Define a cohort that represents
  the ideal state (very high WK3 retention, renewed a 1-month subscription), then ask how
  performing the Key Event within *x* days predicts landing in it. No event correlating strongly
  means either too little data or a job for detailed retention charts — not "no drivers exist".
- **Lifecycle chart** — new, current, dormant and resurrected users. Weaker for identifying true
  drivers, but the right chart for watching what a product change did to retention mechanics over
  time. Segment it the same way as the retention chart.

Use `Return On` rather than `Return On or After` by default — it is the tougher definition, and
the Key Event is the return event.

### Step 7: Monetization

Understand revenue generation:

```
Questions:
- Revenue model: subscription / IAP / ads / hybrid?
- Conversion to paid: trial → subscriber, free → IAP buyer
- ARPU and ARPPU
- Revenue retention: do paying users keep paying?
- Paywall performance: view → purchase conversion
```

### Step 8: Technical Health

Check stability:

```
Questions:
- Crash-free rate (target: >99.5%)
- ANR rate on Android (target: <0.47%)
  - *Neither threshold comes from a team playbook. 0.47% is Google Play's own bad-behaviour
    threshold in Console vitals; 99.5% crash-free is an industry rule of thumb. Say which
    when you quote them, and check Play Console for the current figure rather than this one.*
- App load time
- API error rates
- Top crashes by frequency
```

### Step 9: Competitive Position

Quick competitive check:

```
Questions:
- App Store/Play Store rating vs competitors
- Review sentiment vs competitors
- Feature gaps vs top 2-3 competitors
- ASO keyword positioning
```

## Output

```markdown
# First Product Analysis: [App Name]

**Natural usage frequency: [daily / weekly / monthly]** — every retention, engagement, and funnel figure below is measured at this interval.

## Executive Summary
[3-5 sentences: overall health, biggest strength, biggest opportunity]

## Scorecard
| Area | Score | Status | Key Finding |
|------|-------|--------|-------------|
| Acquisition | [1-5] | [🟢🟡🔴] | [one-line] |
| Onboarding | [1-5] | [🟢🟡🔴] | [one-line] |
| Activation | [1-5] | [🟢🟡🔴] | [one-line] |
| Engagement | [1-5] | [🟢🟡🔴] | [one-line] |
| Retention | [1-5] | [🟢🟡🔴] | [one-line] |
| Monetization | [1-5] | [🟢🟡🔴] | [one-line] |
| Technical | [1-5] | [🟢🟡🔴] | [one-line] |
| Competitive | [1-5] | [🟢🟡🔴] | [one-line] |

## Top 3 Opportunities
1. [Biggest opportunity with estimated impact]
2. [Second opportunity]
3. [Third opportunity]

## Detailed Analysis
[Per-area breakdown with data]

## Recommended Next Steps
[Prioritized action plan]
```

## Follow Up

- Share findings via `/astra-mobile-stakeholder-update`
- Deep dive weakest areas: `/astra-mobile-retention-deep-dive`, `/astra-mobile-activation-audit`, `/astra-mobile-diagnose-acquisition`, `/astra-mobile-diagnose-monetization`
- Set up monitoring: `/build-dashboard` (Anthropic data plugin), `/astra-mobile-weekly-report` for weekly tracking alerts, `/astra-mobile-metrics-review` for the recurring scorecard
- Create improvement roadmap: `/astra-mobile-roadmap-update`
- Investigate metric drops: `/astra-mobile-metric-investigation`

## Tips

- This analysis is best paired with user interviews for qualitative context
- Focus on the BIGGEST drop-off first — that's your highest-leverage opportunity
- Compare metrics with team benchmarks (use `search_knowledge("benchmarks")`)
- Schedule this as a quarterly health check, not just first-time
