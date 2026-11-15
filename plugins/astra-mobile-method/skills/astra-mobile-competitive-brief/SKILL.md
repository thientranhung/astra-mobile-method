---
name: astra-mobile-competitive-brief
description: Create a competitive analysis brief for one or more competitors or a feature area. Use when informing product strategy or feature prioritization, building sales battle cards, prepping board or investor materials, or deciding where to differentiate vs. achieve parity.
argument-hint: "<competitor or feature area>"
---

# Competitive Brief

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Create a competitive analysis brief for one or more competitors or a feature area.

> **Every number in this skill's output carries a link to the query that produced it, or a label saying it was assumed.** See [EVIDENCE.md](../../EVIDENCE.md).

## Usage

```
/astra-mobile-competitive-brief $ARGUMENTS
```


**When not to use:** for keyword-level store comparison, use `/astra-mobile-aso-keywords`. For the strategy this comparison should feed, use `/astra-mobile-growth-strategy-canvas`. To turn a competitive gap into ranked work, use `/astra-mobile-roadmap-update`. For the strategy this comparison should feed, use `/astra-mobile-growth-strategy-canvas`. To turn a competitive gap into ranked work, use `/astra-mobile-roadmap-update`.

## Workflow

### 1. Scope the Analysis

Ask by [CHALLENGE.md § 1](../../CHALLENGE.md#1-ask-before-drafting): first take what the manifest, the tools and earlier documents already say, then ask in one batch only the two to four things that would change this document, each with your recommended answer.

If you're inside an existing app's Project, call `get_project_context` first — the manifest's `competitors[]` (name + differentiator), `main_differentiator`, `app.category`, `app.platforms`, and `app.target_markets` give you the competitor set and our positioning for free. Use them as the default scope and only ask the PM what's missing.

Ask the user:
- **Competitor(s)**: Which specific competitor(s) to analyze? Or a feature area to compare across competitors? (default to the manifest's competitor list)
- **Focus**: Full product comparison, specific feature area, pricing/packaging, go-to-market, or positioning?
- **Context**: What decision will this inform? (product strategy, sales enablement, investor/board materials, feature prioritization)

### 2. Research

**Via web search**:
- Product pages and feature lists
- Pricing pages and packaging
- Recent product launches, blog posts, and changelogs
- Press coverage and analyst reports
- Customer reviews and ratings (G2, Capterra, TrustRadius)
- Job postings (signal of strategic direction)
- Social media and community discussions

If **~~knowledge base** is connected:
- Search for existing competitive analysis documents
- Find win/loss reports or sales battle cards
- Pull prior competitive research

If **~~chat** is connected:
- Search for competitive mentions in sales or product channels
- Find recent deal feedback involving competitors

If **apple-docs** MCP is available AND competitors are iOS-native:
- Use `get_platform_compatibility` on key APIs to identify deprecation risks competitors face
- Use `search_wwdc_videos` to see if competitors' core capabilities depend on platform features Apple is investing in (or pulling back from)
- Use `list_technologies` to identify Apple-native frameworks competitors use vs build custom — exposes their tech debt or platform-lock risks

If **android-docs** MCP is available AND competitors are Android-native:
- Use `get_api_reference` on key APIs competitors are known to use — flags deprecation notes that signal upcoming tech debt for them
- Use `get_release_notes` on Jetpack libraries — see if competitors' core capabilities depend on libraries that are evolving (or being subsumed)
- Use `list_android_packages` to identify Jetpack/AndroidX modules competitors use vs build custom — exposes their dependency surface

### 3. Generate the Brief

Save the result as a stage document, type `competitive-brief`, by [standards/README.md § Saving a stage document](../../standards/README.md#saving-a-stage-document), `status: draft` until the PM approves it. That is how `/astra-mobile-help` knows this step is done.

#### Competitor Overview
For each competitor:
- Company summary: founding, size, funding/revenue if public, target market
- Product positioning: how they describe themselves, who they target
- Recent momentum: launches, funding, partnerships, customer wins

#### Feature Comparison
Compare capabilities across the areas that matter to the app's users. One table: rows are capability areas and their features, columns are our app and each competitor, cells are Strong / Adequate / Weak / Absent. Rate from real use, store reviews and customer feedback, not marketing claims.

#### Positioning Analysis
Analyze how each competitor positions themselves: target user, category claim, key differentiator, and value proposition, as their store listing and site state them.

#### Strengths and Weaknesses
For each competitor:
- **Strengths**: Where they genuinely excel. What customers praise.
- **Weaknesses**: Where they fall short. What customers complain about.
- Be honest and evidence-based — do not dismiss competitors or inflate their weaknesses.

#### Opportunities
Based on the analysis:
- Where are there gaps in competitor offerings we could exploit?
- What are customers asking for that no one provides well?
- Where are competitors making bets we disagree with?
- What market shifts could advantage our approach?

#### Threats
- Where are competitors investing heavily?
- What competitive moves could disrupt our position?
- Where are we most vulnerable?
- What would a "nightmare scenario" competitive move look like?

#### Strategic Implications
Tie the analysis back to product strategy:
- What should we build, accelerate, or deprioritize based on this analysis?
- Where should we differentiate vs. achieve parity?
- How should we adjust positioning or messaging?
- What should we monitor going forward?

### 4. Follow Up

After generating the brief:
- Ask if the user wants to dive deeper on any section
- Offer to create a one-page summary for executives
- Offer to create sales battle cards for competitive deals
- Offer to draft a "how to win against [competitor]" guide
- Offer to set up a monitoring plan for competitive moves

## Output Format

Use tables for feature comparisons. Use clear headers for each section. Keep the strategic implications section concise and actionable — this is where the value is for the reader.

## Tips

- Be honest about competitor strengths. Dismissing competitors makes the analysis useless.
- Focus on what matters to customers, not what matters to product teams. Customers do not care about architecture elegance.
- Pricing is hard to compare fairly. Note the caveats (different packaging, usage-based vs seat-based, enterprise custom pricing).
- Job postings are underrated competitive intelligence. A competitor hiring ML engineers signals a strategic direction.
- Customer reviews are gold. They reveal what real users love and hate, unfiltered by marketing.
- The most valuable part of competitive analysis is the "so what" — the strategic implications. Do not skip this.
- Competitive analysis has a shelf life. Note the date and flag areas that change quickly.
