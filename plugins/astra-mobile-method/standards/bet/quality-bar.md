# Bet Quality Bar — Review Rubric (v1)

Companion to **Bets and Roadmapping v2** (Confluence, space PM, folder *Bets, requirements, roadmapping*). This is the checklist the **distinct review pass** runs against before a bet candidate counts as vetted — ready to sit in **Next** in the rolling pipeline and be considered for the pre-work shortlist. It's kept as its own doc, like the PRD Quality Bar, so the bar can be tightened, loosened, or rebalanced without touching the bets doc or rebuilding the skill.

## How it's used

1. The PM drafts (or revises) a bet in the format from Bets and Roadmapping v2 — Header, Narrative, Owner.
2. A **separate review pass** — not a continuation of the drafting reasoning — reads the finished bet fresh: first against the checks below, then against the *Critical review* further down.
3. Each check and each Critical review gap comes back **Pass**, **Blocking gap**, or **Advisory gap**, pointing at the line in the bet that earned the verdict.
4. Blocking gaps must be fixed, or overridden by the PM with a one-line justification written into the bet, visible at pre-work and the Quarterly Bet Workshop.
5. Advisory gaps and coaching notes are surfaced but don't block.
6. A bet with no unresolved blocking gaps is vetted and belongs in **Next**. One that isn't vetted, or can't be scored yet, belongs in **Future** — which the bets doc defines as "not yet fully scoped or scored".

The review gate mirrors the PRD Quality Bar; Bets and Roadmapping v2 itself defines none for bets.

## Severity guidance

- **Blocking** = Leadership and PMs could not honestly compare this bet against other candidates at pre-work or the workshop, or the Weekly Business Review and End-of-Quarter Bet Review would have nothing concrete to measure it against.
- **Advisory** = would improve comparability, traceability, or the quality of the decision, but doesn't stop the bet being compared, selected, tracked, or reviewed.

Move a check between tiers, or add/remove checks, directly in this doc — the review pass always reads the current version.

## Blocking checks

1. **It is a bet, not experimentation or maintenance.** A major product development effort — a new feature, a new growth mechanism, or a new app. Not a continuous onboarding or paywall improvement of the kind the experimentation backlog runs, and not a hot fix or customer-feedback work. The line is the kind of effort, not the screen it touches: a major onboarding rebuild can be a bet, while a paywall price test is experimentation.
2. **Header is SMART and outcome-oriented.** It names a metric that moves (an outcome, not an output), a specific amount, and a deadline. "We launch a new leaderboard" fails; "By end of Q4, we increase the number of weekly active learners of the myDMV app by 5% by implementing a new leaderboard" passes.
3. **The starting point is stated.** Preferred: the header carries both the change and the starting point — "by x%, from y% to z%". If the header doesn't give the starting point, the first paragraph of the narrative states where we're starting from, as background. A bet that gives neither fails. If the metric isn't measured today, "not measured today" is the starting point to state.
4. **Expected Impact is an estimate based on a model.** E.g. "Estimated $50K in additional quarterly revenue (based on model)". A figure with no stated basis fails.
5. **Confidence states how confident we are, and why.** A confidence level with no reason fails.
6. **Effort is estimated for PM, Designer, and Developer.** A single developer-only estimate fails.
7. **ICE Score is calculated as Impact × Confidence / Effort, each factor rated on a scale from 1 (lowest) to 10 (highest), and the arithmetic is correct.**
8. **One clearly accountable owner.** A team, or "the PMs", fails.

## Advisory checks

1. **Narrative is 1–2 paragraphs.**
2. **The app is one where bets are concentrated** — the bulk of revenue, the strongest signals (e.g. product-market fit or payback period), or the potential to move the revenue needle — or the bet says why this app.
3. **The Expected Impact model is shown.** The inputs and arithmetic behind the estimate are in the bet, each input linked to its data source or marked as an assumption — so another candidate's estimate can be compared against it.
4. **ICE ratings are consistent across the app's candidates.** The Effort rating tracks the Effort estimate consistently — two bets with the same effort estimate shouldn't carry different Effort ratings.
5. **Confidence names its evidence.** The reason says what it rests on — a prior result, a comparable product, measured data about the problem, user requests, or judgment alone — and the confidence level fits it.
6. **Short-term win or long-term growth is clear.** The bets process balances both; the bet makes plain which it is.
7. **Dependencies are named.** Another team, another bet, or a platform change the bet relies on.

## Critical review

The checks above confirm a bet is *complete and comparable*. This pass asks the harder question: is it a *good* bet? It mirrors the PRD Quality Bar's Scope Review.

**Actionable feedback.** Findings name exactly what's weak or worth reconsidering, and what to do about it — not a generic "strengthen this".

**Four lenses:**
- *What has to be true* — what the expected impact depends on, in order, with the least proven marked.
- *The cheaper test* — is there a smaller thing (an experiment, a single cohort, a manual version) that would raise confidence before committing a quarter's capacity? If so, the bet may be right and still premature.
- *What it displaces* — with 1–3 bets per quarter per app, which candidate isn't picked if this one is.
- *Past learnings* — what End-of-Quarter Bet Review learnings on comparable bets suggest. The review is new in v2; where none exist yet, say so rather than implying a track record.

**Personalized to the app.** Findings reference this app's metrics, history, and prior bets — not generic commentary that could be attached to any bet unchanged.

**Coaching, where useful.** Patterns worth learning from are noted separately for the PM, never with a severity.

**The document does not contradict itself.** A claim of "never", "first time", "highest ever" or "no app has" is checked against every number on the page, and against the scope it is claimed at. A bet that called 75% "a level the app has never reached" also reported one iOS version running at 79.3% a few lines above; the CPO read both and asked *"so it has reached this level before? ;)"* (2026-09-22). Either qualify the scope — app-wide, across both platforms, sustained for a week — or drop the claim. **Blocking**, because leadership reads the header and the number next to it in the same minute.

**Severity.** Critical review gaps use the same Blocking / Advisory tiers and criteria as the checks above. Coaching notes are never Blocking.

## Revision log

- **v1.1 — 2026-09-29.** Added the self-contradiction check to Critical review, after the CPO caught a bet claiming a level "the app has never reached" while citing one version above it. Written here, not by the CPO — flag it to him at the next review.
- **v1 — 2026-09-15.** Initial rubric, approved by the CPO. Structure mirrors the PRD Quality Bar. Blocking check 3 records the CPO's decision on the header starting point; blocking check 7 uses the ICE scale from Bets and Roadmapping v2.
