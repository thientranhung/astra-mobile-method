---
name: astra-mobile-diagnose-acquisition
description: Diagnose where new users come from and whether the mix is healthy — channel efficiency, CAC by segment, organic vs paid balance, store conversion, and which acquisition loop the product actually runs on. Use when installs plateau, CAC rises, a channel stops working, or before increasing ad spend.
argument-hint: "<app name, or the acquisition symptom you're seeing>"
---

# Diagnose Acquisition

> Based on team knowledge: Product Growth Strategy §27-28 (acquisition loops) and §17 (levers by company type). Uses `search_knowledge` for framework details.
>
> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Most acquisition problems are diagnosed as "we need more spend" when the actual fault is a channel whose users never convert, a store listing that wastes the traffic already arriving, or a product with no working loop underneath the paid one.


> **Every number in this skill's output carries a link to the query that produced it, or a label saying it was assumed.** See [EVIDENCE.md](../../EVIDENCE.md).

## Usage

```
/astra-mobile-diagnose-acquisition $ARGUMENTS
```

## When to Use

- Installs are flat or falling
- CAC is rising and nobody knows which segment moved
- A channel that used to work stopped working
- Before increasing paid spend — to check the channel converts before scaling it
- Deciding where to invest: paid, ASO, content, or referral

**When not to use:** for keyword-level store optimization, use `/astra-mobile-aso-keywords`. For projecting acquisition on an app that doesn't exist yet, use `/astra-mobile-lean-business-case`.

## Workflow

### Step 0: Data Source (`~~product analytics` connector)

Call `get_project_context` first — it supplies `analytics.amplitude.project_id`, `analytics.amplitude.revenue` (the revenue events, for per-channel LTV), `analytics.bigquery.dataset` (ad spend and cost data live there, not in Amplitude), `app.target_markets`, `app.platforms`, and `competitors`. Don't ask for what the manifest holds.

**If the manifest has no analytics section** — `get_project_context` renders `_(no analytics configured)_` — don't just ask and move on. Asking works for this session and leaves the next one identical.

1. Ask for only the id this skill needs (the Amplitude project id and the BigQuery dataset — CAC cannot be computed without spend data), not the whole set
2. Offer to persist it with `save_project_context` so it is asked once, not every session
3. If the PM declines or is unsure, proceed with the value they give for this run, and tell them `/astra-mobile-project-init <slug> fill` fixes it permanently without re-running Figma discovery

Tools for this skill:
- `query_amplitude_data(...)` → installs and downstream conversion by acquisition source, over time
- `use_amplitude_cohorts(...)` → build per-channel cohorts so quality is measured, not assumed
- `analyze_aso_keywords` → store-side visibility when the bottleneck is organic
- `search_knowledge("acquisition loops")` → the loop framework

**Cost data is not in Amplitude.** Spend, CPI and campaign performance come from `~~attribution` — AppsFlyer or equivalent — or from BigQuery where they are warehoused. Amplitude tells you what acquired users *did*; it cannot tell you what they cost. Any CAC figure requires both.

### Step 1: Establish the mix before judging any channel

Pull installs by acquisition source for the period and the same period last year (not last month — acquisition is seasonal). Produce:

- **Organic vs paid split**, as a percentage and in absolute installs
- **Per-channel volume trend** — which moved, and when
- **Share concentration** — what fraction of installs comes from the single largest channel

**Concentration is a risk finding in itself.** If one channel is over ~60% of installs, the acquisition strategy is that channel's strategy, and a policy or algorithm change there is an existential event, not a bad quarter. (The ~60% line is this skill's rule of thumb, not the deck's — §34.3 argues that distribution follows a power law and concentration is *expected*, so treat this as a prompt to check the dependency, not as a target to engineer away.)

### Step 2: Judge channels on quality, not volume

A channel that delivers installs which never activate is worse than no channel — it consumes budget and inflates denominators everywhere else in the product's metrics.

For each channel with meaningful volume, build a cohort and measure downstream:

| Measure | Why it matters |
|---------|----------------|
| Activation rate (reaches Key Event) | volume that never activates is not acquisition |
| D7 / D30 retention | the channel's users, not the app average |
| Trial start and trial→paid | revenue intent differs sharply by source |
| CAC (spend ÷ paying users acquired) | the only comparable cost figure |

**LTV here means `ARPPU / monthly churn rate`** — revenue per *paying* user, not per user. CAC is the cost to acquire a paying user, so both sides of the ratio must sit on the same denominator; dividing ARPU by churn and comparing it to a paying-user CAC understates the ratio by roughly the paid-conversion rate. `/astra-mobile-lean-business-case` Step 4 carries the full unit-economics table.

Measure ARPPU and churn **per channel** for the period, per [MEASURING-REVENUE.md](../../MEASURING-REVENUE.md) — a single blended ARPPU applied to every channel assumes each channel's users buy the same plans at the same prices, which is the assumption this step exists to test.

Then compare **CAC against LTV per channel, not blended**. A blended LTV:CAC above 3:1 routinely hides one channel below 1:1 subsidised by another above 6:1. The fix is reallocation, which you cannot see without the split.

Rank channels by **contribution to paying users**, not installs. It is common for the largest install source to be the smallest revenue source.

### Step 3: Check the store step — the cheapest traffic you already have

Before adding traffic, check what happens to the traffic already arriving. The store step is a multiplier on every other channel, paid included: paid traffic still passes through the store.

**iOS: read it from Apple, not from product analytics.** Product analytics only sees people who already opened the app; the store step happens before that. Use `fetch_app_store_analytics` with the numeric id from `app.app_store_url`:

| Question | Report | Grouping / filter |
|---|---|---|
| How often is the app seen? | `App Store Discovery and Engagement Standard` | `Event=Impression`, group by `Source Type`, `Territory` |
| How often is the product page opened? | same | `Event=Page view; Page Type=Product page` |
| How many new users? | `App Downloads Standard` | `Download Type=First-time download`, group by `Source Type`, `Page Type` |

**Don't divide all downloads by product page views.** On iOS most first-time downloads come straight from the search results — `Page Type = No page` — without the product page ever opening. On Smart Printer, 14–20 Sep 2026, first-time downloads (44,930) exceeded product page views (27,172), so that ratio passes 100% and means nothing. Use two ratios instead, both per `Source Type`:

- **Seen → downloaded**: first-time downloads ÷ impressions. How well the app converts from wherever it appears.
- **Product page → downloaded**: first-time downloads with `Page Type = Product page` ÷ product page views. This is the listing's own conversion — the one screenshots and description move.
- **Keep both sides on the same `Source Type`.** Search downloads over all-source page views reads low: on Smart Printer, 07-20/09/2026, the listing converted 13.5% within App Store search and 9.0% when the denominator quietly included browse and referrers.

These are the toolkit's definitions, not Apple's. Compare each against the app's own previous weeks, not an industry benchmark. Use `Counts`, never the columns the tool marks *summed — overcounts*. Apple adds noise to small numbers, so a market with a few hundred impressions is not evidence of anything.

If the tool returns 403, the key cannot read reports (it needs Admin, Sales and Reports or Finance) — say so and fall back to what the PM can export from App Store Connect.

Then:
- Which markets in `app.target_markets` underperform the others
- Whether visibility or conversion is the constraint — few impressions is a discoverability problem; many impressions converting poorly is a listing problem

Route to `/astra-mobile-aso-keywords` when the constraint is visibility, and to the listing (screenshots, first three lines, ratings) when it is conversion. A 1-point store conversion gain applies to the whole funnel and costs nothing per install.

### Step 4: Identify the loop actually running

Paid acquisition is not a loop — it is a pump that stops when you stop paying. Ask which self-reinforcing loop, if any, is underneath it. From Product Growth Strategy §28:

| Loop | Mechanism | Evidence it's running |
|------|-----------|-----------------------|
| **Viral** | users bring users through sharing, collaboration, invites | measurable invite → install → invite chain |
| **Content** | users create content that attracts users | user content driving organic discovery / search traffic |
| **Paid** | revenue funds acquisition, acquisition creates revenue | LTV > CAC with payback inside the cash cycle |
| **Sales** | usage and references feed the next sales cycle | not applicable to consumer mobile |

**Name the loop, then measure whether it closes.** A paid loop only closes if payback lands inside the period you can finance — LTV exceeding CAC eventually is not the same as the loop working. If no loop closes, the honest finding is that the app has distribution, not growth, and more spend buys more of the same problem.

Cross-check against the company type from Product Growth Strategy §17: mass market relies on virality and content volume, prosumer on niche virality. If the app is priced mass market but the only loop is paid, the model and the machine disagree.

### Step 5: Diagnose the drop

When a specific channel fell, work these in order and stop when one explains it:

1. **Did tracking break?** Attribution changes, SDK updates, and consent-prompt changes look exactly like a channel dying. Verify raw install counts against the store console before anything else.
2. **Did the channel change?** Campaign paused, creative rotated, budget moved, bid strategy changed. Check spend before behaviour.
3. **Did the store listing or ranking change?** A ranking drop reduces organic while paid holds steady — the shape of the decline tells you which.
4. **Did the market change?** Seasonality, a competitor launch, a platform policy change. Compare against the same period last year, not last month.
5. **Did the product change?** A rating drop after a bad release depresses store conversion across every channel at once.

For a metric decline that isn't channel-specific, use `/astra-mobile-metric-investigation` — it carries the full stop-gate sequence.

### Step 6: Output

```markdown
# Acquisition Diagnosis: [App]

**Period:** [range] vs [same period last year]
**Mix:** [X]% organic / [Y]% paid · largest channel [name] at [Z]% of installs
**Loop:** [viral / content / paid / none identified] — [closes / does not close]

## Channel Quality
| Channel | Installs | Activation | D30 | Paying users | CAC | LTV:CAC |
|---------|----------|-----------|-----|--------------|-----|---------|

## Store Step
Conversion [rate] by market · constraint is [visibility / conversion]

## Primary Finding
[What is actually wrong, with the evidence]

## Recommended Actions
1. [Reallocation or fix, with the channel and the expected effect]
2. …

## Risks
[Concentration, tracking gaps, or loops that don't close]
```

### Step 7: Follow Up

- Visibility constrained → `/astra-mobile-aso-keywords`
- Acquired users don't activate → `/astra-mobile-activation-audit` (the channel may be fine and onboarding broken)
- Users activate but don't pay → `/astra-mobile-diagnose-monetization`
- Competitor pressure on a channel → `/astra-mobile-competitive-brief`
- Recurring watch → `/astra-mobile-metrics-review`

- Retention or conversion campaign is the lever → `/astra-mobile-campaign-audit`
## Tips

- Volume is the vanity number here. Rank channels by paying users, and the ordering usually changes.
- Never scale a channel before measuring its cohort's retention. Scaling a low-quality channel scales the problem and buys a worse average.
- Store conversion is the highest-leverage number in this skill: it multiplies every channel at once and costs nothing per install.
- Compare against the same period last year. Acquisition seasonality is strong enough that month-over-month comparisons routinely invent findings.
- Paid is a pump, not a loop. If nothing compounds underneath it, budget is the product strategy.
