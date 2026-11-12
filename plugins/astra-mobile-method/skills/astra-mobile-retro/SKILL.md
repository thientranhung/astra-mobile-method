---
name: astra-mobile-retro
description: Look back at a finished piece of work from the evidence it left, not from memory. What it set out to do against what happened, what was learned, which decisions and open points to record in the project knowledge base, and what to change in the playbook or the plugin. Use after a PRD is handed off, a release ships, an experiment has its result, or a quarter ends; or when the PM says "retro", "nhìn lại", "rút kinh nghiệm", "what did we learn".
argument-hint: "<what finished: a PRD, a release, an experiment, or 'quarter'>"
---

# Retrospective

> **Source.** Modelled on BMAD's epic retrospective (read the evidence, judge against the original
> goal, follow up the last retro's actions) **(toolkit)**. Bets at quarter end follow the CPO's
> End-of-Quarter Bet Review instead: `/astra-mobile-write-bet retro <bet>`.

Reply in the PM's language. Everything you save is English (team rule for the knowledge bases).

## 1. What finished, and its goal

Name the piece of work and find the documents that set its goal: the PRD's success metrics, the
experiment's hypothesis and expected impact, the release's scope, the stage's exit in
`../../setup/stages.json`. A quarter's bets: hand over to `/astra-mobile-write-bet retro` for each bet,
then come back for what cuts across them.

No written goal: say so. A retro without a goal can only list what happened.

## 2. Read the evidence

- The documents and their history: status now, what changed since they were approved (`git log`
  on the source folder).
- The project knowledge base: decisions, open points, issues and team questions raised during the
  work (`knowledge/` ledgers, or `kb/` in an older project).
- The result: the numbers the goal named. Use the skill that measures them
  (`/astra-mobile-experiment-analysis`, `/astra-mobile-metrics-review`, `/astra-mobile-first-product-analysis`)
  or ask the PM for them. A number nobody measured is reported as not measured, not estimated.
- The last retro for this app, if any: were its actions done?

## 3. Write it

```
# Retro: <what> · <date>
status: draft

Goal: <as written, with source>
Result: <measured against it, with source; or "not measured">
Verdict: met | partly met | not met | cannot tell

What helped / what got in the way: <each with evidence>
Last retro's actions: <done / not done, each>

To record (the PM approves each):
- Decision: <D-… draft for decisions.md, who decided, source>
- Open point closed or opened: <O-…>
- Learned: <one line each, worded so the team can reuse it>

Proposals:
- Playbook: <a change for the PM knowledge base admin, with the section>
- Plugin: <a skill or standard that misled or was missing>
Actions: <owner, what, by when>
```

No blame: name what happened and what the process allowed, not who.

## 4. Save and hand over

Save it in the project's source folder (`retros/<YYYY-MM-DD>-<topic>.md`) with `status: draft`, and
file it to Confluence by `../../standards/README.md` § Filing a document when the PM wants. Draft the
decision and open-point rows, but leave them for the PM to approve in the diff. Then the one next step:
`/astra-mobile-project-knowledge update`, so the team can read what was learned.
