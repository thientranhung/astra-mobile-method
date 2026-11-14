# astra-mobile-method

A toolkit for Astraler's mobile Product Managers in [Claude Code](https://docs.claude.com/en/docs/claude-code).
It has 42 skills and 1 command covering the PM workflow: discovery, triage, strategy, business case,
personas, quarterly bets, PRDs, sprint planning, experiments, ASO, reviews, release notes and weekly
reporting.

It is a fork of Anthropic's `knowledge-work-plugins/product-management`, extended for mobile and for
this team's own playbooks, then ported from Claude Desktop to Claude Code. **Do not install the
Anthropic `product-management` plugin alongside this one**, because the duplicate skills collide.

## Installation

```bash
claude plugin marketplace add thientranhung/astra-mobile-method   # once per machine
cd ~/work/<app> && claude plugin install astra-mobile-method@astra-mobile --scope local
```

Install it per mobile project folder (`--scope local` or `--scope project`), not for the whole
machine. Every command is prefixed `/astra-mobile-` so it never collides with other plugins.

The plugin brings its own MCP server (`astraler-pm-server/`, started with `uv`) for project context,
calculations, App Store Connect and GA4. Only `uv` needs to be installed. Astraler knowledge (the PM knowledge base and
each app's knowledge) comes with the separate **astraler-knowledge** plugin: install it for the same project and sign in once through `/mcp` with the team key. The repo root `README.md` has the full steps.

For work in the browser (store pages, competitor sites, dashboards without an API), the team uses
[BrowserSkill](https://github.com/Tencent/BrowserSkill), also once per machine; the session hook
says when it is missing. See `CONNECTORS.md` § Browser automation.

## Commands

### PM Workflow (7)

| Command | What it does |
|---|---|
| `/astra-mobile-opportunity-map` | Stage 1: market research → validated opportunity map, demand signals, competitor gaps, iOS vs Android delta |
| `/astra-mobile-triage-brief` | Stage 2: 10-minute assessment of a new idea — problem hypothesis, target user, monetization thought |
| `/astra-mobile-growth-strategy-canvas` | Stages 3–5: full Product Strategy Map — audience, jobs, value prop, differentiation, channel, monetization |
| `/astra-mobile-lean-business-case` | Stage 4 gate: 1-page investment memo proving ARR potential before development starts |
| `/astra-mobile-user-persona` | Stage 6: structured personas to feed UX flows and wireframes |
| `/astra-mobile-write-bet` | Quarterly bet candidate in the Bets and Roadmapping v2 format — SMART header, expected impact, confidence and why, effort for PM / Designer / Developer, ICE, one owner. Also reviews a bet, and prepares one for the End-of-Quarter Bet Review |
| `/astra-mobile-write-experiment` | Experiment page in the CPO's Experiments Template — hypothesis, targeting, allocation, duration, variants, expected impact — reviewed against the template's own prompts, then optionally set up in Amplitude Experiment, one experiment per platform, left disabled |
| `/astra-mobile-write-prd` | PRD in the team template — Context, Scope with REQ-IDs, Technical Scope, Non-goals, Experience, Launch plan, Instrumentation, Decision log. Also reviews a PRD against the quality bar |

### Core PM (5 + 1 command)

| Command | What it does |
|---|---|
| `/astra-mobile-roadmap-update` | Update, create or reprioritize the roadmap — RICE, ICE, MoSCoW, Now/Next/Later |
| `/astra-mobile-stakeholder-update` | Stakeholder update by audience and cadence |
| `/astra-mobile-synthesize-research` | Turn interviews, surveys and tickets into structured insights |
| `/astra-mobile-competitive-brief` | Competitive analysis brief for a competitor or feature area |
| `/astra-mobile-metrics-review` | Scorecard against baselines and targets |
| `/astra-mobile-brainstorm` | The one command, not a skill: a sharp thinking partner with no fixed output |

### Mobile operations (5) — wrap MCP computation tools

`/astra-mobile-ab-test-analysis` · `/astra-mobile-app-review-analysis` · `/astra-mobile-aso-keywords` · `/astra-mobile-sprint-planning` ·
`/astra-mobile-release-notes`

### Frameworks (4) — from the team knowledge base

`/astra-mobile-feature-health-check` (TARS) · `/astra-mobile-retention-deep-dive` (XAY) · `/astra-mobile-activation-audit`
(Setup/Aha/Habit) · `/astra-mobile-idea-evaluation` (8-step pipeline)

### Growth diagnostics (4)

`/astra-mobile-diagnose-acquisition` · `/astra-mobile-diagnose-monetization` · `/astra-mobile-build-metric-tree` · `/astra-mobile-campaign-audit`

### Risk (1)

`/astra-mobile-pre-mortem` — assume it failed, convert each cause into a tripwire with a metric, threshold and
owner

### Review lenses (3 + board) — one role's questions each, see [lenses/](lenses/README.md)

| Command | Asks |
|---|---|
| `/astra-mobile-ceo` | Is this the right problem? 5 Whys to the root, naming the causes the room hasn't. Live in a meeting, on meeting notes, or on a document |
| `/astra-mobile-cpo` | Is this done the right way? The CPO's quality bars and template, plus why this, why now, why not cheaper |
| `/astra-mobile-da` | Can we measure it, and is the number right? Evidence, fair comparisons, taxonomy, experiment setup |
| `/astra-mobile-review-board` | Every lens on one document, independently, merged into one fix list. `party` runs it as a meeting: opening positions, cross-talk, the PM's turn, decisions |

More lenses (engineering lead, design, marketing…) are added through `lenses/registry.yaml`.

### Playbooks (5) — operationalized team processes

`/astra-mobile-metric-investigation` · `/astra-mobile-first-product-analysis` · `/astra-mobile-experiment-analysis` · `/astra-mobile-data-taxonomy` ·
`/astra-mobile-outcome-breakdown`

### Reporting & setup (4)

`/astra-mobile-weekly-report` · `/astra-mobile-project-init` · `/astra-mobile-audit-skills` ·
`/astra-mobile-sync-standards` (pull a team document from Confluence into `standards/`)

Asking the knowledge base and building the project's knowledge are in the **astraler-knowledge** plugin:
`/astraler-knowledge-init` (first run: sign in, set up the project's knowledge), `/astraler-knowledge-search`,
`/astraler-knowledge-project` (update, status, ask, push),
`/astraler-knowledge-ingest` (knowledge admin).

## Shared rules every skill links to

| File | What it settles |
|---|---|
| [CONNECTORS.md](CONNECTORS.md) | What each `~~category` placeholder means, which server is the system of record for which number, and what to do when a category is not connected |
| [EVIDENCE.md](EVIDENCE.md) | Every measured number carries a link to the query that produced it; every other number is labelled an assumption |
| [MEASURING-REVENUE.md](MEASURING-REVENUE.md) | The one definition of ARPPU, ARPU, churn and trial-to-paid, so skills that price conclusions off them agree |
| [standards/README.md](standards/README.md) | Which template or rubric a document follows, how its status is reported, and how it is filed into the app's Confluence space |
| [CHALLENGE.md](CHALLENGE.md) | Ask before drafting, attack the draft afterwards, and never let the PM accept a first run unexamined — the discipline `/astra-mobile-write-bet` and `/astra-mobile-write-prd` run on |

## App context comes from the manifest, not from re-asking

`/astra-mobile-project-init` writes one manifest per app (Figma files and flows, Amplitude / BigQuery / GA4
IDs, team, OKRs, metric targets, monetization), and `.claude/astraler-pm.json` in the working
folder to mark it as the active app. A `SessionStart` hook loads the PM rules and that app at the
start of each session. Every other skill reads the manifest with `get_project_context` instead
of asking the PM again. Run `/astra-mobile-project-init` once per app, and re-run it with `refresh` when Figma
or the analytics setup changes.

## Example: writing a bet, then its PRD

```
You: /astra-mobile-write-bet leaderboard for myDMV

Claude: [reads the manifest and the analytics, then asks the six questions that decide
         the bet — which metric, by how much, why you believe it, what it costs,
         what it displaces, who owns it]
Claude: [drafts the bet: SMART header, impact model with its arithmetic shown,
         confidence with the evidence behind it, effort by role, ICE, owner]
Claude: [then argues with its own draft: what has to be true, the cheaper test that
         would raise confidence first, what the retro would blame if it misses]

You: /astra-mobile-write-prd streak freeze          # once the bet is selected and close enough to build

Claude: [interviews, grounds the baseline in Amplitude, checks the existing event
         taxonomy, drafts the PRD in the team skeleton]
Claude: [separate review pass against the CPO's PRD Quality Bar rubric → Pass / Blocking / Advisory per check, then Scope Review]
Claude: [Ready for dev only once no Blocking gap is left unresolved]
```

## Data sources

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](CONNECTORS.md).

Connect your analytics, tracker and knowledge tools for the best results. Without them, provide
the context manually — a skill names the gap in one line and carries on rather than substituting
a weaker source.

**Declared in `.mcp.json`:** `astraler-pm` (bundled server),
`apple-docs` and `android-docs` for platform documentation, and `figma-astraler-mcp` for design.

**Comes with the astraler-knowledge plugin:** `astraler-knowledge`, Astraler knowledge (sign in once through `/mcp`).

**Everything else you add yourself** as a Claude Code plugin or with `claude mcp add`: Atlassian
(Jira, Confluence), Amplitude, AppsFlyer, Slack, Linear, Notion and the rest. Confluence is where
documents are filed. Without it, they are saved under `./pm-docs/`.

**Alternatives in every category** are listed in [CONNECTORS.md](CONNECTORS.md).
