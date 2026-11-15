---
name: astra-mobile-outcome-breakdown
description: Break a success/failure event down by the thing being acted on — printer model, car make, drone model — and rank the worst performers by what they cost. Built to run every week and to work unchanged across apps, because the question is the same shape in all of them. Use when the PM asks which device, model, country or other segment fails most, "what is breaking for whom", or wants the weekly worst-performers list.
argument-hint: "<app slug, an outcome name, or 'weekly'>"
---

# Outcome Breakdown

> Reads `analytics.amplitude.outcomes` from the manifest, so one skill serves every app. Revenue sizing follows [MEASURING-REVENUE.md](../../MEASURING-REVENUE.md).
>
> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Apps that drive hardware succeed or fail per device. A printer pairs or it doesn't; a car connects or it doesn't; a drone binds or it doesn't. The aggregate success rate hides this completely — it can look mediocre while a handful of models are at zero and the rest are fine, and those are opposite problems with opposite fixes.

The question is identical across apps and only the nouns change, which is why this is one skill reading config rather than one skill per app.


> **Every number in this skill's output carries a link to the query that produced it, or a label saying it was assumed.** See [EVIDENCE.md](../../EVIDENCE.md).

## Usage

```
/astra-mobile-outcome-breakdown $ARGUMENTS
```

- `/astra-mobile-outcome-breakdown` — every outcome the manifest defines
- `/astra-mobile-outcome-breakdown weekly` — the recurring cut, framed for a standing meeting
- `/astra-mobile-outcome-breakdown "Printer setup"` — one outcome, in depth

## When to Use

- Weekly, as the standing read on hardware compatibility
- Support or reviews cluster around particular devices
- Before committing engineering to a compatibility fix, to size which devices it actually covers
- After a firmware, OS or SDK change that could have broken a subset

**When not to use:** for the whole product's weekly numbers, use `/astra-mobile-weekly-report` — its Step 6b
carries a five-row summary of this analysis, built by following Steps 0–3 below rather than by
reimplementing them, so a weekly meeting needs one document instead of two. Come here for the
full entity list, the value-variant work and the `known_entities` distinction. To explain why one metric moved, use `/astra-mobile-metric-investigation`. To judge whether a fix is worth the engineering, take this skill's output into `/astra-mobile-lean-business-case`. This skill answers one question — which entities fail — and hands the decision elsewhere.

## Workflow

### Step 0: Load config and fix the window

Call `get_project_context` and read `analytics.amplitude.outcomes`. Each entry supplies the outcome event, the status property, which values mean success and which mean failure, the entity dimensions to break down by, a volume floor, and any known value aliases.

**If no outcome is configured**, don't guess. Look for a likely event with `get_amp_taxonomy(action="events")`, confirm its status and entity properties with `get_amp_taxonomy(action="properties")`, show the PM what you found, and offer to persist it with `save_project_context` so next week costs nothing. A guessed outcome definition produces a table that looks authoritative and measures something nobody asked for.

Respect `analytics.migration.client_plateau` — these are client-side events, so a window crossing the boundary compares coverage, not compatibility.

### Step 1: Clean the entity values before you rank anything

Group the outcome event by the entity dimension and list every distinct value with its volume. Then merge:

- Apply `value_aliases` from the manifest
- Look for **new** variants it doesn't cover — the same device under two labels differing by a suffix, case, spacing or a trailing qualifier

**This step decides whether the ranking is real.** One entity split across two labels appears twice at half its volume each, which pushes it down the table and can hide it behind the volume floor entirely. *Seen on a real app: `DeskJet 2800 series` and `DeskJet 2800` were one printer, 2,522 and 1,852 attempts, ranked separately.*

Any new variant goes back into `value_aliases` with **`update_project_context`** — a dict value merges into the existing aliases, so nothing is lost and the rest of the manifest is untouched:

```
update_project_context(slug, {"analytics.amplitude.outcomes[0].value_aliases": {"X series": "X"}})
```

Also send it to `/astra-mobile-data-taxonomy` Mode D, so it is fixed at the source rather than re-patched here every week. A dozen models needing aliases is a source-side bug, not a typo list.

**Merging is not free — check the two labels behave alike before you merge them.** Two
labels for what looks like one device can be two populations: a different app version, a
different SDK path, a different code branch writing the value. Query each label's success
rate separately first. If they land near each other, merge. **If they are far apart, the
distance is the finding** and merging destroys it.

*Seen on a real app, on an alias already recorded in the manifest: `DeskJet 2900` had 836
attempts and* **zero** *successes, while `DeskJet 2900 series` had 126 attempts at ~34%.
Merged, the row reads 4.47% — an unremarkable bad model, sitting mid-table. Unmerged, the
bare label is a total failure on real volume and belongs at the top of the broken list.*

So the manifest's `value_aliases` is a record of merges that were **checked**, not a list of
strings that look similar. When a check fails, remove the alias and treat the labels as
distinct entities, with a note saying why.

**The group-by result is capped at 12 values, whatever limit you ask for.** Verified by requesting 60 and receiving 12. Two consequences, and the second is the one that bites:

- The entity list is never complete from one query. Stack filtered queries — by brand, by type, by explicit value sets — until coverage is accounted for, and **state the share of attempts covered**.
- **A short result is not evidence that the rest have none.** Twelve rows back from a limit of sixty means the ceiling was hit, not that the thirteenth entity has nothing. Reading it the other way manufactures zero-success findings out of pagination. *This exact inference produced a wrong headline finding on this app: a model recorded as having zero successes had 87 under its alias, ranked below the cap.*

### Step 1b: Before recording anything as absent

`market_absent` is the one field in the outcome config that asserts a negative, and a
negative is the hardest thing to measure here. Two traps, both of which have produced a
wrong entry:

**This event is the wrong place to look.** The outcome event carries only entities that
reached the outcome — an entity whose users all drop out before it fires is absent from
this breakdown by construction, however much demand it has. Check the **earliest event that
records the choice** (a brand picker, a model selector, a scan result) before concluding
anything is missing. If the app has no such event, `market_absent` is not measurable and
should stay empty rather than be filled from this one.

**A short group-by is not an empty tail.** The cap is 12 values, so the thirteenth entity
and a non-existent entity return the same nothing. To record a specific entity as absent,
query for that value explicitly with a filter, over a stated window, and put the window in
the entry.

Neither check is optional, because the cost is asymmetric: a wrong presence claim gets
corrected by the next query that touches it, while a wrong absence claim is quoted as
market context and travels into roadmap and business-case decisions unchallenged. *Seen on
a real app: five brands recorded as absent had been read off the outcome event; two of them
were 16.7% of demand on the intent event, and the error reached a funding memo before
anyone re-measured it.*

### Step 2: Compute the rate

For each entity above `min_volume`:

```
success rate = successes ÷ (successes + failures)
```

Count successes and failures **explicitly**, from `success_values` and `failure_values`. Do not treat "not success" as failure: a third state — cancelled, timed out, unrecorded — belongs in neither, and folding it into failure understates every entity that has a lot of it.

Report attempts alongside the rate, always. A rate without its denominator cannot be argued with.

**Report the per-person rate next to it, and label both.** The rate above is per *attempt*, and
where the flow can be retried the two diverge systematically rather than randomly: a user who
fails fires several events, a user who succeeds fires one, so the attempt-weighted rate is
dragged down by exactly the population it is meant to describe. The gap is not small. *Seen on
a real app: 18.3% per attempt against 65.1% per person, in the same week on the same event —
and the 19% had already been carried into three other reports and read as "four in five people
never get it working", when about two in three do.*

```
per-attempt rate  = successful events ÷ all outcome events      (flow efficiency)
per-person rate   = users with a success ÷ users who attempted  (how many people got there)
```

Both are legitimate and they answer different questions, so the failure mode is not picking the
wrong one — it is publishing one unlabelled. Per-person is the one a stakeholder will assume
they are reading. Note that this ratio is safe even though both sides are unique counts, because
every user in the numerator is in the denominator by construction; that is the exception to the
rule against dividing one unique count by another.

**Watch for entities that are absent from the success breakdown entirely.** A grouped query returns only groups that have the metric, so an entity with attempts and no successes simply does not appear in the success list. That is not a missing value — it is the most important row in the table, and it has to be reconstructed by comparing the two lists rather than read off one. *Seen on a real app: two models with 4,064 attempts between them and no successful setups at all, invisible in the success query.*

### Step 3: Rank by cost, not by rate

The worst rate is rarely the biggest problem. Rank by **failed attempts**, which is rate and volume together, and show both.

| Entity | Attempts | Success | Failed | vs app average |
|--------|---------|---------|--------|----------------|

**The app average is the benchmark**, not a number from outside. Compute it over the same window and put every entity's gap against it. An entity 5pp below a 19% average is ordinary; one at zero is a different category of finding and should be called out as broken rather than underperforming.

Where the outcome gates revenue, size the loss: failed attempts × the downstream conversion those users would have had × ARPPU. Say plainly which part is measured and which is assumed.

### Step 4: Compare against last week

This skill exists to run repeatedly, so the movement matters more than the level:

- **New entrants** to the worst list — usually a firmware or OS update, and the most urgent kind. Read `known_entities` from the outcome config to tell a genuinely new entity from one that was always there and only now crossed the volume floor; those look identical in a single week's table and mean different things. Add any genuinely new entity with today's date via `update_project_context`, so next week can make the same distinction
- **Entities that recovered** — confirm the fix worked, then stop reporting them
- **Persistent entries** — if the same model has led the table for six weeks, the finding is not the model, it is that nobody owns it

Hold the window length constant week to week. A 17-day window compared against a 7-day one moves every number for no reason.

### Step 5: Output

```markdown
# Outcome Breakdown: [Outcome name] — [App]

**Window:** [range] · **Overall success:** [X]% of [N] attempts · **Floor:** [min_volume]

## Broken — no successes at all
| Entity | Attempts | Since | Suspected cause |

## Worst performers
| Entity | Attempts | Success | Failed | vs avg [X]% | WoW |

## Changed since last week
| Entity | Was | Now | Read as |

## Data quality
[New value variants found and merged; entities below floor; unrecorded statuses]

## Recommended
1. [Entity or group, what it costs, what to do]
```

### Step 6: Next step

If nothing changed and nothing is broken, say so in one line. A weekly report that manufactures a finding every week trains people to ignore it. Otherwise, one next step:

- An entity at zero → engineering, not messaging: `/astra-mobile-write-prd`, then `/astra-mobile-sprint-planning`.
- A fix that needs justifying → `/astra-mobile-lean-business-case`, with the failed-attempt count as Reach.
- New value variants → `/astra-mobile-data-taxonomy` Mode D.
- Failures cluster by OS version or region rather than by device → `/astra-mobile-metric-investigation`.

Otherwise: ask `/astra-mobile-help`.

## Tips

- Merge the entity values first. Everything after that step inherits its errors, and the errors are invisible in the output.
- Zero-success entities hide in the gaps between queries, not in the numbers. Reconstruct them by comparing attempts against successes rather than reading the success list.
- Rank by failed attempts. The worst rate is often a device nobody owns.
- Keep the floor and the window fixed. A table whose shape changes weekly for methodological reasons is one nobody trusts.
- The same shape works for any app that drives hardware — only the event and property names differ, and those live in the manifest, not here.
