---
name: astra-mobile-review-board
description: Put one document in front of every review lens at once (CEO, CPO, data analyst, and any lens added later). The default review runs each lens independently, then merges the findings into one list of what to fix. Party mode runs it as a meeting. Each role gives its opening position without seeing the others, then the roles answer each other, the PM answers what they asked, and the chair closes with decisions and owners. Use before a big review, a bet or roadmap meeting, or a launch decision, to hear every question before the real meeting asks it.
argument-hint: "<document: page URL or pasted text>  |  party <document or topic>  |  only <role,role> <document>"
---

# Review board

> **Source.** The lenses and their order come from [lenses/registry.yaml](../../lenses/registry.yaml). Each lens's checks come from its own skill and that skill's sources. This skill adds none of its own. How the meeting runs (independent opening positions, cross-talk, chair) is **(toolkit)**.
>
> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

A document reviewed by one reader gets one kind of question. In the real review it gets all of them, from people who also disagree with each other. This board runs every lens on the document before that meeting happens.

**Independence is the point.** A model that has just read the CEO's findings will review the numbers with those findings in mind. So each lens runs as its **own subagent**, reading only its own skill and the document. The board only merges what they return.

> **Every number in this skill's output carries a link to the query that produced it, or a label saying it was assumed.** See [EVIDENCE.md](../../EVIDENCE.md).

## Usage

```
/astra-mobile-review-board <document>              # review: every lens, independently, then one merged list
/astra-mobile-review-board party <document/topic>  # meeting: opening positions, cross-talk, the PM's turn, decisions
/astra-mobile-review-board only ceo,da <document>  # a subset of lenses
```

## When to Use

- Before a bet review, roadmap meeting or launch decision
- Before sending a PRD or bet that several people will read
- When a decision has sides and you want each side argued from its own sources

**When not to use:** one question from one role: run that lens alone (`/astra-mobile-ceo`, `/astra-mobile-cpo`, `/astra-mobile-da`). It is faster and cheaper. To write the document in the first place, use `/astra-mobile-write-prd`, `/astra-mobile-write-bet` or `/astra-mobile-write-experiment`.

## Workflow

### Step 0: Set up

1. Read [lenses/registry.yaml](../../lenses/registry.yaml). Take every lens in `order`. **`only` mode**: take just the roles named (`only ceo,da`), still in `order`. Say which lenses will run.
2. Call `get_project_context` for the active app slug.
3. Get the document: a Confluence page through `~~knowledge base`, or the pasted text. In `party` mode a topic is also fine ("should we raise the iOS price?"); restate it as the agenda in one sentence.
4. Tell the PM what it costs before starting: one subagent per lens, and in `party` mode one more round each. For three lenses that is a few minutes.

### Step 1: Opening positions, independently

Launch **one subagent per lens, all in the same message** so they run in parallel. Give each this brief, filled in:

> You are the **[role]** lens in a review board. Read `${CLAUDE_PLUGIN_ROOT}/skills/[skill]/SKILL.md` and follow it in review mode on the document below, for app `[slug]`. Run its `## Lens checks` table: each check Pass, Blocking or Advisory, each citing the document line it judged. Use the tools that skill names (`get_project_context`, `search_knowledge`, analytics) for evidence. Speak only from that skill's sources; never invent what a person in this role would say. Do not write, file or create anything. Return: the checks table, then at most three questions you would ask the PM, then one sentence: the thing you would block this on, or "nothing blocking".
>
> Document: [URL or full text]

If subagents are not available in this session, run the lenses one after another instead, and write each lens's findings in full before reading the next lens's skill. Say once that the lenses were not independent this run.

### Step 2 (review mode): Merge

Merge what the lenses returned. Don't re-judge their checks:
- **Blocking first**, then Advisory. Keep each finding's lens and check id (C3, P1, D4).
- **The same issue from two lenses** becomes one finding naming both. Two roles seeing the same gap is a stronger signal; say so.
- **Lenses that disagree** (the CPO's "cut scope" against the CEO's "this doesn't reach the root") are shown side by side as a disagreement. The board does not settle it; the PM does.

Then go to Step 6.

### Step 3 (party mode): Cross-talk

Send each lens the others' opening positions, continuing the same subagent with SendMessage when available, or a new subagent given its own opening plus the others'. Ask each:

> Here is what the other lenses found. In at most five lines: what you agree with, what you disagree with **and the evidence from your sources**, and whether any of it changes your own verdict.

One round of cross-talk. A second round only if a disagreement is still open and the PM asks for it. Never more than two: a board that keeps talking stops adding anything.

### Step 4 (party mode): The PM's turn

Collect the lenses' questions, drop duplicates, and ask the PM **in one message**, at most six, each saying which lens asked it and why it matters (CHALLENGE.md § 1). Wait for the answers. If an answer resolves a Blocking finding, say which. If the PM says "skip", carry the questions into the open list.

### Step 5 (party mode): The chair closes

The chair is the board itself, neutral, not one of the lenses. It closes the meeting with:
- **Decided:** what every lens accepts after the PM's answers
- **Still open:** each remaining disagreement, both sides in one line each, and who decides
- **Actions:** each with an owner and a date
- **Not discussed:** anything no lens covered that the document needs. Name the missing lens, if one would have covered it (see lenses/README.md, *Adding a lens*)

A decision is never made by counting lenses. Two lenses against one is still a disagreement for the PM to decide.

### Step 6: Output

Answer in the PM's language.

```markdown
# Review board: [document title or agenda]

**Lenses:** [ceo, cpo, da] · **Mode:** [review / party] · **App:** [slug] · **Independent:** [yes / no]

## Blocking
| # | Finding | Lens (check) | Where | Fix |

## Advisory
| # | Finding | Lens (check) | Where | Fix |

## Disagreements
| Topic | [lens A] says | [lens B] says | Who decides |

<!-- party mode only -->
## Meeting
**Opening:** one line per lens: its verdict
**Cross-talk:** what changed after the lenses read each other
**PM's answers:** question → answer → what it resolved
**Decided** · **Still open** · **Actions** (owner, date) · **Not discussed**
```

End with the *Before you send this* block from [CHALLENGE.md](../../CHALLENGE.md) § 3. Save to `./pm-docs/review-board/<YYYY-MM-DD>-<slug>.md` and give the path. Don't file it to Confluence unless the PM asks; if they do, follow *Filing a document* steps 3–4 in [standards/README.md](../../standards/README.md).

## Tips

- Run the board on the draft you would actually send, not an outline: lenses judge lines, and an outline has none.
- The disagreements table is often the most useful part. It is the argument the real meeting will have.
- If the board keeps finding the same gap across documents, that is a coaching point for the PM, and possibly a check the writing skill should catch earlier.
