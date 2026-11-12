# Plugin audit: astraler-mobile-pm against BMAD and Matt Pocock's skills

Date 2026-11-13. Read-only audit of `plugins/astraler-mobile-pm/` (paths below are relative to it
unless they start with `docs/` or `CLAUDE.md`). Yardsticks: `docs/research/bmad-method.md`,
`docs/research/mattpocock-skills.md`, and the draft `docs/proposals/astraler-pm-method.md`.
The problem it addresses: a new PM installs the plugin and does not know where to start, what comes
next, or which skill to use.

**Count.** 42 `skills/*/SKILL.md`, 1 command (`commands/astra-mobile-brainstorm.md`) and 1 agent
(`agents/astra-mobile-kb-keeper.md`): 44 entries. The brief said 43 skills, which matches 42 skills plus
the command; `README.md:4` and `CLAUDE.md:8` say "42 skills and 1 command", which is correct.
Total skill text is about 580k characters (~145k tokens). Descriptions, which are always loaded,
come to about 15k characters (~3.8k tokens).

**Evidence levels.** I read every frontmatter, every heading list, every closing section, and these
bodies in full or in large part: `project-init`, `write-prd` §8-10, `write-bet` §8, `write-experiment`
§6, `knowledge-search`, `idea-evaluation` header, `hooks/session_start.py`, `setup/stages.json`,
`setup/pm-assistant.md`, `standards/README.md`, `standards/registry.yaml`. Overlap claims marked
*(headings)* rest on headings and "When not to use" lines only, not a body comparison.

## 1. Inventory

Legend. **Stage**: from `setup/stages.json` (dis, str, def, des, bld, lau, gro; `-` = none).
**Inv**: M = model-invoked. No file sets `disable-model-invocation`, so all 44 are M.
**Desc**: U = says when to use, as situations; Q = includes quoted user phrases; **N** = no
"Use when"; L = more than 500 characters. **Next**: 1 = one next step, or one per outcome
branch; L = a list of 3-6 options; `-` = no closing next step. **Artifact**: chat = shown in the
conversation only, nothing saved; pd = `./pm-docs/<type>/`; CF = Confluence, filed through
`standards/README.md` § Filing; mf = writes facts to the manifest (`update_project_context`).
**Status**: whether the saved artifact carries a status the next skill can read.

| Skill | Lines | Stage | Desc | Next | Artifact | Status |
|---|---|---|---|---|---|---|
| ab-test-analysis | 133 | - | U | L (:119) | chat, mf | no |
| activation-audit | 227 | - | U | L (:208) | chat, mf | no |
| app-review-analysis | 135 | lau | U | L (:113) | chat; store replies | no |
| aso-keywords | 109 | dis, lau | U | L (:95) | chat | no |
| audit-skills | 147 | - | U | L (:132) | chat (maintainer tool) | n/a |
| build-metric-tree | 152 | - | U | L (:139) | chat | no |
| campaign-audit | 220 | - | U | L (:206) | chat, mf | no |
| ceo | 175 | str, gro | U, L | L (:117) | pd/ceo-lens (optional) | no |
| competitive-brief | 319 | dis, str | U | L (:105) | chat | no |
| cpo | 100 | - | U, L | - (lens; returns to caller) | pd/cpo-lens (optional, :100) | no |
| da | 97 | - | U, L | - (lens) | pd/da-lens (optional, :97) | no |
| data-taxonomy | 600 | def, des, bld | U | L (:577) | xlsx, pd/data-taxonomy | no |
| diagnose-acquisition | 182 | - | U | L (:167) | chat, mf | no |
| diagnose-monetization | 192 | - | U | L (:176) | chat, mf | no |
| experiment-analysis | 347 | gro | U | L (:329, :333) | chat; fills the experiment page's Results | no |
| feature-health-check | 248 | - | U | L (:235) | chat, mf | no |
| first-product-analysis | 275 | lau | U | L (:258, :262) | chat | no |
| growth-strategy-canvas | 384 | str | U | L (:360) | chat | no |
| idea-evaluation | 280 | str | U | L (:266) | chat | no |
| knowledge-search | 72 | dis | U | - | none | n/a |
| lean-business-case | 227 | str | **N** | L (:212) | chat | no |
| metric-investigation | 333 | gro | U | L (:319) | chat, mf, tracker tickets | no |
| metrics-review | 152 | gro | U | L (:133) | chat, mf | no |
| opportunity-map | 189 | dis | U | L (:175) | chat | no |
| outcome-breakdown | 205 | - | **N** | L (:191) | chat, mf | no |
| pre-mortem | 145 | def, des, bld | U | L (:131) | chat (Tip :145 says "Save the document", but no step saves it) | no |
| project-init | 603 | des | **N** | 1 (:554) | manifest + `.claude/astraler-pm.json` | stage/waiting_on |
| project-kb | 161 | - | U, L | 1 (:52, no-arg mode) | `kb/`, KB Worker | yes (`status:`) |
| release-notes | 97 | bld, lau | U | L (:84) | chat | no |
| retention-deep-dive | 217 | - | U | L (:204) | chat, mf | no |
| review-board | 117 | def, des | U, L | - (ends with the CHALLENGE block, :111) | pd/review-board | no |
| roadmap-update | 274 | - | U | L (:95) | chat | no |
| sprint-planning | 136 | bld | U | - (offers to share, :87) | chat | no |
| stakeholder-update | 373 | - | U | - | chat | no |
| sync-standards | 108 | - | U | 1 (:94) | `standards/` (maintainer tool) | `status: synced` |
| synthesize-research | 272 | - | U | L (offers, :115-117) | chat | no |
| triage-brief | 157 | dis | U | 1 per decision (:143) | chat | no (decision only in chat) |
| user-persona | 201 | def | U | L (:186) | chat | no |
| weekly-report | 323 | lau, gro | U, **Q** | - (offers to publish/schedule, :225, :307) | HTML file | no |
| write-bet | 295 | gro | U | 1 (:274) | CF/pd type `bet` | Now/Next/Future (:235-246) |
| write-experiment | 311 | bld, gro | U, L | 1 (:282, :301) | CF/pd type `experiment` | none named (:154-163) |
| write-prd | 437 | def, des | U, L | 1 (:404-421) | CF/pd type `prd` | Drafting / Ready for dev / Handed off (:359-399) |
| brainstorm (command) | 384 | - | summary only | L (:109, :342) | chat | no |
| kb-keeper (agent) | 78 | - | L | n/a (called by project-kb) | `kb/` cards | yes |

What the table shows:
- **Triggering.** Only `weekly-report` quotes user phrases. Four entries have no "Use when"
  (`lean-business-case`, `outcome-breakdown`, `project-init`, `brainstorm`). Eight descriptions run
  over 500 characters. All are English, while the hook tells the model to reply in the PM's language
  (`hooks/session_start.py`, "PM language"). BMAD's rule is "summary + `Use when the user says`" with
  quoted phrases, tested by `evals/triggers.json` (`bmad-method.md` §5). We have no trigger evals.
- **Next step.** 6 entries end with one next step. 27 end with an options list. 9 have none.
- **State.** Only 4 skills save something with a readable status (`write-prd`, `write-bet`,
  `project-kb`, `project-init`). Every discovery and strategy document stays in chat
  (`triage-brief`, `opportunity-map`, `growth-strategy-canvas`, `lean-business-case`, `idea-evaluation`),
  even though `stages.json:10,18` makes a triage brief and a lean business case the stage exits.
  A help command cannot see that those exits were met.

## 2. Overlaps, merge candidates, orphans

| Pair or group | Evidence | Verdict |
|---|---|---|
| `ab-test-analysis` / `experiment-analysis` | Each points at the other in its "When not to use" (`ab-test-analysis:15`, `experiment-analysis:15`). Both are `used_by` of type `experiment` (`standards/registry.yaml:55`). ab-test is "the lightweight" version of "the same statistics". *(headings)* | **Merge.** Make ab-test a quick mode of experiment-analysis. |
| `metrics-review` / `weekly-report` / `first-product-analysis` | All three read the same scorecard at different depths. Boundaries are written down (`metrics-review:23`, `first-product-analysis:33`). *(headings)* | Keep, but route only one per stage: first-product-analysis at launch, weekly-report in growth. |
| `outcome-breakdown` / `weekly-report` Step 6b | weekly-report 6b says "Follow `/astra-mobile-outcome-breakdown` Steps 0 → 3" (`weekly-report:126-131`). Nothing else routes to outcome-breakdown. | Keep as a step weekly-report calls. Leave it out of the stage map. |
| `idea-evaluation` / `triage-brief` / `lean-business-case` | idea-evaluation says it is "Not a PM Workflow stage … inside a product that already exists" (`idea-evaluation:7-9`), yet `stages.json:16` lists it under **strategy** (new app, pre-launch). Its description also claims "building a business case for stakeholders", which is lean-business-case's job. | **Fix the stage map:** remove idea-evaluation from strategy and put it on a growth on-ramp. Trim its description. |
| `stakeholder-update` / `sprint-planning` / pm-assistant "standup", "retro" | stakeholder-update carries Meeting Facilitation for stand-up, sprint planning and retro (`stakeholder-update:299-361`). `pm-assistant.md` QUICK COMMANDS routes "retro" and "standup" to plain formats. | Cut the facilitation section (see §4). |
| `roadmap-update` / `write-bet` | roadmap-update reuses the bet's ICE on purpose (`roadmap-update:165-177`), but uses **Now/Next/Later** (`:3`, `:62`) where the CPO's Bets and Roadmapping v2 uses **Now/Next/Future** (`write-bet:9`, `:240-246`). | Align the vocabulary to the CPO document. |
| `knowledge-search` / `project-kb ask` | Two entry points for "ask a knowledge base" (`knowledge-search:9-12`). The draft already plans one search across both (`astraler-pm-method.md`, step 4). After the rename (§6), the names `knowledge-search` and `project-knowledge` will be easy to confuse. | Merge into one ask entry that answers in two labelled parts. |
| `ceo` / `cpo` / `da` / `review-board` | By design: the lenses plus a board that runs them all (`lenses/registry.yaml`). | Keep. Don't list cpo or da in stages. |

**No stage and no clear entry point.** These are in no stage, not in QUICK COMMANDS
(`pm-assistant.md:204-247`), and are reached only through other skills' "When not to use" lines or
optional follow-ups: `build-metric-tree`, `campaign-audit`, `diagnose-acquisition`,
`diagnose-monetization`, `outcome-breakdown`. In QUICK COMMANDS but in no stage:
`activation-audit`, `retention-deep-dive`, `feature-health-check`, `roadmap-update`,
`stakeholder-update`, `synthesize-research`, `ab-test-analysis`, `brainstorm`. That table is never
injected into a session (§5), so for a new PM all 13 are reachable only through their descriptions.
Two maintainer tools (`sync-standards`, `audit-skills`) sit in the PM's skill list alongside the rest.

## 3. Gaps on the main flow, per stage

| Stage | What is missing |
|---|---|
| discovery | No playbook in the PM knowledge base ("discovery triage brief" → no usable hit, `astraler-pm-method.md` test table). `synthesize-research` and `brainstorm` fit here but are not listed. Nothing plans interviews or research. The exit, "A triage brief the team agrees to take further" (`stages.json:10`), has no saved artifact or status to check against. |
| strategy | `idea-evaluation` is in the wrong place (§2). The exit "A GO on the lean business case" (`stages.json:18`) is never recorded: lean-business-case writes nothing and has no "Use when". There is no business-case playbook in the PM knowledge base either ("lean business case go/no-go" → no usable hit). |
| definition | Covered (persona → PRD → taxonomy → pre-mortem → review-board). Gap: `user-persona` needs `synthesize-research` first (`user-persona:18`), and that skill is in no stage. |
| design | The skills listed are the definition skills again, plus init (`stages.json:32`). No skill checks Figma against the PRD or hands over the design. QUICK COMMANDS points to `/design-critique` (`pm-assistant.md:241`), which comes from another plugin that may not be installed. |
| build | The exit includes "events verified on the development environment" (`stages.json:42`). `da` mentions QA on the development environment as a governance step (`da:61`), but no skill or mode runs that check. I am unsure whether `data-taxonomy` Mode D (`:407`) can point at a development project. There is no launch-readiness or store-submission checklist. |
| launch | Release notes, ASO, reviews and first analysis are covered. Missing: a submission checklist, and store-listing edits (the server has `update_app_store_metadata`, but no skill in the launch list uses it). `stakeholder-update` (the launch announcement) is not listed. |
| growth | `exit` is empty (`stages.json:58`). On-ramps are undefined: a metric dropped, reviews piling up, a stakeholder asking for status, revenue flat. The diagnostic set (`diagnose-*`, `retention`, `activation`, `feature-health`, `campaign-audit`, `build-metric-tree`, `roadmap-update`, `app-review-analysis`) is not attached to any trigger. Matt's router shape ("main flow + on-ramps + standalone", `mattpocock-skills.md` §2) fits this stage exactly. |
| all stages | No router (`/astra-mobile-help`), and nothing reads the project's state from its artifacts (BMAD v7 `help.md` §1, `bmad-method.md` §2). |

**Wrong routing found.** "experiment" routes to `experiment-analysis` (`pm-assistant.md:225`), but
writing an experiment is `write-experiment`. `diagnose-monetization:179` says "design it with
`/astra-mobile-experiment-analysis`" and `metric-investigation:323` says "A/B test for fix with
`/astra-mobile-experiment-analysis`". Both should name `write-experiment`.

## 4. Size and context

**Far over size.** BMAD's targets are an entry near 800 tokens (`bmad-method.md` §7). Matt's median
is about 70 lines, and his largest skill is 170 (`mattpocock-skills.md` §1).
- `project-init`: 603 lines, about 11.4k tokens. The branches that should be disclosed:
  - Figma modes and discovery (Steps 3-5b, `:264-337`).
  - Analytics, revenue instrumentation, tracking migration, currency test and static figures. This block is inside Step 3, `:132-194`, and a pre-launch app never needs it.
  - The App Store Connect key walk-through (`:140-150`).
  - Step 9b, connecting the project knowledge base (`:489-524`).
  - Refresh and fill semantics (`:580-597`).
- `data-taxonomy`: 600 lines, about 10.6k tokens. It has four modes (A `:121`, B `:339`, C `:388`, D
  `:407-529`). Each run uses one of them, so each mode should be its own reference file.
- `write-prd`: 437 lines, about 6.8k tokens. It is the CPO's documents and rubric, so it may stay
  long, but the template and review pass could be disclosed.
- `weekly-report` (5.7k tokens), `write-experiment` (5.0k; its Amplitude setup `:164-281` is an
  optional branch), `metric-investigation`, `campaign-audit`, `experiment-analysis` (~4.7-4.9k each).

**Generic text the model already knows.** This text came over from the Anthropic fork. It is "no-op"
material in Matt's pruning terms (`mattpocock-skills.md` §6.7):
- `competitive-brief:114-306`: landscape mapping, win/loss, trend frameworks. About 190 lines.
- `roadmap-update:102-263`: RICE, MoSCoW, dependency and capacity primers. About 160 lines.
- `stakeholder-update:206-361`: RAG status, ROAM, ADR format, meeting facilitation. About 155 lines.
- `synthesize-research:119-259`: thematic analysis, affinity mapping, survey basics. About 140 lines.

Together that is about 650 lines, which can go with no loss of team-specific content. Body
read at heading level only; check each section for a team rule before cutting.

**Text repeated across skills.**
- The EVIDENCE pointer line is in 34 skills, and the CONNECTORS pointer line in 29 (exact duplicate
  lines). Both restate MANDATORY RULE 5, which the hook already injects (`pm-assistant.md:3-25`).
  Each is one line, so this costs little, but it is sediment.
- The "If the manifest has no analytics section … ask, persist, `fill`" block, plus the Amplitude
  connector line, is about 9 lines in each of 10 skills (`metrics-review:31-37` and nine others).
  It restates MANDATORY RULE 1 and is the right place for one shared reference file. It also asks
  the PM for an analytics id, which the stage rule forbids before `launch` (`session_start.py`
  pre-launch line). That rarely bites, because these skills are growth skills.
- `weekly-report:321-323` has its own Language section ("Reply in the same language the user
  used"). That contradicts the hook's PM-language rule, under which a chosen Vietnamese PM is
  answered in Vietnamese whatever they paste.
- Filing steps are already shared through `standards/README.md` § Filing. That is good, and it
  should be extended to the chat-only document skills (§1).

**Intake questions: is one shared interview primitive enough?**

I counted 20 entries with an intake heading ("Gather", "Ask", "Capture", "Scope", "Determine",
"Understand"). Matt's note counted 15 (`mattpocock-skills.md` §7.4, "contents not yet compared").
I read the intake sections themselves. They split into four kinds:

| Kind | Skills | What the section holds | Verdict |
|---|---|---|---|
| A. Ask before drafting a CPO-standard document | `write-prd:137-190`, `write-bet:101-138`, `write-experiment:66-102` | Two parts: (1) the **same rules**, restated in each file: "Do not draft yet", one message, numbered questions, "six at most", a half-sentence on why, skip what is answered, one follow-up round, an **Assumptions** block when "just draft it"; (2) a **numbered list of six questions** tied to the sections of each CPO template | Part 1 duplicates `CHALLENGE.md:33-58` (§1 "Ask before drafting"), the primitive we already have, and should become a pointer (about 6 lines × 3). Part 2 **must stay** in each skill: each question names a template section ("*Targeting* asks Where, Who, When and Size", `write-experiment:93`) |
| B. Field lists for documents outside those standards | `triage-brief:26-33`, `lean-business-case:27-37`, `user-persona:22-36`, `synthesize-research:26-43`, `competitive-brief:26-34`, `roadmap-update:25-60`, `stakeholder-update:24-40` | "Ask the user to provide …" bullet lists of fields, with no cap, no why-line and no Assumptions block. None links `CHALLENGE.md` (only `ceo`, `cpo`, `review-board` and the three `write-*` skills do) | **Good candidates.** Point each to `CHALLENGE.md` §1 and turn the field list into two to four questions that would change the document. The question content stays per skill. The rules come from the primitive |
| C. Data gathering, not an interview | `metrics-review:54`, `ab-test-analysis:47`, `app-review-analysis:28`, `aso-keywords:26`, `release-notes:26`, `sprint-planning:64` | Which connector or tool to pull from, and what to ask only when nothing is connected | Not an interview, so a primitive does not apply. The repeated "check the manifest first" is already MANDATORY RULE 1 (`pm-assistant.md:5`); trim it there (§4, analytics block) |
| D. A method of its own | `ceo:60` (5 Whys: one question at a time, each about the previous answer, fact checks per step), `brainstorm:46` (thinking partner), `project-init:92-262` (setup wizard), `cpo:50` (review questions, not intake) | Each has deliberately different questioning rules. The CEO lens says "Never show all five questions at once", which is the opposite of batching | **Must stay specific.** `project-init` should follow Matt's setup pattern instead (§7 #5) |

**How this compares to `grilling`.** `CHALLENGE.md` §1 already covers most of `grilling`
(`mattpocock-skills.md` §5):

| `grilling` | `CHALLENGE.md` §1 |
|---|---|
| Facts are the agent's job | "Check what you already have first" |
| Each question carries a recommended answer | "Name what you'd assume" |
| Questions come in rounds | Questions are batched |
| Runs until the frontier is empty | Capped at "at most twice" |

That cap is a deliberate choice. It is ours, not the CPO's, and Matt's repo explicitly refuses
question caps (`.out-of-scope/question-limits.md`, cited in `mattpocock-skills.md` §5).

`grilling` covers two things we don't have:
- **The frontier as a done-condition.** List what is still open, and finish when it is empty.
- **"Word each question so that 'yes' accepts your recommended answer."**

Both would make questions easier for a PM writing in their second language.

**Recommendation.** Don't add a new interview skill. Make `CHALLENGE.md` §1 the single primitive:
- Add the frontier and the "yes accepts" wording to it.
- Replace the restated rules in kind A with a one-line pointer.
- Point kind B skills at it.
- Leave kinds C and D alone.

A plain file is enough here. Matt's rule is that reference several skills share lives in a plain
file or in the skill that owns it (`mattpocock-skills.md` §5, `SKILL-MECHANICS.md:14`). All our
skills are model-invoked anyway, so either form can be reached.

Risk: low for kind A, since only rules text moves. Medium for kind B, since the questions change
and the skills' output shape could shift. Test it on the Lumo sandbox.

**`registry.yaml` lists consumers that never read it.** For example, `used_by` names
`lean-business-case`, `user-persona`, `opportunity-map`, `aso-keywords` and `campaign-audit`
(`standards/registry.yaml:82,115,131,99`). None of those skills mentions `registry.yaml`,
`standards/` or Filing. Those types are `status: empty`, so this may be deliberate planning. I am
unsure; MANDATORY RULE 9 may be meant to cover it.

## 5. Onboarding path today

1. **Install.** `README.md:15-18`: add the marketplace, then install with `--scope local` in the app
   folder. The PM knowledge base now ships in `.mcp.json:34` (http) and needs `/mcp` →
   Authenticate. Nothing prompts for that before init.
   - **Observed on this machine, this session:** `figma-astraler-mcp` failed with
     "Executable not found in $PATH" (`.mcp.json:31-32` runs a bare `figma-astraler-mcp` command),
     and `apple-docs` and `android-docs` also failed to connect. A new PM may see three MCP errors
     on their first launch. I have not tested a fresh machine.
2. **First session, before init.** The hook prints one line: "This folder is not a mobile PM
   project … run `/astra-mobile-project-init <slug>`" (`session_start.py:177`). No rules, no
   stages, no welcome. The PM has to invent a "slug". A natural "tôi mới, bắt đầu sao?" depends on
   init's description, which has no "Use when" and opens with manifest and Figma jargon (§1).
3. **Init (603 lines).**
   - Step 0 asks for the language (`:43`). Step 0b checks the PM knowledge base but carries on when
     it is not signed in (`:61-69`). The draft wants this to be a **gate** (`astraler-pm-method.md`,
     "Thứ tự bắt buộc").
   - Step 3 is a wizard of 5 batches and about 40 fields, plus Figma, analytics discovery, revenue
     and migration detection, and the App Store Connect key walk-through.
   - Step 9 writes the pointer and says "Start a new session (or /clear) to load it" (`:484`).
     Step 9b needs the Tech lead's project knowledge base. Connecting it means adding an MCP,
     storing a token, restarting, `/mcp` sign-in, then `/astra-mobile-project-kb` (`:489-524`).
   - Worst case is three restarts: after the PM knowledge base sign-in (the draft has to test this),
     after the pointer, and after adding the project knowledge base.
4. **Init's close.** "What to do next" (`:554-578`) builds a gap list from `search_knowledge` plus
   the project's `status:` documents. For discovery and strategy, the PM knowledge base has no
   playbook, and those stages' documents are never saved (§1). So for exactly the PM this targets
   (a new app), the list comes out empty or invented. It ends with five items, not one next step.
5. **Second session.** The hook injects only MANDATORY RULES, SKILL vs TOOL and KNOWLEDGE BASE
   (`session_start.py:24`), about 10.8k characters. QUICK COMMANDS, PM WORKFLOW and **WELCOME**
   (`pm-assistant.md:204-279`) are never loaded, so the welcome text and the phrase routing table
   are dead in Claude Code. The stage line lists 5-7 skills and tells the model "do not just list
   them" (`session_start.py:150`). Nothing names one command the PM can type to ask "what now?".

**Where it breaks.** It breaks at step 2 (no entry before init), at step 3 (size and restarts),
at step 4 (next steps for discovery and strategy rest on missing playbooks and unsaved artifacts),
and at step 5 (no router, and the routing table is not loaded).

**Stale text.** `project-init:603` says "`schema_version: 2`"; the schema is v6 (`CLAUDE.md`).
`project-init:136` claims nine skills degrade without Amplitude, but the block appears in ten
(`weekly-report` included).

## 6. Naming

Rename the names people type (these are the user's request):
- `astra-mobile-project-kb` → `astra-mobile-project-knowledge`.
- Agent `astra-mobile-kb-keeper` → `astra-mobile-knowledge-keeper`.

References to update, 13 files: the skill folder and its frontmatter, `agents/`, and these files:
- `README.md`, `setup/pm-assistant.md` (3), `skills/astra-mobile-project-init` (5),
  `skills/astra-mobile-knowledge-search` (2), `standards/README.md`, `kb-template/template/README.md`
- `CLAUDE.md` (2), `docs/proposals/` (4 files)

Add a retired-names list that the validator checks, as BMAD does (`bmad-method.md` §4, `retired.toml`).

"kb" also survives in names that live in other repos or in infrastructure. Flag these, but don't
fold them into this rename:
- The MCP names `astraler-pm-kb` (typed at `/mcp`) and `astraler-<slug>-kb`, which the hook builds
  at `session_start.py:82`.
- The `kb/` folder.
- `kb.yaml`.

Renaming the MCP servers breaks every installed `claude mcp add`.

Other user-facing names that are unclear:
- **`astra-mobile-da`**: "DA" is opaque to a new PM. Suggest `astra-mobile-data-analyst`; the lens
  rule only asks for a role.
- **`ab-test-analysis` vs `experiment-analysis`**, and **`metrics-review` vs
  `metric-investigation`**: these differ in one word, and so do their jobs (§2).
- **`growth-strategy-canvas`**: it builds the Product Strategy Map (PSM); people say "PSM" or
  "strategy". **`outcome-breakdown`**: nothing in the name says "failure rate by device or model".
  **`first-product-analysis`**: it reads as "analyse my first product".
- **`knowledge-search` vs `project-knowledge`**: after the rename, two knowledge entries. One
  `astra-mobile-knowledge` (ask both) plus `project-knowledge` (build/publish) would be clearer.
- **`write-*` vs noun names**: `write-prd`, `write-bet`, `write-experiment` are clear. `triage-brief`,
  `lean-business-case` and `user-persona` are nouns and don't say they write a document. This is
  minor; don't rename for consistency alone.
- **The prefix `astra-mobile-`** costs 13 characters per command. It is required (`CLAUDE.md` Gotchas),
  so the router matters more than the names.


## 7. Prioritised refactor list

| # | What | Why (yardstick or evidence) | Files | Risk |
|---|---|---|---|---|
| **P1** | | | | |
| 1 | Add **`/astra-mobile-help`** (model-invoked). It reads `stages.json` plus a new `setup/help.md` (routing prose, "Match the situation" table, one line per skill with what it writes), checks the required order, reads state from artifacts, gives **one** next step with its command, and stops. | BMAD v7 `bmad` + `help.md` (`bmad-method.md` §2). Matt: "recommends and stops", "read the skill before describing it". Stays model-invoked so init and "what now?" reach it (`mattpocock-skills.md` §2, §7). | new `skills/astra-mobile-help/`, `setup/help.md` | low; drift is covered by #2 |
| 2 | Fix the stage map: take `idea-evaluation` out of strategy, give growth an `exit` and on-ramps (metric drop, reviews, revenue flat, status ask), add an `anytime` group and per-stage required documents and gates. The validator fails when a user-facing skill is in no group. | §2, §3. Matt §7.9 (machine check for router coverage). | `setup/stages.json`, `scripts/validate-skills.py` | low |
| 3 | The hook names one command: help next to init in non-PM folders, and one "ask `/astra-mobile-help` anytime" line in PM folders. Move or delete WELCOME and QUICK COMMANDS, which are never injected. | §5. BMAD: few entry points; menu only on request (§6). | `hooks/session_start.py:177`, `setup/pm-assistant.md:204-279` | low |
| 4 | Stage documents save with a `status:`: `triage-brief`, `opportunity-map`, `growth-strategy-canvas`, `lean-business-case`, `user-persona`, `pre-mortem`, `synthesize-research` file through Filing step 5 or 6. One status map in `standards/README.md` (PRD Drafting/Ready for dev/Handed off; bet Now/Next/Future; draft/review/final for the rest); the CPO's literal names stay. | BMAD reads state from artifacts (§2, §8). Without this, help and init's "What to do next" are blind at discovery and strategy (§1, §5). | 7 skills, `standards/README.md`, `registry.yaml` | medium: keep the save prompt to one line |
| 5 | Split `project-init`: a core of about 150 lines (language, the PM knowledge base as a **gate**, slug, stage, identity, pointer, hand-off to help). Figma, analytics/revenue, the App Store Connect key and the project knowledge base connection become reference files read only on their branch or in `fill`. | 603 lines, about 11.4k tokens. Matt's setup: explore first, one question per section (§4, §7.3). BMAD: load only what a run needs (§7). | `skills/astra-mobile-project-init/` + 4 references | **medium-high**: the first skill every PM runs; test on Lumo, not Spark |
| 6 | Rename `project-kb` → `project-knowledge` and `kb-keeper` → `knowledge-keeper`, with a retired-names list in the validator. | User request; §6. BMAD `retired.toml`. | the 13 files in §6 | low-medium: installed users' habits |
| 7 | Fix wrong routing (→ `write-experiment`) at `pm-assistant.md:225`, `diagnose-monetization:179`, `metric-investigation:323`. Delete `weekly-report:321-323`, which contradicts the language rule. | §3, §4 | 4 files | none |
| **P2** | | | | |
| 8 | Replace the 27 "Follow Up" option lists with one conditional next step, then "or ask `/astra-mobile-help`". | BMAD `bmad-build` step 5 and the engine's Close (§3). Matt keeps sequencing in docs, not skills (§3). | about 30 skills | low |
| 9 | Rewrite descriptions as "summary + Use when the user says '…'", with Vietnamese phrases. Trim the 8 over 500 characters, add "Use when" to the 4 without it, and add `triggers.json` evals. | BMAD §5; §1 here | all frontmatter | low, with evals |
| 10 | Prune about 650 lines of generic inherited text from `competitive-brief`, `roadmap-update`, `stakeholder-update`, `synthesize-research`. | Matt §6.7 (no-ops, sediment); §4 | 4 skills | low: read each section for a team rule first |
| 11 | Split `data-taxonomy` by mode into reference files. | 600 lines, about 10.6k tokens; one mode per run (§4) | `skills/astra-mobile-data-taxonomy/` | medium: `outcome-breakdown` and `write-prd` link into its steps |
| 12 | Replace the 10 copies of the "no analytics section" block with one stage-aware `ANALYTICS-SETUP.md`. | §4 | 10 skills + 1 new file | low |
| 13 | Merge `ab-test-analysis` into `experiment-analysis` as a quick mode. Compare the bodies first. | §2 (evidence is headings only) | 2 skills, `registry.yaml:55`, `pm-assistant.md`, init | medium: keep "A/B test" as a trigger |
| 13b | Make `CHALLENGE.md` §1 the one intake primitive: add `grilling`'s frontier and "yes accepts" wording. The three `write-*` skills keep their question lists and point to it for the rules. The 7 field-list skills (kind B) point to it too. | §4 intake table; Matt §5 (`grilling`), §7.4 | `CHALLENGE.md`, 10 skills | low (A), medium (B) |
| **P3** | | | | |
| 14 | Use the CPO's Now/Next/**Future** in `roadmap-update` (`:3`, `:62`). | §2 | 1 skill | low |
| 15 | Set `disable-model-invocation: true` on `sync-standards` and `audit-skills`, after checking what references them. | Matt §7: maintainer entry points only | 2 skills | low |
| 16 | Fix stale text: `project-init:603` (schema v2) and `:136` ("nine skills"; ten carry the block). | §5 | 1 skill | none |
| 17 | When an MCP server fails to start, init says which one and that it is not needed yet. | `.mcp.json:31-32`; observed failures (§5) | `project-init` | low; untested on a fresh machine |
| 18 | Content gaps: a build-stage event QA check, a launch checklist, and discovery/strategy playbooks in the PM knowledge base (the KB admin's job). Add a skill only where composing existing ones fails. | §3; Matt §1 | TBD | n/a |
| 19 | Convert `brainstorm` from a command to a skill, only while renaming anyway. | uniform type | 1 file | low |
| 20 | Decide whether the `registry.yaml` `used_by` entries for skills that never read the registry are planned work or drift. | §4 | `registry.yaml` | none |
