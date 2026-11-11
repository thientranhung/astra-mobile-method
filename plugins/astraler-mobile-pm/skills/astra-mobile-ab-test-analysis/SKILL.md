---
name: astra-mobile-ab-test-analysis
description: Analyze A/B test results with statistical significance and a clear Ship/Iterate/Kill recommendation. Use when evaluating Firebase A/B test data, deciding whether to roll out a variant, or reviewing experiment results with the team.
argument-hint: "<test name or paste test data>"
---

# A/B Test Analysis

> Uses the `analyze_ab_test` MCP tool from PM Assistant for statistical calculations.
>
> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Analyze A/B test results and make data-driven decisions.

> **When NOT to use:** for onboarding, paywall, or other product experiments that need fairness checks, segmentation, and revenue impact, use `/astra-mobile-experiment-analysis` instead — it layers that domain logic on top of the same statistics. `/astra-mobile-ab-test-analysis` is the lightweight path for a simple A/B test (e.g., a Firebase 2-variant rollout).


> **Every number in this skill's output carries a link to the query that produced it, or a label saying it was assumed.** See [EVIDENCE.md](../../EVIDENCE.md).

## Usage

```
/astra-mobile-ab-test-analysis $ARGUMENTS
```

## Workflow

### 0. Data Source (`~~product analytics` connector)

Call `get_project_context` first — it supplies `analytics.amplitude.project_id` (which project to query). Don't ask the PM for anything the manifest already holds.

**If the manifest has no analytics section** — `get_project_context` renders `_(no analytics configured)_` — don't just ask and move on. Asking works for this session and leaves the next one identical.

1. Ask for only the id this skill needs (the Amplitude project id), not the whole set
2. Offer to persist it with `save_project_context` so it is asked once, not every session
3. If the PM declines or is unsure, proceed with the value they give for this run, and tell them `/astra-mobile-project-init <slug> fill` fixes it permanently without re-running Figma discovery

If the team runs experiments via **Amplitude Experiment** (Settings → Connectors: `https://mcp.amplitude.com/mcp`), pull results directly rather than asking for JSON.

Tools for this skill:
- `search_amp_entities(entityTypes=["EXPERIMENT"])` + `use_amp_experiments(action="get")` → list experiments; pick by name/ID
- `use_amp_experiments(action="analyze")` → pull variant users + conversions per metric → feed into `analyze_ab_test` Step 2
- `get_from_url(...)` → expand a shared Amplitude Experiment URL into structured data

Fallback: If team uses Firebase A/B Testing or another platform — PM pastes JSON export or variant numbers manually (existing flow below).

### 1. Gather Test Data

Ask the user for:
- **Test name**: What was being tested?
- **Test data**: JSON from Firebase A/B Testing, or manual input:
  - Control: users count, conversions count
  - Variant: users count, conversions count
- **Primary metric**: The main metric to evaluate (e.g., conversion rate, retention D7)
- **Secondary metrics**: Other metrics to watch for regressions
- **Confidence threshold**: Default 95%

If the user pastes JSON data, parse it automatically.

**When the arms come from a registered experiment in `~~product analytics`, define them by the exposure event, not by the surface users saw.** A funnel that starts at "viewed paywall X" counts everyone who was served X — including users the experiment never enrolled, because X is also the default. Start at the experiment's exposure event grouped by variant, then step to the surface. *Seen on a real app: the control defined by paywall id had 9,973 viewers; the randomised control had 5,590. The run read the 84.5/15.5 split against a 60.5/19.8 allocation as a pooling artefact and declared SRM uncheckable. It was neither.*

**Name the primary metric's event definition, and keep it the one the test was registered with.** If a previous analysis of the same test used a definition, use that one, or say you changed it and show both. *Seen: "paid" was `Trial Converted` in the first analysis and `Trial Converted` ∪ `Subscription Started` in the re-check. The composite read +6.5%; the registered definition read −6%. Neither was significant, but the sign of the headline came from the definition, not the data.*

### 2. Analyze with MCP Tool

Call the `analyze_ab_test` tool with the provided data. The tool calculates:
- Control and variant conversion rates
- Relative lift (%)
- Z-score for statistical significance
- Whether confidence threshold is met

### 3. Evaluate Results

#### Sample ratio mismatch — check this before reading any result

Compare the observed split against the intended one. A 50:50 test that arrives 52:48 on tens of thousands of users is not rounding; it means assignment or logging dropped users non-randomly, and every number downstream is measuring that instead of the variant.

Feed the two user counts to `analyze_ab_test` against an expected 50:50 and read the significance the same way you would for a conversion difference. **If the split itself is significantly off, stop.** Nothing below is interpretable until the imbalance is explained.

For a registered experiment the check is always available: count the exposure event by variant over the window and compare with the allocation. "SRM cannot be checked on these numbers" means the numbers were taken from the wrong event, not that the check is impossible.

#### Statistical Significance
- Is the z-score above the threshold? (95% → z ≥ 1.96)
- Has the test run long enough? (minimum 2 full weeks, to cover both weekend and weekday behaviour and to let novelty decay)

#### Power — what the test could have detected

A result that misses significance means one of two things, and they lead opposite ways: the effect isn't there, or the test was never big enough to see it. Distinguish them before recommending anything.

Work out the smallest lift this sample could have detected at 80% power, given the control's baseline rate and the users per variant. Compare it against the smallest lift that would have been worth shipping:

- **Detectable lift ≤ the lift worth shipping** → the test was adequate. A null result is evidence of no useful effect.
- **Detectable lift > the lift worth shipping** → the test was underpowered. It has not answered the question, and the honest report says so rather than reporting "no difference".

State both numbers in the output. "No significant difference" without the detectable lift beside it is not a finding, because it cannot be told apart from a test that was too small.

#### Practical Significance
- Is the lift meaningful for the business? (1% lift on a core metric may be huge; 50% lift on a niche feature may not matter)
- What is the absolute impact? (e.g., "300 more conversions per month")

#### Guardrail Metrics
- Did any secondary metric regress significantly?
- **A secondary rate is a step-to-step conversion inside one funnel on the same users.** A numerator from one query over a denominator from another is a ratio of two counts, not a rate, and it will tell a story the data does not. *Seen: paid within 7 days (including direct purchases) divided by trials within 1 day read 40.2% vs 48.6%, and became "the variant filters out junk trials" and a re-run recommendation. The same-user cohort, view → trial → paid, read 31.2% vs 32.6%.* See [EVIDENCE.md](../../EVIDENCE.md), "a ratio of two independent counts is not a conversion rate".
- Are there segment differences? (iOS vs Android, new vs returning)

### 4. Recommendation Framework

| Situation | Recommendation |
|-----------|---------------|
| SRM detected | **STOP** — fix assignment or logging, discard the run |
| Significant + positive + no regressions | **SHIP** — roll out variant to 100% |
| Significant + negative | **KILL** — keep control, document learnings |
| Significant + mixed secondary metrics | **INVESTIGATE** — segment analysis needed |
| Not significant + **adequately powered** | **KILL** — the effect isn't there at a size worth shipping |
| Not significant + **underpowered** | **INCONCLUSIVE** — extend or re-run at the size the power calculation asks for; do not report this as "no difference" |

**Direction is not a result.** When a difference misses significance, whether it points up or down is noise — the same test re-run would as readily point the other way. Splitting the two "not significant" rows by *power* rather than by *direction* is the entire point of this table: it separates "we looked and there is nothing" from "we could not have seen it", which are opposite instructions to the team.

### 5. Follow Up

After the recommendation:
- Offer to create a `~~project tracker` ticket for rollout or follow-up test
- Offer to document the test result in `~~knowledge base`
- Suggest next experiment based on learnings
- If ITERATE: help refine the hypothesis and test design

## Tips

- Never peek at results early and stop the test — this invalidates statistical significance (p-hacking)
- A "negative" result is still a result — document what you learned
- Segment analysis often reveals that aggregate results hide important differences
- Consider running the test for at least 2 full business cycles (2 weeks minimum)
- Small effect sizes need larger sample sizes to detect reliably
