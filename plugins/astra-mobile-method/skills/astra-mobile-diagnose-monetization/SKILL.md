---
name: astra-mobile-diagnose-monetization
description: Find where subscription revenue leaks — paywall reach, trial conversion, billing recovery, and price-to-model fit. Walks the revenue funnel stage by stage against healthy ranges, then sizes each leak in revenue terms. Use when revenue is flat while usage grows, trial conversion drops, churn rises, or before changing pricing or packaging.
argument-hint: "<app name, or the revenue symptom you're seeing>"
---

# Diagnose Monetization

> Based on team playbooks: Paywall Experiment Analysis (metric set), Product Growth Strategy §17 (product-model fit), Lifecycle Marketing Campaigns §8 (healthy ranges). Uses `search_knowledge` for the source material.
>
> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Revenue problems are rarely "the price is wrong". They are usually a leak at one specific stage, and the stage matters more than the size — a paywall nobody reaches and a paywall nobody converts on need opposite fixes.


> **Every number in this skill's output carries a link to the query that produced it, or a label saying it was assumed.** See [EVIDENCE.md](../../EVIDENCE.md).

## Usage

```
/astra-mobile-diagnose-monetization $ARGUMENTS
```

## When to Use

- Revenue is flat or falling while active users grow
- Trial-to-paid conversion dropped and nobody knows which step moved
- Subscriber churn is rising
- Before a pricing or packaging change, to establish what is actually broken
- After a paywall experiment, to understand why a variant lost

**When not to use:** to evaluate a single paywall experiment, use `/astra-mobile-experiment-analysis`. To project revenue for an app that doesn't exist yet, use `/astra-mobile-lean-business-case`.

## Workflow

### Step 0: Data Source (`~~product analytics` connector)

Call `get_project_context` first. It supplies `analytics.amplitude.project_id` (which project to query), `analytics.bigquery.dataset` (revenue source of truth — subscription events reconcile there, not in Amplitude), `analytics.amplitude.revenue` (the revenue events and properties), and the `monetization` block: `primary_model`, `price_points`, `store_commission`. Don't ask the PM for anything the manifest already holds.

**Measure ARPPU, churn and trial-to-paid — do not read them.** Every leak in Step 2 is sized in ARPPU, so it has to be the current one, for the period you are analysing, not a figure someone typed in months ago. Follow [MEASURING-REVENUE.md](../../MEASURING-REVENUE.md) before quantifying anything: it covers the currency trap, the gross/net split, the denominator overlap, and why the plan mix changes what ARPPU means. The static figures under `monetization` are the fallback for when there is nothing to query, and they are labelled as superseded in the manifest render when there is.

**If the manifest has no analytics section** — `get_project_context` renders `_(no analytics configured)_` — don't just ask and move on. Asking works for this session and leaves the next one identical.

1. Ask for only the id this skill needs (the Amplitude project id and the BigQuery dataset — revenue has no source of truth without the latter), not the whole set
2. Offer to persist it with `save_project_context` so it is asked once, not every session
3. If the PM declines or is unsure, proceed with the value they give for this run, and tell them `/astra-mobile-project-init <slug> fill` fixes it permanently without re-running Figma discovery

Tools for this skill:
- `query_amplitude_data(...)` → each funnel stage, segmented by platform and country
- `use_amplitude_cohorts(...)` → size the population at each stage; also to define paying vs free segments
- `get_amp_taxonomy(action="events")` / `get_amp_taxonomy(action="properties")` → confirm which events carry the subscription lifecycle before computing anything
- `search_knowledge("paywall experiment analysis")` / `search_knowledge("lifecycle marketing subscription")` → the source playbooks

**Where money is authoritative.** When the app's subscription events are piped into Amplitude with a revenue property, Amplitude can compute ARPPU and the funnel from one source — that is the fast path, and `analytics.amplitude.revenue` says whether it is available. `raw_subscription_events` in `analytics.bigquery.dataset` remains the accounting source of truth: reconcile against it before publishing a revenue figure outside the team. If the two disagree, BigQuery wins and the gap is itself a finding — flag it as a taxonomy issue for `/astra-mobile-data-taxonomy`.

**For an iOS app, cross-check against Apple — this is a step, not an option.** Run it before you
write the funnel, and put its line in the report even when it agrees. Two calls:

- `fetch_app_store_sales_report(report_type="SALES", frequency="WEEKLY", report_date=<each Sunday in the window>, app_id=<the app's numeric id>, group_by="Product Type Identifier")` — sum `Developer Proceeds × Units` on the in-app-purchase rows (product types starting `IA`). **Per currency.** Apple reports every storefront in its own currency — Smart Printer's week to 2026-09-20 spans 43 of them — so compare Apple's USD total against the USD share of the analytics figure, or convert and say at what rate. Comparing Apple's USD against a USD-normalised total is the mistake this step exists to catch.
- `fetch_app_store_sales_report(report_type="SUBSCRIPTION_EVENT", frequency="DAILY", app_id=..., group_by="Event")` — Apple's own count of renewals, cancellations, refunds and trial conversions for a day, and `SUBSCRIPTION` for active subscriptions, billing retry and grace period on that day (counts, not revenue).

If you cannot run it — no key, no vendor number, a 403 — say so in the report where the line
would have been. "Not cross-checked" is a finding; leaving the line out is not.

### Step 1: Check instrumentation before diagnosing

A revenue "leak" that is actually a tracking gap wastes a week. Confirm with `get_amp_taxonomy(action="events")`:

- `Paywall Viewed` fires with a `placement` property (else you cannot attribute conversion to a paywall)
- `Trial Started`, `Trial Converted`, `Subscription Renewed`, `Subscription Cancelled` all exist
- Backend identity events exist: `Purchase Restored`, and the billing states below

Missing any of these: stop, and route the PM to `/astra-mobile-data-taxonomy`. Diagnosing on a broken funnel produces confident nonsense.

### Step 2: Walk the revenue funnel

Two kinds of row below, and mixing them up is the usual source of an impossible funnel:

- **Entry rates** (paywall reach, install→trial) are measured against a *population* — active users or installs — because there is no funnel stage above them.
- **Conversion rates** (trial→paid, intro→standard) are measured against **the stage immediately above**, never against all users.

Segment every row by platform — iOS and Android subscription behaviour differs enough that a blended number describes neither.

| Stage | Rate | Healthy range | Alert |
|-------|------|---------------|-------|
| Paywall reach | Paywall Viewed / active users | app-specific — set a baseline | — |
| Install → Trial | Trial Started / installs | app-specific — set a baseline | — |
| **Trial → Paid** | Trial Converted / Trial Started | **40-60%** | **< 30%** |
| Intro → Standard † | renewed at standard price / intro subscribers | **60-80%** | **< 50%** |
| Install → Paid | paying users / installs | = install→trial × trial→paid | — |
| New Subscriber Share | new / (new + returning) subscribers | app-specific | — |

† Not part of the Paywall playbook's metric set — this stage and its range both come from Lifecycle Marketing §8 (SUB-04). Everything else in the table is the Paywall playbook's.

The ranges above come from the Lifecycle Marketing playbook and are **directional, not targets** — adjust for app maturity and segment. Where a row says app-specific, take the baseline from `metrics_targets` or from the same period last year rather than inventing a number.

**Find the leak, then size it.** The stage with the worst gap against its range is where to look; but before acting, express the gap in revenue: *"trial→paid at 24% instead of 45% costs roughly N subscribers per month × ARPPU"*. A large percentage gap on a tiny stage is not the priority.

### Step 3: Diagnose the leak by stage

**Low paywall reach** — users never see the offer. Look at placement: `query_amplitude_data` broken down by the `placement` property. A paywall only shown in Settings will underperform one shown at the moment of value. This is a product surface problem, not a pricing problem.

**Low install → trial** — the offer is seen but not started. Check: is the trial requiring payment details up front? Is the value proposition on the paywall specific to what the user was just doing? Segment by acquisition source — users from a misleading ad never intended to pay.

**Low trial → paid** (below 30%) — the strongest signal in the funnel. Three distinct causes, and they need different fixes:
- Users never reached the product's Aha Moment during the trial → this is an activation problem wearing a monetization costume. Run `/astra-mobile-activation-audit`.
- Users reached value but the price exceeds it → see Step 4.
- Users forgot the trial was ending → a lifecycle campaign gap, not a product gap. Check whether trial-ending reminders exist and are firing.

**High D0 cancellation** — users cancel the same day they start the trial. Almost always a trust or expectation problem: unclear terms, surprise price, or a paywall that oversold. Read the paywall copy against what the app actually delivers.

### Step 4: Test price against model fit, not against intuition

Before concluding "the price is wrong", check whether the price is even in the right order of magnitude for the business you are. From Product Growth Strategy §17:

| Company type | ARPPU | Customers needed | Acquisition levers |
|--------------|-------|------------------|--------------------|
| Mass market | ~$10 | ~10M | virality, content volume |
| Prosumer | ~$100 | ~1M | virality in targeted niches |
| SMB | ~$1,000 | ~100k | review sites, evangelists |
| Mid-market | ~$10,000 | ~10k | product-led growth, self-serve |
| Enterprise | ~$100,000 | ~1,000 | solution depth, complex sales |

Place the app on this table using its **actual ARPPU** (from BigQuery, not the list price — discounts, intro offers, and regional pricing move it). Then ask whether the customer count the model implies is reachable through the acquisition levers you actually have.

A consumer mobile subscription is almost always mass market or prosumer. The common failure is prosumer pricing with mass-market acquisition, or the reverse: mass-market pricing that needs 10M users the channels can't deliver.

**Willingness to pay** — where the model fit looks right and conversion is still low, segment ARPPU by country and platform. Wide variance means the single global price is wrong for some markets, not wrong everywhere. Regional tiering is the fix, not a global price cut.

### Step 5: Check revenue retention, not just acquisition

Revenue already won leaks too, and these stages have the clearest thresholds:

| Stage | Healthy | Alert | What it means |
|-------|---------|-------|---------------|
| Uncancel rate (after cancellation) | 15-25% | < 10% | win-back campaigns absent or ineffective |
| Grace period resolution | 50-70% | < 35% | payment retry and messaging are failing |
| Billing issue → payment updated in 7d | 40-60% | < 25% | involuntary churn is being left on the table |
| 30-day resurrection | 3-8% | < 1% | no meaningful reactivation motion |

**Involuntary churn is the cheapest revenue in the funnel.** Users whose card simply failed already decided to pay. If grace-period resolution is below 35%, fix that before touching price — it is recovering revenue from people who never chose to leave.

### Step 6: Output

```markdown
# Monetization Diagnosis: [App]

**Model fit:** [company type] · actual ARPPU $[X] · implied customers needed [N]
**Measured over:** [date range] · segmented by [platform / country]

## Revenue Funnel
| Stage | Rate | Healthy | Status | Monthly revenue at stake |
|-------|------|---------|--------|--------------------------|
| | | | 🟢/🟡/🔴 | |

**Apple cross-check (iOS):** proceeds per Apple Sales Reports $[X] in [currency] for [window],
against $[Y] of the analytics figure in the same currency — [agrees within the commission and
tax spread / differs by N%, which is a finding]. Or: not cross-checked, because [reason].

## Primary Leak
[Stage] at [rate] against [healthy range].
**Sized:** [N users/month × ARPPU = $X/month]
**Cause:** [which of the causes in Step 3, and the evidence for it]

## Revenue Retention
[The four Step 5 rates, with any below alert threshold called out]

## Recommended Actions
1. [Highest revenue-at-stake action, with the stage it fixes]
2. …

## Instrumentation Gaps
[Anything Step 1 found missing — these block re-measuring after the fix]
```

### Step 7: Follow Up

- If the leak is trial→paid and users never activated: `/astra-mobile-activation-audit`
- If a price or paywall change follows: write the experiment with `/astra-mobile-write-experiment`, read its results with `/astra-mobile-experiment-analysis`, and read ARPU as the decider
- If instrumentation is missing: `/astra-mobile-data-taxonomy`
- Recurring watch: `/astra-mobile-weekly-report` flags subscription events dropping week over week
- `search_knowledge("subscription lifecycle events")` for the full event contract

- Leak is at billing recovery or win-back → `/astra-mobile-campaign-audit` first. The playbook already specifies a campaign for most of these stages, and checking whether it runs costs a fraction of building anything
- Finding is worth acting on → `/astra-mobile-sprint-planning` to fit it to real capacity, or `/astra-mobile-roadmap-update` if it competes with other bets
## Tips

- Diagnose the stage before the size. A 5-point gap at trial→paid usually outweighs a 30-point gap at a stage almost nobody reaches.
- Never read a monetization funnel blended across iOS and Android. The platforms differ enough that the average describes neither.
- Involuntary churn (billing failures, grace periods) is the least glamorous and highest-yield place to start.
- A price change is the last resort, not the first — it is the only lever you cannot cleanly reverse once customers have seen it.
- Revenue reconciles in BigQuery. If your Amplitude number is the one in the deck, expect finance to disagree.
