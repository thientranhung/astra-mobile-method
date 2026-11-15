---
name: astra-mobile-build-metric-tree
description: Decompose a top-line metric into a computable tree of inputs, put a real number on every node, then find which node actually moves the top line. Use when the team argues about priorities without a shared model, when a North Star needs input metrics, or before planning a quarter's bets.
argument-hint: "<the top-line metric to decompose, e.g. 'monthly subscription revenue'>"
---

# Build Metric Tree

> Based on team knowledge: Product Growth Strategy §32-33 (whiteboard test, quantitative growth model ordering). Uses `search_knowledge` for framework details.
>
> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

A metric tree turns one number everybody watches into the handful of numbers anybody can act on. Without one, prioritisation arguments are really arguments about an unstated model — and the loudest person's model wins.


> **Every number in this skill's output carries a link to the query that produced it, or a label saying it was assumed.** See [EVIDENCE.md](../../EVIDENCE.md).

## Usage

```
/astra-mobile-build-metric-tree $ARGUMENTS
```

## When to Use

- The team debates priorities with no shared picture of what drives the top line
- A North Star exists but has no input metrics under it
- Before quarterly planning, to see where movement is actually available
- After `/astra-mobile-metric-investigation` finds a cause, to check how much it explains

**When not to use:** to review how metrics are trending, use `/astra-mobile-metrics-review`. To diagnose a specific decline, use `/astra-mobile-metric-investigation` — this skill builds the map, that one walks it.

## Workflow

### Step 0: Data Source (`~~product analytics` connector)

Call `get_project_context` first — `team.north_star` is usually the right root, and `metrics_targets` gives the targets each node ladders up to. `analytics.amplitude.project_id` holds the behavioural nodes; `analytics.amplitude.revenue`, when configured, holds the revenue ones too, and `analytics.bigquery.dataset` is where they reconcile.

Revenue nodes — ARPPU, churn, trial-to-paid — are **measured for the tree's period**, per [MEASURING-REVENUE.md](../../MEASURING-REVENUE.md). A tree that mixes a freshly queried subscriber count with a months-old ARPPU will not reconcile in Step 3, and the gap will look like a decomposition error rather than a stale input.

Tools for this skill:
- `query_amplitude_data(...)` → the current value of each node
- `use_amplitude_cohorts(...)` → segment sizes where a node is a population rather than a rate
- `search_knowledge("growth model")` → the source framework

### Step 1: Pick one root, and only one

Take the top-line metric from `team.north_star`, or ask which single number the team is accountable for this quarter. **One root per tree.** A tree with two roots is two trees, and mixing them is how these become unreadable.

Write the root as a quantity with a period attached: "monthly subscription revenue", not "revenue".

### Step 2: Decompose with explicit operators

Break the root into components joined by `×` or `+` — never by vague association. If you cannot write the operator, the child is a *driver*, not a *component*, and it doesn't belong at this level.

The test: **the children must actually reconstruct the parent.** Multiply or add them and you should get the parent's value back, within rounding.

```
Monthly subscription revenue
├── Paying subscribers                          [× ARPPU]
│   ├── New subscribers this month              [+]
│   │   └── Installs × install→trial × trial→paid
│   ├── Retained subscribers                    [+]
│   │   └── Last month's subscribers × (1 − churn rate)
│   └── Resurrected subscribers                 [+]
└── ARPPU                                       [× subscribers]
    ├── Plan mix (monthly vs annual share)
    └── Regional price mix
```

Stop descending when a node is either **directly instrumented** (you can query it today) or **not actionable by this team** (market size, platform fees). Three levels is usually enough; four is rare.

**The whiteboard test** (§32): if the tree cannot be sketched and explained in a couple of minutes, the team doesn't understand the business well enough yet. Simplify rather than adding branches — a model too messy to explain is a model nobody will use.

### Step 3: Put a real number on every node

A tree without numbers is an org chart. Query each leaf and roll the values up.

- Use the **same period and the same segment** for every node — mixing a 28-day retention with a calendar-month revenue silently breaks reconstruction
- Where a node can't be measured, mark it `~estimated` and say so in the output; don't quietly fill it in
- **Reconcile:** compute the root from the leaves and compare against the actual root. A gap over ~5% means the decomposition is wrong or a node is double-counted. Fix the tree before drawing conclusions from it

Revenue nodes reconcile in BigQuery; behavioural nodes in Amplitude. If the two disagree, BigQuery wins and the gap is a taxonomy finding for `/astra-mobile-data-taxonomy`.

**Check the plan mix before trusting the ARPPU node.** On an annual-heavy app, revenue ÷ payers-this-month is a cash-basis figure and the subscriber × ARPPU branch will not reconstruct the root. Normalise each plan's price to a monthly rate first.

### Step 4: Find the leverage, not the biggest number

The largest node is rarely the most useful one. For each node ask: **if this moved by a realistic amount, how much does the root move?**

| Node | Current | Realistic move | Root impact | Effort |
|------|---------|----------------|-------------|--------|
| trial→paid | 32% | +5pp | +$X/mo | M |
| churn rate | 8% | −1pp | +$Y/mo | L |

"Realistic" is the discipline here. A node at 95% has almost no headroom no matter how large it is; a node at 30% against a 50% benchmark has a lot. Take the benchmark from the app's own history, from `metrics_targets`, or from the healthy ranges in `/astra-mobile-diagnose-monetization` — not from ambition.

**Expect one or two nodes to dominate the sensitivity table.** When everything looks equally important, the tree is usually too shallow to have separated them yet — go one level deeper on the largest branch rather than treating the whole list as equal priorities.

(The deck makes the power-law point about *acquisition channels* specifically, in §34.3 — "finding the right one matters far more than spreading effort evenly". The same shape shows up in metric trees in practice, but that generalisation is this skill's, not the deck's.)

### Step 5: Sequence by dependency, not by size

Per the growth-model ordering (§33), fix nodes in the order the model depends on them:

1. **Retention first** — it determines whether anything else compounds or leaks away
2. **Then the habit loop** — the repeated behaviour that keeps users engaged
3. **Then acquisition** — how current usage produces future users
4. **Then linear activities** — spend and one-off programmes that don't compound

§33's fifth step, exploring model variations and sensitivities, is Step 4 above — done before sequencing here, because you need to know where the leverage is before deciding what to fix in what order.

Pouring acquisition into a leaking retention node buys a bigger leak. If retention and acquisition both show leverage, retention goes first even when acquisition's number is larger.

### Step 6: Output

```markdown
# Metric Tree: [Root metric]

**Period:** [range] · **Segment:** [all users / platform / market]
**Root actual:** [X] · **Root reconstructed from leaves:** [Y] · **Gap:** [Z%]

## Tree
[the tree, with each node's value and operator]

## Sensitivity
| Node | Current | Benchmark | Realistic move | Root impact | Effort |

## Where the leverage is
[The 1-2 nodes that dominate, and why the others don't]

## Sequence
[Ordered by the retention → habit → acquisition → linear dependency]

## Estimated nodes
[Anything marked ~ — these weaken any conclusion resting on them]
```

### Step 7: Next step

One next step, by what the tree shows:

- Top nodes are clear → `/astra-mobile-roadmap-update` to turn them into this quarter's bets; the tree gives RICE its Reach.
- A node underperforms its benchmark → the matching diagnosis: `/astra-mobile-diagnose-monetization`, `/astra-mobile-diagnose-acquisition`, `/astra-mobile-activation-audit` or `/astra-mobile-retention-deep-dive`, by which node it is.
- A node moved unexpectedly → `/astra-mobile-metric-investigation`.

To track the tree over time, use `/astra-mobile-metrics-review`. Otherwise: ask `/astra-mobile-help`.

## Tips

- If the children don't reconstruct the parent, the tree is decoration. Reconcile before you present it.
- Resist a fourth level. Depth feels rigorous and reads as noise; three levels with real numbers beats five with estimates.
- The tree is a communication artifact as much as an analytical one — it settles priority arguments by making the implicit model explicit and checkable.
- Rebuild it quarterly, not weekly. The structure changes slowly; only the values move.
- A node nobody on the team can influence still belongs in the tree — it explains why the root moves without anyone acting. It just never appears in the sensitivity table.
