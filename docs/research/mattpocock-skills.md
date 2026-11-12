# Matt Pocock's skills repo: how it designs and links skills

Research for the `astraler-mobile-pm` redesign (a new PM does not know where to start or what comes next).
Snapshot: `~/Documents/5.GITHUB/_refs/skills` at commit `5863806`, plugin version 1.3.2
(`.claude-plugin/plugin.json:3`). All paths below are relative to that clone unless prefixed `our:`
(= `plugins/astraler-mobile-pm/` in this repo). Read-only study; nothing in the clone was changed.

## 1. Layout, grouping, packaging, naming

**Buckets.** Skills live in `skills/<bucket>/<name>/SKILL.md` (repo `CLAUDE.md:1-7`):

| Bucket | Meaning | Ships in plugin? |
|---|---|---|
| `engineering/` | daily code work | yes (promoted) |
| `productivity/` | daily non-code workflow | yes (promoted) |
| `misc/` | kept, rarely used, frozen (`.out-of-scope/frozen-misc-skills.md`) | no |
| `in-progress/` | public beta, feedback wanted (`skills/in-progress/README.md`) | no |
| `deprecated/` | empty; retired skills are deleted and the changeset names the replacement (`skills/deprecated/README.md`) | no |

- **Plugin = curated list.** `.claude-plugin/plugin.json` lists the 27 promoted skill folders one by one in a
  `skills` array; non-promoted buckets are excluded by omission. ADR `.agents/adr/0002-ship-as-a-claude-code-plugin.md`
  records why (explicit array = zero ambiguity; Codex later accepted the same array).
- **Invariants written as rules, not checked by CI.** Every promoted skill needs a README entry, a
  `plugin.json` entry and a human docs page `docs/<bucket>/<name>.md` (repo `CLAUDE.md`, "Every skill in
  `engineering/` or `productivity/`..."). The only automated check is the plugin version sync
  (`package.json:13-14`, `scripts/sync-plugin-version.mjs`); the workflows only mark stale issues, label new
  ones and run the changesets release (`.github/workflows/*.yml`). Nothing checks that the router mentions every skill.
- **Naming.** Bare verb/noun names (`to-spec`, `to-tickets`, `implement`, `grilling`), no prefix. Collisions with
  harness built-ins are not renamed away; users use the namespaced form `/mattpocock-skills:research`
  (`.out-of-scope/harness-name-collisions.md:1-15`). `to-X` names mark "convert conversation into artifact X".
- **Size.** 27 promoted skills, 1,858 lines of `SKILL.md` plus 1,354 lines in sibling reference files
  (median SKILL.md ~70 lines; largest `pr` 170, `teach` 140). Three skills are 7 lines: `grill-me`,
  `grill-with-docs`, `wait-what`. For comparison, `our:skills` has 43 skills, 9,727 lines of `SKILL.md`, largest 603
  (`astra-mobile-project-init`).
- **Curation bar.** New skills are not accepted: "if you can compose the behaviour from existing skills, it
  doesn't get a new skill" (`.out-of-scope/new-skills.md:7-9`). Issues need an observed failure in a real session
  (`SCOPE.md:7-12`). Rejected ideas are kept as one file each in `.out-of-scope/` with prior requests listed.

## 2. The router `ask-matt`

`skills/engineering/ask-matt/SKILL.md` (97 lines) is user-invoked (`disable-model-invocation: true`, line 4).

- **First instruction guards against its own staleness:** "Before stating what a skill does or recommending a
  step be skipped, read that skill's SKILL.md: the summaries here are for orientation only" (line 11).
- **Leading word is *flow*:** "a path through the skills. Most paths run along one main flow, and two on-ramps
  merge onto it. Everything else is standalone, or a vocabulary layer" (line 13).
- **Main flow, idea → ship** (lines 15-34): `grill-with-docs` → *branch* "can you settle every question in
  conversation?" (else prototype detour bridged by `/handoff` both ways) → *branch* "multi-session build?"
  (yes: `to-spec` → `to-tickets` → `implement` per ticket or `implement-spec`; no: `implement` in place) →
  `tdd` + `code-review` inside implement → `pr` → `retro` closes the loop. Branches are explicit questions,
  not a flat list.
- **On-ramps** (lines 42-54): situations that generate work and merge onto the main flow: `triage` (issues you
  did not create; "don't triage" tickets `to-tickets` made), `diagnosing-bugs`, `wayfinder` (too big for one
  session; it "hands off, it doesn't build" and merges at `to-spec`).
- **Codebase health** (56-60), **Vocabulary underneath** (62-67: `domain-modeling`, `codebase-design` as
  model-invoked references), **Standalone** (81-93: each with a one-sentence boundary vs its sibling, e.g.
  `grill-me` vs `grill-with-docs` turns on "are you in a working directory"), **Precondition** (95-97: setup).
- **Phase boundaries** (69-79) are summarised in the router and disclosed to `PHASE-BOUNDARIES.md` (see §3).
- **Behaviour contract** (human docs page `docs/engineering/ask-matt.md:3-5`): "It recommends and stops. It does
  not grill, write a spec, open a file or fire the skill it just named; what you get back is the next thing to
  type." A situation table maps "your situation" → "what the router gives back" (`:11-17`).
- **Staying in sync is a hand-maintained rule:** repo `CLAUDE.md` says whenever a user-reachable skill is added,
  renamed, removed or changes how it fits, re-read and update `ask-matt`, otherwise it is "a router that lies". No
  check enforces it.
- **Admitted failure modes** (`docs/engineering/ask-matt.md:49-90`):
  - **"It told me half the skills aren't installed."** User-invoked skills are left out of the skill list
    injected into the model, so the agent thinks they are missing; 16 of 27 skills carry the flag (`:55-57`).
  - **It describes skills from its own one-line summary**, not the skill, and once recommended skipping
    `to-spec` wrongly (`:59-61`). Hence line 11 of the skill.
  - **Lags the repo:** `grilling` shipped long before the router named it (`:53`).
  - Prose rather than checklist is deliberate: "The prose carries the conditional part: the branches, where a
    human decision is expected, and where to clear or compact" (`:63-65`).
- **Drift found in this snapshot** (evidence the manual sync leaks): router description says "the skills"
  while README says "user-invoked skills" (`ask-matt/SKILL.md:3` vs `README.md:219`); ADR 0001 still names
  `diagnose` (`.agents/adr/0001-explicit-setup-pointer-only-for-hard-dependencies.md:8`); `GLOSSARY.md:19` says `ready-for-afk` while setup writes
  `ready-for-agent` (`setup-matt-pocock-skills/triage-labels.md:9`); `in-progress/README.md` lists 7 skills, the
  folder has 8 (`chief-of-staff` missing); line 13 says "two on-ramps" but the section lists three.

## 3. Hand-offs between skills, phase boundaries, context hygiene

- **Two kinds of link.** (a) *Operative*: a skill's own step tells the agent to "Call the Skill tool with
  "tdd"", which works only when the target is model-invoked (`.agents/invocation.md`, "Dependencies between
  them"). Examples: `implement/SKILL.md:11,15` (tdd, code-review), `grill-me/SKILL.md:7` (grilling),
  `grill-with-docs/SKILL.md:7` ("Call the Skill tool twice"), `retro/SKILL.md:11`, `wayfinder` (grilling +
  domain-modeling). (b) *Human*: when the next step is user-invoked, the skill can only tell the user. The only
  such instruction in the promoted set is the setup precondition ("tell the user to run
  `/setup-matt-pocock-skills`", `to-spec/SKILL.md:9`, `to-tickets`, `implement-spec/SKILL.md:9`, `wayfinder`).
- **No SKILL.md ends with "next, run /X".** A grep of the promoted `SKILL.md` files for every user-invoked
  skill name finds only incidental mentions (`implement-spec/SKILL.md:3`, `triage:49`, `teach:12`), never a
  next-step pointer. The sequence lives in two human-facing places: the router, and each docs page's
  "Where it fits" (e.g. `docs/engineering/to-spec.md:73-81` gives upstream and downstream). So our draft
  `docs/proposals/astraler-pm-method.md` ("mỗi skill chỉ sang skill sau") is imprecise: the pointers exist,
  but in docs, not in the skills the agent runs.
- **Artifacts are the hand-off medium.** `to-spec` publishes to the issue tracker and labels it
  `ready-for-agent` (`to-spec/SKILL.md:19`); `to-tickets` writes tickets with **blocking edges**; `implement`
  fetches a ticket by reference (`implement/SKILL.md:9`). Next skill reads the artifact, not the chat.
- **Context hygiene** (`ask-matt/SKILL.md:36-40`): keep grill → spec → tickets in one unbroken window; each
  `/implement` starts fresh from its ticket; respect the ~150k "smart zone", compact only at a phase boundary.
- **Phase-boundary tree** (`ask-matt/PHASE-BOUNDARIES.md:17-40`), first yes wins: 1 Continue (next phase needs
  this one as a primary source) → 2 `/clear` (context disposable) → 3 `/handoff` (only for new harness, new
  directory, colleague, or side-task fork; "what it buys is portability") → 4 subagent (AFK-able) → 5
  `/compact` (the default, "not the first reach"). Rationale: every move except Continue turns a primary source
  into a lossy secondary source (`:42-51`).
- **`/handoff`** (`productivity/handoff/SKILL.md`, 16 lines): writes to `$TMPDIR`, not the workspace; includes
  "suggested skills" for the next agent; references existing artifacts by path instead of duplicating them;
  redacts secrets; `argument-hint` asks what the next session is for.
- **Subagents start with a fresh context window**, stated in every dispatching skill (repo `CLAUDE.md`, last
  rule; `implement-spec/SKILL.md:15`, `research/SKILL.md:6`, `grilling/SKILL.md:28`). Communication with
  subagents is "sparse ... primarily through context pointers" (`implement-spec/SKILL.md:17`).
- **Multi-session state lives in files.** `wayfinder` keeps a map issue (Destination / Notes / Decisions so
  far / Not yet specified / Out of scope) with child decision tickets; the frontier is "open, unblocked,
  unclaimed" (`wayfinder/SKILL.md:29-70`). `teach` uses the working folder as a stateful workspace
  (`MISSION.md`, `learning-records/`, `lessons/`; `teach/SKILL.md:10-20`).

## 4. First-run setup and per-repo config

`skills/engineering/setup-matt-pocock-skills/SKILL.md` (120 lines, user-invoked).

- **Explore → present → confirm → write** ("prompt-driven skill, not a deterministic script", line 15).
  Explore reads git remote, `CLAUDE.md`/`AGENTS.md`, glossary/ADR dirs, `.scratch/`, whether `triage` is
  installed, monorepo signals (19-30).
- **One section, one answer; lead with the recommended answer; skip sections exploration already settled**
  (34-36). Sections: A issue tracker (GitHub/GitLab/local markdown/other as free prose, 38-51), B triage labels
  (one yes/no question, only if `triage` installed, 53-59), C domain docs (default single-context, written
  without asking, 61-63).
- **Hard check in setup:** a GitHub/GitLab choice is "Done when `gh repo view` / `glab repo view` prints the
  project" (51).
- **Writes:** a short `## Agent skills` block in whichever of `CLAUDE.md`/`AGENTS.md` exists (pointers only,
  89-102; update in place, never duplicate, 84), plus `docs/agents/issue-tracker.md`, `domain.md`,
  `triage-labels.md` from seed templates in the skill folder (108-114). Example output in this repo:
  `docs/agents/triage-labels.md`.
- **Consumer rules travel with the config:** `domain.md` tells every skill to read `GLOSSARY.md`/ADRs and, if
  absent, "proceed silently ... Don't suggest creating them upfront" (`domain.md:11`); use glossary terms;
  flag ADR conflicts explicitly (`:41-51`).
- **Hard vs soft dependency** (`.agents/adr/0001-...md`): only skills whose output is *wrong* without config
  (`to-spec`, `to-tickets`, `triage`) carry the "run setup if not" line; soft ones just mention "the
  project's glossary" vaguely and degrade gracefully.
- **No verify mode:** re-run the same skill and ask it to verify (`.out-of-scope/setup-skill-verify-mode.md`).

## 5. Skill-writing style

- **Invocation is the main design axis** (`.agents/invocation.md`; `writing-for-agents/SKILL-MECHANICS.md:5-14`):
  - *User-invoked*: `disable-model-invocation: true`; description is a **human-facing one-liner**, trigger
    lists stripped (e.g. `to-spec`: "Turn the current conversation into a spec ... no interview, just
    synthesis"). Zero context load; costs human memory. Orchestrators are user-invoked.
  - *Model-invoked*: description is **model-facing** with trigger branches ("Use when the user wants...,
    mentions..."), e.g. `grilling/SKILL.md:3`, `research/SKILL.md:3`, `writing-for-agents/SKILL.md:3`. Test:
    "could the model usefully reach for this autonomously?" (invocation.md). Reusable disciplines are model-invoked.
  - Rule: a user-invoked skill may call model-invoked ones, never another user-invoked one (`README.md:211`).
- **Primitives reused by thin wrappers.** `grilling` (30 lines) is the interview engine: design tree, rounds,
  the **frontier**, numbered questions each with a recommended answer, "word each question so 'yes' accepts
  your recommended answer", facts are the agent's job (dispatch a subagent), decisions are the user's, done when
  the frontier is empty (`grilling/SKILL.md:6-30`). `grill-me` = one line calling it; `grill-with-docs` =
  grilling + `domain-modeling`; `triage`, `wayfinder`, `improve-codebase-architecture` run it internally
  (`README.md:257`). Other shared references: `codebase-design`, `domain-modeling`, `tdd`, `writing-for-agents`.
- **No duplication:** shared material lives in the skill that owns it and is reached by calling that skill,
  not by `../other-skill/FILE.md` links (`invocation.md`, "Dependencies"). Reference that two user-invoked skills
  both need goes in a plain file outside the skill system (`SKILL-MECHANICS.md:14`).
- **Templates inline as tagged blocks** (`<spec-template>` in `to-spec/SKILL.md:21-75`,
  `<questionnaire-template>` in `to-questionnaire`), bulky reference disclosed to sibling files
  (`triage/AGENT-BRIEF.md`, `tdd/mocking.md`, `teach/*-FORMAT.md`).
- **Defining constraint up front:** "Do NOT interview the user; just synthesize" (`to-spec/SKILL.md:7`).
- **"Done when" is selective, not universal.** Labelled per-step criteria appear in 4 promoted skills
  (`diagnosing-bugs:84`, `setup:51`, `wizard:25,31`, `to-questionnaire:12-16`); `grilling:30` and
  `wayfinder:13` state a whole-session condition in prose. The principle is in
  `writing-for-agents/SKILL.md:45-52`: every step ends on a criterion that is clear and demanding
  ("checkable and exhaustive"); vague bounds invite premature completion.
- **Positive phrasing, leading words, no em dashes** (repo `CLAUDE.md` rule; `writing-for-agents/SKILL.md:61-74`).
- **Out-of-scope style calls:** plain-chat questions, no question cap, no recursion guards in skill text
  (`.out-of-scope/native-question-tool.md`, `question-limits.md`, `subagent-recursion.md`).

## 6. Guidance on writing for agents

`skills/productivity/writing-for-agents/SKILL.md` (81 lines) + `SKILL-MECHANICS.md` (22 lines). Key rules:

1. **Context pointers** (10-18): a description or a CLAUDE.md line is a pointer; its *wording* decides when
   the material is reached. Front-load the leading word; one trigger per distinct branch (synonyms collapse);
   cut identity the body already carries.
2. **Two loads** (20-27): *context load* (always-loaded text, every turn) vs *cognitive load* (the human must
   remember what exists). "The human is the index." Spend cognitive load only where human judgement matters.
3. **Information hierarchy** (29-43): in-file steps → in-file reference → disclosed reference behind a
   pointer. Inline what every branch needs; disclose what only some branches reach. Co-locate a concept's
   definition and caveats. *Sprawl* (too long even when every line is live) is a failure mode.
4. **Completion criteria** (45-52): clarity and demand; sharpen the bound before hiding later steps; hiding
   only works across a real context boundary (handoff or subagent).
5. **When to split** (54-59): by sequence (later steps tempt the agent to rush) or by invocation (a distinct
   trigger word, or another skill must reach it). Each split spends a load.
6. **Leading words** (61-72): a pretrained compact concept (*tight*, *red*, *tracer bullet*, *frontier*)
   repeated as a token. **Negation** backfires: state the positive target.
7. **Pruning** (76-81): single source of truth; the environment is a source of truth, so don't cache what one
   command can look up; hunt **no-ops** (instructions the model already follows) and delete whole sentences;
   beware **sediment**.
8. **Router skills** (`SKILL-MECHANICS.md:20-22`): when user-invoked skills pile up, one user-invoked router
   names them so the human remembers one; it can only hint, never fire them.

Related: `retro/SKILL.md:37-44`: `CLAUDE.md`/`AGENTS.md` hold mostly navigation pointers.

## 7. What to copy for `astraler-mobile-pm`, and what not to

**Worth copying**

1. **A flow-shaped router, not a skill list.** Main flow + on-ramps + standalones + "precondition", with each
   branch written as a question and each confusable pair given one concrete test (`ask-matt/SKILL.md:13-97`).
   Our main flow already exists as stages (`our:setup/stages.json`); on-ramps for a PM would be "a metric
   dropped" (`metric-investigation`), "reviews piling up" (`app-review-analysis`), "a stakeholder asked for a
   status" (`stakeholder-update`/`weekly-report`). Router contract: say where you are, the next thing to type,
   and stop (`docs/engineering/ask-matt.md:3-5`).
2. **"Read the skill before describing it"** as the router's first rule (`ask-matt/SKILL.md:11`), because the
   router-from-summary bug is documented (`docs/engineering/ask-matt.md:59-61`).
3. **Setup that explores first, leads with a recommended answer, one question per section, skips what it can
   infer, and writes pointer-only config** (`setup-matt-pocock-skills/SKILL.md:15-36,89-102`). Applies directly
   to `astra-mobile-project-init` (603 lines today). Plus the hard/soft dependency split (ADR 0001): only skills
   that produce wrong output without the manifest should say "run `/astra-mobile-project-init` first".
4. **One interview primitive** like `grilling` (recommended answer per question, frontier rounds, facts are the
   agent's job). 15 of our 43 skills have their own intake/questions heading (grep of `our:skills/*/SKILL.md`
   headings; contents not yet compared), so a shared model-invoked primitive may remove duplication. To verify.
5. **Artifacts as hand-off medium**, with the "suggested skills" line in a hand-off doc
   (`handoff/SKILL.md:10`). Our equivalent: the saved PRD/bet/brief and the project KB carry state; the next
   skill reads them, the chat does not have to survive.
6. **Phase-boundary guidance** (`PHASE-BOUNDARIES.md`), shortened: long PRD/bet sessions benefit from "compact
   at a boundary, not mid-phase".
7. **Selective "Done when" with checkable, exhaustive criteria** (`writing-for-agents/SKILL.md:45-52`), and the
   no-op/sediment pruning pass for our long skills.
8. **A written out-of-scope record** (`.out-of-scope/*.md`, one file per rejected idea with prior requests), so
   re-proposed ideas get the same answer.
9. **A machine check for router coverage**, which Matt's repo lacks (only version sync is automated,
   `package.json:13-14`) and whose absence shows as drift (§2). Our `scripts/validate-skills.py` can add "every
   skill appears in the router or in `stages.json`".

**Not worth copying, or only with changes**

1. **"The human is the index" / a user-invoked router.** Matt's audience is engineers who learn slash
   commands. A new PM is exactly the user who does not know the router exists. Our router must therefore stay
   **model-invoked** (so init can call it and natural questions like "what now?" trigger it), a deliberate
   departure from `ask-matt`. Our `SessionStart` hook already prints the stage goal and suggested skills, but
   only where `.claude/astraler-pm.json` exists (`our:setup/stages.json` `_comment`). The gaps are the session
   before init, and a single next step instead of a list.
2. **Flipping many skills to user-invoked.** User-invoked skills cannot be called by other skills
   (`.agents/invocation.md`), and are hidden from the model's skill list, so the router reports them "not
   installed" (`docs/engineering/ask-matt.md:55-57`). Ours has 0 of 43 user-invoked, and skills reach each
   other (`/astra-mobile-review-board` fans out to lenses from `our:lenses/registry.yaml`; other `/astra-mobile-`
   mentions are a mix of calls and "run this first" notes to the user). Only maintainer entry points nothing
   calls (`sync-standards`, `audit-skills`) are candidates; the router and reusable steps (`data-taxonomy`,
   lenses, `knowledge-search`) stay model-invoked. Check each candidate's inbound references before flipping.
3. **Router that knows only its own set and is hand-maintained.** Fine for 27 skills; with 43 and a stage file
   we should generate or validate the router's skill list from `stages.json` rather than keep two lists.
4. **Bare skill names and "no new skills" curation.** Our `astra-mobile-` prefix is required (repo
   `CLAUDE.md`, Gotchas). The "compose instead of adding" bar is worth adopting; the closed-door contribution
   policy is not relevant to an internal team plugin.
5. **Harness-neutral plain-chat grilling** (`.out-of-scope/native-question-tool.md`). We ship only for
   Claude Code, so the native question UI for simple choices is a valid call for non-technical PMs.
6. **Human docs page per skill on a website** (`.agents/writing-docs.md`). Its four-section frame (What it
   does / When to reach for it / Common questions / It's working if) is a good template for our skill help
   text, but a separate published docs tree is maintenance we do not need now.
