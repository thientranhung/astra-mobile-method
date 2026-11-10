# PRD Quality Bar — Review Rubric (v1)

Companion to **PRD Guideline & Template** (Confluence, space PM, folder *Bets, requirements, roadmapping*). This is the checklist the **distinct readiness-check review pass** runs against before a PRD moves from Drafting to Ready for dev. It's kept as its own doc so the bar can be tightened, loosened, or rebalanced without touching the template or rebuilding the skill.

## How it's used

1. The PM drafts (or revises) the PRD using the template.
2. A **separate review pass** — not a continuation of the drafting reasoning — reads the finished draft fresh: first against the structural checklist below, then against the *Scope Review* analysis further down, since Scope is the core of the PRD and deserves its own deeper pass.
3. Each structural check and each Scope Review gap comes back **Pass**, **Blocking gap**, or **Advisory gap**. Coaching notes from Scope Review are their own category — see below — and never carry a severity.
4. Blocking gaps must be fixed, or overridden by the PM with a one-line justification recorded in the PRD's FAQ / Decision log — visible for CPO review.
5. Advisory gaps and coaching notes are surfaced but don't block Ready for dev.
6. The skill and the PM keep iterating until there are no unresolved blocking gaps. Only then does the PRD move to Ready for dev and become visible to the CPO — the gate stands in for a first read, not an extra step before one.

## Severity guidance

- **Blocking** = a developer (or an AI coding agent) would be materially unable to build the right thing, or the CPO would be evaluating a PRD that doesn't actually say what's being built or why.
- **Advisory** = would improve traceability, polish, or downstream tooling, but doesn't block someone from building the right thing.

Move a check between tiers, or add/remove checks, directly in this doc — the review pass always reads the current version.

## Blocking checks

1. **Problem statement is substantiated, not assumed.** The problem is stated explicitly — not implied by jumping straight to the solution — and grounded in something concrete: data, a quote, a metric, a support trend. An unsupported one-line assertion fails this.
2. **Success metric is measurable and owned.** At least one primary metric with a specific target or threshold, a named owner, and where and how often it's measured (e.g. "Priya Nair — Amplitude — reviewed weekly"). "Improve," "increase," or "better" with no number fails this — so does a metric with a number but no owner or measurement cadence, since it won't actually get watched after launch.
3. **Scope and Non-goals are both actually bounded.** Scope reads as a decided set of requirements, not a wishlist — a developer could read it and know when they're done. Non-goals states real exclusions, not left implicit.
4. **Every success metric has corresponding instrumentation.** If Context names a metric, Instrumentation names the event(s) that make it measurable. A metric with no way to observe it fails this.
5. **Consistent depth across sections.** No section is dramatically under- or over-written relative to the others — three paragraphs of Customer insights next to a single unexplained bullet in Scope fails this, even if each section individually looks fine in isolation.
6. **Content reflects real thinking, not template-filling.** The problem statement, requirements, and non-goals read as reasoned decisions specific to this feature — not generic language that could be pasted into any PRD unchanged.
7. **Technical Scope / Non-Functional Requirements reflects real thinking, not skipped.** Performance, scale, data, security/privacy, dependency, and compatibility constraints relevant to this feature are named — or the section explicitly concludes "N/A" after actually considering them, not left blank or copy-pasted. A PRD that only describes functionality and UI with no technical-constraint thinking fails this.
8. **All sections are filled in.** Every section of the template is present and answered. "N/A" or "TBD" is acceptable only when it states a decision — who decided it, or when it will be known — not when the section simply wasn't considered. Maintenance-originating PRDs are expected to carry more "N/A" answers and less depth in Scope than bet-originating ones; that's fine, as long as each "N/A" is a decision rather than a gap. It is still the same template. The metadata block, design linkage, and the FAQ / Decision log are not covered by this check — gaps there stay advisory under A2–A4.

## Advisory checks

1. **Requirement IDs used consistently.** REQ-# numbering present, and referenced correctly in Jira tickets where those already exist.
2. **Metadata block complete.** Status, owner, target release, and (if applicable) originating bet are all filled in.
3. **Design linkage present or explicitly TBD.** The Experience section has a Figma link — whole-feature or, for a large file, per requirement/sub-feature — or is explicitly marked TBD with an owner and expected date, not silently blank.
4. **FAQ / Decision log captures real decisions.** At least the non-obvious calls made while writing the PRD are recorded, not left as a placeholder.
5. **User benefit is a single short paragraph at the top of Scope.** Not folded into Context, not repeated per requirement — exactly one location, so it's easy to scan for. The pain relieved or gain created should be identifiable, not just the mechanic.
6. **Instrumentation and metrics are checked against the existing Amplitude taxonomy.** New events, properties, or metrics aren't near-duplicates of ones that already exist — the PRD should show the taxonomy was checked, not just that events are named. If the internal naming-convention doc wasn't available when the PRD was drafted, that should be noted in the FAQ / Decision log rather than silently skipped.

## Scope Review (strategic)

Structural checks confirm Scope is *present and bounded*. This pass asks the harder question: is it *right*? Scope is the core of the PRD — everything else supports it — so it gets its own deeper review, not just a presence check.

**CPO-level, actionable feedback.** Findings name exactly what's missing, wrong, or worth reconsidering, and what to do about it — not a generic "clarify this." Written the way an experienced product leader would flag it in a real review, not a linter.

**Gap analysis across three lenses:**
- *Competitive* — does Scope address, or knowingly choose not to address, what comparable products already do here? Is there a gap a competitor has already closed that this PRD doesn't acknowledge?
- *Technical* — are there constraints, dependencies, or risks Scope doesn't account for that could block or complicate implementation?
- *UX* — does Scope create an inconsistency, a missing state, or friction that Non-goals or Experience doesn't already cover?

**Coaching, where it's useful.** If Scope shows a pattern worth learning from — consistently under-specifying failure states, scoping too large for a v1, and so on — note it separately as a coaching aside for the PM. Coaching notes never block Ready for dev and never need a PM response; they're for the PM's growth, not a gate on this particular PRD, and stay visibly separate from the gap findings below them.

**Personalized to the product and domain.** Findings reference what's actually known about this product, its users, and its history — prior bets, sibling PRDs, the app's own metrics and context — not generic PM-textbook commentary that could apply to any team's PRD unchanged. A finding that reads the same regardless of which product it's attached to has failed this check on itself.

**Severity.** Competitive, technical, and UX gap findings use the same Blocking / Advisory tiers and criteria as the structural checklist — a gap serious enough that a developer would build the wrong thing, or the CPO would be evaluating a scope that doesn't actually hold up, is Blocking; everything else is Advisory. Coaching notes are never Blocking.

## Revision log

- **v1 — 2026-08-31.** Initial rubric. The six blocking checks are derived directly from the recurring gap patterns the CPO named as reasons PRDs miss the bar today: vague or unmeasurable success metrics, scope/non-goals that aren't actually bounded, weak or assumed problem statements, and inconsistent depth or formatting — plus a sixth check for content that's structurally present but not "fully thought through," since that gap is qualitative and won't be caught by checking whether sections merely exist.
- **v1 — 2026-08-31 (revised).** Check #2 extended to also require a named owner and measurement cadence (tool + frequency) alongside the numeric target — a metric nobody's assigned to watch, on no set cadence, doesn't actually get tracked after launch.
- **v1 — 2026-08-31 (revised again).** Added advisory check #5 for user-benefit statements, matching the template's new requirement to note the pain relieved / gain created alongside each requirement or requirement group.
- **v1 — 2026-08-31 (revised again).** Check #5 loosened to match the template change: benefit lives in Context or one Scope paragraph, not per requirement. Added the Scope Review section — CPO-level, actionable, competitive/technical/UX gap analysis plus non-blocking coaching, personalized to the product and domain — since structural completeness alone doesn't tell you whether Scope is the *right* scope.
- **v1 — 2026-08-31 (revised again).** Check #5 tightened further: benefit is fixed to exactly one location, a Scope paragraph — the Context option was dropped so there's a single place to scan for it, not a choice PMs have to make each time.
- **v1 — 2026-09-02 (revised).** Added advisory check #6: Instrumentation and Success metrics must be checked against the existing Amplitude taxonomy before introducing new events, properties, or metrics, matching the template's new *Amplitude data taxonomy* guardrail — avoids near-duplicates that fragment downstream analysis.
- **v1 — 2026-09-10 (revised).** Added blocking check #7 for the template's new Technical Scope / Non-Functional Requirements section — a recent PRD reached review having only described functionality and UI, missing underlying technical constraints; this closes that gap at the readiness gate rather than relying on it being caught later.
- **v1 — 2026-09-15 (revised).** Companion reference updated to *PRD Guideline & Template* — same doc, renamed. Added blocking check #8: all sections filled in, with "N/A" or "TBD" accepted only as a stated decision — named by the CPO as the top priority for PRD review. Recorded the CPO's clarification that maintenance-originating PRDs use the same template but are expected to carry more "N/A" answers and less depth in Scope.
- **v1 — 2026-09-15 (revised again).** Clarified that blocking check #8 does not cover the metadata block, design linkage, or the FAQ / Decision log — those stay advisory under A2–A4, per CPO decision.
