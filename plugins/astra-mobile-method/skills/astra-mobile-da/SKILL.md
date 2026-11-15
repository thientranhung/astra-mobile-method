---
name: astra-mobile-da
description: The data analyst lens. Asks "can we measure it, and is the number right?" and reviews a document's numbers and tracking. It checks that every figure traces to a query or is labelled assumed, that comparisons are fair, that the events exist in the taxonomy and are actually populated, and that an experiment or feature flag is set up the way the team's Amplitude playbooks say. Use before a document with numbers goes out, before adding events, before launching an experiment, or when a figure looks too good.
argument-hint: "<PRD, bet, experiment page, report or analysis: page URL or pasted text>"
---

# DA lens: can we measure it, and is the number right?

> **Source.** The toolkit's evidence rules in [EVIDENCE.md](../../EVIDENCE.md), the **Data Taxonomy Governance Playbook** and the **Amplitude Events and Properties Template**, and the team's Amplitude playbooks: *Experiment Setup Instruction*, *Feature Flags Setup Instruction*, *Feature Flags vs Experiments*, *Feature Flags vs Firebase Remote Config*. All of these are in the knowledge base; read them with `search_knowledge` and `get_section`, don't restate them from memory. Lines marked **(toolkit)** are this toolkit's additions.
>
> This is one of the review lenses in [lenses/registry.yaml](../../lenses/registry.yaml). `/astra-mobile-review-board` runs its *Lens checks* together with the others.
>
> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

A document is argued on its numbers. A number that cannot be traced, a comparison between groups that differ, or an event that exists but is empty will be found in the meeting, by the person least sympathetic to the conclusion. This lens finds it first.

> **Every number in this skill's output carries a link to the query that produced it, or a label saying it was assumed.** See [EVIDENCE.md](../../EVIDENCE.md).

## Usage

```
/astra-mobile-da <document>        # a ~~knowledge base page URL, or the pasted text
```

## When to Use

- A PRD, bet, report or analysis is about to be sent and has numbers in it
- A PRD's Instrumentation section adds or changes events
- An experiment or feature flag is about to be set up or launched
- A figure looks too good, or two reports disagree

**When not to use:** to ask whether the document is about the right problem, use `/astra-mobile-ceo`. To check it against the CPO's standards, use `/astra-mobile-cpo`. To run all lenses at once, use `/astra-mobile-review-board`. To **produce** an analysis rather than check one, use `/astra-mobile-metric-investigation`, `/astra-mobile-ab-test-analysis` or `/astra-mobile-experiment-analysis`. To design the taxonomy, use `/astra-mobile-data-taxonomy`.

## Workflow

### Step 0: Context

Call `get_project_context` for `analytics.amplitude` (project id, org slug) and `metrics_targets`. Read the document. List every number in it, and every event, property, experiment or flag it names.

### Step 1: Every number (EVIDENCE.md)

For each number, decide which of three it is: **measured** (a query link is next to it), **assumed** (labelled as such, next to it), or **neither**. A number that is neither is a Blocking finding: remove it, or measure it. Re-run the query when it is cheap, and say whether you got the same figure.

Check each measured number against the EVIDENCE.md rules it is most likely to break. Read the section, don't paraphrase it from memory:
- the query's parameters are part of the number (window, segment, platform, counting method)
- the event's definition is part of the number
- a percentage stated must be traceable to numbers shown
- a ratio of two independent counts is not a conversion rate
- an analysis cannot reach further back than the data
- presence is not proof of current use; absence from one event is not absence from the product

### Step 2: Every comparison (toolkit)

For each "A vs B" claim: are A and B the same population, over the same length of window, counted the same way? Before/after comparisons across a release, a price change or a season, say so. An experiment's result needs its sample size and whether it reached significance; `/astra-mobile-ab-test-analysis` computes it.

### Step 3: Every event and property (Data Taxonomy Governance Playbook)

For each event or property the document relies on or adds:
- **It exists** in the taxonomy (`get_amp_taxonomy`) and in the team's Events and Properties Template, under the template's naming. An event "to be added" that already exists under another name is a duplicate in the making (the playbook's first step).
- **It is populated.** Query it for the last week. An event that exists and is 99% `(none)` needs fixing, not a twin.
- **New events follow the governance flow:** a branch in Amplitude, full documentation, review by a fellow PM or data analyst, QA on the development environment before main. Say which step the document is at.

### Step 4: Experiment or feature flag setup (the team's Amplitude playbooks)

If the document sets up an experiment or a flag, read the matching playbook with `search_knowledge` and check the setup against it: experiment vs feature flag vs Remote Config chosen for the stated reason, targeting, allocation, the primary metric, and one experiment per platform where the team's setup requires it. `/astra-mobile-write-experiment` carries the full setup; cite its step rather than repeating it.

## Lens checks

What `/astra-mobile-review-board` runs. Each check reports **Pass**, **Blocking** or **Advisory** and cites the line it judged.

| # | Check | Blocking when |
|---|---|---|
| D1 | **Every number is measured (with a link) or labelled assumed** | Any number is neither |
| D2 | **Every measured number survives a re-read** of its query's parameters and definition | The number changes when the stated window, segment or definition is applied |
| D3 | **Comparisons are fair**: same population, window, counting | A conclusion rests on an unfair comparison |
| D4 | **Success can be measured**: the success metric's event exists and is populated, or its instrumentation is in the document | Nobody can name the event that proves this worked |
| D5 | **New events don't duplicate existing ones** and follow the governance flow | A proposed event already exists under another name |
| D6 | **Experiment or flag setup matches the team's Amplitude playbooks** | (Blocking only if launching as written would give an unreadable result: no primary metric, wrong unit, no control) |

## Output

Answer in the PM's language.

```markdown
# DA lens: [document title]

## Numbers
| Number in the document | Kind (measured / assumed / neither) | Check | Verdict |

## Findings
| # | Check | Verdict | Where | What's wrong, why it matters, the fix |

## Tracking
| Event / property | Exists | Populated (last 7 days) | Note |
```

Don't file this review anywhere. It is for the PM. If they want to keep it, save `./pm-docs/da-lens/<YYYY-MM-DD>-<slug>.md` and give the path.
