---
name: astra-mobile-metric-investigation
description: Systematically diagnose why a key metric declined using a structured investigation framework. Use when a core KPI drops (conversion, revenue, retention, activation), an experiment shows unexpected results, or a metric behaves abnormally vs historical trends.
argument-hint: "<metric name and decline description>"
---

# Metric Investigation

> Based on team playbook: Metric Investigation. Uses `search_knowledge` for team-specific context.
>
> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Systematically diagnose metric declines and identify root causes.


> **Every number in this skill's output carries a link to the query that produced it, or a label saying it was assumed.** See [EVIDENCE.md](../../EVIDENCE.md).

## Usage

```
/astra-mobile-metric-investigation $ARGUMENTS
```

## When to Use

- A core KPI declines (conversion, revenue, retention, activation)
- An experiment shows unexpected negative results
- A metric behaves abnormally vs historical trends


**When not to use:** to build the model of what drives the metric in the first place, use `/astra-mobile-build-metric-tree`. To read the whole scorecard rather than chase one movement, use `/astra-mobile-metrics-review`. If the decline is confined to one acquisition channel, `/astra-mobile-diagnose-acquisition` carries the channel-specific sequence. This skill walks one metric back to one cause.

## Preparation

Before starting, identify:
- **Primary metric**: Which metric declined? (e.g., Install-To-Trial Conversion Rate)
- **Timeframe**: When did the decline start?
- **Magnitude**: How much did it drop? (absolute and relative)

## Data Source (`~~product analytics` connector)

Call `get_project_context` first — it supplies `analytics.amplitude.project_id` (which project to query), `analytics.bigquery.dataset` for the Q1/Q5 fallbacks, and `metrics_targets` to judge how far the metric has moved from target. Don't ask the PM for anything the manifest already holds.

**If the manifest has no analytics section** — `get_project_context` renders `_(no analytics configured)_` — don't just ask and move on. Asking works for this session and leaves the next one identical.

1. Ask for only the id this skill needs (the Amplitude project id, plus the BigQuery dataset if Q1 or Q5 need raw-event verification), not the whole set
2. Offer to persist it with `save_project_context` so it is asked once, not every session
3. If the PM declines or is unsure, proceed with the value they give for this run, and tell them `/astra-mobile-project-init <slug> fill` fixes it permanently without re-running Figma discovery

Team uses **Amplitude** (add via Settings → Connectors: `https://mcp.amplitude.com/mcp`). Faster than BigQuery for segmentation drill-down across all questions below.

Tools for this skill:
- `search_amp_entities(queries=["<metric name>"])` → find the canonical chart for the metric
- `query_amplitude_data(...)` → pull the metric with segmentations (Q5: by platform, country, source, user type; Q4: by app version)
- `use_amplitude_cohorts(...)` → build ad-hoc cohorts for segment comparison
- `get_from_url(...)` → expand any Amplitude chart URL the PM shares
- `get_amp_taxonomy(action="events")` / `get_amp_taxonomy(action="properties")` → verify event/property existence during Q1 (data-issue check)

BigQuery (`project_context.analytics.bigquery.dataset`) is the right fallback for Q1 raw-event-count verification and Q5 crash-free rate joins — things Amplitude doesn't expose cleanly.

## Investigation Framework

Work through these questions IN ORDER. Stop when you find the root cause.

**Every rate you quote here must come from a funnel, not from dividing two segmentation
queries, and every rate must be reported with its conversion window.** The ratio is the faster
query and it reads about a point high, because its numerator picks up users who converted in
this window after entering in an earlier one. That is enough to turn a flat platform into a
rising one while leaving the headline decline intact — and a decomposition built on inflated
levels is wrong in its parts even when it sums correctly. See [EVIDENCE.md](../../EVIDENCE.md).

### Q1: Is it a data issue?

**Check `analytics.migration` in the manifest first.** If the app is mid-migration between analytics stacks, the single most likely explanation for a metric moving by multiples is that the measurement changed, not the product. Two rules:

- A change that crosses `client_plateau` is not comparable at all. Re-run the comparison on one side of that date or stop here.
- The *direction* is a giveaway. On the stack being adopted, migration makes metrics rise as coverage grows; on the stack being replaced, it makes them fall. A "decline" on the old stack during a migration is the migration.

Investigating a migration as though it were a product decline burns the whole sequence below and ends with a confident wrong answer, so this gate comes before everything else.

Then check:
- Did tracking break? (missing events, SDK update, consent changes)
- Did definitions change? (metric calculation updated, new filters applied)
- Is the data pipeline delayed or broken?
- Did a new app version change event naming?
- Did a property or an enum value get renamed? A value spelling that changed mid-flight splits one series into two, and each half looks like a drop
- **Search `~~project tracker` for shipped work naming any event in the metric.** A rename, a replacement, a split or a merge redefines the metric without moving its volume the way a migration does — the new event just starts where the old one stopped. This is one query against the tracker and it settles a question the data cannot: comparing two labels' trajectories tells you they moved together, but an event replaced cleanly leaves no trajectory to compare. Do both; the tracker is the cheaper one and the only one that catches a clean swap

**How to verify:**
- Compare raw event counts vs processed metric
- Check tracking implementation dates
- Review recent SDK/analytics tool changes
- Query BigQuery for raw event volume by day

**If YES** → Fix data issue. Re-calculate metric. Investigation done — **but not before you
record the boundary where the next run will find it.**

A Q1 answer is not a finding about this week. It is a durable fact about which comparisons are
valid, and it invalidates numbers that other skills have already stored and will keep quoting.
A report file does not reach them. `/astra-mobile-weekly-report` re-reads the manifest every run and checks
`analytics.migration` before it compares two weeks; if the true boundary is not in there, it
compares across it silently, every week, and nobody sees an error.

So when Q1 establishes that a source, platform or event has a coverage start date:

- **Write the date into `analytics.migration`** via `update_project_context`, using only the
  fields that exist: `from_stack`, `to_stack`, `client_start`, `client_plateau`,
  `server_complete`, `status`, `notes`. **Never invent a sub-field.** A boundary that does not
  fit one of these belongs in `notes` and in `blocked_analyses[+]`, which is a list and takes
  any shape. A single "server-side complete" date is also wrong the moment one platform lands a
  week after the other — say so in `notes` rather than inventing a per-platform field.

> A run needed a per-event boundary, invented an `event_validity_boundaries` child under the
> migration block, and reported that the manifest now carried it. The write replaced the whole migration object:
> `client_plateau` — the date every comparison guard reads — `client_start`, `server_complete`
> and the notes carrying two measurement rules all became null, and the block rendered as `{}`.
> Validation passed because every field is optional. The guard did not become stricter; it went
> blind, and the run announced the opposite. Read `get_project_context` back after any write and
> confirm the field you meant to set is there **and** that the fields you did not touch still are.
- **The start date is the first day of production volume, not the first non-zero day.** An
  integration is smoke-tested before it is switched on, and those tests land in the same
  event as real traffic. Plot the daily series and look for the step change; single-digit days
  before it are QA, not coverage. Taking the first non-zero day moves the boundary earlier and
  re-admits exactly the partial window you are trying to exclude.

> Measured on a real integration: Android read 3 events on 30/07, nothing for four days, 9 on
> 03/08, then **5,126** on 04/08. iOS read 1 event on 04/08 and 1 on 05/08, then **4,292** on
> 13/08. First-non-zero gives 30/07 and 04/08; both are wrong, and the iOS one is nine days
> early — wide enough to swallow a whole reporting week.
- **Append to `blocked_analyses[+]`** the comparison that is now known to be invalid, its
  reason, and the first date it becomes valid again. Use the append syntax so you do not
  overwrite what earlier runs recorded.
- **Retract the numbers this invalidates.** A boundary discovered today usually means a figure
  quoted last week was computed on partial data. Search the manifest notes and the published
  reports for it and correct it there, not only here — see [EVIDENCE.md](../../EVIDENCE.md).

**Separate what the data proves from what a person must confirm.** That an event carried no iOS
volume before a given date is established by the query and should be written immediately. *Why*
it started — which ticket, whose deploy — is a claim about the world; put the ticket reference
in the entry as unconfirmed and ask the owner. Waiting for that confirmation before recording
the boundary leaves the guard blind in the meantime, which is the window when it is needed.

> A run correctly traced a 38pp install-source gap to an integration that carried Android from
> 04/08 and iOS only from 13/08, and correctly declined to assert the ticket's go-live without
> the owner. It also wrote nothing to the manifest, which still said "server-side complete
> 20/07". The investigation was right and the next weekly report would not have known.
**If NO** → Continue to Q2.

### Q2: Is the decline statistically meaningful?

Before investigating a cause, confirm there is something to investigate. This gate exists so the team doesn't spend a week explaining normal variance.

**Use a stated threshold, not a feeling.** A gate without a number gets applied differently every time it runs.

**How to verify:**
1. Pull the same metric for the **8 preceding same-weekday values** (weekday effects are the largest source of false alarms — compare Tuesday to Tuesdays)
2. Take the mean and standard deviation of those 8
3. A drop **inside ±2 standard deviations is normal variance** — that is the default stop threshold. Outside it, continue
   - *±2 SD is the ordinary statistical convention, not a figure from the deck. The deck asks
     "is the sample size sufficient, have we reached a confidence level" and leaves the
     threshold to you. Say which you used; on a small daily series it is a loose gate.*

Also check, whatever the band says:
- **Absolute counts, not just percentages.** A segment of 200 users swings wildly by construction; if the affected population is under ~1,000, the percentage is close to meaningless
- **For rate metrics, check the denominator.** A conversion rate "drop" is often the denominator growing, which is a different story with a different fix
- **And check what the denominator counts — attempts or people.** They are different metrics and they can disagree on significance. Compute both before calling a regression: *seen on a real app, a weekly decline was p=0.008 per attempt and p=0.052 per user, on the same event over the same days.* Which one settles the question depends on what is being asked, so name it rather than taking whichever came back first
- **One day is not a trend.** Require the movement to hold for at least 2-3 consecutive periods before treating it as a decline

State the band you computed in the output, so the next person can see what "normal" was defined as.

**If NO** → **Stop here.** Monitor, but don't overreact. Record the threshold at which you would re-open the investigation.
**If YES** → Continue to Q3.

### Q3: Is it seasonal or a known cyclical pattern?

**First check how far back the data goes.** This question asks for a year of history, and a
stack that went live this quarter does not have one. Read `analytics.migration.client_start`
from the manifest — and confirm it against the data, since a start date recorded once can be
wrong. If there is no same-window data from last year, **say the question cannot be answered
and move to Q4**; do not substitute last month for last year and do not call a metric
"non-seasonal" on evidence that does not exist. Weekday shape is still available on a few
weeks of data and is worth checking; year-over-year is not.

> Measured on a project whose Amplitude went live 13/07 and plateaued 03/08: the whole history
> was six weeks, of which three were post-plateau. Two valid week-over-week comparisons existed
> in total. A year-over-year overlay had nothing to overlay.

Check:
- Year-over-year trend for the same calendar window — **only if the data reaches that far**
- Same-weekday patterns (weekday vs weekend shape)
- Known seasonal events — holidays, school terms, Black Friday, Valentine's, Tet

**How to verify:**
- Overlay the same period from last year, not just last month
- Compare weekday-to-weekday rather than raw consecutive days
- Check the marketing/retail calendar for the window

**If YES** → **Stop here.** Document the pattern, set the expectation for next cycle, and move on. It is not a regression.
**If NO** → Continue to Q4.

### Q4: Was there a recent release?

**The deck asks this before segmentation, and the order matters.** A release is a dated, known
event that one query settles; segmentation run first will show you *where* a rollout landed and
read like a segment problem. Clear the release, then segment.

Check:
- Was a new version released? Compare metric before/after release
- Did a feature change or A/B test affect the funnel?
- Pricing changes, experiment launches, marketing launches
- Is there a new bug or crash? Check crash rates

**How to verify:**
- Segment by app version
- Check `~~project tracker` and release notes for what shipped in the window
- Review crash reports
- Compare funnel step-by-step before/after

**If YES** → Perform a **release impact analysis**, and instrument the deck's read-outs:
**24-hour, 7-day and 28-day** reads across the major KPIs. One post-release number is a snapshot;
the three together separate a launch dip that recovers from damage that persists.
**If NO** → Continue to Q5.

### Q5: Is it a segmentation issue?

Check:
- Did the USER MIX change? (more users from low-converting segments)
- Did one specific segment crash while others are stable?
- Did acquisition source mix shift? (more paid vs organic)
- Did geo mix change? (new market with different behavior)

**How to verify:**
- Break metric down by: platform, country, acquisition source, user type (new/returning)
- Look for segments where the decline is concentrated
- Check if aggregate decline is driven by mix shift or actual performance change

*In the deck this is not a standalone gate — it is the action taken when Q7 finds the decline is
gradual across new cohorts (by geo, channel, use case, device). Kept as its own question because
a mix shift is common and cheap to check, but if it comes back clean, Q7 is where it returns.*

**If YES** → Identify which segment changed and why. Investigate that segment specifically.
**If NO** → Continue to Q6.

### Q6: Is it a channel/external issue?

**This is an `~~attribution` question, not a `~~product analytics` one.** Campaign, media source,
spend and install counts belong to the attribution tool; the analytics tool holds a copy that
begins when the integration was connected. If no `~~attribution` server is connected, say so and
name what it would have settled before answering from the copy — see
[CONNECTORS.md](../../CONNECTORS.md).

Check:
- Did ad campaigns change? (paused, new creative, different targeting)
- Did a competitor launch something? (check App Store)
- Did App Store/Play Store algorithm change?
- Did Apple/Google change policies affecting the app?

**How to verify:**
- Check ad spend and campaign status
- Review competitor activity
- Check industry news

**If YES** → Quantify external impact. Decide if action needed or wait it out.
**If NO** → Continue to Q7.

### Q7: Is the decline gradual across new cohorts, or sudden across all?

The shape of the decline tells you where to look when Q1-Q6 haven't produced a single cause.

**Gradual, concentrated in newer cohorts** → the product didn't break; the incoming user mix did. Segment by geography, channel, use case, OS, and device to find what is different about recent cohorts.

**Sudden and pronounced across every cohort** → something changed for everyone at once. Check external events (market shifts, Google Trends, competitor launches) and check for bugs in the user experience that Q5 didn't surface.

**If neither shape is clean** → The cause is likely a combination of small factors. Document what each question ruled out.

### Q8: Quantify Impact

Once root cause is identified:
- **Scope**: How many users affected?
- **Duration**: How long has this been happening?
- **Revenue impact**: Estimated revenue loss per day/week
- **Trend**: Is it getting worse, stable, or recovering?

## Output

```markdown
# Metric Investigation Report

## Summary
- **Metric**: [name]
- **Decline**: [X]% over [timeframe]
- **Root Cause**: [data / segmentation / product / external]
- **Impact**: [quantified]

## Investigation Path
| Question | Finding | Evidence |
|----------|---------|----------|
| Q1: Data issue? | [Yes/No] | [what you checked] |
| Q2: Statistically meaningful? | [Yes/No] | [what you checked] |
| Q3: Seasonal? | [Yes/No] | [what you checked] |
| Q4: Recent release? | [Yes/No] | [what you checked — and the 24h / 7d / 28d read-outs if Yes] |
| Q5: Segmentation? | [Yes/No] | [what you checked] |
| Q6: External? | [Yes/No] | [what you checked] |
| Q7: Cohort shape | [Gradual/Sudden] | [what you checked] |

## Root Cause Detail
[Detailed explanation with data]

## Recommended Actions
1. [Immediate action]
2. [Short-term fix]
3. [Long-term prevention]

## Monitoring Plan
- [What to watch going forward]
- [Alert thresholds to set]
```

## Follow Up

- Create `~~project tracker` tickets for fix actions
- Set up monitoring alerts via `/build-dashboard` (Anthropic data plugin), or recurring checks via `/astra-mobile-weekly-report` — it flags events dropping >30% week-over-week
- If product issue → write an A/B test for the fix with `/astra-mobile-write-experiment`
- Update team via `/astra-mobile-stakeholder-update`

- Cause found and the fix is agreed → `/astra-mobile-sprint-planning` to schedule it
## Tips

- Always start with Q1 (data). Many "drops" are actually tracking issues.
- Q2 and Q3 are stop gates, not formalities — most "drops" that reach a PM are noise or seasonality
- Segmentation (Q5) is the most common real cause — mix shifts are sneaky. But clear the release (Q4) first; a rollout landing unevenly looks exactly like a mix shift
- Don't jump to conclusions. Follow the order. Document evidence at each step.
- If you can't find a single cause, it's often a combination of small factors
