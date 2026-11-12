# Ask first. Then attack the draft.

Two skills in this toolkit write the documents a team commits money to: `/astra-mobile-write-bet` and
`/astra-mobile-write-prd`. Both are held to the discipline in this file. Any skill that produces a document
someone will act on can use it.

## The failure this prevents

A model can produce a complete-looking PRD from two sentences of input. It fills the gaps with
whatever is most plausible, and plausible is exactly what a reader cannot distinguish from
researched. The document then gets reviewed on its *prose*, which is uniformly good, instead of
on its *claims*, which are uneven.

This is the team's own stated reason for standardising the PRD, in the guideline's first
paragraph: *"heavy LLM use is amplifying rather than smoothing over the resulting
inconsistency."*

The documented case in this toolkit is [EVIDENCE.md](EVIDENCE.md)'s: a `/astra-mobile-campaign-audit` run
named a messaging vendor that appears nowhere in the knowledge base, the manifest, or the app,
and the recommendation built on it got within one step of a stakeholder before anyone checked.

The two guards are cheap and neither substitutes for the other:

1. **Ask before drafting.** A question costs the PM ten seconds. An invented answer costs a
   sprint.
2. **Attack after drafting.** A separate pass, reading the finished draft the way a hostile
   reviewer would — not the same reasoning that wrote it, grading itself.

And one that belongs to the human:

3. **The PM does not accept the first run.** Say so, in the output, every time.

## 1. Ask before drafting

**Do not start writing until the unknowns that would change the document are answered.** Not all
unknowns — the ones that change it. The test for every question: *if the answer went the other
way, would a section of this document read differently?* If no, don't ask it.

Rules:

- **Check what you already have first.** The manifest (`get_project_context`), the analytics
  tool, the tracker, the knowledge base, prior documents. A question whose answer is already
  in the manifest costs credibility — it tells the PM the toolkit isn't reading its own data.
- **Batch, don't interrogate.** Ask in one message, as numbered prose questions. Six at most.
  A twenty-question form gets abandoned; a wall of one-at-a-time questions gets abandoned
  faster.
- **Say why each question matters** in a half-sentence — "so Success metrics has a baseline to
  move from, not just a target". A PM answers a question they understand the use of, and skips
  one that reads like a form field.
- **Name what you'd assume** if they don't answer. This is what turns a question into a real
  choice: "if you'd rather not dig this up, I'll assume X and flag it."
- **Lead with your recommended answer, worded so "yes" accepts it.** "Trial length: 7 days, as
  in the overview PRD. Yes?" A PM working in a second language answers that in one word; an open
  question costs them a paragraph.
- **Keep a list of what is still open.** Each round closes some items and may open new ones that
  depend on the answers. Ask only the items whose prerequisites are settled; the interview is done
  when the list is empty or you hit the two-round limit below.
- **Ask at most twice.** One round of questions, one short follow-up on what the answers opened
  up. Then draft. Interviewing forever is its own failure mode.

If the PM says "just draft it": draft it. Then every gap you filled yourself appears in an
**Assumptions** block at the top of the draft, one line each, with what would change if it's
wrong. An unmarked assumption is the thing this whole file exists to prevent; an assumption
marked and visible is a normal, honest way to work.

## 2. Attack after drafting

The review pass is **separate from the drafting pass** — a different section of the run, reading
the finished text, not a checklist run while writing it. The model that just wrote a paragraph
is the worst available judge of whether the paragraph is true.

Each skill carries its own rubric for what to check — `references/prd-quality-bar.md` for
`/astra-mobile-write-prd`, `references/bet-quality-bar.md` for `/astra-mobile-write-bet`. Independent of which rubric, the
attack asks these:

| Question | What it catches |
|---|---|
| Which claims have no source? | The invented number, the assumed cause, the borrowed benchmark |
| Which sentence would survive being false? | Unfalsifiable framing — "improves the experience", "users want" |
| What does a skeptical engineer ask first? | Unstated constraints, work hidden in a verb ("simply syncs") |
| What does the CPO ask first? | Why this, why now, why not the cheaper version |
| If the core assumption is wrong, what's still true? | Whether the document has a thesis or a hope |
| What did I write because it's conventional? | Sections filled to look complete — padding fails the bar as hard as a gap |

Report each check as **Pass**, **Blocking**, or **Advisory**, never as a mood:

- **Blocking** — the document cannot be handed off with this open. A metric with no number, a
  missing Non-goals section, an ICE score whose Impact came from nowhere.
- **Advisory** — a real suggestion the PM may decline. Advisory findings never gate anything.

Each finding says: where, what's wrong, why it matters, and the specific fix. "Section 3 is
weak" is not a finding.

**Every verdict cites the document.** A Pass names the line that satisfies the check; a gap
names the line that fails it. That is the guard in both directions: nothing waved through because
the draft *looks* complete, and nothing invented to make the review look rigorous. A manufactured
finding is the same failure as a manufactured number.

## 3. The PM's own pass

The CPO's instruction for the PRD review gate, which applies just as well to a bet:

> *"Most importantly, we need to ensure all sections are filled in and that we critically think
> about the content — do not just let AI write without reviewing."*

A model reviewing its own draft is one judgment applied twice. It catches a missing section, a
metric with no number, a requirement that contradicts another — and it cannot catch the thing it
was confidently wrong about while writing, because the same confidence runs the review. Only a
human closes that gap.

Every document these skills produce therefore ends with this block, adapted but never dropped:

```markdown
---
**Before you send this.** This is a first draft from a model that filled some gaps itself.
Three things to check yourself, in order:

1. <the claim in this document that would do the most damage if it were wrong>
2. <the number the model produced rather than measured, if there is one>
3. <the section a reviewer will push on hardest>

Re-run with your corrections rather than editing around them — the skill will re-check the
whole document, and you won't have to remember which parts were assumed.
```

It is not decoration. It is the only line in the output that tells the reader the document is a
draft by a machine, and it is the line a PM in a hurry needs most.

## When the PM pushes back

A PM overriding a Blocking finding is a normal outcome — they know things the run doesn't. What
must not happen is the finding quietly disappearing because the PM sounded confident.

- **Record the override in the document**, in the FAQ / Decision log (PRD) or the bet's
  narrative: what was flagged, the PM's reason, accepted. Visible to whoever reviews it next.
- **Don't re-litigate.** Once recorded, it's decided. State the disagreement once, at most.
- **Don't agree instantly either.** If the PM's reason doesn't actually address the finding, say
  which part is still open in one sentence, then record it and move on.

And when the PM says "looks good" with no changes: name the weakest section anyway, in one line,
before saving. Agreement is not evidence.
