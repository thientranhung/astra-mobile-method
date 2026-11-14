# The astra-mobile-method map

What `/astra-mobile-help` routes from. The stage list, each stage's documents, its exit and its
starter questions are in `stages.json`; this file says how they connect. Answer only from these two
files and the files you read; never from memory. Before you describe a skill or advise skipping one,
read its `SKILL.md`.

## Before anything: three things, in order

```mermaid
flowchart LR
  A["PM knowledge base signed in<br/>/mcp → astraler-knowledge"] --> B["App set up in this folder<br/>/astra-mobile-project-init &lt;slug&gt;"]
  B --> C["Project knowledge built<br/>/astraler-knowledge-init"]
```

1. **PM knowledge base.** Without it the skills do not know how Astraler works. It comes with the
   astraler-knowledge plugin, installed next to this one; `/astraler-knowledge-init` checks the sign-in and says how; the PM authenticates once
   (`/mcp` → `astraler-knowledge` → Authenticate, team key). Missing: that is the next step (install the plugin, or
   sign in), and nothing else is suggested until it is done.
2. **The app.** No `.claude/astraler-pm.json` in this folder: the next step is
   `/astra-mobile-project-init <slug>`.
3. **Project knowledge.** No `knowledge/` in this folder: say so in one line and point at
   `/astraler-knowledge-init --project <slug>`, but carry on: the PM can work without it, the team cannot read
   the work until a `push` batch is uploaded to Astraler knowledge.

## The main flow

```mermaid
flowchart LR
  DIS["discovery"] --> STR["strategy"] --> DEF["definition"] --> DES["design"] --> BUI["build"] --> LAU["launch"] --> GRO["growth"]
  GRO -. "next quarter, next feature" .-> DEF
```

An app is in one stage (`stage` in the manifest). A stage is done when its `exit` documents exist
with a final status. Then suggest moving on (`/astra-mobile-project-init <slug> fill` sets the stage).

## Picking the one next step

Look at the current stage's `documents` in `stages.json`, the project's own documents (the folders in
`knowledge/knowledge.yaml` `sources`, or `kb/kb.yaml` in an older project, else `docs/` and `pm-docs/`)
and the project knowledge base ledgers. Read each document's `status` through the project's
`status_map`. The first match wins:

1. **Something blocks the stage's exit.** An open high-severity issue (`issues.md`) or a contradiction
   in a document the exit needs: resolve it first. Name who decides.
2. **A document exists but is not final.** Getting it approved comes before anything new. A PRD in
   review beats a second PRD.
3. **The team is waiting.** Open rows in `questions.md`: answer them (`/astraler-knowledge-project`).
4. **A stage document is missing.** The first missing one in `documents` order, with its skill.
5. **Everything for the exit is final.** Suggest the next stage.

One step only. Then one line for what comes after it, and stop.

## On-ramps: something happened

When the PM describes a situation rather than a stage, `on_ramps` in `stages.json` maps it to a
skill ("a core metric dropped" → `/astra-mobile-metric-investigation`). These work in any stage
after launch.

## Match the situation

| The PM says | Skill | Because |
|---|---|---|
| "tôi mới", "bắt đầu thế nào", "giờ làm gì", "what next" | `/astra-mobile-help` | it reads where the app is |
| "Lumo dùng thử mấy ngày?", "viết bet thế nào?", any question | `/astraler-knowledge-search` (astraler-knowledge plugin) | asks both knowledge bases and keeps app facts apart from method |
| "viết PRD", "sửa PRD" | `/astra-mobile-write-prd` | the CPO's PRD template |
| "viết experiment", "thiết kế A/B test" | `/astra-mobile-write-experiment` | writing one, not reading results |
| "kết quả experiment", "A/B test thắng chưa?" | `/astra-mobile-experiment-analysis` | reading results |
| "review giúp tài liệu này", "party mode", "họp hội đồng" | `/astra-mobile-review-board` (`party` for a meeting) | every lens at once |
| "nhìn lại", "retro", a PRD handed off, a release shipped | `/astra-mobile-retro` | judges the work against its goal from the evidence |
| "có những skill nào?" | `/astra-mobile-help` | lists this stage's skills and the anytime ones |

## Anytime

`anytime` in `stages.json`: the guide, the two knowledge searches, the review board and its lenses
(CEO, CPO, data analyst), brainstorming, stakeholder updates, project setup. `maintainers` are for the
people who keep the plugin, not for PMs.
