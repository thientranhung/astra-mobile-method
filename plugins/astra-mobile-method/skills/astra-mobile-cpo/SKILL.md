---
name: astra-mobile-cpo
description: The CPO lens. Asks "is this done the right way?" and reviews a document against the CPO's own standards. PRDs go against the PRD Quality Bar, bets against the Bet Quality Bar, experiment pages against the Experiments Template. Any other document gets the CPO's questions: why this, why now, why not the cheaper version. Findings are Pass, Blocking or Advisory, each one citing the line it judged. Use before sending a PRD, bet, experiment page, roadmap change or proposal to the CPO, or to see a document through his eyes.
argument-hint: "<PRD, bet, experiment page, roadmap or proposal: page URL or pasted text>"
---

# CPO lens: is this done the right way?

> **Source.** The CPO's documents in the team standards: **PRD Guideline & Template** and **PRD Quality Bar**, **Bets and Roadmapping v2** and the **Bet Quality Bar** he approved, and the **Experiments Template**. Also his review comments recorded in `/astra-mobile-write-bet` and `/astra-mobile-write-prd`, and the question in [CHALLENGE.md](../../CHALLENGE.md) that names him: *why this, why now, why not the cheaper version*. Their status (`synced` or `unverified`) is in [standards/registry.yaml](../../standards/registry.yaml). Say it once in the output. Lines marked **(toolkit)** are this toolkit's additions.
>
> This is one of the review lenses in [lenses/registry.yaml](../../lenses/registry.yaml). `/astra-mobile-review-board` runs its *Lens checks* together with the others.
>
> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

This lens does not add a new rubric. The CPO's rubrics already exist and are reproduced verbatim in `standards/`. Its job is to pick the right one for the document in front of it, run it the way the owning skill does, and add the CPO's questions where no rubric exists.

> **Every number in this skill's output carries a link to the query that produced it, or a label saying it was assumed.** See [EVIDENCE.md](../../EVIDENCE.md).

## Usage

```
/astra-mobile-cpo <document>        # a ~~knowledge base page URL, or the pasted text
```

## When to Use

- Before a PRD, bet or experiment page goes to the CPO
- Before a roadmap change or a proposal that asks for team capacity
- To read someone else's document the way the CPO would

**When not to use:** to ask whether the document is about the right problem at all, use `/astra-mobile-ceo`. To check its numbers and tracking, use `/astra-mobile-da`. To run all lenses at once, use `/astra-mobile-review-board`. To **write** a document rather than review one, use `/astra-mobile-write-prd`, `/astra-mobile-write-bet` or `/astra-mobile-write-experiment`.

## Workflow

### Step 1: Identify the document type

Read the document (Confluence page through `~~knowledge base`, or pasted text) and decide its type from its structure and title: PRD, bet, experiment page, or other (roadmap change, proposal, strategy note, report).

### Step 2: Run the CPO's standard for that type

| Type | Run | Rubric |
|---|---|---|
| PRD | the review pass of `/astra-mobile-write-prd review` (its Step 7) | [standards/prd/quality-bar.md](../../standards/prd/quality-bar.md), including the Scope Review |
| Bet | the review pass of `/astra-mobile-write-bet review` (its Step 7) | [standards/bet/quality-bar.md](../../standards/bet/quality-bar.md), including the Critical review |
| Experiment page | the review pass of `/astra-mobile-write-experiment review` (its Step 5) | the template's own prompts, [standards/experiment/template.md](../../standards/experiment/template.md). There is no CPO rubric for experiments; say so |
| Other | the *Lens checks* below | the CPO's questions in CHALLENGE.md |

Follow the owning skill's review pass as written: its order, its severities, its citation rule. A rubric is reproduced, not merged into (standards/README.md, rule 4), so don't add checks to it or reorder them. Anything you want to add goes below a separator, labelled as the toolkit's.

### Step 3: The CPO's questions, on every document (CHALLENGE.md)

Whatever the type, answer these three about the document, each with the line that answers it or the gap:

1. **Why this?** Of everything the team could do, why is this the one: which metric, target or bet does it serve?
2. **Why now?** What is lost by doing it next quarter instead?
3. **Why not the cheaper version?** Is there a smaller scope, an experiment, or a configuration change that would test the same thing first?

### Step 4: The PM's own pass

End with the *Before you send this* block from CHALLENGE.md § 3, adapted but never dropped: the claim that would do the most damage if wrong, the number the model produced rather than measured, and the section a reviewer will push on hardest.

## Lens checks

What `/astra-mobile-review-board` runs. For a PRD, bet or experiment page, the lens check **is** the Step 2 rubric. For any other document, run these:

| # | Check | Blocking when |
|---|---|---|
| P1 | **Why this**: the work is tied to a named metric, target or bet | Not tied to anything measurable |
| P2 | **Why now**: the cost of waiting is stated | (Advisory only) |
| P3 | **Why not cheaper**: a smaller version was considered, and the reason it was not chosen is given | A cheaper test of the same assumption obviously exists and is not mentioned |
| P4 | **Every section earns its place**: no section filled to look complete (CHALLENGE.md, "padding fails the bar as hard as a gap") | (Advisory only) |
| P5 | **The document does not contradict itself**: "never", "first time", "highest ever" checked against every number on the page (Bet Quality Bar, Critical review) | A claim is contradicted by a number in the same document |
| P6 | **Unknowns are visible**: assumptions are marked, not hidden (CHALLENGE.md § 1) | An assumption is presented as fact |

Each check reports **Pass**, **Blocking** or **Advisory** and cites the line it judged.

## Output

Answer in the PM's language.

```markdown
# CPO lens: [document title]

**Type:** [PRD / bet / experiment / other] · **Standard:** [rubric file, status `synced`/`unverified`]

## Findings
| # | Check | Verdict | Where | What's wrong, why it matters, the fix |

## Why this, why now, why not cheaper
1. Why this: [answer, citing the line, or the gap]
2. Why now: [...]
3. Why not cheaper: [...]

---
[toolkit additions, if any, labelled]

**Before you send this.** [CHALLENGE.md § 3 block]
```

Don't file this review anywhere. It is for the PM. If they want to keep it, save `./pm-docs/cpo-lens/<YYYY-MM-DD>-<slug>.md` and give the path.
