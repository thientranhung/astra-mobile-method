---
name: astra-mobile-opportunity-map
description: "PM Workflow Stage 1 output: Synthesize market research into a validated Opportunity Map covering problem spaces, market size/TAM, competitor gap analysis, and iOS vs Android behavioral delta. Use when starting discovery for a new app idea, evaluating a new category, or auditing market opportunity."
argument-hint: "<app category or problem space>"
---

# Opportunity Map

> PM Workflow Stage 1 Output. Combines data from Google Trends, Keyword Planner, AppTweak, and user review analysis into one decision document.

> **Every number in this skill's output carries a link to the query that produced it, or a label saying it was assumed.** See [EVIDENCE.md](../../EVIDENCE.md).

## Usage

```
/astra-mobile-opportunity-map $ARGUMENTS
```


**When not to use:** for a fast read on a single idea rather than a whole market, use `/astra-mobile-triage-brief` (Stage 2). To prove revenue potential before development, use `/astra-mobile-lean-business-case` (Stage 4). For a bet inside a product that already exists, use `/astra-mobile-idea-evaluation`, which sits off the numbered ladder.

## Workflow

### Step 1: Define the Problem Space

Ask PM for:
- **Category / problem area** (e.g., "photo editing", "sleep tracking", "personal finance")
- **Initial hypothesis:** What unmet need do you see?
- **Target markets:** US, EU, APAC, Global?
- **Platform focus:** iOS-first, Android-first, or both?

### Step 2: Demand Signals

Gather evidence of user demand from multiple sources:

**App Store Search Volume (Intent)**

Use `analyze_aso_keywords` if available, or ask PM to provide data.

| Keyword | App Store Volume | Google Play Volume | Competition | Trend (3mo) |
|---------|-----------------|-------------------|-------------|-------------|
| | | | | |
| | | | | |
| | | | | |

**Google Search Interest**

| Keyword | Monthly Search Volume | Trend (12mo) | Seasonality? |
|---------|----------------------|-------------|--------------|
| | | | |
| | | | |

**User Pain Points (from reviews)**

Use `analyze_app_reviews` on top 3-5 competitors to extract:

| Pain Point Theme | Frequency | Severity (1-5) | Unaddressed by top apps? |
|-----------------|-----------|-----------------|--------------------------|
| | | | |
| | | | |
| | | | |

**Apple Platform Signals** (if `apple-docs` MCP is available AND platform focus includes iOS):
- `get_documentation_updates` — recent WWDC announcements / new APIs relevant to the category
- `search_wwdc_videos` with the category keyword — sessions revealing Apple's investment direction
- `list_technologies` filtered by category — what native frameworks Apple offers (opportunity = build on Apple's stack; threat = Apple may bundle this natively in a future iOS)

**Android Platform Signals** (if `android-docs` MCP is available AND platform focus includes Android):
- `search_android_docs` with the category keyword — surfaces Google's recommended frameworks/patterns and discoverable changelogs
- `get_release_notes` on relevant Jetpack libraries — recent additions signal Google's investment direction for the category
- `list_android_packages` filtered by category — what native AndroidX modules exist (opportunity = build on Jetpack stack; threat = Google may absorb this functionality into a stable Jetpack library)

### Step 3: Market Sizing

| Metric | iOS | Android | Combined | Source |
|--------|-----|---------|----------|--------|
| Category downloads/month | | | | |
| Category revenue/month | | | | |
| Top app downloads/month | | | | |
| Top app revenue/month | | | | |
| Number of apps with >10k downloads | | | | |
| YoY category growth | | | | |

**iOS vs Android Delta:**
- Revenue split: iOS ___% vs Android ___%
- Download split: iOS ___% vs Android ___%
- ARPU ratio: iOS $___ vs Android $___
- Is this category proven to monetize on Android, or iOS-only behavior?

### Step 4: Competitor Gap Analysis

Map top competitors and identify whitespace:

| Competitor | Downloads | Revenue (est.) | Rating | Key Strength | Key Weakness | Gap we can exploit |
|-----------|-----------|---------------|--------|-------------|-------------|-------------------|
| | | | | | | |
| | | | | | | |
| | | | | | | |
| | | | | | | |
| | | | | | | |

> Use `/astra-mobile-competitive-brief` for deeper analysis on top 3.

**Whitespace Summary:** What needs are underserved across all competitors?

### Step 5: Validated Problem Spaces

Synthesize Steps 2-4 into validated opportunities:

| # | Problem Space | Demand Evidence | Market Size | Competition Level | iOS/Android fit | Score (1-5) |
|---|--------------|----------------|-------------|-------------------|-----------------|-------------|
| 1 | | | | | | |
| 2 | | | | | | |
| 3 | | | | | | |

**Scoring criteria:**
- 5: High demand + large market + low competition + both platforms
- 4: High demand + medium market + moderate competition
- 3: Medium demand or niche market
- 2: Low demand or saturated market
- 1: No clear demand signal or tiny market

### Step 6: Output

Save the result as a stage document, type `opportunity-map`, by [standards/README.md § Saving a stage document](../../standards/README.md#saving-a-stage-document), `status: draft` until the PM approves it. That is how `/astra-mobile-help` knows this step is done.

```markdown
# Opportunity Map — [Category / Problem Space]

**Date:** [date]
**PM:** [name]
**Markets:** [target markets]

---

## Executive Summary
[2-3 sentences: what opportunity exists, how big it is, and why now]

## Demand Signals
### App Store Keywords
| Keyword | Volume | Competition | Trend |
|---------|--------|-------------|-------|

### User Pain Points (from competitor reviews)
| Pain Point | Frequency | Severity | Addressed? |
|-----------|-----------|----------|------------|

## Market Size
| Metric | iOS | Android | Combined |
|--------|-----|---------|----------|

### iOS vs Android Delta
- Revenue: iOS ___% / Android ___%
- Monetization proven on Android? [YES / NO / UNCLEAR]

## Competitor Landscape
| App | Downloads | Revenue | Rating | Gap |
|-----|-----------|---------|--------|-----|

### Whitespace
[Key underserved needs]

## Validated Problem Spaces (Ranked)
| Rank | Problem Space | Score | Key Evidence |
|------|--------------|-------|-------------|
| 1 | | | |
| 2 | | | |
| 3 | | | |

## Recommendation
[Which problem space(s) to pursue → feed into Stage 2 Triage Brief]

---
*Next step: `/astra-mobile-triage-brief` for the top-ranked problem space*
```

### Step 7: Next step

One next step:

- A top problem space stands out → `/astra-mobile-triage-brief` (Stage 2).
- The map needs evidence first → `/astra-mobile-competitive-brief` (competitors), `analyze_aso_keywords` (keywords) or `analyze_app_reviews` (review sentiment).
- Several spaces are worth it → `/astra-mobile-growth-strategy-canvas` for the full strategy (Stages 3-5).

Otherwise: ask `/astra-mobile-help`.

## Tips

- Don't skip the iOS vs Android delta — many categories have 5-10x revenue difference between platforms
- User reviews from competitors are the cheapest source of validated pain points
- A large TAM with no competition usually means no demand, not an opportunity
- Keyword volume + review complaints = strongest signal of real unmet need
- Update this map quarterly — markets shift fast in mobile
