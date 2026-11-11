---
name: astra-mobile-ceo
description: The CEO lens. Asks "is this the right problem?" with 5 Whys, the root-cause method leadership uses in meetings. Every answer must be backed by a fact. At each step it names causes the room has not mentioned, and it checks whether the cause found explains the whole problem. Ends with a fix, an owner and a check date. Use when a metric dropped, a launch, bet or experiment failed, or a problem keeps coming back; before choosing quarterly bets or the roadmap; or to test a proposal against the business problem it claims to solve. Works live in a meeting, on meeting notes, or on a document.
argument-hint: "<problem, in one sentence>  |  notes <meeting notes or transcript>  |  review <bet, roadmap, PRD or proposal>"
---

# CEO lens: is this the right problem?

> **Source.** The method is 5 Whys, from Toyoda Sakichi, the founder of Toyota (1930s), later used in Lean and Six Sigma. Leadership uses it in meetings to get from a symptom to the cause worth fixing. The steps and rules follow the 1C Việt Nam article [*5 whys là gì*](https://1c.com.vn/vn/news/5-whys-la-gi). There is no team document for it in the knowledge base yet. Lines marked **(toolkit)** are this toolkit's additions, not the article's or leadership's.
>
> This is one of the review lenses in [lenses/registry.yaml](../../lenses/registry.yaml). `/astra-mobile-review-board` runs its *Lens checks* together with the others.
>
> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

The CEO's question comes before the others. Before a document can be right, it has to be about the right problem. You ask "why" about a problem; each answer becomes the subject of the next "why"; you stop at a root cause. Fix the root and the problem does not come back. Fix the symptom and it does.

What makes this worth running with a model, rather than alone, is Step 3: **(toolkit)** at every step the model names the causes nobody in the room mentioned. A team answering its own "why" tends to give the answer it already believes. A chain is only as good as the alternatives it ruled out.

> **Every number in this skill's output carries a link to the query that produced it, or a label saying it was assumed.** See [EVIDENCE.md](../../EVIDENCE.md).

## Usage

```
/astra-mobile-ceo <the problem>                  # live: one "why" at a time, the room answers
/astra-mobile-ceo notes <notes or transcript>    # rebuild and check the chain from a meeting that happened
/astra-mobile-ceo review <bet, roadmap, PRD>     # does this document solve the problem worth solving?
```

## When to Use

- A problem comes up in a meeting and the discussion is jumping to solutions: a metric fell, a release slipped, a bug reached users, an experiment or bet missed
- The same problem has come back after it was "fixed"
- A post-mortem
- Before choosing the quarter's bets or changing the roadmap: are these aimed at the problem that matters most?
- A proposal arrives as a solution ("we should build X") and nobody has said which problem it solves

**When not to use:**
- To check whether a document meets the team's standards, use `/astra-mobile-cpo`. To check its numbers and tracking, use `/astra-mobile-da`. To run all lenses at once, use `/astra-mobile-review-board`.
- For a metric decline that needs a query at every step, use `/astra-mobile-metric-investigation`. It runs the same descent with the team's investigation questions, and its findings can be the answers here.
- To look ahead at how a launch could fail, use `/astra-mobile-pre-mortem`.
- The article says 5 Whys fits problems with a clear chain of cause and effect, of moderate difficulty. If the answers keep branching into many independent causes, say so and switch to a cause map: a fishbone, or `/astra-mobile-build-metric-tree` for metrics.

## Workflow

### Step 0: Context (toolkit)

Call `get_project_context` for the active app. `team.north_star`, `metrics_targets` and `flows[]` tell you which numbers matter and who owns what. If the problem names a metric, a ticket or an experiment, have the evidence ready: `~~product analytics` for the number, `~~project tracker` for the ticket and its history. `search_knowledge` for the team playbook on the area (retention, activation, paywall, onboarding), because its known failure modes are the first alternative causes in Step 3. Don't ask the PM for what the manifest or a tool already holds.

### Step 1: State the problem (article, step 1)

One sentence. A good problem sentence is:
- **A fact, with a number and a time.** "Paywall conversion on iOS fell from 4.1% to 2.9% in the week of 3 Nov", not "conversion is bad".
- **Observed, not a cause.** "Users are confused by the new paywall" is already an answer to a "why".
- **One problem.** Two problems means two chains.

Read it back to the room and get agreement before the first "why". A wrongly stated problem sends the whole analysis the wrong way.

**`review` mode** starts here, from the document: find the problem it says it solves, and state it as above. If the document only states a solution, ask "why do we need this?" upward until you reach a business problem with a number: lost revenue, churn, a missed target. If you cannot reach one, that is the first finding.

### Step 2: Ask "why", one step at a time (article, step 2)

Each "why" is asked about the **previous answer**, not about the original problem. Record every pair.

**Live** (the default): ask one question, wait, write the answer down, then ask the next. Never show all five questions at once. With several people, the article says to hear each person and record their answers. **(toolkit)** Ask the people closest to the work before the most senior person speaks, so the room does not anchor on the first opinion.

**`notes` mode** (meeting notes or a transcript): rebuild the chain from what was said. Mark a step the meeting skipped as `missing: [the question nobody asked]` rather than filling it yourself, and mark each place where the meeting **accepted an answer without evidence and moved on**: that is where a chain usually goes wrong.

Every answer passes these checks before the next "why":

| Check | From | If it fails |
|---|---|---|
| **Fact, not a guess.** It rests on data or on what happened | article | Ask "how do we know?" Point to a number, a ticket, a log or a user quote, or mark it `unverified` and add a check to the action list |
| **Answers this question.** It explains the previous answer, not the original problem | article | Ask again about the previous answer |
| **Reads back as a chain.** "[answer N] therefore [answer N−1]" makes sense | toolkit | A step is missing between them; insert it |
| **Process, not person.** "Nobody reviewed the paywall copy before release", not "An was careless" | toolkit | Rephrase as the step, rule or resource that let it happen. People are named as owners of a fix, not as causes |

### Step 3: Name what the room hasn't (toolkit)

After each answer, before the next "why", put **two or three other causes** for the same step on the table, ones nobody mentioned. Draw them from:
- **The data:** split the Step 1 metric by platform, app version, country, acquisition source and new vs returning users. A drop confined to one segment points somewhere the room's answer may not.
- **The calendar:** releases, experiments started or stopped, price changes, store featuring, marketing campaigns, OS releases, seasonality.
- **The knowledge base:** the playbook's known failure modes for this area.
- **The app's history:** earlier root causes and accepted risks recorded in the manifest notes.

For each one, the room either rules it out **with evidence** or keeps it as a branch (3a, 3b). Keep at most three branches; more than three means 5 Whys is the wrong tool.

Then check **coverage**: does the cause explain the whole size of the problem? If the paywall bug accounts for 0.3 of a 1.2-point drop, 0.9 is still unexplained. That remainder is a branch the room has not seen. Say it with the numbers.

Don't overdo it: alternatives that the data already rules out get one line ("Android is flat, so not a backend change"), not a debate.

### Step 4: Know when to stop (article)

Five is a guideline. The article says stop at four if the root is found, go to six or more if it isn't, and stop when the answers no longer add useful information. **(toolkit)** Concretely, stop when all hold:

- The cause is **inside the team's control**. "Apple changed the review rules" is a fact you design around, not a root.
- Fixing it would **prevent this problem and others like it**, not only this occurrence.
- One more "why" gives an answer nobody can act on: budget, the market, human nature.

If the chain ends at a person ("leadership allocated resources badly", the article's own example), take one more step: what process or information led to that decision? Fix that, so the next person in the role does not repeat it.

### Step 5: Fix the root (article, step 3)

A fix that is direct and concrete enough to start this week. **(toolkit)** For each:

| Field | Requirement |
|---|---|
| **Fix** | an action, not "be more careful" |
| **Owner** | one named person |
| **Due** | a date |
| **Proof it worked** | the signal that shows the problem stopped: the Step 1 metric, a ticket count, a checklist step that now exists |
| **Check on** | the date someone looks at that signal |

Keep a short-term symptom fix if needed (rollback, hotfix), labelled as such. The meeting is not done until the root has its own fix.

**`review` mode:** instead of fixes, say whether the document's solution addresses the root you reached, a symptom, or a different problem; and what the document would change if it aimed at the root.

### Step 6: Follow up (article, step 4)

Implement, then monitor the numbers and adjust. **(toolkit)**
- Create tickets in `~~project tracker` only when the PM approves the list.
- On the check date, compare the Step 1 metric. If the problem came back, the chain stopped too early or a link was a guess: re-open it from the weakest `unverified` step.
- Record the root where the next reader will look: `update_project_context` (a manifest note) or the document below. An assistant's private memory does not count (EVIDENCE.md, "a lesson goes where the next reader will look").

## Lens checks

What `/astra-mobile-review-board` runs on a document, in `review` mode. Each check is reported as **Pass**, **Blocking** or **Advisory** and cites the line it judged, the same as [CHALLENGE.md](../../CHALLENGE.md).

| # | Check | Blocking when |
|---|---|---|
| C1 | **The problem is stated** as a fact with a number and a time, not as a solution | No problem, only a solution |
| C2 | **The chain from problem to the proposed work holds**: each "why" is answered with evidence | A link rests on a guess the document presents as fact |
| C3 | **Alternatives were considered**: segments, calendar events, the playbook's failure modes (Step 3) | A cause the data points to is not mentioned at all |
| C4 | **Coverage**: the cause explains the size of the problem | The cause explains less than half the movement and the document claims it explains all of it |
| C5 | **The work aims at the root**, not the symptom | The document fixes a symptom and calls it the solution |
| C6 | **It matters to the business**: the link to `team.north_star` or revenue is stated | (Advisory only) |

## Output

Answer in the PM's language.

```markdown
# CEO lens: [problem, short]

**Date:** [YYYY-MM-DD] · **Who was there:** [names] · **App:** [slug]
**Problem:** [the Step 1 sentence, with its number and source]

## The chain
| # | Why? | Because | Evidence | Ruled out |
|---|------|---------|----------|-----------|
| 1 | Why [problem]? | [answer] | [link / number / quote, or `unverified`] | [alternatives and how each was ruled out] |
| … | | | | |

**Root cause:** [the last answer, as a process or rule that failed]
**Read back:** [root] → therefore [answer N−1] → … → therefore [problem]
**Coverage:** explains [x] of the [y] movement. [Unexplained remainder, if any, and the branch it opens]

## Fixes
| Fix | Owner | Due | Proof it worked | Check on |

**Symptom fix (temporary):** [if any]

## Open checks
- [each `unverified` answer, and how to verify it]
```

In `review` mode, replace *Fixes* with the *Lens checks* table and the verdict from Step 5.

Save to `./pm-docs/ceo-lens/<YYYY-MM-DD>-<slug>.md` and give the path. If the PM wants it in Confluence, ask which page to put it under, then follow steps 3–4 of *Filing a document* in [standards/README.md](../../standards/README.md): show the space, parent and title, and write only after the PM approves.

## Tips

- The commonest failure is a guess posing as an answer. One `unverified` step near the top makes everything below it unreliable.
- Write the chain on a shared screen as you go. People argue more honestly with a written sentence than with a spoken one.
- If the room keeps proposing solutions before the chain is done, park them in a "solutions later" list and keep asking.
- Five steps fit in 15–20 minutes. If it takes an hour, the problem statement is too broad: split it.
