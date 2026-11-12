---
name: astra-mobile-write-prd
description: Write a PRD in the team's standard template — metadata block, Context, Scope with REQ-IDs, Technical Scope, Non-goals, Experience, Launch plan, Instrumentation, Decision log. Asks what it needs before drafting, then reviews the finished draft against the CPO's PRD Quality Bar rubric — Pass, Blocking gap or Advisory gap per check, plus a Scope Review. Use when turning a selected bet, an urgent fix, or an experiment into a spec developers and AI coding agents can build from. Also runs as a review-only pass on a PRD someone else wrote.
argument-hint: "<feature or problem statement>  |  review <PRD page or pasted draft>"
---

# Write PRD

> Based on team document: PRD Guideline & Template (Confluence, space PM) — the section skeleton, the statuses, and the PRD Quality Bar rubric mirrored in [standards/prd/](../../standards/prd/). Uses `search_knowledge` for the team's copy.

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).
>
> **This skill asks before it drafts, and attacks the draft after it writes it.** Both are
> non-negotiable — see [CHALLENGE.md](../../CHALLENGE.md).
>
> **Every number in this skill's output carries a link to the query that produced it, or a label saying it was assumed.** See [EVIDENCE.md](../../EVIDENCE.md).

Writes a Product Requirements Document in the team's standard skeleton, defined in the
**PRD Guideline & Template** (Confluence, space PM, folder *Bets, requirements, roadmapping*) and mirrored in
[standards/prd/template.md](../../standards/prd/template.md). Section names and their order are fixed
so that a developer — and increasingly an AI coding agent drafting tickets, tests or code from it
— can find "Scope" or "Non-goals" without guessing.

**One skeleton, flexible depth.** A section can be one line, or "N/A". That is a complete answer,
not a shortcut. Padding a thin section to look thorough fails the bar just as hard as skipping it.

**How long (the toolkit's convention, not the guideline's).** Length is not the goal — an unread
PRD is the problem, and a PRD covering four sub-features has more to say than one covering a
button. So the budget is per unit of content, and only the parts that *don't* grow with scope are
capped:

| Part | Budget | Grows with scope? |
|---|---|---|
| Context | ~200 words | No — one problem, however many requirements follow |
| Scope, benefit paragraph | ~100 words | No |
| Scope, each REQ | 1-2 sentences | **Yes** — ten requirements is ten lines |
| Technical Scope / NFR | ~80 words per constraint that binds | Yes, by constraint |
| Non-goals | one line each | Yes |
| Experience | ~50 words per sub-feature, plus the Figma link | Yes |
| Launch plan | ~5 lines: flag, split, window, rollback | No — one rollout, however big the feature |
| Instrumentation | one line per event, key properties only; spec is linked | Yes |
| FAQ / Decision log | one or two lines per decision actually made | Yes, by decision |

A single-feature PRD written this way lands near 1,000 words, which is where the guideline's two
samples sit (about 800 and 900). **A longer PRD is fine when the extra words are REQs, events,
constraints and decisions.** It is not fine when they are the list below — and that is what the CPO
was pointing at: *"so much stuff that is clearly AI generated and that noone reads"*.

**Past ~1,500 words, say why in one line at the top of the cut report** — "2,400 words: 14 REQs
across three sub-features" is an answer; "the analysis needed context" is not. Five PRDs the team
wrote in September 2026 ran 4,843-8,361 words, where Instrumentation and the FAQ alone averaged
about 2,500 — those are not REQs, they are pasted event tables and per-question owner blocks.
(Counted 2026-09-23 on the page bodies as markdown, split on whitespace; treat the figures as
approximate.)

**Writing in another language buys at most a fifth more words.** Vietnamese runs longer than the
same text in English — on this toolkit's own parallel guides, ratios of 1.04 and 1.15 measured on
2026-09-23, and those move whenever the guides are rewritten. So **a part may run to ×1.2 of its
budget in another language, and no further**: past that, the extra is content, and you name which
REQs, events or decisions carry it. Never invent a conversion ratio to excuse a length — "Vietnamese
counts about 30% higher" was one such invention, on a real draft, and it was wrong by half.

**What a PRD does not contain.** Cut these on sight — they are the bulk of what the CPO called
"clearly AI generated and that noone reads":

- **How a number was produced.** The query window, the denominator debate, why an alternative
  measurement was rejected. The number and where it came from, nothing else.
- **That a check was performed.** "Re-queried to confirm", "computed on the events as they exist
  today", "the naming-convention document was available this session". Do the check; don't report
  doing it. **The one exception is section 7's opening line**, which the guideline's own sample
  carries and rubric check A6 looks for: keep it, to one line, saying what is reused and what is
  new — not how the check was run. (The CPO commented "no need to call this out" on a long version
  of that line on 2026-09-22; until he says the line itself goes, it stays, short.)
- **Cross-references mid-sentence.** "(see FAQ)", "(see Success metrics)" — a reader on one page
  does not need a map of the other sections.
- **Owner / deadline / consequence blocks under every open question.** One line: the question and
  who answers it.
- **Restating a decision in more than one section.**

## Usage

```
/astra-mobile-write-prd $ARGUMENTS
/astra-mobile-write-prd review <PRD page link or pasted draft>
```

`review` skips drafting entirely and runs Step 7 on a PRD that already exists — including one a
different PM wrote.

**When not to use:** to decide whether the thing is worth building, use `/astra-mobile-idea-evaluation` or
`/astra-mobile-lean-business-case`. To write the bet a PRD descends from, use `/astra-mobile-write-bet`. Once the PRD is
agreed, run `/astra-mobile-pre-mortem` before build starts, then `/astra-mobile-data-taxonomy` for the event spec and
`/astra-mobile-sprint-planning` to schedule it.

## The three feeder tracks

PRDs arrive from three places, and all three use this same template:

| Track | What it is | Typical depth |
|---|---|---|
| **Bet-derived** (~70%) | A bet selected at the quarterly workshop, now close enough to build | Full treatment of every section |
| **Maintenance / unplanned** | Hot fix, customer feedback, urgent work outside the quarterly cycle | Same template, more "N/A" answers, less depth in Scope — each "N/A" still a decision, not a gap |
| **Experiment-derived** | An onboarding or monetization experiment that warrants a PRD rather than a test spec | Thinner; Instrumentation usually the fullest section |

Name the track in one line before drafting. A maintenance PRD is *expected* to be thin; that is
not a licence for a bet-derived PRD to be.

PRDs run on a **rolling ~1.5-month window**, checked weekly — half the horizon of the 3-month bets
pipeline, because scope drifts and a PRD drafted too far ahead is effort spent on work that may
change. A bet graduates out of the bets pipeline and into the PRD window when it is close enough
to build to be worth thinking through properly. If the PM is drafting a PRD for something three
months out, say so — it is usually early.

## Workflow

### 0. Load context

Call `get_project_context` for the active app (`active_app: <slug>` from the session context):

- `app.platforms` — gates which platform docs to pull in Step 2 and whether Scope needs
  per-platform requirements
- `team.north_star`, `okrs`, `metrics_targets` — what a success metric here has to ladder up to.
  Read the labels: an entry marked `BASELINE, NOT A TARGET` is the current number, not the goal.
- `analytics.amplitude` — the project to pull baselines and the existing taxonomy from
- `team.confluence_space`, `team.jira_project` — where the PRD and its tickets are filed
- `competitors`, `monetization`, `flows[]` — prior art, constraints, and which surfaces this touches

If no manifest exists, proceed from what the PM gives you — don't block. Say once that the PRD's
numbers will be unanchored without it.

### 1. Restate the ask, name the track

One sentence back to the PM: what is being spec'd, for whom, and which of the three tracks it
came from. If it came from a bet, get the bet link now — it belongs in the metadata block, and
the bet's SMART goal usually *is* the PRD's success metric.

### 2. Gather before you ask

Every question you can answer from a tool is a question the PM shouldn't be asked.

If **~~project tracker** is connected: related tickets, the epic if one exists, dependencies,
and whether any of this was attempted before.

If **~~knowledge base** is connected: prior PRDs on the same surface, research, post-mortems.
Also `search_knowledge` for the team's own frameworks. A PRD that contradicts a decision the team
already made is the most expensive kind of rework.

If **~~product analytics** is connected: the current value of whatever metric this feature is
supposed to move. See Step 4 — this is not optional context, it is where the target comes from.

If **~~design** is connected: existing flows and design-system components for this surface.

If **apple-docs** is available AND the feature targets iOS / iPadOS / macOS / watchOS / tvOS /
visionOS: `search_apple_docs` for HIG sections and framework references,
`get_platform_compatibility` to verify API availability and deprecation across the versions you
support, `search_wwdc_videos` for design rationale.

If **android-docs** is available AND the feature targets Android / Wear OS / Android TV / Android
Auto: `search_android_docs` for framework and design guidance, `get_api_reference` to verify a
class exists at your minimum SDK, `get_release_notes` for breaking changes in a Jetpack library
this depends on.

If a category you need is not connected, say so once — which category, and what the PRD will lack
— then proceed. Do not answer the gap from a worse source.

### 3. Ask the PM — the questions that change the document

**Do not draft yet.** Ask what you still need, in one message, as numbered prose questions. Six
at most, each with a half-sentence on why it changes the PRD. Skip anything Steps 0 and 2 already
answered.

The questions that usually matter, in rough order of how often they change a PRD:

1. **What is the evidence the problem is real?** A number, a support trend, a research quote.
   Context is the section most likely to be assumed rather than argued.
2. **Who exactly, and how many of them?** "All users" almost never survives contact with the data.
3. **What does success look like as a number, and who watches it after launch?** A metric with no
   named owner, tool and cadence stops being watched the week after ship.
4. **What did you consider and decide not to do?** This becomes Non-goals, the most-skipped and
   most-expensive-to-skip section.
5. **What constrains this technically** — a dependency, a platform limit, a deadline, existing
   data that has to keep working? Ask an engineer if the PM doesn't know; write "needs engineering
   input" rather than inventing an answer.
6. **Has design started?** If not, Experience gets `TBD — owner: [name], expected: [date]`, not
   placeholder prose.

Then one short follow-up round on whatever the answers opened up. Then draft.

If the PM says "just draft it": draft it, and open the document with an **Assumptions** block —
one line per gap you filled yourself, and what changes if it's wrong.

### 4. Ground the numbers before writing them

Two lookups, both in the product's analytics, both before the draft exists:

**Baseline.** The success metric is "move X from ⟨baseline⟩ to ⟨target⟩". Pull the current value
and link the chart. If the team hasn't set a target, the PRD says so and names the baseline —
never promote a baseline to a target, and never invent a plausible-looking number.

**Existing taxonomy.** Before naming any event, property or metric anywhere in the PRD, check
what already exists: `get_amp_taxonomy(action="events")` and `get_amp_taxonomy(action="properties")` for the product's current taxonomy, plus
the team's naming convention and events template via `search_knowledge` (Data Taxonomy Governance
Playbook, Amplitude Events & Properties Template v3.0). Reuse whatever already captures what's
needed. A second event for something already tracked, or a metric that's a slight rewording of an
existing one, fragments the data and breaks dashboards downstream. Monetization and subscription
events are **template-only** — take them from the template, never define them in a PRD.

This is a lookup, not a design. Which new events the PRD needs is only knowable once Scope exists —
that part happens in Step 5.

If the naming-convention document isn't available this session, **say so in the FAQ / Decision
log** rather than guessing at conventions or inventing a plausible-looking one.

### 5. Draft against the template

Follow [standards/prd/template.md](../../standards/prd/template.md) exactly — the skeleton in Part 1,
the per-section bar in Part 2, the style rules in Part 3, the guideline's own sample in Part 4.

**Don't copy an existing PRD's shape.** The ones already in the knowledge base were each written
to their author's own taste, before this standard existed — they are what the guideline was
written to replace. Read them for *what the team decided* about this surface; take the structure
only from the template.

Three things the template will not do for you:

**Benefit lives in exactly one place** — the paragraph opening Scope. Not per requirement, not
restated in Context. A fixed location means anyone, human or agent, knows where to look.

**Requirements are declarative system behaviour**, numbered `REQ-1`, `REQ-2`. Not "As a ⟨user⟩,
I want ⟨goal⟩ so that ⟨benefit⟩" — that repeats what Target audience and the benefit paragraph
already say, and it doesn't fit a requirement that isn't a user-facing want. Tag the actor
instead when there's more than one persona: "REQ-3 (Admin): …". A technical detail that changes
how one requirement behaves goes directly under that requirement, not in a separate section —
keeping them together is what stops them drifting apart across revisions.

**The success metric's first sentence carries the metric and the movement.** The CPO's rule, given
on a PRD review on 2026-09-22: *"The first line should always say the the metric and by how much we
want to move it. Then followed by where we are going to measure it, the owner and cadence. Any
additional explanations can be cut or added as bullet point below."* The guideline's Sample 1 holds
that shape — *"Day-30 retention among affected users (streak 7+, one missed day) increases from 41%
to 50%+. Owner: Priya Nair (PM) — measured in Amplitude, reviewed monthly…"* So:

```
<Metric> from <x> to <y>. Owner: <name> — measured in <tool>, reviewed <cadence>.
- Guardrail: <metric> must not <threshold>.
- <anything else, only if a reader cannot act without it>
```

Where there is no baseline to move from, the guideline's template section shows the shape —
*"Install-to-paid conversion rate reaches 8%. Owner: Priya Nair (PM) — measured in Amplitude,
reviewed weekly."* — target first, same sentence length.

Splitting guardrails onto their own bullets is **the toolkit's convention**: the guideline's sample
keeps a guardrail inside the paragraph. His 2026-09-22 instruction governs the first sentence; the
bullets are how this skill keeps the rest out of it. Every one of the five PRDs measured on
2026-09-23 buried the number 17 to 34 words into the first sentence — the most-cited complaint on
them.

**Run the edge-case checklist while drafting, and write down only what changed a decision.**
Error and empty states · permissions and roles · localization · accessibility · offline and
degraded states · platform differences · rollback. Each one that mattered lands as a Scope
inclusion, a Non-goals exclusion, or a Technical Scope constraint. There is deliberately no
"Edge Cases" section — a forced one becomes padding or a false sense of coverage.

**Section 7 is written last, from the rest of the draft.** Every metric in Context and every REQ
that changes user behaviour needs an observable event. Apply the rules `/astra-mobile-data-taxonomy` uses for
Mode A — reuse first, name new events to the team's pattern, casing and tense, template-only
categories stay template-only — and write section 7 in the guideline's shape: one line saying the
taxonomy was checked and which convention new events follow, then `event_name` (key properties) —
new / reused.

Don't run the full `/astra-mobile-data-taxonomy` workflow inside this one. It asks its own questions and works
from Figma flows, and a PRD is often written before design starts. Instead, offer it once the PRD
is agreed: it produces the complete spec — every property, source, trigger, user property — as the
team's xlsx template, and section 7 then links to that file.

Write the draft at Status **Drafting**. It has not earned anything else yet.

### 6. Stop, and say what you assumed

Before the review pass, in three or four lines: what in this draft came from a tool, what came
from the PM, and what you filled in yourself. This is the last moment where the three are still
distinguishable to you — after the review pass they all look equally finished.

### 7. Review pass — read it as a second reviewer

A **distinct pass**, separate from drafting, checking the finished draft against
[standards/prd/quality-bar.md](../../standards/prd/quality-bar.md) — the CPO's **PRD Quality Bar —
Review Rubric**, kept word for word as he wrote it. Don't paraphrase it, extend it, or reorder its
checks in the output: the rubric is its own document precisely so the bar can change without the
skill changing, and the review pass always reads the current version.

Run it the way its *How it's used* section says:

1. **Every Blocking check, then every Advisory check**, in the rubric's own numbering. Each comes
   back **Pass**, **Blocking gap**, or **Advisory gap** — a check that passes is reported as passing,
   not skipped.
2. **Then Scope Review** — competitive, technical and UX gap analysis on Scope, written as
   CPO-level actionable feedback, and personalized to this product: the manifest, the analytics,
   prior bets and sibling PRDs in `~~knowledge base`. The rubric says it plainly — a finding that
   reads the same regardless of which product it is attached to has failed on itself.
3. **Coaching notes last, visibly separate**, never with a severity.

**Maintenance-originating PRDs** are expected to carry more "N/A" answers and a thinner Scope — the
CPO's clarification. Judge check 5 (consistent depth) on *imbalance* within the document, not on a
maintenance PRD being thin overall, and check 8 (all sections filled in) on whether each "N/A" is
a stated decision.

Use the rubric's own **Severity guidance** to decide a tier, not a feeling about how bad it looks:
Blocking means a developer or AI coding agent would be materially unable to build the right thing,
or the CPO would be evaluating a PRD that doesn't say what's being built or why.

**Every verdict cites the PRD.** A Pass names the line that satisfies the check; a gap names the
line that fails it, or the section where the line should be and isn't. This is what keeps the pass
honest in both directions — no check waved through on the document's general air of completeness,
and no gap manufactured to look rigorous.

Report like this:

```markdown
| Check | Verdict | Evidence in the PRD | Fix |
|-------|---------|---------------------|-----|
| B2 Success metric is measurable and owned | Blocking gap | "Retention improves" — no number, no owner | "D30 from 41% to 50%. Owner: <name> — Amplitude, monthly" |
| B5 Consistent depth across sections | Pass | Every section 2–6 lines; none a lone bullet | — |
| A3 Design linkage present or explicitly TBD | Advisory gap | Experience section is blank | "TBD — owner: <designer>, expected: <date>" |
```

Then Scope Review findings, then coaching notes, in that order.

In `review` mode the run starts here: load the PRD the PM pointed at, do Steps 0, 2 and 4 for
context, then run this pass and stop. Don't rewrite someone else's PRD unless they ask.

### 7b. Cut it back

The rubric checks whether something is *there*. Nothing in it checks whether the document is worth
reading, and a draft that has survived a review round is at its longest, because every gap was
answered by adding. So before the status moves, do one pass whose only job is removal:

1. Delete every line in the "What a PRD does not contain" list above. This is the pass's real
   work, and it does not depend on length — a 900-word draft still loses its provenance sentences.
2. Then check each part against its budget. A section over budget is either carrying explanation
   that belongs in the list above, or it is covering more scope than the PRD admits — say which.
3. Move provenance out of sentences: `67.1% (Amplitude, 70,560 of 105,139 viewers, 10-16/08/2026)`
   becomes `67.1% — Amplitude, 10-16/08/2026`, with the chart link on the figure where you ran the
   query yourself. A number the PM gave you carries who gave it: `29.4% — PM, from Amplitude,
   03-20/08/2026`; you did not check it and the document should not imply you did.
4. Reread the success metric against the shape in Step 5.
5. Tell the PM what you cut, in one line, so they can object: "cut ~1,200 words: baseline method,
   per-question owner blocks, the event table (now linked)." Past ~1,500 words, add what the length
   buys: "2,400 words: 14 REQs across three sub-features."

Cutting is not the same as hiding a gap. If a Blocking gap was resolved by a paragraph of
explanation, the fix is a shorter answer, not a deleted one.

**Then run it again after Step 8.** Resolving Blocking gaps adds text — that is the whole reason
this pass exists — so the last thing that happens before the status moves is this list, applied to
what Step 8 wrote.

### 8. Resolve every Blocking gap, then set the status

The rubric's rule, applied literally: the skill and the PM keep iterating until no Blocking gap is
unresolved. Each one ends as exactly one of:

- **Fixed** — you revise the draft and say which sections changed.
- **Overridden** — the PM gives a one-line justification, and it goes into the FAQ / Decision log,
  visible for CPO review. Record it; don't argue it twice.
- **Open** — the PRD stays at **Drafting**, and you say so plainly.

Run 7b once more over whatever resolving those gaps added, and only then does the PRD move to
**Ready for dev** and become visible to the CPO — the gate stands
in for his first read, not an extra step before one. Advisory gaps and coaching notes never gate
anything.

B5 asks that no section be dramatically under- or over-written *relative to the others*. The
budgets above are that balance, not a breach of it: the guideline's own samples pair a ~200-word
Context with one-line Non-goals. A section inside its budget is not a B5 gap.

If a review turns up a gap the rubric has no check for, **don't add a rule to the rubric** and
don't grade it as though one existed. Report it under Scope Review, and tell the PM it is a
candidate for the rubric's revision log — which the CPO maintains.

### 9. Publish and wire it up

Ask before writing to any external tool, and confirm the destination.

**The PRD lives in `~~knowledge base`**: Confluence for this team, filed by the steps in
[standards/README.md § Filing a document](../../standards/README.md#filing-a-document) with type
`prd`. The track from Step 1 picks the subfolder: bet-derived → `bet`, experiment-derived →
`experiment`, maintenance / unplanned → `fix`. Link it to the release. Not a Jira epic: Jira is a work-tracking unit, not a document, and the
review loop happens where page history and comments are.

**Tickets reference REQ-IDs.** When creating work in `~~project tracker`, each ticket says which
requirement it implements — "Implements REQ-3" — not just "see the PRD". That makes an uncovered
requirement visible, and gives a human or an AI dev agent a precise trace from doc to ticket to
code. Where practical, embed the tracker's live-status macro in the PRD page so the doc reflects
real build progress without manual syncing.

Once development is underway or scheduled against it, the PRD moves to **Handed off**. The three
statuses — Drafting, Ready for dev, Handed off — are the same ones the PRD pipeline tracks, so
keep them literal.

If nothing is connected, save the local copy the filing steps describe and say where.

### 10. Hand off

Close with the reminder block from [CHALLENGE.md](../../CHALLENGE.md), filled in for this PRD —
the claim that would do the most damage if wrong, the number that was produced rather than
measured, and the section a reviewer will push on hardest.

**Say which parts of the document the PM has not yet thought about themselves.** A model that
drafts and then reviews its own draft has produced one judgment twice, not two judgments; the
second reader still has to be human. Name the sections the PM supplied, the sections that came
from a tool, and the sections you wrote from inference — the third list is what they owe a read
before this goes anywhere.

Then the follow-ups that actually come next: `/astra-mobile-pre-mortem` before build starts (the last cheap
moment to change scope), `/astra-mobile-data-taxonomy <feature>` to turn section 7 into the full event spec
and link it back into section 7, and
`/astra-mobile-sprint-planning` to schedule it. If the PRD needs a business case behind it, that's
`/astra-mobile-lean-business-case`, not more sections here.

## Tips

- **Thin is fine; vague is not.** "N/A" is a complete answer. "Should improve the experience" is
  not, anywhere in the document.
- **The PRD is written for two readers** — the developer, and the coding agent that may draft
  tickets, tests or code from it. Structure that helps one usually helps the other: fixed section
  names, REQ-IDs, a metadata block that parses, literal language over clever phrasing.
- **Bundle sub-features into one PRD** when they share a surface and a success metric; group
  Scope and Experience by sub-feature rather than flattening the list. Split them when they don't.
- **Anything cut, deferred or overridden gets written down** in Non-goals, Later, or the Decision
  log. A decision that only exists in chat did not happen.
- **Empowering, not exhaustive.** Give context and rationale; don't try to enumerate every use
  case and edge case. More contextual information, less implementation information — the team
  building this knows how to build; what they lack is why.
- **Same bar for everyone.** No junior mode. Coaching on PRD quality is a human job — the review
  conversation — not something this skill does differently by seniority.
