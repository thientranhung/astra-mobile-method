---
name: astra-mobile-aso-keywords
description: Analyze App Store Optimization keywords — find gaps, compare with competitors, and optimize app metadata (title, subtitle, keyword field, description). Use when optimizing App Store or Play Store listing, researching keywords for a new market, or analyzing competitor keyword strategy.
argument-hint: "<app name, keywords, or market>"
---

# ASO Keyword Analysis

> Uses the `analyze_aso_keywords` MCP tool from PM Assistant.

Research and optimize keywords for App Store and Google Play Store.

> **Every number in this skill's output carries a link to the query that produced it, or a label saying it was assumed.** See [EVIDENCE.md](../../EVIDENCE.md).

## Usage

```
/astra-mobile-aso-keywords $ARGUMENTS
```


**When not to use:** for the broader competitive position rather than keywords, use `/astra-mobile-competitive-brief`. If the store constraint is conversion rather than visibility, `/astra-mobile-diagnose-acquisition` Step 3 covers the listing itself.

## Workflow

### 1. Gather Information

Ask the user for:
- **App name**: Which app to optimize?
- **Current keywords**: What keywords are you currently targeting?
- **Competitor keywords**: Keywords your competitors rank for (optional)
- **Target markets**: Which countries/languages? (e.g., Vietnam, US, Global)
- **AppTweak data**: JSON export from AppTweak (optional, for deeper analysis)

**iOS: measure search visibility before changing keywords.** `fetch_app_store_analytics` with report `App Store Discovery and Engagement Standard`, filter `Source Type=App Store search`, grouped by `Event` and `Territory`, gives search impressions and taps per market; `App Downloads Standard` with the same filter gives first-time downloads from search. That is the baseline a keyword change has to beat — record it before the change, then compare the same weeks after. `fetch_app_store_ratings` gives the rating per market, which moves conversion as much as keywords do. Both need the app's numeric id from `app.app_store_url`; the analytics report needs a key with Admin, Sales and Reports or Finance.

### 2. Analyze with MCP Tool

Call `analyze_aso_keywords` with the data. The tool identifies:
- **Keyword gaps**: Competitor keywords you're missing
- **Unique keywords**: Keywords only you target (potential advantage or waste)
- **Shared keywords**: Where you compete directly

### 3. Keyword Strategy

#### Platform-Specific Rules

**iOS App Store:**
- Title: 30 characters max (highest weight)
- Subtitle: 30 characters max (high weight)
- Keyword field: 100 characters, comma-separated (medium weight)
- No need to repeat words across fields
- Singular/plural are treated the same

**Google Play Store:**
- Title: 30 characters max
- Short description: 80 characters max
- Long description: 4000 characters max (keyword density matters)
- No hidden keyword field — everything comes from visible text
- Natural language matters more than keyword stuffing

#### Keyword Evaluation Criteria
For each keyword, evaluate:
- **Search volume**: How many people search for this?
- **Difficulty**: How competitive is this keyword?
- **Relevance**: How relevant is this to your app?
- **Current rank**: Where do you rank now? (if available)

Priority: High volume + Low difficulty + High relevance = Quick win

### 4. Metadata Recommendations

Provide specific suggestions for:
- **Title**: Optimized title with primary keyword
- **Subtitle** (iOS): Secondary keywords and value proposition
- **Keyword field** (iOS): Comma-separated, no spaces, no duplicates with title/subtitle
- **Short description** (Android): Hook with keywords
- **Long description** (Android): Natural keyword integration

**Applying it (iOS).** `update_app_store_metadata` changes `keywords`, `subtitle`, `name` or `promotional_text` for one locale, with the version named explicitly. Preview first — it shows before → after and the character count against Apple's limit (keywords 100, name and subtitle 30, promotional text 170), and refuses anything over. Only after the PM approves the exact values, call again with `confirm=True`.

What Apple lets you change when:
- **Promotional text** — any time, even on the live version. The cheapest place to test a message.
- **Keywords** — only while a version is being prepared; they go live with that version.
- **Name and subtitle** — app-level fields, editable when the app info is (usually alongside a new version).

Record the search baseline from step 1 *before* the change goes live, or there is nothing to compare against.

### 5. Action Plan

- **Immediate** (this week): Update metadata with quick wins
- **Short-term** (1 month): A/B test title/subtitle variants, monitor rank changes
- **Long-term** (quarterly): Full ASO review, market expansion, seasonal keywords

### 6. Next step

One next step, by what the analysis showed:

- Competitors own the keywords you need → `/astra-mobile-competitive-brief` on their listings.
- You need natural-language keywords → `/astra-mobile-app-review-analysis` (reviews contain the words users use).
- If AppTweak is connected, pull fresh data to validate before changing the listing.

Otherwise: ask `/astra-mobile-help`.

## Tips

- Title carries the most weight — put your #1 keyword there
- Don't repeat keywords across iOS fields (title, subtitle, keyword field) — Apple already combines them
- Long-tail keywords (3+ words) are easier to rank for and often convert better
- Localize keywords per market — direct translation rarely works
- Update keywords when launching new features — users search for what's new
- Monitor competitor keyword changes monthly — they reveal strategic shifts
