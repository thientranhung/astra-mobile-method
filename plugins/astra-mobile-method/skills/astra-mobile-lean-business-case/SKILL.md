---
name: astra-mobile-lean-business-case
description: Create a 1-page investment memo proving Annual Recurring Revenue potential for a new app idea. This is the Stage 4 gate in PM Workflow — every new app requires this before Dev starts. Covers market sizing (TAM/SAM/SOM), MRR projection, ROI lifecycle, and go/no-go recommendation. Use when a new app idea passed triage and the PM asks "is it worth building", "business case", "ARR potential", or needs the GO before definition starts.
argument-hint: "<app name or idea>"
---

# Lean Business Case

> Stage 4 Gatekeeping: "Every new app requires a 1-page investment memo proving Annual Recurring Revenue potential before Dev starts."
>
> **When to use this vs the other go/no-go skills:** `/astra-mobile-lean-business-case` is the financial gate for leadership — TAM/SAM/SOM, MRR projection, unit economics, GO/NO-GO. It assumes the idea already cleared the earlier gates: `/astra-mobile-triage-brief` (fast 10-min screen) and, for deep product vetting, `/astra-mobile-idea-evaluation`. Use this when the decision hinges on "can this make money?", not "is the idea good?".


> **Every number in this skill's output carries a link to the query that produced it, or a label saying it was assumed.** See [EVIDENCE.md](../../EVIDENCE.md).

## Usage

```
/astra-mobile-lean-business-case $ARGUMENTS
```


**When not to use:** for a bet inside a product that already ships, use `/astra-mobile-idea-evaluation`. To judge a feature that is already live, use `/astra-mobile-feature-health-check`. Once the decision is made and you want to know how it fails, use `/astra-mobile-pre-mortem`. This is the Stage 4 gate for a new app before development starts.

## Workflow

### Step 1: Gather Inputs

Ask by [CHALLENGE.md § 1](../../CHALLENGE.md#1-ask-before-drafting): first take what the manifest, the tools and earlier documents already say, then ask in one batch only the two to four things that would change this document, each with your recommended answer.

Call `get_project_context` first and reuse what the manifest already holds — `app.category`, `app.platforms`, `app.target_markets`, `monetization.primary_model`, `competitors`, and `metrics_targets` — so you only ask the PM for what's genuinely missing. Don't re-ask for fields the manifest already answers.

Then pull from the PSM if `/astra-mobile-growth-strategy-canvas` was run (`search_knowledge("growth strategy")`), and confirm or fill the gaps:

- **App name & category** · **Target platform** · **Target markets** — prefill from manifest
- **Monetization model** & **planned price points**
- **Competitor references** (top 3 with estimated revenue if known)

This is a decision-maker's memo: every number you gather has to move the GO/NO-GO, or it doesn't belong.

### Step 2: Market Sizing

Calculate TAM → SAM → SOM:

**Total Addressable Market (TAM)**
- Category search volume (App Store + Google Play)
- Total category downloads/month globally
- Source: AppTweak, Sensor Tower, or PM estimates

**Serviceable Addressable Market (SAM)**
- TAM filtered by: target platforms, target markets, language
- Narrow by user segment fit

**Serviceable Obtainable Market (SOM)**
- Realistic capture rate in Year 1 (typically 0.5-3% of SAM for new apps)
- Based on: channel strategy, marketing budget, competitive density

| Metric | Value | Source / Assumption |
|--------|-------|---------------------|
| TAM (monthly users) | | |
| SAM (monthly users) | | |
| SOM Year 1 (monthly users) | | |
| SOM Year 2 (monthly users) | | |

### Step 3: Revenue Projection

Build MRR/ARR projection:

**Key Assumptions:**

| Assumption | Value | Benchmark |
|------------|-------|-----------|
| Monthly installs (avg Y1) | | |
| Trial start rate | | Industry: 15-30% |
| Trial-to-paid conversion | | Industry: 3-8% (soft paywall), 15-30% (hard paywall) |
| Monthly churn rate | | Measure it when the app is live (see MEASURING-REVENUE.md — count churn on expiry, not cancellation). Industry: 5-10% for subscriptions |
| ARPPU (monthly, per paying user) | | **Gross.** If the app is live and `analytics.amplitude.revenue` is configured, measure it per [MEASURING-REVENUE.md](../../MEASURING-REVENUE.md) and quote the period. If it is not live, use `monetization.arppu_monthly`, or a comparable app's figure with the comparison named. Never the list price, and never a figure with no period attached |
| Viral coefficient (K) | | Organic: 0.1-0.3 |

**MRR Projection:**

| Month | New Installs | New Subs | Churned | Active Subs | MRR |
|-------|-------------|----------|---------|-------------|-----|
| 1 | | | | | |
| 3 | | | | | |
| 6 | | | | | |
| 12 | | | | | |
| 18 | | | | | |
| 24 | | | | | |

**Key Milestones:**
- Days to $50k MRR: ___
- Days to $100k MRR: ___
- Does this app have a realistic path to $100k MRR within 6 months? **[YES / NO / CONDITIONAL]**

### Step 4: Unit Economics

| Metric | Value | Healthy Range |
|--------|-------|---------------|
| CPI (Cost Per Install) | | **Measure it from `~~attribution` if one is connected** — it holds spend and installs; the analytics tool holds neither. If nothing is connected, say so, then use $1-5 (iOS), $0.5-3 (Android) and mark the whole unit-economics block as an industry-benchmark estimate rather than a measurement. See [CONNECTORS.md](../../CONNECTORS.md) |
| CAC (Cost to Acquire Paying User) | | CPI / install-to-paid conversion rate |
| LTV (Lifetime Value, per paying user) | | ARPPU / monthly churn rate |
| LTV:CAC ratio | | Target: > 3:1 |
| Payback period | | CAC / (ARPPU x gross margin). Target: < 6 months |
| Gross margin | | 1 − store commission, less serving costs. Measure the commission from net/gross rather than assuming 30% — the small-business and second-year rates are 15%. Target: > 70% for apps |

> **Keep both sides of LTV:CAC on the same denominator.** CAC here is the cost to acquire a *paying* user, so LTV must be per *paying* user too — that means **ARPPU** (revenue / paying users), not ARPU (revenue / all users). Dividing ARPU by churn and comparing it to a paying-user CAC understates the ratio by roughly the paid-conversion rate.

### Step 4b: Say whether the differences you are relying on are real

A business case usually rests on a gap between two groups — converts better, retains longer, spends more. State each such gap with the two group sizes and whether it is distinguishable from zero, not as a bare percentage-point difference.

For a rate difference, the check is the same one `/astra-mobile-metric-investigation` Q2 applies: with groups of n₁ and n₂, a difference of a couple of percentage points on groups in the hundreds is usually noise; on groups in the tens of thousands it usually isn't. Run `analyze_ab_test` on the two counts rather than eyeballing it — the tool exists and takes seconds.

**A difference that isn't distinguishable from zero is still an answer**, often a decisive one: "fixing this changes nothing measurable" kills a project faster than any cost estimate. What is not acceptable is quoting the gap as though its size were established when the sample cannot support it.

Also name the group that carries the case. If the whole projection rests on a segment of a few hundred users, that is a finding in its own right — say it next to the number, not in a footnote.

### Step 5: Risk Assessment

Evaluate key risks:

| Risk | Likelihood | Impact | Mitigation |
|------|-----------|--------|------------|
| Category proven on iOS only — Android monetization unproven | | | |
| High competitive density / red ocean | | | |
| Dependency on paid acquisition (no organic loop) | | | |
| Regulatory / policy risk (App Store rejection) | | | |
| Technical complexity / long dev timeline | | | |

**For iOS targets — if `apple-docs` MCP is available**, stress-test 2 additional risks:
- **Apple platform consolidation**: use `list_technologies` + `get_documentation_updates` to check if Apple already ships or signals upcoming native functionality that subsumes the idea (highest-impact, often-missed risk).
- **API deprecation lifecycle**: use `get_platform_compatibility` on the core APIs the app depends on — deprecated/legacy frameworks add yearly migration cost; bake 10-20% engineering overhead into projections.

**For Android targets — if `android-docs` MCP is available**, stress-test 2 additional risks:
- **Google platform consolidation**: use `list_android_packages` + `get_release_notes` to check if AndroidX/Jetpack already ships or signals upcoming functionality that subsumes the idea (highest-impact, often-missed risk).
- **Library deprecation lifecycle**: use `get_api_reference` on the core APIs the app depends on — deprecated classes (especially old support library / pre-AndroidX) add migration cost; bake 10-20% engineering overhead into projections.

### Step 6: Go / No-Go Recommendation

Based on analysis, provide a clear recommendation:

**GO criteria (must meet ALL):**
- Realistic path to $100k MRR within 6 months
- LTV:CAC > 3:1
- Category proven to monetize on target platform(s)
- No blocking risks without clear mitigation

**NO-GO signals:**
- LTV:CAC < 2:1 even in optimistic scenario
- No comparable apps monetizing in this category
- Requires > 6 months dev before revenue validation
- Addressable market too small (SOM < 50k users/month)

**When LTV:CAC cannot be bounded, that is the finding.** A ratio that spans the GO and the
NO-GO threshold at once — because churn, LTV or CAC rests on too short a history — does not
resolve to CONDITIONAL-with-a-footnote. Say the ratio is not determinable, say what would
determine it and by when (usually a stated number of days of subscription history), and
size that as a decision in its own right. It is frequently a bigger decision than the one
being asked about: a business whose LTV:CAC could be 0.3:1 or 5:1 has a more urgent question
than whether to fund this release.

### Step 7: Output

Save the result as a stage document, type `lean-business-case`, by [standards/README.md § Saving a stage document](../../standards/README.md#saving-a-stage-document), `status: draft` until the PM approves it. That is how `/astra-mobile-help` knows this step is done.

```markdown
# Lean Business Case — [App Name]

**Date:** [date]
**PM:** [name]
**Category:** [app category]
**Platform:** [iOS / Android / Both]
**Status:** [GO / NO-GO / CONDITIONAL]

---

## Opportunity Summary
[2-3 sentences: what is the app, who is it for, why now]

## Market Size
| TAM | SAM | SOM (Y1) | SOM (Y2) |
|-----|-----|----------|----------|
| | | | |

## Revenue Projection
| Milestone | Timeline | Confidence |
|-----------|----------|------------|
| $50k MRR | | |
| $100k MRR | | |
| $1M ARR | | |

## Unit Economics
| LTV | CAC | LTV:CAC | Payback |
|-----|-----|---------|---------|
| | | | |

## Key Risks
1. [Risk 1 + mitigation]
2. [Risk 2 + mitigation]
3. [Risk 3 + mitigation]

## Recommendation
**[GO / NO-GO / CONDITIONAL]**

[1-2 sentences justifying the decision]

### If CONDITIONAL:
- [ ] [What needs to be validated before proceeding]
- [ ] [Experiment or data needed]

---
*This business case is a living document. Revisit after first 30 days of launch data.*
```

### Step 8: Next step

One next step, by decision:

- GO → `/astra-mobile-write-bet` if this belongs in the quarterly pipeline, then `/astra-mobile-write-prd` to start the PRD.
- CONDITIONAL → design the validation experiment with `/astra-mobile-write-experiment`, and revisit in 2 weeks.
- NO-GO → record the learnings, and archive the case for future reference.

If the full PSM is not done yet, `/astra-mobile-growth-strategy-canvas` comes first. Otherwise: ask `/astra-mobile-help`.

## Tips

- Be conservative in projections — use bottom-up estimates, not top-down wishful thinking
- For an app already live, don't project these assumptions — measure them: `/astra-mobile-diagnose-acquisition` for CAC and channel mix, `/astra-mobile-diagnose-monetization` for actual ARPPU and conversion
- "Is this category already proven to monetize on Android, or is it an iOS-only behavior?" — always ask this for dual-platform plans
- Benchmark against actual competitor revenue data, not theoretical TAM
- A CONDITIONAL is better than a wrong GO — it sets up a validation step
- This is a 1-page document — keep it concise, numbers-driven, decision-focused
