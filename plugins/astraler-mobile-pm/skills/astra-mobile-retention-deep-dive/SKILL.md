---
name: astra-mobile-retention-deep-dive
description: Define the right retention metric using the XAY framework (Frequency + Core Action + Who), build Use Case Maps, analyze Power User Curves, and interpret cohort patterns. Use when setting up retention tracking, investigating retention drops, or defining what "retained" means for your product.
argument-hint: "<product name or retention question>"
---

# Retention Deep Dive

> Based on team knowledge: Product Retention. Uses `search_knowledge` for framework details.
>
> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Define, measure, and analyze retention the right way.


> **Every number in this skill's output carries a link to the query that produced it, or a label saying it was assumed.** See [EVIDENCE.md](../../EVIDENCE.md).

## Usage

```
/astra-mobile-retention-deep-dive $ARGUMENTS
```


**When not to use:** for getting new users to first value, use `/astra-mobile-activation-audit` — it owns the moments before the habit. For one feature's health, use `/astra-mobile-feature-health-check`. To decompose retention into a tree with numbers on every node, use `/astra-mobile-build-metric-tree`.

## Workflow

### Step 0: Data Source (`~~product analytics` connector)

Call `get_project_context` first — it supplies `analytics.amplitude.project_id` (which project to query) and `analytics.bigquery.dataset` for the custom-frequency fallback. Don't ask the PM for anything the manifest already holds.

**If the manifest has no analytics section** — `get_project_context` renders `_(no analytics configured)_` — don't just ask and move on. Asking works for this session and leaves the next one identical.

1. Ask for only the id this skill needs (the Amplitude project id), not the whole set
2. Offer to persist it with `save_project_context` so it is asked once, not every session
3. If the PM declines or is unsure, proceed with the value they give for this run, and tell them `/astra-mobile-project-init <slug> fill` fixes it permanently without re-running Figma discovery

Team uses **Amplitude** (add via Settings → Connectors: `https://mcp.amplitude.com/mcp`). Pull retention data directly — no manual paste.

Tools for this skill:
- `search_amp_entities(queries=["retention"])` → find existing retention charts / cohort tables for this app
- `query_amplitude_data(...)` → retention curves, cohort heat maps (supports the 5 cohort views below)
- `use_amplitude_cohorts(...)` → segment cohorts (e.g., activated vs non-activated, by acquisition source)
- `get_from_url(...)` → if PM pastes an Amplitude retention-chart URL, expand directly

Fallback: BigQuery (via `project_context.analytics.bigquery.dataset`) for custom frequency queries not in Amplitude, or PM manual paste.

### Step 1: Build Use Case Map

Before measuring retention, understand WHY users come back. For each use case:

| Component | Question | Example |
|-----------|----------|---------|
| **Problem** | What problem does the user solve? | "I'm bored and want a quick word puzzle" |
| **Persona** | Who is this user? | "Casual gamer, 25-45, plays during commute" |
| **Alternative** | What would they do instead? | "Play Candy Crush, scroll social media" |
| **Why** | Why choose your app? | "Quick games, no long commitment" |
| **Frequency** | How often does this problem occur? | "Daily, during commute (2x/day)" |

Ask the PM to define 2-3 main use cases. The Frequency row is the PM's *hypothesis* about how often the problem occurs — Step 2 measures whether the data agrees.

### Step 2: Define XAY Retention Metric

Per the playbook, every retention metric answers **how often, what action, for which user type**:

```
X = Frequency   — how often, measured from the usage-interval curve (below)
A = Core Action — the action that reflects value actually delivered
Y = Who         — which user type the metric counts

Reads as: "[X] active [Y] who [A]"
```

Worked examples from the deck:

| Metric | X (frequency) | A (core action) | Y (who) |
|--------|---------------|-----------------|---------|
| Instagram **DAU** | daily | viewing the feed | user |
| Pinterest **WAR** (Weekly Active Repinner) | weekly | pinning / repinning | repinner |

Give the metric a short internal name like DAU or WAR — a named metric travels through the org far better than a sentence.

**Finding the right Core Action:**
- List candidate actions (open app, complete game, create content, make purchase)
- **Drop any candidate that isn't repeatable, before plotting anything.** Measure the
  candidate's own week-over-week repeat rate inside a single cohort: users who did it in
  week 0 and did it again in week 1. Under a few percent and it is an **activation gate,
  not a habit** — setting it as A guarantees a metric that collapses every week by
  construction, and no amount of product work will move it. *Seen on a real app: of 6,228
  users who connected a printer, 23 connected again the next week — 0.37%. It was the
  PM's own nomination for the core action, and it was the right thing to build the
  activation gate on and the wrong thing to build a retention metric on.*
- For each survivor: plot retention curve of users who do it vs users who don't
- The action with the BIGGEST gap between the two curves = best core action
- **Plot those curves on the app's entry event, never on `_active`.** On a subscription
  app `_active` counts users made active by store-notification events who never opened
  anything, and the padding is not evenly spread across candidate actions — it clusters
  on whichever action correlates with paying. So the comparison that picks A is measuring
  subscriber mix, not value delivered. *Same app, same cohort: 53.4% week-1 retention on
  `_active` against 14.3% on app opens — 39 points of server-side events. Run on `_active`
  the winner was Scan; run on app opens it was Print, with 58% of the cohort behind it.
  The naive chart picks the wrong core action and everything downstream inherits it.*
  See [EVIDENCE.md](../../EVIDENCE.md).

**Finding the right Frequency — measure it, don't infer it from the use case:**

The Use Case Map gives you a hypothesis ("feels weekly"). Confirm it against the data before it becomes X, because X propagates into every retention number that follows.

1. Open a retention chart, **measured as Usage Interval**
2. Set the Core Action you just picked as the Repeat Event
3. Look at the last 15 days, or 8 weeks for a lower-frequency product *(the First Product Analysis playbook's own wording: "the last 15 days or 8 weeks depending on your product intuition of whether the app should have a daily or weekly frequency")*
4. Find where the curve **begins to flatten** — that point is the natural usage frequency

Reading it: if daily retention collapses right after Day 0, the product is very likely not daily — step up to weekly, and some products only show a realistic pattern monthly. Then:

- Don't force daily if the measurement says weekly. A weekly product judged on DAU will always look broken.
- If the measured frequency contradicts the PM's use-case hypothesis, that gap is itself a finding — either the use case is wrong or the product isn't serving it as intended. Surface it rather than silently picking one.
- Cross-check against the Power User Curve in Step 3; the two should agree.

> `/astra-mobile-first-product-analysis` Step 1 runs this same measurement. If it was done recently for this app, reuse that result instead of re-querying.

### Step 3: Power User Curve

Analyze the frequency histogram:

```
Y axis: % of active users
X axis: Number of days active in a month (1-30)

Healthy patterns:
  "Smile" shape → many power users (daily apps)
  Right-leaning → most users are power users

Unhealthy patterns:
  Left-leaning → most users use 1-2 days only
  Flat → no clear habit forming
```

Query the frequency distribution (`query_amplitude_data`) rather than asking the PM to recall it.

**Make the shape a calculation, not an impression.** The playbook describes these curves qualitatively, so the skill supplies the arithmetic rather than inventing a benchmark it cannot source:

- **Habit Zone** = users active on ≥ the X days/month implied by the frequency from Step 1. State the count and the share.
- **Forgettable Zone** = users active on ≤ half that. State the count and the share.
- **Smile** = the top bucket is higher than the bucket below it. That is what "smile" means numerically; report it as present or absent, not as an adjective.
- **Left-leaning** = the mode sits in the bottom third of the range.

**Judge every share against this app, not against a number from elsewhere.** Two legitimate comparators, in order: the same distribution 90 days ago, and `metrics_targets` from the manifest. If neither exists, report the shares and say plainly that there is no baseline yet — a first measurement is a baseline, and calling it "unhealthy" without one is an opinion wearing a percentage.

> **Divergence from the source, recorded for re-checking rather than to suppress it.** Searched the Product Retention playbook for team thresholds on 2026-08-21 and found curve shapes and a Pinterest example, no numbers. Rather than invent numbers it does not contain, this skill makes the classification computable and anchors it to the app's own history. Re-check the whole playbook, not the curve-shape section — a threshold stated elsewhere would supersede this.

### Step 4: Cohort Analysis

Guide the PM through cohort interpretation:

**4 patterns to look for in cohort heat maps:**
1. **Vertical stripes** — Every cohort dips at the **same point in its own lifecycle** (D7 always drops = an onboarding cliff, a trial ending, a paywall at month 2). The column is one period-since-acquisition, so this is a product-lifecycle cause and it will keep happening until the product changes.
2. **Horizontal stripes** — One specific cohort behaves differently (bad onboarding version, different acquisition source)
3. **Diagonal stripes** — Every cohort dips **on the same calendar date** (an outage, a bad push, a holiday). Cohort date + periods elapsed lands on one day, which draws a diagonal.

> **These two are the easiest thing on the page to get backwards, and getting them backwards sends the investigation to the wrong place entirely** — hunting a server outage when the cause is a paywall, or auditing a release when the cause is the calendar. Read it off the axes rather than from memory: columns are periods since acquisition, so a **column** (vertical) is a lifecycle cause; a fixed calendar day cuts **across** columns as a diagonal.
4. **Outlier blocks** — A localized event affecting only a few cohorts, not a trend across them.
   *The deck's example: a successful experiment improved retention for two cohorts out of eleven.*
   A block is bounded on all sides; a run of newer cohorts improving is not this pattern.

**5 cohort views:**
1. Percentage — *What percentage of the starting cohort is still active in period X?* (remaining / initial)
2. Absolute — *How many users are still active?*
3. Absolute relative — *How many users went dormant in that period?* (the drop, in users)
4. Percentage relative — *What percentage of the cohort went dormant in that period?* (the drop, as a share)
5. Average relative — *How is one cohort performing relative to the overall average?* (not a smoothing)

### Step 5: Output

```markdown
# Retention Deep Dive Report

## Use Case Map
| Component | Use Case 1 | Use Case 2 |
|-----------|-----------|-----------|

## Retention Metric (XAY)
Definition: "[X = frequency] active [Y = who] who [A = core action]"
Internal name: [e.g. WAR]

Current value: [% of users meeting it]
Target: [from `metrics_targets` in the manifest; if unset, the app's own figure 90 days ago; if neither, write "no baseline" — do not fill this from memory]

## Power User Curve
[Interpretation of frequency distribution]
Habit Zone: [%] of users
Forgettable Zone: [%] of users

## Cohort Analysis
[Pattern identification + interpretation]

## Recommendations
1. [Highest impact action]
2. [Second priority]
3. [Third priority]
```

### Step 6: Follow Up

- Use `search_knowledge("retention cohort")` for deeper framework guidance
- Offer to query BigQuery for actual frequency/cohort data
- Connect with `/astra-mobile-activation-audit` — retention problems often start at activation
- Create `~~project tracker` tickets for retention improvement initiatives

- Retention lever is messaging rather than product → `/astra-mobile-campaign-audit`
## Tips

- The biggest retention mistake: measuring the wrong action at the wrong frequency
- D1/D7/D30 are starting points, not the final metric — XAY is the goal
- Power User Curve reveals more than retention curves — it shows frequency distribution
- Always segment cohorts by acquisition source — paid vs organic retain very differently
