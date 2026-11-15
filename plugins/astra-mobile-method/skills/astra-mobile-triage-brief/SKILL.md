---
name: astra-mobile-triage-brief
description: "PM Workflow Stage 2 output: Create a quick Triage Brief for a new app/feature idea with problem hypothesis, target user, initial monetization thought, and store/search references. Lightweight gate before committing to deep research (Stage 3+). Use when a new idea comes in and needs quick assessment."
argument-hint: "<idea or problem from Stage 1>"
---

# Triage Brief

> PM Workflow Stage 2 Output. A lightweight, 10-minute assessment to decide if an idea is worth deeper investigation. Input: Opportunity Map output or a raw idea. Output: Brief problem hypothesis with enough signal to proceed or kill.
>
> **When to use this vs the other go/no-go skills:** `/astra-mobile-triage-brief` is the fast 10-min screen — "is this worth a closer look?". If it scores PROCEED and you want rigorous vetting, use `/astra-mobile-idea-evaluation`. When you need to prove revenue potential to leadership before Dev starts, use `/astra-mobile-lean-business-case`. Don't run all three at the same depth on the same idea — each is a different gate.

> **Every number in this skill's output carries a link to the query that produced it, or a label saying it was assumed.** See [EVIDENCE.md](../../EVIDENCE.md).

## Usage

```
/astra-mobile-triage-brief $ARGUMENTS
```


**When not to use:** for the market-wide view that precedes this, use `/astra-mobile-opportunity-map` (Stage 1). If the brief passes, the path is `/astra-mobile-growth-strategy-canvas` (Stage 3) then `/astra-mobile-lean-business-case` (Stage 4). This gate is deliberately lightweight — reaching for depth here defeats its purpose.

## Workflow

### Step 1: Capture the Idea

Ask by [CHALLENGE.md § 1](../../CHALLENGE.md#1-ask-before-drafting): first take what the manifest, the tools and earlier documents already say, then ask in one batch only the two to four things that would change this document, each with your recommended answer.

If you're working inside an existing app's Project, call `get_project_context` first and reuse what it already knows — target markets, platform mix, monetization model, competitors — so you don't re-ask the PM for them below. (For a brand-new app idea with no manifest yet, skip this and gather from scratch.)

Then ask the PM to provide (or pull from `/astra-mobile-opportunity-map` output):
- **Idea title** (1 line)
- **Problem space** (from Opportunity Map, or describe the unmet need)
- **Source:** Where did this idea come from? (user reviews, competitor gap, trend, internal brainstorm, stakeholder request)

### Step 2: Build the Triage Brief

Fill in each section — keep answers short and hypothesis-driven. This is NOT a full analysis, it's a quick signal check.

**Problem Hypothesis**
- What specific problem are we solving? (1-2 sentences)
- Who has this problem? (target user in 1 sentence)
- How painful is it? (daily annoyance / occasional friction / hair-on-fire)
- How are users solving it today? (workaround, competitor, nothing)

**Target User**
- Primary persona (1 sentence: demographics + behavior + context)
- Estimated segment size: S (<100k) / M (100k-1M) / L (1M-10M) / XL (>10M)
- Willingness to pay: Low / Medium / High
- Platform preference: iOS-heavy / Android-heavy / Both

**Initial Monetization Thought**
- Model: Subscription / Lifetime / IAP / Ads / Hybrid
- Price range: $ (< $5/mo) / $$ ($5-15/mo) / $$$ (> $15/mo)
- Comparable apps monetizing successfully? (name 1-2)
- Is this category proven on target platform?

**Store & Search References**
Provide links or data points to validate demand:

| Source | Reference | Signal |
|--------|-----------|--------|
| App Store search | [keyword + volume] | |
| Google Trends | [term + trend direction] | |
| Top competitor | [app name + rating + downloads] | |
| User reviews | [specific complaint/request quote] | |
| Other | [Reddit, forums, social media signals] | |

**Apple platform check** (if `apple-docs` MCP is available AND target platform is iOS): add 1-2 rows above using:
- `list_technologies` — does Apple offer a native framework for this need? (changes "How are users solving it today?")
- `get_documentation_updates` — recent WWDC mentions of the problem space (signal: Apple's investment direction)

**Android platform check** (if `android-docs` MCP is available AND target platform is Android): add 1-2 rows above using:
- `list_android_packages` — does AndroidX/Jetpack offer a native module for this need? (changes "How are users solving it today?")
- `get_release_notes` on relevant Jetpack libraries — recent additions signal Google's direction for the problem space

### Step 3: Quick Score

Rate on 4 dimensions (1-5 each, gut-feel is OK at this stage):

| Dimension | Score (1-5) | Note |
|-----------|-------------|------|
| **Problem severity** — How painful is this for the user? | | |
| **Market signal** — Is there evidence of demand? | | |
| **Monetization potential** — Can this make money? | | |
| **Feasibility** — Can we build an MVP in < 4 weeks? | | |
| **Total** | /20 | |

**Triage Decision:**
- **16-20: PROCEED** → Move to Stage 3 (Problem & User Insight Definition)
- **11-15: INVESTIGATE** → Need more data before committing. Specify what's missing.
- **6-10: PARK** → Not strong enough now. Revisit if new evidence appears.
- **1-5: KILL** → Fundamental blocker. Document why and move on.

### Step 4: Output

Save the result as a stage document, type `triage-brief`, by [standards/README.md § Saving a stage document](../../standards/README.md#saving-a-stage-document), `status: draft` until the PM approves it. That is how `/astra-mobile-help` knows this step is done.

```markdown
# Triage Brief — [Idea Title]

**Date:** [date]
**PM:** [name]
**Source:** [where the idea came from]
**Decision:** [PROCEED / INVESTIGATE / PARK / KILL]

---

## Problem Hypothesis
[1-2 sentences: specific problem for specific user]

## Target User
- **Who:** [persona in 1 sentence]
- **Segment size:** [S/M/L/XL]
- **Willingness to pay:** [Low/Medium/High]
- **Platform:** [iOS / Android / Both]

## Initial Monetization Thought
- **Model:** [subscription / lifetime / IAP / ads]
- **Price range:** [$/$$/$$$]
- **Category proven?** [Yes — e.g., "AppX makes $Xk/mo" / No / Unclear]

## Store & Search References
| Source | Reference | Signal |
|--------|-----------|--------|
| | | |
| | | |
| | | |

## Quick Score: [X]/20
| Problem severity | Market signal | Monetization | Feasibility |
|-----------------|--------------|-------------|-------------|
| /5 | /5 | /5 | /5 |

## Decision: [PROCEED / INVESTIGATE / PARK / KILL]
[1 sentence justification]

### If INVESTIGATE — what's needed:
- [ ] [Missing data point 1]
- [ ] [Missing data point 2]

---
*If PROCEED → next step: `/astra-mobile-growth-strategy-canvas` (Stage 3-5) or deep-dive with `/astra-mobile-idea-evaluation`*
```

### Step 5: Next step

One next step, by decision:

- PROCEED → `/astra-mobile-growth-strategy-canvas` for the full PSM (Stages 3-5); with high confidence, `/astra-mobile-lean-business-case` for the Stage 4 gate.
- INVESTIGATE → gather the missing data, then re-run `/astra-mobile-triage-brief`; for a deeper evaluation, `/astra-mobile-idea-evaluation` (8-step pipeline).
- PARK → add it to the idea backlog with a date to revisit.
- KILL → record why in one line, so nobody re-raises it.

Otherwise: ask `/astra-mobile-help`.

## Tips

- This should take 10-15 minutes max. If it takes longer, you're over-thinking at this stage
- The store/search references section is critical — no references = no evidence = likely PARK
- "Comparable apps monetizing successfully" is the single strongest signal at triage stage
- A PARK is not a failure — it's discipline. Most ideas should be parked
- Keep Triage Briefs archived — patterns emerge over time about what works in your category
