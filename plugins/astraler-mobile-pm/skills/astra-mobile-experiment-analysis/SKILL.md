---
name: astra-mobile-experiment-analysis
description: Evaluate A/B experiment results for onboarding flows, paywalls, or any product experiment. Handles experiment fairness checks, segmentation analysis, statistical significance, revenue impact, and clear winner/loser determination. Use when analyzing onboarding experiments, paywall experiments, feature experiments, or any A/B/multivariate test.
argument-hint: "<experiment name or type (onboarding/paywall/feature)>"
---

# Experiment Analysis

> Based on team playbooks: Onboarding Experiment Analysis + Paywall Experiment Analysis. Uses `analyze_ab_test` MCP tool for statistical calculations.
>
> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Comprehensive experiment evaluation for mobile apps.

> **When NOT to use:** for a quick, simple A/B test (e.g., a single Firebase 2-variant rollout), `/astra-mobile-ab-test-analysis` is faster. Use `/astra-mobile-experiment-analysis` when the experiment is an onboarding flow, paywall, or feature test that needs fairness checks, segmentation, and revenue impact.


> **Every number in this skill's output carries a link to the query that produced it, or a label saying it was assumed.** See [EVIDENCE.md](../../EVIDENCE.md).

## Usage

```
/astra-mobile-experiment-analysis $ARGUMENTS
```

## When to Use

- Analyzing results of onboarding experiments
- Analyzing results of paywall experiments
- Analyzing any A/B or multivariate product experiment
- Re-evaluating historical experiments

## Workflow

### Step 0: Data Source (`~~product analytics` connector)

Call `get_project_context` first — it supplies `analytics.amplitude.project_id` (which project to query). Don't ask the PM for anything the manifest already holds.

**If the manifest has no analytics section** — `get_project_context` renders `_(no analytics configured)_` — don't just ask and move on. Asking works for this session and leaves the next one identical.

1. Ask for only the id this skill needs (the Amplitude project id), not the whole set
2. Offer to persist it with `save_project_context` so it is asked once, not every session
3. If the PM declines or is unsure, proceed with the value they give for this run, and tell them `/astra-mobile-project-init <slug> fill` fixes it permanently without re-running Figma discovery

If the team runs experiments via **Amplitude Experiment** (Settings → Connectors: `https://mcp.amplitude.com/mcp`), pull results directly.

Tools for this skill:
- `search_amp_entities(entityTypes=["EXPERIMENT"])` + `use_amp_experiments(action="get")` → list active/recent experiments for this project
- `use_amp_experiments(action="analyze")` → per-variant metrics, conversion rates, lift, segment breakdowns
- `get_from_url(...)` → if PM pastes the experiment URL, expand directly
- `query_amplitude_data(...)` → secondary/guardrail metrics not in the experiment panel

Pass the variant-level numbers (users, conversions) from `use_amp_experiments(action="analyze")` into the `analyze_ab_test` MCP tool in Step 4 for z-score / significance. Fallback: PM pastes Firebase/Amplitude CSV export.

### Step 1: Identify Experiment Type

Ask PM:
- **Type**: onboarding / paywall / feature / other?
- **Experiment name/ID**: for tracking reference
- **Variants**: how many? what does each variant change?
- **Primary metric**: what defines "winning"?
- **Duration**: how long has it run?

### Step 2: Fairness Checks

**First: is there a control arm, and is assignment randomised?** Ask this before any comparison,
because the answer decides whether the rest of this skill applies at all. Many things a team
calls an experiment are a staged rollout or a set of geo-targeted configs — the arms are real,
the assignment is not random, and the differences between them are mostly differences between
the populations they were shown to.

Establish both, from the data rather than from what the config is named:

- **A control arm exists** if one variant is the unchanged baseline and is still receiving
  traffic. A baseline that was *retired* when the variants launched is not a control — it can
  only be compared across time, against a period when everything else was different too. Say so
  and name what you are using in its place.
- **Assignment is randomised** if each arm's population looks like the others on the dimensions
  that move the metric — country first, then platform, app version, and acquisition channel. An
  arm that is ~100% one country while another has none of it is segmented, not randomised.

**When assignment is not randomised, every comparison must be within a stratum**, and the
blended table across arms is not a result — it is a population mix. Report the within-stratum
comparison and say which stratum, or say the question cannot be answered with the arms as they
stand. Do not name a winner off the blended table.

> A real run: on the all-country table one variant led at 16.01% and looked like the winner.
> Controlled for country it was 5.7pp *worse* than control. The same variant read 21.50% in the
> US and 11.20% outside it — geography was a 2x effect, larger than anything the experiment was
> testing, and one arm had 7,608 viewers per week and zero US traffic.

**Where there is no control at all, that is the finding**, and it outranks any variant ranking:
until one exists no change to that surface is measurable. Recommend freezing one arm as the
declared control or restoring a holdout, and mark the arm comparisons as provisional. Record it
with `blocked_analyses[+]` so the next run does not rediscover it.

**When one population is served under several surface ids, split by id before comparing with
any baseline.** A blended rate moves both the rate and the population it is applied to, and
the loss figure with them. *A real run: the 10-country read reported 8.78% on 8,086 viewers
and ≈355 trials lost per week. Split by id, the geo-flag arm was 7.84% on 4,837 viewers and a
third id nobody had named was 10.33% on 3,200 — older builds that never read the flag. The
analysis a week earlier had split them; the final read did not, and nothing in the output
showed the difference.*

Then verify the rest of experiment integrity:

**Confirm users were evenly exposed to the tested surface.** For a paywall test the playbook
asks for paywall view rate to be equal across variants — allocation being correct is not the
same as exposure being correct. A variant that assigns 50% of users but shows its paywall to
fewer of them will read as a conversion difference when it is a delivery difference, and no
SRM check catches it.

**Define each arm by the experiment's exposure event grouped by variant, then step to the
surface.** Defining an arm by the id of the surface it shows counts everyone who was served
that id, including users the experiment never enrolled, because the control's id is usually
also the default. *A real run: the control defined by paywall id had 9,988 US viewers; the
randomised control had 5,590. The paid rates happened to agree (6.52% vs 6.40%), which is
luck, not method — the extra 4,400 users were old builds that never evaluated the flag.*


**Localization Check**
- If pricing differs by region, evaluate PER REGION
- A variant might win in US but lose in Vietnam due to price sensitivity
- Check: variant distribution by country

**Sample Size & Power**
- Before reading any result, ask what movement the test could have detected at all. An underpowered test that shows "no difference" has told you nothing
- Compute the minimum detectable effect for the sample you have, or state the sample needed for the effect you care about
- Rule of thumb for a conversion metric: detecting a 10% relative lift on a 5% baseline needs roughly 30k users per variant at 80% power. Small tests need large effects
  - *This figure, the Bonferroni correction below, and the SRM check are standard
    experimentation practice, not the team playbooks. The playbooks say to wait for
    statistical significance and point at an external article and Amplitude's "measured as
    Significance" option; they set no sample floor and no multiple-comparison rule. Say so
    when a decision turns on one of them.*
- **If the test could never have detected the effect you're looking for, say so and stop** — extend or accept it as inconclusive, don't hunt for significance in segments

**Traffic Balance (SRM check)**
- "Roughly equal" is not a check. Sample Ratio Mismatch is the formal test: compare observed split against intended split with a chi-square test
- If the experiment platform exposes an SRM flag (Amplitude returns `srmDetected`), read it directly — and recompute it on the exposure event for the window you are reading. A flag read a week earlier, before a rollout-weight change reset the window, says nothing about this window. *A real run cited `srmDetected: false` from 26/08 for a window that began 22/08; one query on the exposure event gave 8,296 / 2,705 / 2,702 against 60.5 / 19.8 / 19.7 and settled it.*
- **SRM is disqualifying, not a caveat.** A significant mismatch means bucketing or instrumentation is broken, so the variants aren't comparable and no result from the test is trustworthy — including results that look good
- Report expected vs actual allocation as percentages when it fires

**Time Period Check**
- Run for at least 2 full weeks (cover weekday + weekend patterns)
  - *Standard practice, not this skill's two playbooks: a fortnight covers both weekend cycles,
    so a test read over one week carries whatever that week's day-mix was. Neither Onboarding nor
    Paywall Experiment Analysis sets a minimum duration; Lifecycle Marketing Campaigns §7.2 sets
    "Minimum 14 days OR until sample size reached, whichever later" for campaign tests — the
    same fortnight, from a playbook.*
- Check: does the result hold across different days?
- Red flag: result only appears on certain days

**Platform Split (mandatory for monetization experiments)**
- The playbook evaluates experiments **per platform, always** — iOS and Android subscription behaviour differs greatly
- Never declare a paywall winner on a blended iOS+Android number
- Check: variant results computed separately for each platform

**Ad Traffic Stability**
- If ad performance swung during the test window, that noise lands in your variants
- Prefer running the evaluation on BAU campaigns only, excluding campaigns with high performance variance
- Check: acquisition-source mix and campaign performance across the test window

**Region tiering (when traffic is thin)**
- If pricing is regional but no single market has enough traffic, cluster into tiers — e.g. Tier-1 US/CA, Tier-2 AUS/EU, Tier-3 ROW — and aim for a similar tier mix across variants

### Step 3: Analyze Results by Experiment Type

#### For Onboarding Experiments:

| Metric | What to Measure |
|--------|----------------|
| **Full Funnel Analysis** | Where each variant loses users, step by step |
| **Onboarding Completion** | % users who complete all onboarding steps |
| **Install to Aha Moment** | Often *the* primary metric for onboarding experiments, ahead of ARPU |
| **Time to Aha Moment** | How long it takes — and it sets the conversion window for the metric above |
| **Install to Habit Moment** | Reaching repeat use, not just first value |
| **Permission Grant Rate** | % granting notifications, tracking, etc. |
| **Trial Start Rate** | % starting free trial (if applicable) |
| **New User Key Event Retention — D7 / WK2** | Secondary; may only be readable after the experiment closes |

**Set the conversion window from the behaviour, not the default.** The playbook's own example: if
Time to Aha Moment is usually 3 days, use a 4-day window for Install to Aha Moment. That is why
Time to Aha Moment is measured alongside — it calibrates the metric above it.

Key question: Does the variant improve activation AND retention, not just completion?

**If an onboarding and a paywall experiment run at once, evaluation takes longer for both** —
there are now four segments (onboarding A × paywall A, A × B, B × A, B × B), not two. Say so
before either is read as decided.

#### For Paywall Experiments:

**Primary metrics** (per the playbook):

| Metric | What to Measure |
|--------|----------------|
| **Paywall View Rate** | % of onboarding users who actually reach the paywall |
| **Install-to-Trial CR** | % of installs that start a trial |
| **Trial-to-Paid CR** | % of trial users who convert to paid — as one funnel step on the same users, never trial-converted-within-7d over trial-started-within-1d |
| **Install-to-Paid CR** | % of installs that end up paying |
| **New Subscriber Share** | share of subscribers that are new vs returning |
| **ARPPU** | average revenue per *paying* user |
| **ARPU** | average revenue per user — **this is the metric that decides the winner** |
| **D0 Subscription Cancellation Rate** | trials cancelled the same day they start |

**Secondary metrics** — engagement and retention. A paywall change can hurt how well users reach the Aha Moment or retain in the app. Check these before any final call; a monetization win that damages activation is not a win.

Key question: does ARPU improve? Conversion rate alone can mislead.

**ARPU vs ARPPU — read them together.** A variant can *lose* on ARPU while *beating* the baseline on ARPPU. That means it converts a smaller share of users but the ones who do convert pay more. The experiment still fails, but it points at a follow-up hypothesis: keep the higher price point, fix the reach.

**Revenue calculation:**
```
ARPU  = Total subscription revenue / Total users in the variant
ARPPU = Total subscription revenue / Paying users in the variant
```
Chaining from rates instead of totals: `ARPU = Install-to-Trial CR × Trial-to-Paid CR × Price`. That already yields a per-user figure — do **not** divide by user count again.

Set a conversion window that matches the flow: for an onboarding paywall without a trial, up to 1 day is reasonable.

A variant with lower trial start but higher trial-to-paid may still generate more revenue — which is exactly why ARPU, not conversion rate, is the decider.

#### For Feature Experiments:

| Metric | What to Measure |
|--------|----------------|
| **Feature Adoption** | % users who try the feature |
| **Feature Retention** | % users who use it again |
| **Impact on Core Metrics** | Did it improve retention, engagement, revenue? |
| **Guardrail Metrics** | Did anything important get worse? |

### Step 4: Statistical Analysis

Use `analyze_ab_test` MCP tool for calculations:
- Conversion rates per variant
- Relative lift (%)
- Statistical significance (z-score, p-value)
- Confidence level vs threshold (usually 95%)

**Multiple Metrics**
- Every additional metric read at p<0.05 adds another chance of a false positive. Read 20 metrics and one will look significant by luck alone
- Reading 5 or more metrics: apply a Bonferroni correction — the threshold becomes `0.05 / number of metrics`
- Declare the primary metric **before** looking; a secondary metric that wins is a hypothesis for the next test, not this test's result

### Step 5: Segmentation Analysis

Break results by key segments — aggregate results can hide important differences:

| Segment | Check for |
|---------|----------|
| **Platform** | iOS vs Android (different user behavior) |
| **Country** | Especially if pricing differs |
| **New vs Returning** | New users respond differently |
| **Acquisition Source** | Organic vs paid users |
| **Device Type** | Phone vs tablet |

Red flag: variant wins overall but LOSES in your most valuable segment.

### Step 6: Decision Framework

| Situation | Decision |
|-----------|----------|
| Significant win + no guardrail regressions | **SHIP** winner |
| Significant win + guardrail concern | **INVESTIGATE** segment |
| Not significant + positive direction | **EXTEND** test duration |
| Not significant + flat | **KILL** test, try new hypothesis |
| Significant loss | **KILL** variant, document learnings |
| Mixed across segments | **SEGMENT** rollout (different variants per segment) |

For monetization experiments, "significant win" means **ARPU**. Read the other metrics to understand *why* the variant won or lost, but don't let a better conversion rate override a worse ARPU.

**Stopping early.** The default is to wait for statistical significance — in Amplitude, Funnel Charts have a "measured as Significance" option. Review results daily so a decided experiment isn't left running. The playbook allows **two** early stops, not one:

- One variant **consistently underperforms across multiple days and across multiple key
  metrics**.
- **No meaningful pattern emerges after sufficient traffic** — a null result is a result, and
  an experiment that has spent its traffic without separating the arms should be ended rather
  than left running for a significance it is not going to reach.

The second one is the one teams forget, and it is the one that frees traffic.

### Step 7: Document Learnings

Win or lose, every experiment generates knowledge:

```markdown
## Experiment: [Name]
- **Hypothesis**: [What we expected]
- **Result**: [What actually happened]
- **Why**: [Our best explanation]
- **Learning**: [What we know now that we didn't before]
- **Next**: [What to test next based on this learning]
```

## Output

```markdown
# Experiment Analysis: [Name]

## Setup
| | |
|---|---|
| Type | [onboarding/paywall/feature] |
| Variants | [list] |
| Duration | [dates] |
| Primary Metric | [metric] |

## Fairness Checks
| Check | Status | Note |
|-------|--------|------|
| Localization | [✅/⚠️] | |
| Sample Size | [✅/⚠️] | |
| Enrollment Balance | [✅/⚠️] | |
| Time Period | [✅/⚠️] | |

## Results
| Variant | [Primary Metric] | Lift | Significant? |
|---------|-----------------|------|-------------|

## Segment Breakdown
[Key differences by segment]

## Decision: [SHIP / EXTEND / KILL / INVESTIGATE]
[Reasoning]

## Learnings
[What we learned regardless of outcome]

## Next Steps
1. [Action items]
```

## Follow Up

- Create `~~project tracker` ticket for rollout or next experiment
- Document in `~~knowledge base` — if the experiment has a page from `/astra-mobile-write-experiment`, write the result into its **Results** and **Learnings** sections
- Update stakeholders via `/astra-mobile-stakeholder-update`
- If onboarding change → re-evaluate with `/astra-mobile-activation-audit`
- If paywall change → monitor revenue with `/astra-mobile-metrics-review`

## Tips

- Revenue per User > Conversion Rate for paywall experiments
- Always check segment breakdowns — aggregate results lie
- Negative results are valuable — document what you learned
- Don't stop experiments early — p-hacking risk
- One experiment at a time per funnel stage to avoid interaction effects
