---
name: astra-mobile-campaign-audit
description: Check which lifecycle campaigns the team's playbook says should be running, measure how many users qualify for each, and find out which ones are actually firing. Use when conversion or retention is flat and you want to know whether the machine that is supposed to be working on it is switched on.
argument-hint: "<app slug, or a campaign id like SUB-09, or 'P0'>"
---

# Campaign Audit

> Based on team playbook: Lifecycle Marketing Campaigns (campaign briefs, §3.2 priority ordering, §8 KPI thresholds). Uses `search_knowledge` for the catalogue and `~~product analytics` for the measurement.
>
> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

A team can have a complete, well-reasoned lifecycle programme written down and shipping none of it. Nothing surfaces that: the playbook doesn't know what's deployed, the campaign tool doesn't know what the playbook wanted, and product analytics shows only the consequences. The gap sits in the space between three systems that each look healthy on their own.

This skill closes that space. It reads the campaigns the playbook specifies, counts how many users qualify for each in this app, and checks whether anything actually reaches them.


> **Every number in this skill's output carries a link to the query that produced it, or a label saying it was assumed.** See [EVIDENCE.md](../../EVIDENCE.md).

## Usage

```
/astra-mobile-campaign-audit $ARGUMENTS
```

- `/astra-mobile-campaign-audit` — the P0 campaigns, which is the right default
- `/astra-mobile-campaign-audit P0 P1` — wider sweep, more queries
- `/astra-mobile-campaign-audit SUB-09` — one campaign, in depth

## When to Use

- Conversion, retention or resurrection is flat and you are about to fund engineering to fix it
- Before building anything that a campaign already covers on paper
- After a campaign-tool migration, when nobody is sure what survived
- Quarterly, as maintenance — campaigns fail silently and stay failed

**When not to use:** to design a new campaign, read the playbook directly (`/astraler-knowledge-search`). To diagnose the funnel stage itself rather than the messaging on top of it, use `/astra-mobile-diagnose-monetization` or `/astra-mobile-activation-audit`. This skill assumes the campaigns are already specified and asks whether they run.

## Workflow

### Step 0: Load context and fix the measurement window

Call `get_project_context`. You need `analytics.amplitude.project_id`, the `analytics.amplitude.revenue` block (to size gaps in money), **`analytics.migration`**, and **`tech_stack.messaging`** — the tool where campaigns are actually built.

**Never name a messaging vendor the manifest doesn't.** This audit's whole output is "go and check X", and a guessed vendor sends the PM to a product they may not own — which discredits the finding underneath it. Write "the campaign tool" until you know its name.

**And when `tech_stack.messaging` is unset, don't just ask.** PMs frequently do not know which tool sends their push, because someone else configured it — so a bare question returns "I don't know" and the audit stalls. Read the delivery events instead and hand back something answerable:

1. `get_amp_taxonomy(action="properties")` on the delivery event. Campaign identifiers usually live there as a notification or campaign id, plus a type or category.
2. Group the delivery event by that id and list every value with its volume. That is the campaign programme as it actually runs, whoever built it.
3. **Read the naming.** Opaque hashes or console-style names point at a commercial CRM. Hand-numbered slugs — `Retention_1`, `Activation_2` — point at an in-house scheme or a tool someone configured to a local convention.
4. Give the PM the question to take to their team, with the evidence in it: *"Something sends these 12 campaigns, `Retention_1` through `Transactional_1`, reaching 55,000 users a week. Who set them up and where?"* Whoever named them will recognise the names instantly.

This also usually answers the audit's real question along the way. A programme already running at volume means the missing campaign is a gap in a working system — configuration — while no delivery events at all means there is no system yet, which is a different and much larger piece of work. Say which one you found.

Record the answer with `update_project_context({"tech_stack.messaging": "..."})` once you have it — one field, nothing else rewritten. Until then, write "the campaign tool (unidentified — see the notification ids above)" and keep the finding, since the campaign being unwired is true regardless of what sends it.

**The migration boundary is not optional here.** Campaign delivery is measured from client-side events — push received, in-app shown, offer redeemed — and those ramp with SDK adoption. Measuring delivery across a migration reports campaigns as broken that were merely invisible. Start the window at `client_plateau`. If the manifest has no migration block, check for a step change before trusting any delivery figure.

Use one window throughout, at least 30 days, and state it in the output.

### Step 1: Read the catalogue, don't recall it

`search_knowledge("campaigns at a glance")` and `search_knowledge("campaign briefs")` to pull the catalogue. Each brief carries the fields this audit needs:

| Field | What it becomes here |
|-------|---------------------|
| **Trigger** | the query that counts who qualifies |
| **Channels** | which delivery events to look for |
| **KPI** | what "working" means for this campaign, per the playbook |
| **Priority** | the audit order, and the interpretation in Step 4 |

Scope to the priority tier the arguments ask for. Auditing all of them at once costs a lot of queries and buries the P0 findings under long-tail ones.

**Never invent a campaign.** If the catalogue doesn't contain it, it isn't in scope — this skill audits the team's programme against reality, not against best practice in general.

### Step 1b: Read the configured spec, not just the playbook

There are three descriptions of a campaign programme and they routinely disagree:

| Source | Says | Where it lives |
|--------|------|----------------|
| **The playbook** | what should exist | the knowledge base |
| **The spec** | what was actually configured | `tech_stack.messaging_spec` — a sheet, a Notion page, a ticket |
| **The delivery data** | what fired | `~~product analytics` |
| **The acquisition data** | spend, media source, installs, ROAS | `~~attribution` |

An audit reading only the first and third has to **infer** what each campaign does from its name and volume, and inference is where this skill has gone wrong. Read `tech_stack.messaging_spec` and treat it as the authority on intent. If the manifest has no spec source, ask for one and offer to persist it — a link, once, replaces guessing forever.

**Compare all three and report the disagreements, because each pair means something different:**

- **Playbook says, spec doesn't** — a campaign was specified and never built. This is the gap worth sizing.
- **Spec says, delivery doesn't** — built and not firing, or firing under a name the analytics doesn't carry.
- **Spec and playbook disagree on what a campaign is for** — the most misleading case, because both look present. *Seen on a real app: the playbook's billing-recovery campaign was matched to a slot named `Transactional_1`, which the spec defines as a trial-ending reminder for iOS users. The names aligned, the purposes did not, and a business case was built on the confusion.*

**Check what version of the spec each trigger belongs to.** A campaign id survives releases while its trigger changes underneath it, and the delivery data cannot show this — the id is identical either way. *Seen on the same app: two retention campaigns moved from "no app open in 3 / 7 days" to "+7 / +28 days after first open", turning them from behavioural win-backs into time-based sends that reach active users too. Volumes in the tens of thousands, and nothing in the analytics distinguishes the two rules.*

**When the spec gives one id two purposes across platforms, check delivery per platform before reporting both as live.** The spec describes intent; only a per-platform delivery count says which intent shipped. *Seen on the same app: the spec defined `Monetization_1` as a paywall-limit offer on Android and a trial-end reminder on iOS. Delivery by platform showed 47k Android users and zero iOS users since July — the id had two meanings in the spec and one in the app, and the audit's table listed both as running.* Report the platform that fires and the one that does not as separate rows.

### Step 1c: What the system can be triggered by

Establish this before translating triggers — it decides whether a missing campaign is configuration or engineering.

- **Server-triggered** — a backend or CRM watches state and sends. It can react to anything the server knows, and campaigns change without an app release.
- **Client-scheduled** — the app schedules local notifications per user. Sends spread evenly across 24 UTC hours rather than spiking at a few; the delivery event usually carries no campaign or message id.

**Do not assume a client-scheduled app is blind to subscription state.** StoreKit and Play Billing expose subscription status — active, in grace period, in billing retry — to the app itself, so trial-end, cancellation and billing-issue campaigns are all implementable client-side. What a client genuinely cannot do is react to state only a server holds: a segment recomputed overnight, cross-device behaviour, anything from a warehouse.

The real constraint on a client-scheduled system is different and easy to miss: **every change ships with the app.** Copy, timing, targeting and switching a campaign off all wait for a release, so nothing can be A/B tested quickly and nothing harmful can be stopped today. Say that plainly — it changes what "just configure it" costs.

### Step 2: Translate each trigger into this app's taxonomy

Playbook triggers are written in canonical event names — `Application Installed`, `Billing Issue Occurred`, "hits `feature_limit` paywall ≥ 2 times in 24h". **The app's own names may differ**, so resolve them with `get_amp_taxonomy(action="events", projectId)` and `get_amp_taxonomy(action="properties")` rather than assuming the playbook's wording is what the app sends.

Where a trigger names a property value (a paywall placement, a subscription state), confirm the value exists *and* how populated it is. A property present on 14% of events will silently shrink every population you count from it.

If a trigger cannot be expressed in this app's events, that is a finding in its own right and the most actionable kind: **the campaign cannot run here until the event exists.** Record it and route it to `/astra-mobile-data-taxonomy` — do not quietly skip it.

### Step 3: Count who qualifies

For each campaign, count unique users matching its trigger over the window. This is the campaign's addressable population, and it is the number that decides whether the campaign is worth arguing about at all.

Report it as a count and as a share of the relevant base — qualifying users against active users, or against paying users, whichever the campaign concerns.

**When a count comes from a warehouse table, check the table is finished before you quote it.** A recent creation time means the table was rebuilt, and rebuilt is not changed: a nightly full-refresh table is dropped and recreated every day. Before reporting a gap against product analytics as a data-quality finding, confirm the rebuild is complete — the latest partition is current and the row count holds across two runs — and until then quote nothing from it below the total. *Seen on a real app: an audit reported billing-issue users "7.6x below Amplitude" with per-platform grace figures from a table that was recreated again two hours after the run; the finished table gave 0.8x.* The caution "reconcile before quoting" was right; the specific numbers beside it were not worth the ink.

### Step 4: Find out whether anything reaches them

This is the step the other skills don't do.

Build a funnel from the **trigger event** to the campaign's **delivery event**, inside the campaign's stated timing ("push immediate", "within 4h", "email within 1h"). Use the playbook's own window; a campaign that fires three days late has failed its brief even if the message eventually lands.

**Set the conversion window from the campaign's brief, not from the default.** Amplitude's funnel window defaults to one day, which is right for a campaign the playbook says fires immediately and wrong for one with a 7-day or 21-day KPI. Using the default everywhere reports slow campaigns as dead ones.

Report the window you used beside the rate. And where a campaign shows near-zero delivery, re-run it once at a longer window before concluding anything: if delivery appears at seven days for a campaign specified as immediate, the campaign runs but late, which is a different fix from a campaign that never fires. *Seen on a real app: a billing-issue campaign specified as "push immediate" delivered to 0.95% within a day and 3.5% within a week, at a median of two days — running, barely, and nowhere near its brief.*

Then read the result against a baseline, because the number alone does not distinguish the three cases that matter:

| Delivery rate | Overall delivery volume | Reading |
|---------------|------------------------|---------|
| ~0% at the brief's window, and still ~0% at a longer one | healthy elsewhere | **campaign not running** — infrastructure works, this trigger isn't wired |
| ~0% | ~0 everywhere | **not measurable here** — delivery isn't reported into analytics at all |
| moderate | healthy | **running, underperforming** — audit targeting and timing |
| high | healthy | **running** — go to the KPI in Step 5 |

**Row two is the honest-failure case and it is easy to get wrong.** If the campaign tool never reports delivery back into product analytics, absence of delivery events is absence of evidence, not evidence of absence. Say "cannot verify from analytics — check it in `tech_stack.messaging`, or ask which tool sends these if the manifest does not say" and name what would need instrumenting. Reporting an unverifiable campaign as switched off is worse than reporting nothing, because someone will act on it.

**Check the priority rules before calling a low-priority campaign broken.** §3.2 orders campaigns for users who qualify for several at once, so a P1 campaign showing little delivery may be correctly suppressed by a P0 one rather than failing. Suppression rules do the same. A campaign is only failing if it is losing users it should have won.

### Step 5: Measure the KPI the playbook named

Each brief states its own KPI — payment update rate within 7d, conversion within 48h of trigger, resolution rate, resurrection rate. Measure that one, not a substitute.

**§8.2 also sets alert thresholds that apply to every campaign**, so check them alongside the brief's own KPI:

| Signal | Threshold | Reads as |
|--------|-----------|----------|
| Per-campaign conversion | drop > 30% week over week | creative, targeting or a broken trigger |
| Push opt-out | spike > 5% | frequency or creative problem |
| Email unsubscribe | spike > 1% | deliverability or relevance |
| Hold-out conversion rising while treatment flat | — | creative fatigue: the campaign is now doing nothing |

That last row is the one teams miss, because both series look stable in isolation and only the comparison shows the campaign has stopped earning its place.

Where §8 gives no threshold for a particular KPI, compare against this app's own earlier period and say that is what you did.

A campaign that fires reliably and misses its KPI is a different problem from one that never fires, and it leads somewhere different: message and targeting work, not plumbing work.

### Step 6: Size each gap in money

A list of broken campaigns ranked by brokenness sends people to the wrong one. Rank by what the gap is worth.

For each campaign not delivering, take the qualifying population and the outcome it is meant to protect or convert, and express the gap in monthly revenue using measured ARPPU — see [MEASURING-REVENUE.md](../../MEASURING-REVENUE.md), and use the same window as the population count.

State the assumed lift **as an assumption**, and give the break-even alongside it. "Recovering half of N users is worth $X" is a projection; "N users qualify and Y% currently resolve unaided" is a measurement. Keep them visibly separate, and lead with the measurement.

Retention campaigns beat conversion campaigns at equal size: they act on users who already pay, so the revenue is existing ARPPU rather than a new conversion at some rate.

### Step 7: Output

```markdown
# Campaign Audit: [App]

**Window:** [range] — starting at client_plateau [date] · **Scope:** [P0 / P0+P1 / one campaign]
**Catalogue:** [N] campaigns in tier · [M] auditable · [K] blocked on missing events

## Not running — ranked by what the gap is worth
| Campaign | Pri | Qualifying users | Delivery | KPI | Gap $/month | Assumption |

## Running but under KPI
| Campaign | Pri | Qualifying | Delivery | KPI vs threshold | What to change |

## Cannot verify from analytics
| Campaign | Why | What to instrument, or where to check instead |

## Blocked — trigger not expressible in this app's events
| Campaign | Missing event or property | → `/astra-mobile-data-taxonomy` |

## Running to spec
[Worth listing. A later audit needs to see what was already confirmed, and when.]

## Recommended order
1. [Campaign, what it costs to switch on, what it is worth]
```

### Step 8: Next step

A campaign whose qualifying population is tiny gets deprioritised however broken it is. Say so, so nobody re-raises it. Re-run this audit each quarter: campaigns fail silently and stay failed. One next step:

- Highest-value gap is a retention campaign → it is usually configuration, not engineering; check that before it enters a roadmap.
- Blocked on a missing event → `/astra-mobile-data-taxonomy`, and re-run this after the event ships.
- Running but under KPI → `/astra-mobile-experiment-analysis` on the message and timing.

Otherwise: ask `/astra-mobile-help`.

## Tips

- The measurement is the qualifying population and the delivery rate. Everything after that is a projection — keep the two visibly apart, and lead with the measurement.
- A P0 campaign with a large qualifying population and no delivery is the cheapest finding in this whole toolkit: the content, the channel and the KPI are already written down, so the work is configuration rather than design.
- Absence of delivery events is not proof a campaign is off. Establish that delivery is reported into analytics at all before drawing that conclusion.
- Users already paying are worth more than users who might: an involuntary-churn campaign acts on existing ARPPU, while a conversion campaign has to get through a conversion rate first.
- Audit P0 only unless asked. A long tail of correctly-suppressed P2 campaigns buries the one finding worth acting on.
