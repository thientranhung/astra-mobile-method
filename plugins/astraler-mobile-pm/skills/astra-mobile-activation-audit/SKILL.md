---
name: astra-mobile-activation-audit
description: Diagnose and improve activation using Setup/Aha/Habit Moments, Four Fits diagnosis (Audience/Promise/Intent/Knowledge), and PNIP intervention design (Product/Notifications/Incentives/People). Use when onboarding conversion is low, new users churn early, or you need to define what "activated" means.
argument-hint: "<product name or activation problem>"
---

# Activation Audit

> Based on team knowledge: Product Activation. Uses `search_knowledge` for framework details.
>
> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Diagnose activation gaps and design interventions.


> **Every number in this skill's output carries a link to the query that produced it, or a label saying it was assumed.** See [EVIDENCE.md](../../EVIDENCE.md).

## Usage

```
/astra-mobile-activation-audit $ARGUMENTS
```

## Framework Overview

```
User Journey:  Signed Up → Setup → Aha → Habit → Engaged

Diagnose with: Four Fits (why users don't activate)
Design with:   PNIP (how to fix it)
```


**When not to use:** to define what "retained" means and read the curve, use `/astra-mobile-retention-deep-dive`. If users activate and then don't pay, use `/astra-mobile-diagnose-monetization`. If the question is one feature rather than the path to first value, use `/astra-mobile-feature-health-check`.

## Workflow

### Step 0: Data Source (`~~product analytics` connector)

Call `get_project_context` first — it supplies `analytics.amplitude.project_id` (which project to query), the app's discovered `flows[]` (seed the Step 2 funnel from the onboarding entries — match `category` as `Onboarding` **or** the older `ONBOARDING`, since manifests written before 2026-08-27 hold the ALL-CAPS spelling; if the filter returns nothing, say so rather than continuing with an empty seed), and `analytics.bigquery.dataset` for the fallback. Don't ask the PM for anything the manifest already holds.

**If the manifest has no analytics section** — `get_project_context` renders `_(no analytics configured)_` — don't just ask and move on. Asking works for this session and leaves the next one identical.

1. Ask for only the id this skill needs (the Amplitude project id), not the whole set
2. Offer to persist it with `save_project_context` so it is asked once, not every session
3. If the PM declines or is unsure, proceed with the value they give for this run, and tell them `/astra-mobile-project-init <slug> fill` fixes it permanently without re-running Figma discovery

Team uses **Amplitude** (add via Settings → Connectors: `https://mcp.amplitude.com/mcp`). Pull activation funnel data directly.

Tools for this skill:
- `search_amp_entities(queries=["activation", "onboarding funnel"])` → find existing activation funnels for this app
- `query_amplitude_data(...)` → funnel conversion per step, segmented by cohort
- `use_amplitude_cohorts(...)` → build "activated vs non-activated" cohorts to compare retention curves (core to finding the Aha Moment)
- `query_amplitude_data(...)` with segmentation → break funnel by platform, country, acquisition source (for Four Fits diagnosis)

Fallback: BigQuery (custom funnel SQL) or PM manual paste.

### Step 1: Define the 3 Activation Moments

**Setup Moment** — Preconditions for value
- What must the user DO before they can experience value?
- Examples: create profile, connect account, grant permissions, add first item
- Metric: Setup completion rate

**Aha Moment** — First time user experiences core value
- What action makes users say "I get it, this is useful!"?
- Find via correlation: users who do [X] retain significantly better
- Metric: % of new users reaching Aha within [timeframe]

**Habit Moment** — User develops a usage pattern
- When does usage become regular/predictable?
- Find via correlation: users who do [action] [Y] times in [period] retain long-term
- Metric: % of users reaching habit frequency within first [timeframe]

**Every moment needs a time window, and "correlates strongly" needs to be a number.** Product Activation §22 requires a Setup metric to be *"the user completing the necessary setup actions **within a defined time period**"* and to *"correlate strongly with Aha Moment"*. A moment stated without its window is not measurable, and "strongly" left as an adjective means two people audit the same app and disagree.

So don't ask the PM to pick by intuition — measure the candidates:

1. **List candidate actions** for each moment from `flows[]` in the manifest
2. **Fix the window before measuring.** Take it from the app's natural usage frequency (`/astra-mobile-retention-deep-dive` Step 2 derives it, as the X in XAY); a daily app's setup window is not a weekly app's. State it — "within 24h of install" — and use the same window for every candidate, or the comparison is rigged.
3. **Measure each candidate against the next moment**, not against a feeling. Build two cohorts — completed the action inside the window, and didn't — and compare their rate of reaching the next moment (Setup → Aha, Aha → retained at the app's natural frequency).
4. **Test the gap, and apply the playbook's threshold.** Feed the two cohort sizes and their outcome counts to `analyze_ab_test`. A candidate qualifies when it clears all three: the Product Activation playbook's floor of **correlation ≥ 0.3** (Step 3, *Eliminate weak signals*), a significant difference between the two cohorts, and a gap large enough to matter — a 2pp difference on a hundred thousand users is significant and useless. Rank the qualifying candidates by the size of the gap.
5. **Read PPV and NPV, not just the gap.** The deck evaluates a candidate on four things —
   correlation, sample size, **Positive Predictive Value** and **Negative Predictive Value** — and
   the two cohorts from step 3 already contain them:
   - **PPV** = of users who *did* the action, the share later retained. Says whether the action is
     **sufficient**.
   - **NPV** = of users who did *not* do it, the share later *not* retained. Says whether it is
     **necessary**.

   A candidate can clear step 4 and still be weak: doers retaining at 12% against non-doers at 4%
   is a threefold gap, significant, and still leaves 88% of doers churning — driving everyone to
   that action moves retention very little. High PPV *and* high NPV is the action worth building
   the funnel around; a high gap with low PPV is a marker, not a lever.

6. **Test each candidate against all three horizons, not just the next moment.** The deck's
   **Setup Moment Matrix** tests a setup action against **Aha Moment, Habit Moment and long-term
   retention** — on the same four metrics as step 5. Steps 3–5 measure the next moment only, and
   an action can predict it well while predicting nothing further out: a prompt that reliably
   gets someone to Aha and never to Habit has moved the funnel one step and bought no retention.
   Run the same two cohorts against each horizon and report all three. Where they disagree, say
   so — that disagreement is the finding, not noise to average away.

7. **Check for a second path to the same behaviour before settling.** The same outcome is often reachable two ways — a guided flow and an automatic one — and they fire different events. Measure each against the next moment; where both separate the groups, the Key Event is their union, and picking one silently discards the other's users.

8. **If no candidate separates the groups**, that is the finding: the funnel has no action that predicts the next moment, and picking one anyway invents an activation metric the product doesn't have.

### Step 2: Measure Current Funnel

```
Signed Up:     100%
 ↓ [drop %]
Setup Done:    [?]%
 ↓ [drop %]
Aha Reached:   [?]%
 ↓ [drop %]
Habit Formed:  [?]%
 ↓ [drop %]
Engaged:       [?]%
```

Identify the biggest drop-off. That's where to focus.

### Step 3: Diagnose with Four Fits

If activation is broken, diagnose WHY using Four Fits:

**Audience Fit** — Are we attracting the right users?
- Check: acquisition source breakdown
- Signal of misfit: users from certain channels never activate
- Fix: refine targeting, change messaging, adjust channels

**Promise Fit** — Does our messaging match reality?
- Check: what do users expect vs what they experience?
- Signal of misfit: high signup but immediate drop at Setup
- Fix: align marketing message with actual first experience

**Intent Fit** — Does the activation design match the user's intent *at that moment*?
- The deck's two axes: **Candy vs Painkiller**, and **Exploration vs Decision Time**. Some users
  are browsing lightly; others arrive urgent, trying to solve a painful problem now.
- Signal of misfit: a casual, discovery-paced flow shown to urgent users reads as slow and
  unserious; a high-urgency painkiller flow shown to someone still exploring reads as aggressive
- Fix: match the flow to the user's actual mode, or branch on it — not "fewer steps" by default
- **Not to be confused with Knowledge Fit**, which is how much the flow assumes the user already
  knows. "Do users understand what to do first?" is that question, not this one

**Knowledge Fit** — Can users figure out how to get value?
- Check: do users know how to use the product?
- Signal of misfit: users start but fail at key interactions
- Fix: better tooltips, tutorials, progressive disclosure

### Step 4: Design Interventions with PNIP

For each activation gap, design fixes across 4 layers:

**P — Product**
- Simplify the path to Aha Moment
- Remove steps, reduce friction, auto-fill defaults
- Make the Setup Moment as short as possible

**N — Notifications**
- Trigger-based messages when users stall
- Push notification / email at key moments
- "You're almost there" for incomplete Setup
- "Try this" for users who haven't reached Aha

**I — Incentives**
- Reward completing Setup (unlock feature, bonus content)
- Gamify the path to Aha (progress bar, streaks)
- Time-limited offers for reaching Habit frequency

**P — People**
- Personal onboarding (chat, call, community)
- Social proof (show what other users do)
- Invite friends for social activation

### Step 5: Output

```markdown
# Activation Audit Report

## Activation Moments
| Moment | Definition (+ window) | Current Rate | Baseline | Gap vs non-completers |
|--------|----------------------|--------------|----------|----------------------|
| Setup  | [action] within [window] | [%] | [`metrics_targets`, or this app 90d ago, or "no baseline"] | [pp, and whether significant] |
| Aha    | [action] within [window] | [%] | [same] | [pp, significant?] |
| Habit  | [action] [Y]x/[period] | [%] | [same] | [pp, significant?] |

Leave `Baseline` as "no baseline" rather than filling it from memory. A first measurement *is* the baseline.

## Funnel Drop-offs
[Biggest gap identification]

## Four Fits Diagnosis
| Fit | Status | Evidence | Fix |
|-----|--------|----------|-----|

## PNIP Intervention Plan
| Layer | Intervention | Priority | Effort |
|-------|-------------|----------|--------|

## Priority Actions
1. [Highest impact]
2. [Second priority]
3. [Third priority]
```

### Step 6: Follow Up

- Use `search_knowledge("activation")` for deeper framework details
- Run `/astra-mobile-ab-test-analysis` after implementing changes
- Connect with `/astra-mobile-retention-deep-dive` — activation feeds retention
- If users activate but never pay, the leak is downstream: `/astra-mobile-diagnose-monetization`
- If whole acquisition channels never activate, the leak is upstream: `/astra-mobile-diagnose-acquisition`
- Create `~~project tracker` tickets for interventions
- Set up an activation metrics dashboard with `/build-dashboard` (Anthropic data plugin)
- Track the funnel week to week with `/astra-mobile-weekly-report` (Key Event health card + activation rate)

- A drop-off has a campaign in the playbook → `/astra-mobile-campaign-audit` to check it is actually firing before designing a new intervention
- Intervention agreed → `/astra-mobile-write-prd`, then `/astra-mobile-sprint-planning`
## Tips

- Fix Setup before Aha, fix Aha before Habit — go in order
- The best Aha Moment is discovered from data, not assumed
- Most apps have too many Setup steps — audit ruthlessly
- Different user segments may have different Aha Moments
- PNIP layers compound — product fix + notification + incentive > any single fix
