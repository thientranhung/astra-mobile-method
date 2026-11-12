---
name: astra-mobile-idea-evaluation
description: Evaluate product or feature ideas through a structured 8-step pipeline with scoring, pivot loops, market validation, and go/no-go decisions. Use when assessing a new feature idea, deciding whether to invest in a product bet, evaluating a pivot, or building a business case for stakeholders.
argument-hint: "<feature/product idea>"
---

> **Not a PM Workflow stage.** The numbered ladder — `/astra-mobile-opportunity-map` (1) → `/astra-mobile-triage-brief` (2) → `/astra-mobile-growth-strategy-canvas` (3) → `/astra-mobile-lean-business-case` (4, the gate) → `/astra-mobile-growth-strategy-canvas` (5) → `/astra-mobile-user-persona` (6) — runs for a **new app**. This skill runs in parallel, on ideas and bets **inside a product that already exists**. Following the stage numbers will never route you here, which is correct: it is entered by having an idea, not by finishing stage N.
>
> **When not to use:** for a new app, the ladder above is the path — start at `/astra-mobile-triage-brief`. To prove ARR before development, use `/astra-mobile-lean-business-case`. Once the decision is made and you want to know how it fails, use `/astra-mobile-pre-mortem`. To write the idea up as a quarterly bet candidate for the rolling pipeline, use `/astra-mobile-write-bet` — this skill is the deeper vetting behind one, not a replacement for it.


# Idea Evaluation Pipeline

> Adapted from academic research evaluation methodology. Uses `search_knowledge` for team frameworks and `/astra-mobile-competitive-brief` for market analysis.
>
> **When to use this vs the other go/no-go skills:** `/astra-mobile-idea-evaluation` is the deep vetting — "should we resource this bet?" — with scoring, pivot loops, and market validation. Run `/astra-mobile-triage-brief` first for a fast screen and only escalate here when an idea clears it. When the question is purely financial (ARR potential for a leadership gate), use `/astra-mobile-lean-business-case`. If you already have a triage brief, start from it rather than re-asking the same questions.

Structured evaluation of product/feature ideas with forced iteration.

> **Every number in this skill's output carries a link to the query that produced it, or a label saying it was assumed.** See [EVIDENCE.md](../../EVIDENCE.md).

## Usage

```
/astra-mobile-idea-evaluation $ARGUMENTS
```

## Pipeline Overview

```
1. EVALUATE ──► 2. REVIEW ──► Score >= 7? ──Yes──► 5. MARKET RESEARCH
                    │                │
                    └── Redo if      │ No
                        unfair       ▼
                               3. PIVOT ──► 4. RE-EVALUATE
                                                  │
                                                  └── Score < 7? Back to 3
                                                       (max 3 iterations)
                                                  │
                                                  ▼ Score >= 7
                                             5. MARKET RESEARCH
                                                  │
                                             6. VERIFY RESEARCH
                                                  │
                                             7. FINAL VERDICT
                                                  │
                                             8. REVIEW VERDICT
                                                  │
                                             Score >= 7? ──No──► Back to 3
                                                  │ Yes
                                                DONE ✅
```

## Idea Input Template

Ask PM to provide:

```
IDEA TITLE: [One-line title]

TYPE: [New feature / New product / Improvement / Pivot]

PROBLEM STATEMENT:
[1-2 sentences. What user problem does this solve?]

HYPOTHESIS:
[What do you predict will happen? What metric will improve and by how much?
What alternative explanations exist?]

TARGET USERS:
[Who specifically benefits? Segment, persona, size]

PROPOSED SOLUTION:
[2-3 sentences. How does this solve the problem?]

SUCCESS METRICS:
[Primary metric + target. Secondary metrics.]

EFFORT ESTIMATE:
[T-shirt size: S/M/L/XL. Rough timeline.]

CLOSEST COMPETITORS/ALTERNATIVES:
[3 apps/features that solve a similar problem. How is yours different?]
```

## Step 1: EVALUATE IDEA

Score the idea on 6 criteria (1-10 each):

| Criterion | Question | Weight |
|-----------|----------|--------|
| **User Value** | Does this solve a real, frequent, painful problem? | High |
| **Differentiation** | How is this meaningfully different from alternatives? Not just "X applied to Y"? | High |
| **Market Size** | How many users would this impact? Is the TAM worth pursuing? | Medium |
| **Feasibility** | Can the team build this with current resources and timeline? | Medium |
| **Strategic Fit** | Does this align with product strategy, OKRs, and team's north star metric? | Medium |
| **Evidence** | Is there data supporting the hypothesis? (user research, metrics, reviews, market data) | High |

**Composite Score** = weighted average, where the three **High**-weight criteria count double:

```
Composite = (2*User Value + 2*Differentiation + 2*Evidence
             + Market Size + Feasibility + Strategic Fit) / 9
```

All three High criteria carry the same 2x weight — don't drop Evidence, it is what separates a real bet from a confident guess.

Be honest. A 5 that leads to a good improvement is better than an inflated 7 that wastes a quarter.

Rules for scoring:
- 1-3: Weak. Fundamental problems with the idea
- 4-6: Promising but needs significant work
- 7-8: Strong. Worth investing with minor adjustments
- 9-10: Exceptional. Rare — requires overwhelming evidence

Output:
```
Score: [X]/10
Top strengths: [2-3 points]
Top weaknesses: [2-3 points]
Key risks: [what could kill this idea]
Missing evidence: [what data do we need]
```

## Step 2: REVIEW EVALUATION

Cross-check the evaluation for fairness:
- Is the score too harsh? (penalizing something fixable)
- Is the score too lenient? (overlooking a critical weakness)
- Is the differentiation assessment accurate?
- Are competitor comparisons fair?
- Is the feasibility estimate realistic?

State: AGREE / PARTIALLY AGREE / DISAGREE with score.
If disagree, provide adjusted score with justification.

## Step 3: PIVOT (if score < 7)

Reshape the idea to address weaknesses while keeping the core problem:

1. **Keep the core problem** — don't abandon what the PM cares about
2. **Sharpen the target user** — narrower is often better
3. **Strengthen differentiation** — what specifically is new that competitors can't easily copy?
4. **Add evidence** — what data supports the pivot? User quotes, metrics, market trends?
5. **Reduce scope** — a focused MVP beats an ambitious but vague vision
6. **Propose specific metrics** — how will we know the pivot worked?

If this is a 2nd+ pivot, explain what went wrong with the previous pivot.

Max 3 pivot iterations. If still < 7 after 3 pivots, the idea has hit its ceiling — recommend parking it or fundamentally rethinking.

## Step 4: RE-EVALUATE PIVOT

Score the pivoted idea using the same 6 criteria from Step 1.
Compare with original score. If score dropped or stayed flat → back to Step 3.

## Step 5: MARKET RESEARCH (score >= 7)

Search for threats the PM may have missed:

1. **Competitor Threat Search**
   - Apps/features that solve a similar problem (even in different markets)
   - Recent launches or announcements from competitors
   - Products from adjacent categories that could expand into this space
   - Use `/astra-mobile-competitive-brief` for structured analysis
   - Use `search_knowledge` for team's competitive intelligence
   - **If `apple-docs` MCP is available AND target platform is iOS**: Apple itself is a threat — use `list_technologies` + `get_documentation_updates` to check whether Apple already ships (or is about to ship) native functionality that subsumes the idea. A native iOS feature one tap away in the next OS is the highest possible threat level.
   - **If `android-docs` MCP is available AND target platform is Android**: Google itself is a threat — use `list_android_packages` + `get_release_notes` to check whether AndroidX/Jetpack already ships (or is about to ship in a stable release) functionality that subsumes the idea. A native Android API or first-party app feature is the highest possible threat level.

2. **User Evidence Check**
   - Do app reviews mention this need? Use `analyze_app_reviews` if available
   - Is there search demand? (ASO keyword volume, Google Trends)
   - Are users currently using workarounds?

3. **Market Validation**
   - Similar features in other markets — did they work?
   - Industry benchmarks for this type of feature
   - Use `search_knowledge` for team frameworks on market sizing

4. **Threat Assessment** for each finding:
   - HIGH: Directly solves the same problem for the same users
   - MEDIUM: Solves the same problem differently, or different users
   - LOW: Tangentially related but a stakeholder might raise it

## Step 6: VERIFY RESEARCH

Fact-check the market research:
- Are competitor claims accurate? (actually launched, not just announced?)
- Are market size estimates sourced? (not hallucinated numbers)
- Are user evidence claims verifiable? (actual reviews, actual data)
- Is the gap analysis honest? Has the space been closed by competitors?

Remove any unverifiable claims. Adjust threat levels if needed.

## Step 7: FINAL VERDICT

Synthesize everything into a decision:

```
## Final Verdict: [IDEA TITLE]

### Score: [X]/10
[Justification — why this score and not one point higher/lower]

### Decision: GO / CONDITIONAL GO / NO-GO
[Clear recommendation with reasoning]

### If GO:
- Suggested scope for MVP
- Key metrics to track
- Timeline recommendation
- Top 3 risks and mitigations
- Recommended next steps (design, prototype, user test)

### If CONDITIONAL GO:
- Conditions that must be met (with deadlines)
- Evidence gaps to fill
- Go/no-go gates before full investment

### If NO-GO:
- Why this idea should be parked
- What would need to change for reconsideration
- Alternative directions worth exploring
```

## Step 8: REVIEW FINAL VERDICT

Final cross-check:
1. Is the score consistent with evidence from all steps?
2. Is the threat assessment balanced?
3. Are next steps actionable and realistic?
4. Were concerns from earlier steps addressed?

State: AGREE / PARTIALLY AGREE / DISAGREE.

If score < 7: recommend PIVOT AGAIN / ADJUST / PARK.

## Output Summary

After the full pipeline:

```markdown
# Idea Evaluation: [Title]

## Pipeline Summary
| Step | Result |
|------|--------|
| Initial Score | [X]/10 |
| Review | [Agree/Adjust] |
| Pivots | [0-3 iterations] |
| Final Score | [X]/10 |
| Market Threats | [HIGH: X, MEDIUM: Y, LOW: Z] |
| Verdict | [GO / CONDITIONAL GO / NO-GO] |

## Idea (final version after pivots)
[Refined problem + solution + target + metrics]

## Key Evidence
[Supporting data points]

## Top Risks
1. [Risk + mitigation]
2. [Risk + mitigation]
3. [Risk + mitigation]

## Next Steps
1. [Immediate action]
2. [Short-term action]
3. [Go/no-go gate]
```

## Tips

- Score honestly. A 6 that leads to a focused MVP is better than an inflated 8
- The pivot step is where most value is created — embrace it, don't resist
- Market research (Step 5) often reveals that "nobody has done this" is wrong
- Verify step (Step 6) catches hallucinated competitors and fake market data
- If the idea can't reach 7 after 3 pivots, it's a signal, not a failure
- Combine with `/astra-mobile-feature-health-check` for existing feature evaluation
- Combine with `/astra-mobile-growth-strategy-canvas` for strategic alignment check
