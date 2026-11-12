# Bet format — from Bets and Roadmapping v2

Snapshot of the format in *Bets and Roadmapping v2* (Confluence, space PM), section *Example bet
format*, with the CPO's later decisions quoted where they apply. Status and source: see the `bet`
entry in [registry.yaml](../registry.yaml). The block after "Toolkit additions" is the toolkit's, not
the document's.

The format from *Bets and Roadmapping v2*, section *Example bet format*:

```markdown
### Header (SMART and outcome-oriented)

"By <deadline>, we <increase/reduce> <metric> of the <app> app by <change>, from <baseline> to
<target>, by <mechanism>."

<Keep each lever in the mechanism to a few words — "(1) failure-reason tracking on both platforms,
(2) a weekly broken-model watch, (3) the v4.2.0 Connect flows". The detail belongs in the narrative:
"Keep the 1), 2), and 3) a bit more concise in the header since you can provide more details below
anyways." (CPO, 2026-09-22.)>

### Narrative (1–2 paragraphs)

<Two short paragraphs at most, and they are paragraphs a person reads — not one block. Where the
argument is a list, make it a list. "Very tough to read; this could benefit from some paragraphs,
bullet points, etc." (CPO, on a bet's narrative, 2026-09-22.) If the header doesn't give the
starting point, open with it as background. It includes:>

1. **Expected Impact:** <estimated additional quarterly revenue, based on model — the table from Step 4>
2. **Confidence:** <the score, then two or three bullets for it and two or three against. Not a
   paragraph: "This is too detailed and honestly speaking really hard to follow" (CPO, on a
   confidence section, 2026-09-22)>
3. **Effort:** <estimate for PM, Designer, Developer>
4. **ICE Score:** <Impact> × <Confidence> / <Effort> = <score> (each factor rated 1–10)

### Owner

<one clearly accountable owner>
```

The document's own header example: *"By end of Q4, we increase the number of weekly active
learners of the myDMV app by 5% by implementing a new leaderboard."*

**The starting point is required — the CPO's decision.** His preference is that the header carries
both the change ("by 5%") and the starting point ("from x to y"). If the starting point isn't in the
header, the narrative's first paragraph must state where we're starting from, as background. A bet
that gives neither fails the review.

Then, **below the format and clearly separated**, the toolkit's additions. Say they are the
toolkit's when a PM asks, and drop them if the PM wants the document's format only:

```markdown
---
*Toolkit additions — not part of the team format*

**What has to be true:** <the assumptions the Confidence line rests on; mark the least proven>
**Guardrail:** <what must not get worse>
**Kill criteria:** <what would make us stop this mid-quarter>
**Instead of:** <the candidate this displaces, if selected>
**Pipeline view:** Now | Next | Future
```

The Now / Next / Future view is the document's; recording it on the bet is the toolkit's. Kill
criteria turn the document's *"we may stop one bet and start another"* into a condition agreed in
advance.
