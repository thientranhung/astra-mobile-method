# Bets and Roadmapping v2

> **Fetched from Confluence 2026-09-17**, space `PM`, page `1508900878`, author Thomas Siegl, folder *Bets, requirements, roadmapping*. Final after the PM meeting presentation; it replaces "Bets and roadmapping" (page 1362690051), now marked *[v1; deprecated]*. Confluence is authoritative — this copy is a snapshot for offline search.

_v2 — adds the PRD rolling pipeline alongside the bets and an updated review cadence._

# Part 1 — Product Bets

## What is a bet?

In gambling, a bet means risking something of value (usually money) on an uncertain outcome with the hope of winning something of greater value.

In our context, a **bet** is a logical container of investment - time, attention, focus, and funds - that we are willing to risk in pursuit of a desired impact.

We place bets because:

* Resources are limited.
* Outcomes are uncertain.
* Learning comes from committing and testing.

👉 Imagine you're betting your own money. We need to place bets intelligently and strategically. The selected bets are expected to have the highest impact on our target metrics to drive our North Star Metric of achieving $100M ARR at profitability.

## Bets vs. ongoing experimentation

**Bets** are our major product development efforts, such as implementing new features, launching new growth mechanisms, or building entirely new apps.

**Ongoing experimentation** is a parallel stream focused on continuous improvements in onboarding and paywall performance. This drives install-to-paid conversion, install-to-Aha conversion, and ARPU.

## Purpose of bets

With a portfolio of 20+ apps and limited resources, we cannot pursue every opportunity. Bets are concentrated in the main apps that generate the bulk of revenue or show the strongest signals (e.g. product-market-fit or payback period) or have the potential to move the revenue needle (e.g. new apps).

The bets process ensures that:

1. We focus on the highest potential revenue drivers.
2. We maintain speed and accountability through quarterly prioritization.
3. We balance short-term wins with long-term growth initiatives.

## Number of bets

**We strive for 1-3 product bets per quarter per app.**

Bets should occupy ~70% of the development team. The remainder is reserved for:

1. Experimentation backlog
2. Maintenance / paper cuts
3. Unexpected work

## The rolling bet pipeline

Historically, bet candidates were only drafted 1-2 weeks before the quarterly workshop. For many apps this meant we didn't have enough vetted ideas ready when planning started, and ended up playing catch-up. To fix this, product bets now draw from a rolling pipeline instead of a one-off pre-work window.

* **Always ~3 months ahead:** for every app, we aim to always have roughly three months' worth of drafted, scored bet candidates sitting in the pipeline.
* **A pool, not a commitment:** being in the pipeline does not mean a bet will be built. It means it's ready to be considered when the next quarterly workshop happens.
* **Continuously fed:** PMs add, refine, and ICE-score candidate bets as ideas emerge, rather than waiting for a planning deadline to start thinking about them.
* **Monthly pipeline check-in:** once a month, as a standing agenda item in the existing Weekly PM Meeting (not every week), the team reviews pipeline health per app - is there enough mature runway ~3 months out? Stale ideas are retired, new ones added, and ICE scores refreshed. See Part 3 - Governance & Review Cadence for the full schedule.

## Bet selection process

1. **Rolling pipeline (ongoing):** bet candidates are drafted, refined, and ICE-scored continuously per app, and checked monthly in the Weekly PM Meeting.
2. **Pre-work (final 1-2 weeks of the quarter):** PMs shortlist the most mature, highest-scoring candidates from the pipeline. Leadership and PMs review the shortlist and give first input.
3. **End-of-Quarter Bet Review:** before selecting new bets, we review how the outgoing quarter's bets performed and capture learnings (see Part 3).
4. **Quarterly workshop:** shortlisted bets are reviewed, scored, and prioritized - informed by the End-of-Quarter Review - and the roadmap for the new quarter is set.
5. **Selection:** 1-3 product bets are selected per app as that app's official "roadmap" for the quarter. Bets that aren't selected are not rejected outright - they stay in the rolling pipeline as candidates for a future quarter.

We maintain a Now / Next / Future view:

| **Now** | **Next** | **Future** |
| --- | --- | --- |
| This quarter's selected, active bets. | The rolling pipeline: vetted, scored bet candidates covering roughly the next 3 months, refreshed monthly, and the source the quarterly workshop selects from. | Earlier-stage ideas beyond the 3-month horizon - not yet fully scoped or scored, kept under observation. |

⚡ If a highly impactful new idea emerges mid-quarter, we may stop one bet and start another, pulling from the rolling pipeline rather than starting from scratch. The bets process is not an excuse for moving slowly.

## Continuous experimentation backlog

The continuous experimentation is always running in parallel and does not follow the quarterly planning cadence. In addition, it is:

* Focused on **onboarding and paywall experiments**.
* Managed as a **rolling pipeline**, separate from quarterly bets.
* Prioritized weekly using lightweight **ICE scoring**.

The continuous experimentation backlog is like a factory line of small bets - cheap to run, easy to kill, and constantly feeding insights into the bigger quarterly bets.

## Example bet format

### Header (SMART and outcome-oriented)

"By end of Q4, we increase the number of weekly active learners of the myDMV app by 5% by implementing a new leaderboard"

### Narrative (1-2 paragraphs)

Explains the bet in more detail, it includes:

1. **Expected Impact:** Estimated $50K in additional quarterly revenue (based on model)
2. **Confidence:** describe how confident we are in the bet and provide the reason WHY we are confident in this bet
3. **Effort:** Effort estimation for PM, Designer, Developer
4. **ICE Score:** Calculated as Impact x Confidence / Effort. Each factor is rated on a scale from 1 (lowest) to 10 (highest).

### Owner

Each bet has one clearly accountable owner.

# Part 2 — PRD Rolling Pipeline

Bets draw from a rolling pipeline (see Part 1). PRDs work the same way, on a shorter horizon: rather than writing PRDs in one batch right after a bet is selected, we keep a rolling ~1.5-month window of PRDs in progress, fed continuously from three tracks.

## Why a rolling window, and why 1.5 months

Three reasons:

* **PRDs take real thinking.** Writing a good PRD is work - it deserves to be thought through properly, and that quality drops if we try to draft three months of scope all at once.
* **Scope shifts.** The further out we draft, the more likely priorities change before the work is built - drafting too far ahead risks wasting that effort.
* **It matches dev capacity.** 1.5 months keeps developers supplied with ready work without drafting so far ahead that we outrun what the team can actually build.

## Three feeder tracks

PRDs are fed from three tracks, not just selected bets:

| **Track** | **What it covers** |
| --- | --- |
| Bet-derived | A bet selected at the quarterly workshop (see Part 1) needs a PRD before it's ready for dev. This is the largest track. |
| Maintenance / unplanned | Hot fixes, customer feedback, and other urgent or unscheduled work that surfaces outside the quarterly cycle and needs a PRD to be built well rather than ad hoc. |
| Product (in-app) experiments | Onboarding, monetization, and other in-app experiments (see Part 1's continuous experimentation backlog) that sometimes warrant a PRD rather than a lightweight test spec. |

As a rough target, **~70% of PRD work is bet-derived**, in line with the ~70% of development capacity that bets occupy (see Part 1). When the three tracks compete for the same PM's time, the **CPO arbitrates**.

_PRD templates also differ by scope - including for bet-originating PRDs - and are tracked as a separate, ongoing workstream._

## How the two windows relate

The bets pipeline looks ~3 months ahead; the PRD window looks ~1.5 months ahead - half as far, and refreshed weekly rather than monthly. A bet enters the bets pipeline first; only once it's within reach of the PRD window does it get its own PRD. In short: a bet graduates from the 3-month bets pipeline into the 1.5-month PRD window when it's close enough to build that it's worth the thinking-through a PRD requires.

## PRD stages

| **Stage** | **What's true at this stage** |
| --- | --- |
| Identified | The need for a PRD is known (a bet was selected, an urgent issue surfaced, or an experiment needs one) but drafting hasn't started. |
| Drafting | A PM is actively writing the PRD, within the rolling 1.5-month window. |
| Ready for dev | The PRD is reviewed and complete enough to hand off. |
| Handed off | Development is underway or scheduled against the PRD. |

## Cadence & governance

The PRD window is checked weekly, in the same Weekly PM Meeting that hosts the monthly bets pipeline check-in (see Part 3):

* Is there ~1.5 months of PRD work identified and moving across the three tracks?
* Are any PRDs stuck, or blocked waiting on a decision?
* Does the mix across the three tracks look right, relative to the ~70% bet-derived target?

# Part 3 — Governance & Review Cadence

Bets and PRDs are reviewed at three cadences: weekly (status), monthly (bets pipeline health), and quarterly (outcomes and selection). All three reuse meetings that already exist - the Weekly Business Review and the Weekly PM Meeting - plus one new meeting: the End-of-Quarter Bet Review.

## Weekly - Weekly Business Review

No change to the meeting itself. For every active ("Now") bet, we add a standing status line reviewed each week:

| **Bet** | **Status** | **Update as of this week** |
| --- | --- | --- |
| e.g. myDMV - Leaderboard | 🟢 On track | Leaderboard shipped to 50% of users; WAL up 2% so far. |
| ... | 🟡 At risk | ... |
| ... | 🔴 Off track | ... |

Status is a simple traffic light (🟢 on track / 🟡 at risk / 🔴 off track against the bet's SMART goal); the update is a one-line note on what moved and any blockers. The continuous experimentation backlog continues to share results weekly, as before.

## Weekly - Weekly PM Meeting: PRD Window Check-in

Every week, the Weekly PM Meeting also covers the rolling PRD window (see Part 2):

* Is ~1.5 months of PRD work identified and moving across the three feeder tracks?
* Are any PRDs stuck, or blocked waiting on a decision?
* Does the mix across the three tracks still look right, relative to the ~70% bet-derived target - and if several tracks are competing for the same PM's time, the CPO arbitrates.

## Monthly - Weekly PM Meeting: Pipeline Check-in

The Weekly PM Meeting continues to run every week for its normal agenda. Once a month (e.g. the first PM meeting of the month), it includes a Rolling Pipeline Check-in:

* Per app: does the pipeline still hold ~3 months of mature, scored candidates?
* Retire stale or superseded ideas.
* Add newly surfaced ideas and ICE-score them.
* Flag apps that are falling behind on pipeline depth before it becomes a quarterly-planning fire drill.

## End-of-Quarter Bet Review

Purpose: assess whether each of the quarter's bets hit its goal, understand why, and capture learnings before the next quarter is planned - so the workshop that follows is informed by what we just learned, not just new ideas.

For each bet, the retro covers:

1. **Outcome:** Hit / Partial / Miss, against the bet's original SMART goal.
2. **Result:** actual metric movement vs. the target.
3. **Why:** what drove the outcome - execution, a wrong hypothesis, external factors, etc.
4. **Learnings:** what we now know that we didn't before, and what we'd do differently.
5. **Decision:** Kill / Iterate (re-submit a refined version to the pipeline) / Scale (extend to more apps) / Graduate to the ongoing experimentation backlog.

Attendees: the same group as the quarterly workshop (Leadership + PMs). Output: learnings are logged so they can inform pipeline grooming and the next workshop's selection.

## Quarterly Bet Workshop

Shortlisted bets - informed by the End-of-Quarter Review - are reviewed, scored, and prioritized, and the roadmap for the new quarter is set. Selected bets go live and enter the Weekly Business Review; non-selected shortlist candidates are not rejected outright - they return to the rolling pipeline as candidates for a future quarter.

## Quarterly cycle

An illustrative 13-week quarter:

| **Timing** | **Meeting** | **Purpose** |
| --- | --- | --- |
| Weeks 1-11 (every week) | Weekly Business Review | Track status of active bets and the experimentation backlog. |
| Weeks 1-11 (once a month) | Weekly PM Meeting - Pipeline Check-in | Groom the rolling 3-month pipeline per app. |
| Week 12 | Pre-work | PMs shortlist the strongest candidates from the pipeline; Leadership + PMs give first input. |
| Week 13 | End-of-Quarter Bet Review (new) | Retro the outgoing quarter's bets: hit / partial / miss, why, learnings, decision. |
| Week 13 (same week, follows the review) | Quarterly Bet Workshop | Score and prioritize the shortlist, informed by the End-of-Quarter Review; select next quarter's bets. |
| Week 1 of new quarter | Roadmap kickoff | Selected bets go live and enter the Weekly Business Review; non-selected shortlist candidates return to the rolling pipeline. |

## Governance summary

| **Cadence** | **What** | **Where** |
| --- | --- | --- |
| Weekly | Active bet status (traffic light + update) | Weekly Business Review |
| Weekly | Experimentation backlog results | Weekly Business Review |
| Weekly | PRD rolling window status | Weekly PM Meeting |
| Monthly | Rolling pipeline health per app | Weekly PM Meeting |
| Quarterly | Bet outcomes retro | End-of-Quarter Bet Review |
| Quarterly | Selection of next quarter's bets | Quarterly Bet Workshop |
| Anytime | Experimentation backlog (Kanban) | Reviewable at all times |
