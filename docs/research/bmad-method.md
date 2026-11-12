# BMAD Method: how it guides a user (research notes)

Date 2026-11-13. Source: local clone `~/Documents/5.GITHUB/_refs/BMAD-METHOD` at `e435a22` (read-only).
Paths are relative to that repo root. Paths prefixed `V6.12:` were read from the `V6.12` branch on
GitHub (`gh api .../contents/<path>?ref=V6.12`), not from the clone.

**Two lines, read both.** The clone is the **v7 preview alpha** (`skills/method/bmod-method/bmod.toml`
says `version = "6.13.0-next"`; `README.md` "V7 Preview Alpha"). The stable line is **v6.12**
(`README.md` "Stable: v6.12"). Most blog-level knowledge of BMAD (`bmad-help`, a CSV catalogue,
numbered phases) is v6. Each claim below is labelled v7 or v6.
- `workflow-init` is gone from both current lines: no skill or path of that name in the v7 clone
  or the V6.12 tree (838 paths, not truncated). `CHANGELOG.md:874,883` (6.0.0-Beta.1): `bmad-help`
  "replaces the alpha workflow-init and workflow tracking". Our draft
  `docs/proposals/astraler-pm-method.md` cites `workflow-init` as BMAD's first-run step; the current
  equivalent is `bmad setup` (§ 4).
- `bmad-help` was renamed `bmad` in v7 (`skills/core-tools/bmod-core-tools/retired.toml`:
  `renamed = [{ from = "bmad-help", to = "bmad" }]`).
- Phases: the draft's "Analysis → Planning → Solutioning → Implementation" matches V6.12's docs
  (`V6.12:docs/*/explanation/why-solutioning-matters.md`), but V6.12's catalogue already labels
  phases `plan`, `ship`, `anytime` (`V6.12:src/bmm-skills/module-help.csv`). v7 names analysis,
  planning, implementation, validation, and "They are not a mandatory sequence"
  (`skills/method/bmod-method/help/help.md:13`).

Short form: `help.md:NN` below means `skills/method/bmod-method/help/help.md`, the method module's help.

## 1. Structure: modules, phases, agents, workflows

| Unit | v7 shape | Evidence |
|---|---|---|
| Module | A folder of skills plus a **record** folder `bmod-<code>/` holding `bmod.toml`, `help/`, `roster.toml`, `retired.toml`, `migration-<n>.toml`. Modules: `core-tools`, `method`, `toolsmith`, `founder` | `skills/*/`, `docs/reference/module-files.md` |
| Phase | A label for the kind of help a skill gives, not a gate | `skills/method/bmod-method/help/help.md:13` |
| Agent (persona) | 6 named experts (Mary analyst, John PM, Sofia PO, Sally UX, Winston architect, Amelia dev), each a thin skill that adopts a persona and dispatches to a menu | `skills/method/bmod-method/roster.toml`, `skills/method/bmad-agent-pm/SKILL.md` |
| Workflow skill | Multi-step skill, split into step files (`bmad-build`, `bmad-code-review`, `bmad-walkthrough`) | `skills/method/bmad-build/` |
| Engine skill | One generic document coach, `bmad-facilitate`, runs every create/update/validate; agents only pass persona, templates, altitude and next steps | `skills/core-tools/bmad-facilitate/SKILL.md`, `skills/method/bmad-agent-pm/SKILL.md` § Calling the engine |
| Template | A markdown file whose frontmatter and HTML comments steer the coach (`facilitation_order`, `not_for`, `rubric`, `done when`, `next`) | `skills/method/bmad-agent-pm/assets/template-prd.md` |

The big v7 move: **personas no longer own workflows.** John has 3 menu items, all "call
`bmad-facilitate` with intent create|update|validate" (`skills/method/bmad-agent-pm/customize.toml`
`[[agent.menu]]`). Twelve PM document types are just templates in `bmad-agent-pm/assets/`.
About 50 v6 skill names collapsed into 15 method skills (`skills/method/bmod-method/retired.toml`).

**File layout of one skill:** `SKILL.md` (entry, ~20 lines for `bmad-build`), `workflow.md`,
`step-0N-<verb>.md`, `customize.toml` (defaults, "DO NOT EDIT"), `bmod.toml` (`[skill]` link to its
module), `assets/`, `references/`, `scripts/`, `evals/triggers.json` (`skills/method/bmad-build/`).

**Step files and why.** `skills/method/bmad-build/workflow.md` § WORKFLOW ARCHITECTURE: "Micro-file
Design", "Just-In-Time Loading: Only load the current step file", "NEVER load multiple step files
simultaneously", "ALWAYS halt at checkpoints". State is the plan file's frontmatter `status`; step 1
reads it and jumps: `draft` → step-02, `ready-for-dev`/`in-progress` → step-03, `in-review` →
step-04 (`step-01-clarify-and-route.md` § Intent check). So a step file is both context control
and a resume point. Step files are Jinja templates rendered per project by
`_bmad/scripts/render_skill.py` ("Render a skill's Markdown sources into an immutable project
snapshot", `skills/core-tools/bmad/scripts/render_skill.py:6`), so customization values are baked in
and branches not taken never reach the model.

The newer engine (`bmad-facilitate`) does **not** use step files: one 100-line SKILL.md plus
templates, resumable through an append-only `.memlog.md` per run folder
(`skills/core-tools/bmad/scripts/memlog.py:6`, "What is not logged is lost on resume",
`bmad-facilitate/SKILL.md` § Conventions). The authoring guide now prefers outcome over scripted
steps: "Write the Outcome, Not the Steps" (`docs/toolsmith/write-a-good-skill.md`).

## 2. Orientation: how "what's done / what's next" is decided

**v6.12: a CSV catalogue plus artifact scan.** `V6.12:src/core-skills/bmad-help/SKILL.md` reads
`_bmad/_config/bmad-help.csv`, assembled at install from each module's `module-help.csv`. Columns
(`V6.12:src/bmm-skills/module-help.csv` header):

```
module,skill,display-name,menu-code,description,action,args,phase,preceded-by,followed-by,required,output-location,outputs
BMad Method,bmad-prd,Create Edit and Review PRD,PRD,"Create a new PRD ...",,,2-planning,bmad-product-brief,,true,planning_artifacts,prd
```

- `phase` groups rows (`anytime` = always available); `preceded-by`/`followed-by` are soft order;
  `required=true` gates later phases.
- Completion: glob `outputs` under the resolved `output-location`, fuzzy-match to rows. "Treat a
  matching output as evidence that the skill started, not that it completed"; look for a final
  status marker; "When completion cannot be determined reliably, say so and ask".
- A `_meta` row points to the module's docs URL for general questions.
- Output: `[menu-code] Display name`, the skill name, args; "Show optional items first, then the
  next required item"; "Feel oriented, not overwhelmed ... don't dump the entire catalog"; offer to
  run the single clear next skill; "Recommend running each skill in a fresh context window".

**v7: prose help per module, state read from the artifacts themselves.** No catalogue, no state file.
- `skills/core-tools/bmad/SKILL.md`: every help answer "comes from the installed modules' own help,
  never from memory of BMad or inference from skill names". It runs
  `scripts/knowledge.py --content`, which returns JSON with keys `skills`, `documents` (each module's
  `help/help.md` in full), `topics` (other `help/*.md`, path only, never text), `templates`,
  `migrations`, `problems` (`skills/core-tools/bmad/scripts/knowledge.py:95-132`).
- `skills/core-tools/bmad/references/help.md` § 1: read `core.output_folder` and
  `core.active_initiative` from config, read the active `initiative-<slug>.md` and relevant
  `epic-<slug>.md`, list the `<type>-<slug>/` folders and match them against outputs the module help
  names. "A match shows a skill ran, not that its work is finished; ask when it matters."
- The module help (`skills/method/bmod-method/help/help.md`) carries the routing: a Mermaid
  decision tree keyed on the state of the spec ("Every 'what next' is answered by the state of the
  spec at its altitude", line 41), a **"Match the situation"** table (user phrase → skill → because,
  lines 94-111), a one-line-per-skill table with what each **writes** (lines 113-135), and a
  "More detail" table of topic files read only when the question is about that subject (lines 17-37).
- Status lives in frontmatter: plan `status` (`draft` … `built`, `done`), epic `refined: true|false`,
  run documents `status: draft|final` (`tools/ticket-tree-rules.md` § Status;
  `bmad-facilitate/SKILL.md` § Close). `tickets.py next` groups tickets into `ready_to_refine`,
  `ready_to_start`, `in_progress`, `blocked` with `waiting_on`
  (`skills/method/bmad-agent-po/scripts/tickets.py:582-605`).
- Rule: "Mid-path, recommend the next unfinished step of the route the user is on, not a restart"
  (`help.md:91`). "Recommend the smallest path that safely fits the work; never march the user
  through every skill" (`help.md:7`).

## 3. Hand-off at the end of each workflow

- `bmad-build` step 5: one-to-two-sentence summary, then "Offer applicable next actions in one short
  line" (PR, `bmad-walkthrough`, another change), then a customizable `on_complete` hook
  (`skills/method/bmad-build/step-05-present.md`).
- Agents pass their **next steps** to the engine at call time, so the coach names them at Close:
  "Sofia writes the initiative's Requirements from it ... `bmad-architecture` ... comes after Sofia
  ... the `bmad` skill gives the authoritative route" (`bmad-agent-pm/SKILL.md` § Calling the engine;
  `bmad-facilitate/SKILL.md` § Close "name the caller's next steps").
- Templates carry their own `<!-- next: ... -->` (`template-prd.md`: "the PRD is revisited after each
  epic lands").
- Each skill's "what next" in the module help table ("Next: talk to Sofia ... Recommend that first",
  `help/planning-skills.md` § bmad-architecture).
- Cross-skill hand-off and return: a planning skill with no active initiative hands off to `bmad`,
  and "A skill that handed off here continues its own work when this ends"
  (`skills/core-tools/bmad/references/initiative.md`).
- A skill that needs setup and finds none offers `bmad setup` rather than failing
  (`bmad-build/SKILL.md`, `bmad-agent-pm/SKILL.md` step 1).

## 4. Install, first run, project state

- Install (v7): `npx skills add .../skills/core-tools --skill '*'` then `.../skills/method`
  (`docs/start/install-bmad.md`). Then ask the `bmad` skill for `bmad setup`.
- Setup = check, report, fix in one flow; `--status` writes nothing; first install goes straight to
  fix (`skills/core-tools/bmad/references/setup.md` § 1-2). Config questions are declared per module
  as `[[bmod.config_questions]]` (`key`, `prompt`, `default`, `scope = team|user`) and asked "in order,
  and no others" (`docs/reference/module-files.md`; `setup.md` § Config).
- Default config is two keys: `project_name`, `output_folder = "{project-root}/_bmad-output"`
  (`skills/core-tools/bmad/assets/config.template.toml`). Personal answers go to
  `_bmad/custom/config.user.toml`, which must be git-ignored (`setup.md` `custom_gitignore`).
- Project state = an **active initiative pointer** (`active_initiative` in `config.user.toml`) plus
  the folder tree `{output_folder}/initiative-<slug>/` with `<type>-<slug>/<type>-<slug>.md`
  documents and a `tickets/` breakdown (`references/initiative.md`; `help.md:115`).
- `bmad status` doubles as "what to run next" (`README.md`). Updates: `bmad setup` again; renamed
  skills' customizations move automatically and retired names are never reused
  (`skills/method/bmod-method/retired.toml` header).

## 5. Naming conventions

- Every skill is `bmad-<name>`; the validator enforces `^(?:bmad|bmad-[a-z0-9]+(?:-[a-z0-9]+)*)$`
  (`tools/skill-validator.md` SKILL-04). Module records are `bmod-<code>` with the fixed description
  "Required bmod metadata. Never invoke this skill." so they never steal a trigger (SKILL-06).
- Personas are `bmad-agent-<role>`; workflow skills are noun or verb (`bmad-build`, `bmad-ux`,
  `bmad-architecture`). Earlier names with a module infix (`bmad-bmm-create-prd`) and verb-noun names
  (`bmad-create-epics-and-stories`) were retired (`skills/method/bmod-method/retired.toml`).
- Agent menu codes are short caps (`CREATE`, `UPDATE`, `VALIDATE`), scoped to the agent; the same
  code means different things per agent (`docs/reference/skills-and-agents.md` § Agents).
- The description is the trigger: "a five-to-eight-word summary ... then `Use when the user says`
  with the quoted phrases"; `Not for ...` only when a neighbour steals requests
  (`docs/toolsmith/write-a-good-skill.md` § Make the Description the Trigger). Triggers are tested:
  `evals/triggers.json` holds `{query, should_trigger}` pairs per skill
  (`skills/method/bmad-agent-pm/evals/triggers.json`).
- Learnability comes from **few entry points**: the README teaches two names, `bmad` (ask anything,
  setup, status) and `bmad-build` (do a change); agents are reached by name or role when wanted
  (`README.md`, `docs/start/build-your-first-change.md`, `help.md:100-102`).

## 6. Introducing the catalogue to a newcomer

- First-run tutorial uses one skill only (`bmad-build` on a kata), then "/bmad Explain what
  bmad-build just did" (`docs/start/build-your-first-change.md`).
- Agents never show a menu up front. "No request: say in one line that you create, update and
  validate planning documents, and wait"; "When the user asks what you can do, show the menu as a
  numbered table of `Code` and `Description`" (`bmad-agent-pm/SKILL.md` step 8). Sofia has "no menu
  is shown" at all; phrases dispatch to capabilities (`help.md:100`).
- Each agent's first message carries one line naming three escape hatches: party mode, advanced
  elicitation, and `bmad` for questions (`bmad-agent-pm/SKILL.md` step 6).
- Reference tables, not lists: skills grouped by phase with "For" and "Writes" columns
  (`help.md:117-135`); a "Who reviews what" matrix (`help.md:139-144`); agents with codes
  (`docs/reference/skills-and-agents.md`).
- Docs are organised by **user goal**, not by skill: `docs/plan/choose-a-planning-path.md`,
  `docs/build/build-a-change.md`, `docs/existing-codebases/...`.

## 7. Checklists, quality gates, elicitation, small context

**Quality gates**
- Readiness standard in the workflow itself: "Ready for Development" = Actionable, Logical, Testable
  (Given/When/Then), Complete, Sufficient, Coherent (`bmad-build/workflow.md`).
- Rubrics are short and shared: 5 dimensions rated strong/adequate/thin/broken, then the template's
  `done when` lines (`bmad-facilitate/references/rubric-planning.md`, `rubric-general.md`).
- Review = parallel subagents: a rubric walker, a **fresh reader given only the document** ("what it
  would still need answered to use it"), plus configured reviewers; each writes `review-<lens>.md`
  and returns only verdict + top findings + path (`bmad-facilitate/SKILL.md` § Review).
- Stakes scale everything: hobby, internal, pitch, publication, launch, regulated; at hobby stakes a
  section is one line and review is light (`bmad-facilitate/references/guidance-planning.md`).
- Status gates: no skill moves a ticket past `built`; only the user marks `done`
  (`tools/ticket-tree-rules.md` § Status). A document stays `draft` while a blocking open question
  remains (`bmad-facilitate/SKILL.md` § Close).
- Set-level checks (coverage of every requirement id, no dependency cycles) in
  `skills/method/bmad-agent-po/references/validate-checks.md`.

**Elicitation and questioning**
- Brain dump first, "anything else?", then read back purpose, reader and stakes; then choose
  coaching (one question at a time, max two asks per message) or fast path (one batch: every missing
  required input, topped up to three with its own high-impact questions; draft everything, log
  defaults as assumptions, walk them after)
  (`bmad-facilitate/SKILL.md` § Facilitation).
- "Ask only what only the user knows"; research the rest via subagents. "Nothing goes in as the
  user's that they did not say or accept"; a yes to a group "accepts nothing" (§ Scale and writing).
  Inline tag `[ASSUMPTION: ...]` is the only tag (`guidance-planning.md`).
- Progress line on every question: `PRD · 6 of 24 done · open: Non-goals, MVP scope`
  (`bmad-facilitate/SKILL.md` § Progress).
- `bmad-advanced-elicitation`: cold subagent readers apply named critique methods from
  `assets/methods.csv` (`num,direction,method_name,description,form,tier,aliases`), then one merged
  revision the user accepts by number (`skills/core-tools/bmad-advanced-elicitation/SKILL.md`).

**Keeping context small**
- "SKILL.md is read on every run ... A plain skill's entry aims near 800 tokens, and an agent's near
  1,200"; references one level deep, named only when their branch is reached
  (`docs/toolsmith/write-a-good-skill.md` § Load Only What a Run Needs).
- Help topics listed by path only (`knowledge.py` docstring); templates listed by id and
  description, loaded only once chosen (`bmad-facilitate/SKILL.md` § Choose the template).
- "The ticket is the spec": downstream skills read the ticket, never re-read its sources
  (`help.md:9`). Plan target 900-1,600 tokens (`bmad-build/workflow.md` § SCOPE STANDARD). Input
  ceiling ~40 pages, condense first (`docs/plan/choose-a-planning-path.md`).
- Project rules block kept tiny: "Extra context is a cost"; "When the evidence supports ten lines,
  ten lines is the deliverable" (`docs/existing-codebases/theory-of-project-context.md`).
- Scripts for anything with one right answer (status, ids, counts), prose for judgment
  (`write-a-good-skill.md` § Use Scripts).

## 8. For `astraler-mobile-pm`: copy, adapt, skip

**Worth copying**

| BMAD pattern | Where it lands in our plugin | Why |
|---|---|---|
| One help skill that reads **module-authored prose help** (routing diagram + "Match the situation" table + one line per skill with what it writes) and is told never to answer from memory | `/astra-mobile-help` reading a `setup/help.md`, routed by `setup/stages.json` | v7 dropped the CSV for prose because routing needs "because" reasons; our stages already carry `goal`, `skills`, `exit` |
| State from artifacts, not a state file; "a match shows it ran, not that it finished; ask" | Scan `./pm-docs/<type>/` and the project knowledge base for documents and their `status`; `project.json` `stage` + `waiting_on` stay the only stored state | We already store `stage`; a second tracker would drift |
| `status: draft|final` in every document's frontmatter, written only at close | Our document skills (`write-prd`, `write-bet`, `write-experiment`) | Lets help tell "started" from "done" cheaply |
| Recommend one next step, mid-route not restart, smallest path, offer to run it in a fresh context | `/astra-mobile-help` answer shape (already in our draft § 4) | Matches v6 "oriented, not overwhelmed" |
| Each document skill ends with one line of next steps, passed in rather than hardcoded where possible | End of each `astra-mobile-*` document skill; next steps per stage in `stages.json` | `bmad-build` step 5; engine Close |
| Few named entry points in onboarding: help, init, one doing skill | Session hook text and init's closing message | `README.md` teaches only `bmad`, `bmad-build` |
| Menu only on request; one line of escape hatches on first message | Session hook: "ask `/astra-mobile-help` anytime" | Avoids dumping 43 skills |
| Description = summary + `Use when the user says '...'`, tested with `evals/triggers.json` | Validator rule + a trigger eval set for our 43 descriptions | 43 skills will steal each other's triggers |
| Rubric = 5 short dimensions + the template's `done when`; fresh-reader review subagent | `standards/<type>/quality-bar.md` stays the CPO's; add a fresh-reader pass in the review step | Cheap, catches missing context |
| Stakes scale depth (hobby → regulated) | Stage-aware depth: pre-launch docs lighter | Our `pre_launch` flag already exists |
| Brain dump → read-back → coaching or fast path; ask only what only the PM knows; `[ASSUMPTION]` tags | Document skills' questioning sections | Directly applicable to PRD/bet drafting |
| Progress line `PRD · 6 of 24 done · open: ...` | Long document skills | Low cost, high orientation |
| Retired-name list with renames | A `retired` list in the plugin, used by the validator | We will rename skills during the redesign |

**Not worth copying**

| BMAD pattern | Why not |
|---|---|
| Named personas (Mary, John, Sofia) and party mode | Our CLAUDE.md rule: lenses are named by role, never by person (`astra-mobile-ceo`, `-cpo`, `-da`) |
| `_bmad/` runtime, `uv run` script layer, Jinja-rendered snapshots (`render_skill.py`), `customize.toml` merge layers | Heavy; our per-app config is one MCP-managed `project.json`; a plugin update already replaces skills |
| Ticket tree (`initiative/epic/story`, `tickets.toml`, `tickets.py`) | Delivery tracking is the project tracker's job for us; PMs file in Confluence via `standards/registry.yaml` |
| Hard step-file discipline ("NEVER load multiple step files") | Fits code builds with resume points; PM documents resume better from the draft plus a log, as `bmad-facilitate` itself now does |
| v6 CSV catalogue with `preceded-by`/`required` gates | BMAD itself replaced it; phases are not gates for PMs either |
| One generic engine skill for all documents | Tempting, but our PRD/bet/experiment skills encode distinct CPO documents and rubrics; merging them would blur the "only those documents are sources" rule |
| Module install via `npx skills`, migrations TOML | We ship one Claude Code plugin; the session hook replaces setup checks |
