---
name: astra-mobile-feature-health-check
description: Evaluate feature health using the TARS framework (Target, Adoption, Retention, Satisfaction), calculate S/T scores, and classify features into the Feature Matrix (Core/Liability/Project/Over-performing). Use when auditing existing features, deciding what to improve/kill/invest, or reviewing feature performance after launch.
argument-hint: "<feature name or 'all features'>"
---

# Feature Health Check

> Based on team knowledge: Feature Strategy. Uses `search_knowledge` for framework details.
>
> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Evaluate features using the TARS framework and Feature Matrix.


> **Every number in this skill's output carries a link to the query that produced it, or a label saying it was assumed.** See [EVIDENCE.md](../../EVIDENCE.md).

## Usage

```
/astra-mobile-feature-health-check $ARGUMENTS
```

## Framework: TARS

TARS is a **nested funnel** — each stage is measured against the stage above it, not against all users.

| Dimension | Question | Formula |
|-----------|----------|---------|
| **T**arget | How many active users belong to this feature's intended audience? | `Active Target Users / Active Users` — the base denominator. Get this wrong and A, R and S are all measured on the wrong users. Ground it in a cohort (Step 1a). |
| **A**doption | How many target users start using it? | `Active Adopted Users / Active Target Users` |
| **R**etention | Among adopters, how many keep using it? | `Active Retained Users / Active Adopted Users` |
| **S**atisfaction | Among retained users, how many are genuinely satisfied? | `Satisfied Retained Users / Active Retained Users` |

Satisfaction is a separate question from usage: a feature can show heavy usage because it is mandatory or unavoidable, not because users like it.


**When not to use:** to judge the whole product rather than one feature, use `/astra-mobile-first-product-analysis`. To decide whether to build something that doesn't exist, use `/astra-mobile-idea-evaluation`. To decide whether fixing this feature is worth the engineering, use `/astra-mobile-lean-business-case`. This skill judges a feature that already ships.

## Workflow

### Step 0: Data Source (`~~product analytics` connector)

Call `get_project_context` first. It supplies `analytics.amplitude.project_id` (which project to query) and the app's discovered `flows[]`, which is the default set of features to evaluate in Step 1. Don't ask the PM for anything the manifest already holds.

**If the manifest has no analytics section** — `get_project_context` renders `_(no analytics configured)_` — don't just ask and move on. Asking works for this session and leaves the next one identical.

1. Ask for only the id this skill needs (the Amplitude project id), not the whole set
2. Offer to persist it with `save_project_context` so it is asked once, not every session
3. If the PM declines or is unsure, proceed with the value they give for this run, and tell them `/astra-mobile-project-init <slug> fill` fixes it permanently without re-running Figma discovery

Team uses **Amplitude** (add via Settings → Connectors: `https://mcp.amplitude.com/mcp`). Pull Adoption (A) and Retention (R) for each feature directly.

Tools for this skill:
- `search_amp_entities(queries=["<feature name>"])` → find feature-adoption charts / events
- `query_amplitude_data(...)` → feature adoption %, repeat usage %, per-segment breakdowns
- `get_amp_taxonomy(action="events")` → verify which events map to each feature before calculating adoption
- `use_amplitude_cohorts(...)` → size the target population for **T**, and use the same cohort as the denominator for **A** (see Step 1a)
- `use_amplitude_ai_feedback(facet="insights")` / `(facet="trends")` → satisfaction (S) from **Amplitude Feedback** — themed insights over collected feedback, filterable by type (`request`, `complaint`, `lovedFeature`, `bug`, `painPoint`). Best source for S when the org has Feedback connected; `facet="sources"` returns nothing when it isn't
- `use_amp_guides_surveys(action="list")` / `(action="get")` → alternative S source when the team runs in-app CSAT/NPS through **Guides & Surveys** instead. Different product from Feedback — don't treat them as interchangeable

Fallback: BigQuery for custom queries; `/astra-mobile-app-review-analysis` output for satisfaction if no in-app survey.

### Step 1: List Features

**Start from the manifest, not a blank page.** `get_project_context` (Step 0) returns `flows[]` — the app's flows already discovered from Figma, each with `page`, `category`, and `is_key_event`. Present that as the default evaluation set:

```
Features in the manifest for <app>:
1. Onboarding      (Onboarding)    * Key Event flow
2. Paywall         (Paywall)
3. Document scan   (CORE)
...
Evaluate all, or pick a subset (e.g. "1,3,5")?
```

Only ask the PM to name features by hand when the manifest is missing or `flows[]` is empty — then point them at `/astra-mobile-project-init <slug> refresh`.

Then run Step 1a and Step 1b in that order for each selected feature — every TARS figure is measured *within* the target cohort, so the cohort has to exist before any number is read.

**Strategic Importance** — collect this here too; Step 3 needs it for the matrix. It is a PM/leadership judgment, not an analytics number: how central is this feature to the product's *current* strategy? Rate each High or Low and record the reasoning.

### Step 1a: Ground T in a cohort, don't estimate it

T is the base denominator: get it wrong and A, R and S are all measured on the wrong users. It is the one TARS input analytics cannot hand you directly — Amplitude knows who *did* use the feature, not who *should*. But only the first half of T is a judgment call.

**The judgment is choosing the segment. The counting is analytics.**

1. Ask the PM to state the target audience as a **rule, not an adjective**. "Power users" is unusable; "users who completed onboarding and opened the app ≥3 times in the last 14 days" is a cohort.
   Useful dimensions to push on: platform, plan/subscription state, acquisition source, country, lifecycle stage, and whether they've performed a prerequisite action.
2. Express that rule as an Amplitude cohort — `use_amplitude_cohorts(...)` to find one that already exists, or define the equivalent filter set.
3. **T = cohort size / active users** in the same window.

**Which half of this is load-bearing:** defining the cohort (item 2 above). It is what Step 1b measures A, R and S inside, so getting it right determines all three. Counting T (item 3) is for the report — it lets a reader judge whether a 40% adoption rate covers a broad audience or a sliver, and it is what makes two features comparable at all. Don't skip it on the grounds that T cancels out of the S/T arithmetic; skipping it costs you the ability to interpret the score you just computed.

Record the cohort rule next to the feature in the report. Two features are only comparable on S/T if their target populations were scoped with equal rigour, and a written rule is what makes that checkable later.

**When it can't be expressed as a cohort** — the segment depends on something untracked (intent, job role, offline context). Then T stays an estimate: say so explicitly, mark it with `~` in the report, and treat that feature's S/T as directional only. Don't kill a feature on an estimated denominator.

### Step 1b: Read A, R and S inside that cohort

With the cohort from Step 1a applied as the segment on every query:

- **A** — adopters as % of **target users** (not all users). `query_amplitude_data` segmented by the cohort
- **R** — retained as % of **adopters**
- **S** — satisfied as % of **retained users** — from Amplitude Feedback or an in-app survey; else estimate from reviews / support tickets

All three are **stage-relative** — each measured against the stage above it, never against all active users. Step 2 chains them; don't pre-convert here.

If exact numbers aren't available, help estimate — but mark which figures are estimates, since they propagate into the S/T score.

### Step 2: Calculate S/T Score

The **Satisfaction-to-Target score** compresses the whole TARS funnel into one comparable number: *of the audience this feature was built for, how many end up satisfied?*

```
S/T score = % satisfied users / % target users
```

Both are percentages **of all active users**, so chain the funnel down first. Worked example from the playbook:

- target audience = 80% of users
- 50% of target users adopt → 40% of all users
- 70% of adopters are retained → 28% of all users
- 90% of retained are satisfied → ~25% of all users

**S/T = 25% / 80% = 31%** — the feature satisfies only 31% of the users it was built for.

> Satisfied users are a subset of target users, so **S/T can never exceed 100%**. A result above 100% means the funnel was chained wrong — usually a stage-relative rate from Step 1 was used directly as an absolute figure.

**Compute it as `S/T = A x R x S`** — chaining the stage-relative rates from Step 1b (50% x 70% x 90% = 31.5% in the example above). T cancels out of the arithmetic, so the two routes agree; use the multiplication and treat the chained-absolutes walkthrough above as the explanation of *why*, not a second method to run. T still matters enormously — it defines *which users* A, R and S are measured within, so a wrong target population makes all three wrong — but it does not appear in the final ratio. Two features are only comparable on S/T if their target populations were scoped with the same rigour.

Rough reading: >60% strong, 30-60% mixed, <30% weak. **These bands are this skill's own — the
Feature Strategy deck gives the S/T formula and the worked example but no interpretation
thresholds.** Which is why the sentence that follows matters more than the numbers: the real
value of S/T is comparability — rank features against each other rather than against an
absolute bar, and expect the bands to sit differently on a defensive feature than an
offensive one (Step 2b).

### Step 2b: Problem severity, frequency and defensive value

TARS measures how a feature performs. It does not say what to expect of it, and the Feature
Strategy deck supplies that separately — without it, a low S/T reads as failure when it may be
the correct outcome for the feature.

- **User problem severity** (§6.5) — low / medium / high. *"If a problem is severe and frequent,
  adoption should usually be high if the feature is surfaced well."* So a severe, frequent problem
  with low adoption is a surfacing failure; a low-severity problem with low adoption may be fine.
- **Problem frequency** — daily, weekly, monthly. Sets the window A and R should be read over.
- **Business impact** (§6.6) — **offensive** features directly help acquisition, retention or
  monetization; **defensive** ones meet market expectations or avoid losing to competitors. *"Not
  every valuable feature needs to be a growth engine. Some are essential because the market
  expects them."*

Record all three per feature before Step 3. A defensive feature judged on offensive numbers gets
killed for doing its job.

### Step 3: Build Feature Matrix

Plot each feature on two axes:

- **vertical = S/T score** (Step 2 — measured)
- **horizontal = Strategic Importance** (Step 1 — judgment)

```
                      High S/T score
                            |
   OVER-PERFORMING          |          CORE
   (low importance,         |          (high importance,
    high S/T)               |           high S/T)
   -> expand / monetize     |          -> protect & scale
                            |
  ──────────────────────────┼──────────────────────────
   Low strategic            |          High strategic
   importance               |          importance
                            |
   PROJECT                  |          LIABILITY
   (low importance,         |          (high importance,
    low S/T)                |           low S/T)
   -> invest, sunset,       |          -> fix urgently
      or replace            |
                            |
                       Low S/T score
```

The two axes answer different questions: S/T says how well the feature works, Strategic Importance says how much it matters. A feature can work beautifully and still be strategically peripheral — that is the Over-performing quadrant, not a problem to fix.

### Step 4: Recommendations

**Core** (high importance + high S/T): The strongest features in the product — they matter strategically and they work. Maximize their value, expand reach, deepen retention, monetize where appropriate. Monitor for regression.

**Liability** (high importance + low S/T): The riskiest features in the portfolio — they matter a lot and they are underperforming. Left alone they damage the core proposition, create churn, and slow growth. **Highest priority.** Prioritize improvement, run fast iterations, gather feedback, reduce friction; revisit UX, onboarding, architecture, and positioning.

**Project** (low importance + low S/T): Lowest priority — but the right response is a clear decision, not indefinite neglect. Invest intentionally, sunset, or replace. Don't let them survive as historical leftovers with no strategic purpose.

**Over-performing** (low importance + high S/T): Users love these even though they aren't central to today's strategy. Examine value capture, consider expanding the audience, and reassess whether the feature's strategic importance should be raised — or whether the product strategy itself needs revisiting.

Use the TARS funnel to localize *where* a low S/T is produced, because the fix differs by stage:
- low **A** → discovery, value proposition, or entry friction
- low **R** → the feature isn't good enough to stay in the workflow
- low **S** → usage may be compulsory rather than valued; look at quality, not reach

### Step 5: Output

Generate a Feature Health Report:

```markdown
# Feature Health Report

## Feature Matrix

| Feature | T (% all users) | A (% of T) | R (% of A) | S (% of R) | S/T | Strategic importance | Quadrant | Action |
|---------|-----------------|------------|------------|------------|-----|----------------------|----------|--------|
| [name]  | [T%] | [A%] | [R%] | [S%] | [S/T%] | [High/Low] | [quad] | [rec] |

Column headers name each denominator on purpose — A, R and S are stage-relative, only T is a share of all users.

**Target definitions** — list the cohort rule behind each T, so the scores stay auditable:

| Feature | Target rule | T | Measured or estimated |
|---------|-------------|---|-----------------------|
| [name]  | [e.g. completed onboarding + opened ≥3x in 14d] | [T%] | [cohort / ~estimate] |

> Mark estimated figures with `~` so readers can tell measured from judged.

## Priority Actions
1. [Highest priority action]
2. [Second priority]
3. [Third priority]

## Detailed Analysis
[Per-feature breakdown with reasoning]
```

### Step 6: Follow Up

- Offer to create `~~project tracker` tickets for priority actions
- Offer to search knowledge base for deeper TARS guidance: `search_knowledge("TARS framework")`
- Suggest scheduling this as a quarterly review

- Verdict is fix or invest → `/astra-mobile-write-prd`, then `/astra-mobile-sprint-planning`
## Tips

- Target scoping is a product decision, but the number shouldn't be: turn the audience into a cohort rule and count it (Step 1a). Not every feature is for 100% of users
- An estimated T makes S/T directional only — fine for ranking, not for a kill decision
- Low adoption isn't always bad — niche features can be high-value for specific segments
- Run this quarterly or after major launches
- Combine with `/astra-mobile-metrics-review` for data and `/astra-mobile-app-review-analysis` for satisfaction signals
