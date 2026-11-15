---
name: astra-mobile-pre-mortem
description: Assume the launch already failed, then work backward to find why — and convert each cause into a tripwire with a metric, a threshold, and an owner. Use after a spec is approved and before build starts, or before any launch or migration that would be expensive to reverse.
argument-hint: "<feature, launch, or migration to pre-mortem>"
---

# Pre-Mortem

> Adapted from Gary Klein's prospective hindsight. Not sourced from the team knowledge base — the framework is general, the tripwire discipline below is this toolkit's addition.
>
> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

A risk register written in the future tense ("this might fail") produces polite, hedged risks. Writing in the past tense ("this failed, and here is why") produces the specific ones, because the mind fills in a story rather than assessing a probability.

The output that matters is not the list of risks. It is the set of tripwires: a metric, a threshold, and a named owner, decided before anyone is emotionally invested in the launch succeeding.

> **Every number in this skill's output carries a link to the query that produced it, or a label saying it was assumed.** See [EVIDENCE.md](../../EVIDENCE.md).

## Usage

```
/astra-mobile-pre-mortem $ARGUMENTS
```

## When to Use

- A spec is approved and build hasn't started — the cheapest moment to change course
- Before a launch, migration, or pricing change that is expensive to reverse
- Before a bet large enough that the team would struggle to admit it failed — `/astra-mobile-write-bet` writes and scores the bet itself; this skill asks how it goes wrong

**When not to use:** to decide whether an idea is worth doing at all, use `/astra-mobile-idea-evaluation`. To prove revenue potential, use `/astra-mobile-lean-business-case`. This skill assumes the decision is made and asks how it goes wrong.

## Workflow

### Step 0: Load context

Call `get_project_context` — `metrics_targets` gives the thresholds many tripwires should key off, `team.north_star` says which failure would actually matter, and `flows[]` tells you which surfaces the change touches. If a spec exists from `/astra-mobile-write-prd`, take the success metrics from it: a pre-mortem without stated success criteria has nothing to invert.

### Step 1: Set the scene in the past tense

Works either as a facilitated session or solo with the model — Step 2 splits the two. Either way, state it plainly with a real date:

> "It is [launch date + 3 months]. We shipped [feature]. It failed — clearly enough that we are shutting it down or rebuilding it. Why?"

Two rules make this work:

- **Past tense, not conditional.** "It failed" beats "it might fail". The certainty is the mechanism.
- **Specific failure, not vague underperformance.** "We shut it down" forces concrete causes; "it did okay" produces none.

### Step 2: Generate independently before discussing

Everyone writes their own causes **before** anyone speaks. Five minutes, silent, no sharing.

Discussion-first pre-mortems converge on whatever the most senior person says in the first two minutes. Independent generation is the entire reason this technique beats a normal risk review — don't skip it to save time.

If running this solo with the model: generate causes from each stakeholder's vantage separately — engineering, design, data, support, finance, and the user — before merging. Different seats fail differently.

### Step 3: Sort causes by type

Group the raw list, because different types need different responses:

| Type | Example | Response |
|------|---------|----------|
| **Demand** | nobody wanted it; the problem wasn't painful enough | validate before build — `/astra-mobile-synthesize-research`, or re-run `/astra-mobile-triage-brief` on the underlying problem |
| **Execution** | shipped late, shipped buggy, scope collapsed | scope cut now, not later |
| **Adoption** | built well, nobody found it | discoverability plan — `/astra-mobile-activation-audit` |
| **Measurement** | can't tell whether it worked | instrumentation — `/astra-mobile-data-taxonomy` |
| **Second-order** | it worked, and broke something else | guardrail metric |
| **External** | platform policy, competitor, seasonality | contingency, not prevention |

**Measurement failures are the ones teams skip and regret.** A feature you cannot evaluate can neither be defended nor killed, so it survives indefinitely on opinion. If nobody can name the event that proves this worked, that is the first thing to fix.

**A measurement cause inherited from an earlier report is re-checked before it becomes a cause.** "Still no error code", "still no ticket", "still no placement" are claims about today, and the earlier report was about its day. One taxonomy search, one Jira query, one flag read. Then name the thing that exists: a property that is in the taxonomy and 99% empty is a different fix from a property that does not exist — populate it, do not add a twin. *A real run carried "`Printer Setup Result` has no `error_code`" forward from a two-week-old business case and proposed a new property. The event had `failure reason` and `error detail` all along; `failure reason` was (none) on 7,307 of 7,343 failures that week. The cause was right, the prescription would have created a duplicate, and `/astra-mobile-data-taxonomy` exists to stop exactly that.*

### Step 4: Convert each surviving cause into a tripwire

This is where a pre-mortem stops being a workshop and starts being useful. For each cause worth watching:

| Field | Requirement |
|-------|-------------|
| **Signal** | a metric that already exists or ships with the feature — not "user sentiment" |
| **Threshold** | a number, decided now |
| **When checked** | a date or cadence, not "we'll keep an eye on it" |
| **Owner** | one person, by name |
| **Action if tripped** | what happens — roll back, halve rollout, escalate |

A cause without a measurable signal isn't a risk you are managing; it is a worry. Either instrument it now or drop it from the list honestly.

Wire the tripwires into what already runs: `/astra-mobile-weekly-report` flags events dropping >30% week over week, and Amplitude alerts can carry the thresholds. A tripwire nobody will see is not a tripwire.

### Step 5: Decide the kill criteria now

Write down, before launch, what result would make you stop. Then write who gets to make that call.

Teams reliably fail to kill things after launch because by then the number has become someone's reputation. Deciding at a moment when nobody is invested is the only time this is cheap.

State it as a sentence: *"If [signal] is below [threshold] by [date], we [roll back / rebuild / stop investing], and [name] makes the call."*

### Step 6: Act on what's still preventable

Split the causes:

- **Preventable now** → change the spec, cut scope, add instrumentation, sequence differently. These are worth more than the whole rest of the exercise, because they are free at this stage and expensive later
- **Detectable only** → tripwire from Step 4
- **Accepted** → written down and accepted explicitly, so nobody relitigates it at the post-mortem. Written down where the post-mortem will read it: the report, and a manifest note via `update_project_context`. An assistant's private memory does not count — see EVIDENCE.md, "a lesson goes where the next reader will look".

### Step 7: Output

```markdown
# Pre-Mortem: [Feature / launch]

**Scenario:** It is [date]. [Feature] failed. Written before build.

## Top causes
| # | Cause | Type | Likelihood | Damage if it happens |

## Preventable now — changes to make before build
1. [Change, and what it costs]

## Tripwires
| Signal | Threshold | Checked | Owner | If tripped |

## Kill criteria
If [signal] is below [threshold] by [date], we [action]. [Name] decides.

## Accepted risks
[Explicitly accepted, with the reasoning — this is what stops the post-mortem
from rediscovering them as surprises]
```

### Step 8: Next step

Revisit this document at the post-mortem: comparing what you predicted with what happened is how the team's forecasting improves. One next step:

- Preventable changes found → feed them into `/astra-mobile-write-prd` before build begins.
- Instrumentation gaps → `/astra-mobile-data-taxonomy`, and set the tripwire alerts alongside `/astra-mobile-weekly-report`.
- Demand risk dominates the list → the decision may not be as settled as assumed; go back to `/astra-mobile-idea-evaluation`.

Otherwise: ask `/astra-mobile-help`.

## Tips

- Independent writing before discussion is the technique. Everything else is a normal risk review with better framing.
- A pre-mortem that produces no spec change is usually one where people were being polite. Push for the cause someone is reluctant to say out loud.
- Aim for causes specific enough to be wrong. "Users won't like it" cannot be prevented or detected; "users won't find it because it lives behind a second tap in Settings" can be both.
- Keep it to 45 minutes. This is a forcing function, not an analysis project.
- Save the document. Its real value lands months later, at the post-mortem, when you can see which of your predictions were right — and whether you acted on them.
