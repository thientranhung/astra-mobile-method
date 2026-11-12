---
name: astra-mobile-write-bet
description: Write a product bet for the rolling pipeline in the format from Bets and Roadmapping v2 — SMART outcome header, a narrative carrying expected impact, confidence and the reason for it, effort for PM / Designer / Developer, and the ICE score, plus one accountable owner. Asks what it needs before drafting, then reviews the draft in a separate pass. Use when drafting or scoring a quarterly bet candidate, reviewing someone else's bet, or preparing a bet for the End-of-Quarter Bet Review.
argument-hint: "<bet idea>  |  review <bet draft>  |  retro <bet that ran>"
---

# Write Bet

> Based on team document: Bets and Roadmapping v2 (Confluence, space PM) — bets per quarter, capacity, ICE 1-10, Now/Next/Future, the narrative's four parts. Uses `search_knowledge` for the team's copy.

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).
>
> **This skill asks before it drafts, and reviews the draft after it writes it.** Both are
> non-negotiable — see [CHALLENGE.md](../../CHALLENGE.md).
>
> **Every number in this skill's output carries a link to the query that produced it, or a label saying it was assumed.** See [EVIDENCE.md](../../EVIDENCE.md).

**The source for this skill is *Bets and Roadmapping v2*** (Confluence, space PM, folder *Bets,
requirements, roadmapping* — final since the PM meeting presentation). Where the CPO has since
decided something the document doesn't say, the skill follows that decision and says so. Anything
else this skill asks for beyond the document is labelled as the toolkit's where it appears. Bets pages already in Confluence were each written to their author's own taste and are
not a second source: don't copy their shape, their phrasing, or their scales.

A **bet** is a logical container of investment — time, attention, focus, and funds — that we are
willing to risk in pursuit of a desired impact. We place bets because resources are limited,
outcomes are uncertain, and learning comes from committing and testing.

Imagine you're betting your own money. The selected bets are expected to have the highest impact on
the target metrics that drive the North Star Metric: **$100M ARR at profitability**.

This skill produces a bet candidate for the rolling pipeline — not a decision, and not a
commitment.

## Usage

```
/astra-mobile-write-bet $ARGUMENTS
/astra-mobile-write-bet review <bet draft or link>
/astra-mobile-write-bet retro <bet that ran>
```

**When not to use:** small, continuous onboarding and paywall improvements belong to the ongoing
experimentation backlog — cheap to run, easy to kill, prioritized weekly — not to the quarterly
bets; `/astra-mobile-write-experiment` writes those. A hot fix or customer-feedback work goes straight to `/astra-mobile-write-prd` on the maintenance track.
To decide whether an idea is worth resourcing at all, `/astra-mobile-idea-evaluation` is the deeper vetting and
`/astra-mobile-lean-business-case` is the financial gate. Once a bet is selected and close enough to build,
`/astra-mobile-write-prd` turns it into a PRD.

## Where a bet sits

All from *Bets and Roadmapping v2*:

| | |
|---|---|
| **Volume** | 1–3 product bets per quarter per app |
| **Capacity** | Bets occupy ~70% of the development team. The rest is experimentation backlog, maintenance / paper cuts, and unexpected work |
| **Where bets go** | Concentrated in the main apps that generate the bulk of revenue, show the strongest signals (e.g. product-market fit or payback period), or have the potential to move the revenue needle (e.g. new apps) |
| **Balance** | The bets process balances short-term wins with long-term growth initiatives |
| **Pipeline** | Always ~3 months of drafted, scored candidates per app. A pool, not a commitment — being in it means being ready for consideration at the next quarterly workshop |
| **Now / Next / Future** | **Now** = this quarter's selected, active bets · **Next** = the rolling pipeline: vetted, scored candidates for roughly the next 3 months · **Future** = earlier-stage ideas beyond that horizon, not yet fully scoped or scored |
| **Grooming** | Monthly pipeline check-in in the Weekly PM Meeting: enough mature runway per app? Retire stale ideas, add new ones, refresh ICE scores |
| **Selection** | Pre-work shortlist in the final 1–2 weeks → End-of-Quarter Bet Review → Quarterly Bet Workshop → 1–3 selected per app |
| **While it runs** | One status line per active bet in the Weekly Business Review: 🟢 on track / 🟡 at risk / 🔴 off track against the SMART goal, plus a one-line update |

Bets that aren't selected are not rejected outright — they stay in the rolling pipeline as
candidates for a future quarter.

## Workflow

### 0. Load context

Call `get_project_context` for the app (`active_app: <slug>` from the session context):

- `team.north_star`, `okrs`, `metrics_targets` — what this bet has to ladder up to
- `monetization` — `arppu_monthly`, `arpu_monthly`, `trial_to_paid_rate`,
  `subscriber_churn_monthly`, price points: the inputs to the impact estimate in Step 4
- `analytics.amplitude` — where the baseline and the existing taxonomy come from
- `competitors`, `flows[]` — prior art, and which surfaces the bet touches
- `team.pm`, `team.confluence_space` — likely owner, and a likely home for the pipeline

If no manifest exists, say once that the impact estimate will be unanchored, then proceed.

### 1. Is this a bet?

The document draws the line by **kind of effort**, not by which screen it touches:

- **Bets** are major product development efforts — implementing new features, launching new
  growth mechanisms, building entirely new apps.
- **Ongoing experimentation** is a parallel stream of continuous improvements in onboarding and
  paywall performance — a factory line of small bets, cheap to run and easy to kill.
- **Maintenance** — hot fixes, customer feedback, urgent unscheduled work — goes to a PRD, not the
  bets pipeline.

So a small paywall test is experimentation, and a major onboarding rebuild can still be a bet.
When the idea is plainly one of the other two, say so in one line and route it. When it's
borderline, ask the PM which they intend and why, rather than deciding for them.

Also note whether the app is one where bets are concentrated (revenue, strong signals, or
potential to move the needle). If it isn't, the bet needs to say why this app, now.

### 2. Gather before you ask

If **~~product analytics** is connected: the current value of the metric this bet would move, the
size of the affected population, and whether the metric is instrumented at all.

If **~~knowledge base** is connected: research and post-mortems on the same surface, and
`search_knowledge` for the team's frameworks. Look for End-of-Quarter Bet Review learnings on this
app too — but the review is **new in v2**, so early on there may be none. If there are none, say
so; don't imply a track record that doesn't exist.

If **~~project tracker** is connected: whether anything like this was attempted before, and what
happened.

If **~~competitive intelligence** or **~~user feedback** is connected: evidence that the problem
is real and that someone comparable has solved it.

If a category you need is not connected, name the gap once and proceed from what the PM provides.

### 3. Ask the PM — the questions that change the bet

**Do not draft yet.** One message, numbered prose questions, six at most, each with a half-sentence
on why it changes the bet. Skip anything Steps 0 and 2 already answered.

1. **Which metric moves, from what to what, by how much, by when — and is this a short-term win
   or a longer growth initiative?** The header has to be SMART and outcome-oriented and state the
   starting point, and the portfolio balances both kinds.
2. **How confident are you, and why?** The document asks for the reason, not just the level.
3. **What does this cost in PM, Designer and Developer time?** The document asks for all three.
4. **Who is the one accountable owner?** One name, not a team.
5. **What has to be true for this to work?** It names what the confidence is resting on, and the
   rubric's Critical review asks for it.
6. **What does this displace if selected?** With 1–3 bets per quarter, the alternative is part of
   the case, and the rubric's Critical review asks for it.

Then one short follow-up round. Then draft.

If the PM says "just draft it": draft it, and open with an **Assumptions** block — one line per
gap you filled, and what changes if it's wrong.

### 4. Estimate the impact — and show the model

The document's example: *"Estimated $50K in additional quarterly revenue (based on model)."* So
Expected Impact is an estimate of additional quarterly revenue, based on a model.

**Show that model in the bet** — the Bet Quality Bar asks for it (advisory check 3), because a
figure whose model nobody can see can't be compared with another candidate's figure at the
workshop. Show the
chain — typically affected population × expected rate change × value per user × quarter — with
each input either linked to the query that produced it or labelled as an assumption.

**Show it as a table, one row per input, not as a sentence of arithmetic.** A chain written inline
reads as a wall — *"This is very detailed but very hard to follow in this format. Can you either
link to a spreadsheet with the calculations or make it easier to digest in a table?"* (CPO, on a bet
page, 2026-09-22). Either shape satisfies him; the table is the one this skill writes.

| Input | Value | Source |
|---|---|---|
| Monthly active users | 120,000 | [chart](…) |
| In the affected segment | 18% | [chart](…) |
| Conversion lift | +3pp | **assumed** |
| ARPPU (net, monthly) | $4.20 | [chart](…) |
| **Result** | **≈ $8.2K per quarter** | halve the lift → $4.1K |

**Price it in the team's pLTV model where one exists** — *"Instead of calling out total impact on
Q4, I would call out the expected impact on pLTV"* (same review). Ask the PM which model is current
and whose it is; if there is none, say so and keep quarterly revenue.

**Count the renewals.** *"What about subscription renewals? If subscriber lifetime is longer for
users with connected printers, this bet can have a large impact on pLTV"* (same review). When the
behaviour the bet moves also changes retention, one quarter of first payments understates it by
whatever the extra cycles are worth: model the renewal cycles too, or say plainly that you have the
retention difference but have not priced it, and why.

Measure revenue inputs — ARPPU, ARPU, churn, trial-to-paid — the way
[MEASURING-REVENUE.md](../../MEASURING-REVENUE.md) defines them, so candidates are comparable.

**Define the bet's metric as something one chart computes, and split it by platform.** A ratio the
reader has to assemble from two charts is not monitorable: *"This calculation is a bit weird. Why not
use a funnel?"* and *"If it is not a funnel chart, then we should at least calculate it like this in
one chart which makes it much easier to monitor… And we should monitor separately for iOS and
Android (also in the bet metric)"* (CPO, 2026-09-28). So:

- Where the steps exist as events, define it as a **funnel** and link that funnel.
- Where they don't, build the ratio as **one chart** (a formula chart) and link that.
- Split iOS and Android in the metric itself, not only in the monitoring — a bet whose two platforms
  move in opposite directions reads as no movement.

### 5. Score it

**ICE Score = Impact × Confidence / Effort** — the document's formula.

**Each factor is rated on a scale from 1 (lowest) to 10 (highest)** — the document's rule. A score
is only meaningful next to other scores on the same scale, and the monthly check-in and the
workshop both compare scores across candidates.

Keep the Effort rating consistent with the Effort estimate across every candidate in the app. One
live pipeline has two bets with the same effort estimate rated Effort 7 and Effort 4 — their ICE
scores can't be compared, which defeats the purpose of scoring.

**When there is no measurable baseline, the Impact rating is a guess.** The starting point to state
is then "not measured today" — say so, and place the candidate in **Future** rather than Next: the
document defines Next as *vetted, scored* candidates, and Future as ideas *not yet fully scoped or scored*. Name what would need to be
measured to move it up.

### 6. Draft the bet

Read the `bet` entry in [standards/registry.yaml](../../standards/registry.yaml), then draft in the
format in [standards/bet/template.md](../../standards/bet/template.md) — header, narrative, owner,
then the toolkit additions below a separator. The template file carries the CPO's decisions on the
header's starting point and on the narrative's shape; they are checks, not suggestions.

### 7. Review pass

A **distinct pass** on the finished draft, against
[standards/bet/quality-bar.md](../../standards/bet/quality-bar.md) — the Bet Quality Bar, approved
by the CPO. Read it as written; don't extend it or reorder its checks in the
output. Not a checklist ticked while writing.

Before the checks, read the draft once for **claims that argue against their own numbers** —
"never reached", "first time", "the only", "no platform" — and check each against every figure on the
page and the scope it is claimed at. This is the cheapest gap to catch and the most expensive to be
caught on: the CPO caught one in a single reading.

Run it the way its *How it's used* section says: every Blocking check, then every Advisory check,
in the rubric's own numbering, each **Pass**, **Blocking gap**, or **Advisory gap** — then the
Critical review, then coaching notes kept separate.

Every verdict cites the line in the bet that earned it, a Pass included. Don't manufacture a
finding to look rigorous — an invented gap is the same failure as an invented number.

In `review` mode the run starts here, on a bet the PM points at — including one someone else
wrote. Do Steps 0 and 2 for context, run this pass, and stop. Don't rewrite another PM's bet
unless they ask.

### 8. Resolve, then place it

Every Blocking gap ends as **Fixed**, **Overridden** (the PM's one-line justification written into
the bet), or **Open**.

Then place it in the document's view:

- **Now** — only when replacing an active bet mid-quarter, which the document allows.
- **Next** — vetted and scored. A bet with an open Blocking gap, or no usable score, isn't there yet.
- **Future** — not yet fully scoped or scored.

Then file it by the steps in
[standards/README.md § Filing a document](../../standards/README.md#filing-a-document) with type
`bet`. The document doesn't say where each app's pipeline is kept; the registry's `destination`
is the toolkit's default, so ask the PM to confirm it.

### 9. Retro mode — prepare the End-of-Quarter Bet Review

The End-of-Quarter Bet Review is a **meeting** — new in v2, held in week 13 before the Quarterly
Bet Workshop, attended by Leadership and PMs. `/astra-mobile-write-bet retro <bet>` **prepares** a bet for it;
the meeting makes the call.

Pull the bet's original SMART goal, then measure what actually happened — don't ask the PM for
numbers the analytics can answer. Fill the five items the document lists:

| Item | What goes in it |
|---|---|
| **Outcome** | Hit / Partial / Miss, against the bet's **original** SMART goal |
| **Result** | Actual metric movement vs the target, with the chart linked |
| **Why** | What drove the outcome — execution, a wrong hypothesis, external factors, etc. |
| **Learnings** | What we now know that we didn't before, and what we'd do differently |
| **Proposed decision** | Kill · Iterate (re-submit a refined version to the pipeline) · Scale (extend to more apps) · Graduate to the ongoing experimentation backlog — marked *proposed*, since the meeting decides |

The goal is the one written at the start, not a restated one. A wrong hypothesis is a legitimate
**Why** — learning comes from committing and testing.

The document says learnings are logged so they inform pipeline grooming and the next workshop's
selection. Ask the PM where their app logs them, and link the retro from the bet.

### 10. Hand off

Close with the reminder block from [CHALLENGE.md](../../CHALLENGE.md), filled in for this bet —
the claim that would do the most damage if wrong, the number that was modelled rather than
measured, and the part the workshop will push on hardest. Name which parts came from the PM, which
from a tool, and which the model inferred — the last group is what the PM owes a read.

Next steps: `/astra-mobile-write-bet review` once the PM has revised it, `/astra-mobile-pre-mortem` for a bet large enough
that failure would be expensive to admit, `/astra-mobile-lean-business-case` if leadership wants the full
financial case, and `/astra-mobile-write-prd` once the bet is selected and close enough to build.

## Tips

- **The header carries the bet.** The Weekly Business Review tracks it against the SMART goal,
  and the End-of-Quarter Bet Review judges it against the original SMART goal. A header with no
  metric, number or date leaves both with nothing to measure.
- **Confidence needs its WHY.** The document asks for the reason, not just the level.
- **Effort covers three roles** — PM, Designer, Developer — as the document asks.
- **The pipeline is fed continuously.** The document's reason: when candidates were only drafted
  1–2 weeks before the workshop, many apps didn't have enough vetted ideas ready.
- **Mid-quarter change is allowed.** If a highly impactful idea emerges, one bet can be stopped
  and another started from the pipeline. The bets process is not an excuse for moving slowly.
