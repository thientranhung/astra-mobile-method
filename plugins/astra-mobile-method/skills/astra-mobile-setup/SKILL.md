---
name: astra-mobile-setup
description: Set up an app in this folder, or refresh it. Asks the PM's language, checks the PM knowledge base sign-in, records the app (stage, Figma, analytics, team) in its manifest, points this folder at it, and builds the project's knowledge. Use when the PM starts on a new app or folder, says "init", "setup", "khai báo app", or when Figma, analytics or the team changed (refresh, fill). Ends by handing over to /astra-mobile-help.
argument-hint: "<app-slug> [refresh | fill]"
---

# Project Init

> Creates the single source of truth for an app's context: Figma file URLs + discovered flows, analytics IDs, team metadata. Written via the `save_project_context` MCP tool to `~/.claude-astraler-pm/<slug>/project.json` — one folder per project, outside the plugin, so it survives plugin updates. Manifests from the old `~/.claude-pm-data/` are copied there automatically on first start. Report the path the tool returns rather than assuming one. Other skills read this via `get_project_context` instead of re-asking the PM.

> Based on team playbook: Events and Properties Template v3.0 (event and property naming, the CHANGELOG rows this skill cites). Uses `search_knowledge` for team standards.

> If you see unfamiliar placeholders, or need the rules for reading a connected tool correctly, see [CONNECTORS.md](../../CONNECTORS.md).

> **Every number in this skill's output carries a link to the query that produced it, or a label saying it was assumed.** See [EVIDENCE.md](../../EVIDENCE.md).

## Usage

```
/astra-mobile-setup <app-slug>          # first-time setup for an app
/astra-mobile-setup <app-slug> refresh  # re-run Figma discovery, preserve PM notes
/astra-mobile-setup <app-slug> fill      # fill only what's missing — no Figma calls
```

Examples: `/astra-mobile-setup tanning-app`, `/astra-mobile-setup dmv refresh`, `/astra-mobile-setup dmv fill`

**`fill` mode** exists because analytics IDs usually arrive after the Figma work is done, and re-running discovery to add one number is a waste. It loads the manifest, lists every empty field that a downstream skill depends on, asks only for those, and saves. No `get_metadata`, no `get_design_context`, no re-selection of flows.

## When to Use

- **First time working on an app** in Claude Code → run this to capture the app's Figma files, Amplitude project ID, BigQuery dataset, Jira key, etc. Every subsequent skill reads the manifest automatically.
- **Figma file has been restructured** (pages renamed, new flows added) → run with `refresh` to re-run `get_metadata` and mark stale/missing pages.
- **New PM onboarding** → the manifest is the fastest way to hand off context.
- **Starting a new quarter** with updated analytics/team/Jira info → edit the manifest file directly, or re-run this skill.

Do NOT use for: per-session project notes (those go in the PM Notes section, not this skill), per-feature taxonomy (use `/astra-mobile-data-taxonomy`), or one-off Figma lookups (just call the Figma connector directly).


**When not to use:** to design or audit events, use `/astra-mobile-data-taxonomy`. To check whether skills still match the playbooks they cite, use `/astra-mobile-audit-skills`. This skill records what the app *is*; it never analyses it.

## Workflow

### Step 0: Ask which language the PM works in

Before anything else, unless `.claude/astraler-pm.json` in this folder already has `language`,
ask one question, in both languages, and wait for the answer:

```
Bạn muốn làm việc với trợ lý bằng tiếng Việt hay tiếng Anh?
Would you like to work with the assistant in Vietnamese or English?
  1. Tiếng Việt
  2. English
```

Save the answer as `vi` or `en` (Step 9 writes it). From here on, run the whole wizard in that
language. The setting is the PM's own, per working folder, not the app's: two PMs on one app can
choose differently. Say in one line, in the chosen language, that it changes how the assistant
talks to them, not the documents: what goes to the project knowledge base and Confluence stays
English (team rule). In refresh and fill mode, keep the saved value unless the PM asks to change it.

### Step 0b: The PM knowledge base (required)

Everything after setup drafts from the team's playbooks in the PM knowledge base, so it comes first.
It comes with the astraler-knowledge plugin (MCP `astraler-knowledge`), installed next to this one. Its tools
may be named `mcp__plugin_astraler-knowledge_astraler-knowledge__…` and may be deferred: look them up
(ToolSearch "astraler-knowledge") before deciding they are missing. Then call `list_documents`.

- **It answers:** one line, "PM knowledge base: connected", and go on.
- **Nothing at all:** the astraler-knowledge plugin is not installed. Stop and tell the PM to install it for
  this project (`/plugin install astraler-knowledge@astraler-plugins --scope project`), then restart.
- **Only an authenticate tool:** stop here. Tell the PM, in their language, to run `/astraler-knowledge-init`,
  which checks the sign-in and says how; the PM authenticates once themselves (`/mcp` → `astraler-knowledge` → Authenticate, team key). No key: give them a
  message for the PM lead ("I need the team key for Astraler knowledge, astraler-knowledge").
  When they say it is done, check again. Still missing: the sign-in loads at the next start; tell them
  to restart Claude Code and run `/astra-mobile-setup <slug>` again (it starts from Step 0).
- **An error** (unreachable, 5xx): say which, and stop. The PM lead or the knowledge base admin fixes it.

### Step 1: Confirm mode and slug

Parse `$ARGUMENTS`:
- First token → `slug` (lowercase, hyphens, digits only). If PM gives a name with spaces/uppercase, propose a slug and confirm.
- Second token (optional): `refresh` — re-runs Figma discovery on an existing manifest. `fill` — fills only the empty fields, no Figma calls.
- No second token → create mode.

**State the mode back before doing anything.** The three take very different paths — fill mode skips Steps 4, 5, 5b and 6 entirely and goes from Step 3f straight to Step 7 — and a mode misread costs either an unwanted Figma re-discovery or a silent no-op.

Validate: slug must match `^[a-z0-9][a-z0-9\-]{0,63}$`. If not, propose a fix and ask PM to confirm.

### Step 2: Check for existing manifest

Call `list_project_contexts` to see what manifests already exist. Then:

- **Create mode** (default): if `~/.claude-astraler-pm/<slug>/project.json` already exists, stop and ask the PM whether to `refresh` or pick a different slug. Do not silently overwrite.
- **Refresh mode**: call `get_project_context` to load the current manifest. If the slug doesn't exist yet, inform the PM and switch to create mode.
- **Fill mode**: call `get_project_context` to load the current manifest. If the slug doesn't exist, say so and switch to create mode — there is nothing to fill. Then go to **Step 3f**, not Step 3.

In refresh and fill mode, remember the existing `analytics`, `team`, `app.bundle_id_*`, and `notes_markdown` fields — these are preserved unless the PM explicitly overrides them in this session.

### Step 3: Gather app info (wizard)

The manifest is the single source of truth for this app — no separate `team-context.md` anymore. Each working directory maps to one manifest (Step 9). Collect the full picture in one pass (skip optionals the PM doesn't know):

**App identity**
- **App name** (human-readable, e.g. "Tanning App")
- **Platforms** — iOS / Android / Both
- **Bundle ID iOS** (optional) — e.g. `com.example.tanning`
- **Bundle ID Android** (optional)
- **Category** (optional) — store category
- **Target markets** (optional) — e.g. Vietnam, Southeast Asia
- **App Store URL** / **Play Store URL** (optional)

**Stage** — ask this right after the app's identity, because it decides what the rest of the wizard
expects. Offer the list from `setup/stages.json` with one line each:
`discovery` (stages 1-2) · `strategy` (3-5) · `definition` (6-7, PRD) · `design` · `build` · `launch` · `growth` (live app).
- **Before `launch`**, missing Figma, analytics or a tracker is normal. Figma is asked once as
  optional (below). Analytics is not asked at all, per [ANALYTICS-SETUP.md](../../ANALYTICS-SETUP.md);
  record it only if the PM offers it. Accept "not yet" without a warning, and don't tell the PM that
  skills degrade.
- **Waiting on** (optional): anything the project is blocked on outside the team, such as "Figma
  from the designer". Record `what`, `who`, `since` (today if unsure) and `expected` if the PM
  knows it. The session hook shows it every session and flags it once it is overdue.

**Figma, analytics and the App Store key** each have their own reference file, read only on their branch:

- **Figma** — ask once whether the team has Figma files yet. If yes, read [references/figma.md](references/figma.md) for the two layouts (Mode A, Mode B) and the URLs to collect. If not, skip: the manifest saves without flows and `refresh` adds them later. Before `launch`, "not yet" is the expected answer.
- **Analytics** — for a pre-launch stage, don't ask: there is nothing to measure yet, and `fill` adds it when the project exists. At `launch` and `growth`, or when no stage is set, or whenever the PM offers an Amplitude id, read [references/analytics.md](references/analytics.md): which ids to collect, revenue instrumentation, tracking migration, the currency test and the static fallback figures.
- **App Store Connect key** (iOS apps) — read [references/app-store-connect.md](references/app-store-connect.md) in every mode, including `refresh` and `fill`, because the key is per machine, not per app.

**Team & delivery**
- **PM name** (optional)
- **Team size** (optional)
- **Sprint duration** (1 or 2 weeks)
- **Sprint cadence** (optional) — e.g., "Monday to Friday"
- **Average velocity** (optional) — story points per sprint
- **Estimation scale** (optional) — "Fibonacci 1-13" | "T-shirt" | "hours"
- **Jira project key** (optional) — e.g. `TAN`
- **Jira project URL** (optional)
- **Confluence space** / **Confluence space URL** (optional)

**Strategy**
- **North star metric** (one sentence)
- **Current quarter** (optional) — e.g., "Q2 2026"
- **OKRs this quarter** (optional) — list of objectives + KRs
- **Metrics targets** (optional): D1 / D7 / D30 retention, crash-free rate, store rating, activation rate
- **Monetization primary model** (optional) — "Subscription" | "IAP" | "Ads" | "Freemium"

**Competitive**
- **Competitors** (optional) — list of name + 1-line differentiator
- **Our main differentiator** (optional) — 1 sentence

**Stack & ops**
- **Tech stack** (optional): frontend, backend, analytics, crash reporting, ASO tool, CI/CD
- **Team's working language**, for standups and Slack (Vietnamese / English / Both). Not the PM's own language, which Step 0 asked
- **Standup format** (optional) — Daily sync | Async Slack | Weekly
- **Slack channels** (optional) — list

In refresh mode, **only ask for values that are missing** from the current manifest — don't re-ask everything.

Group questions into the 5 sections above so the PM can answer in batches rather than 30 one-by-one prompts. If the PM skips a batch, move on — all optionals default to unset.

### Step 3f: Fill mode — enumerate the gaps, then ask only for those

**Fill mode only.** Read [references/refresh-fill.md](references/refresh-fill.md) and follow its Step 3f (list the gaps, discover before asking, ask for the rest, save through Step 7). For the revenue, currency and Key Event gaps it uses [references/analytics.md](references/analytics.md).

### Steps 4-6: Figma discovery and the Key Event

**Refresh mode: first read [references/refresh-fill.md](references/refresh-fill.md) § Refresh semantics**, before any discovery or saving. It says what a refresh keeps (missing or stale flows, `stage`, `waiting_on`, PM notes); `save_project_context` with `overwrite=True` loses whatever you did not carry over.

**Create and refresh mode only** — fill mode reached Step 7 already and must not enter here. Steps 4 to 5b (parse the Figma URLs, discover flows, cache screen details) are in [references/figma.md](references/figma.md); skip them when no Figma URL was given. Step 6 (identify the Key Event and verify the event exists) is in [references/analytics.md](references/analytics.md); skip it when there is no analytics project yet.

### Step 7: Build and save the ProjectContext

Construct a `ProjectContext` object matching the current pydantic schema (`schema_version` is
filled in by the server; don't set it):

```python
ProjectContext(
  app=ProjectAppInfo(slug=..., name=..., bundle_id_ios=..., bundle_id_android=...,
                     platforms=[...], category=..., target_markets=[...],
                     app_store_url=..., play_store_url=...),
  stage="design",                      # one of setup/stages.json; unset = live app
  waiting_on=[ProjectWaitingOn(what="Figma screens", who="designer", since="2026-11-11", expected=...)],
  figma=ProjectFigmaContext(
    files=[ProjectFigmaFile(label=..., file_url=..., file_key=..., is_branch=..., branch_key=...)],
    last_refreshed_at=<today ISO date>,
  ),
  analytics=ProjectAnalyticsContext(
    amplitude=ProjectAmplitudeContext(
      project_id=...,
      revenue=ProjectRevenueConfig(events=[...], revenue_property=..., net_revenue_property=...,
                                   currency_property=..., currency_filter=..., period_property=...,
                                   source=...),
    ),
    migration=ProjectAnalyticsMigration(from_stack=..., to_stack=..., client_start=...,
                                        client_plateau=..., server_complete=..., status=...,
                                        notes=...),
    bigquery=ProjectBigQueryContext(project=..., dataset=..., events_table=...),
    ga4=ProjectGA4Context(property_id=...),
  ),
  team=ProjectTeamContext(jira_project=..., jira_project_url=..., confluence_space=...,
                          confluence_space_url=..., pm=..., north_star=...,
                          size=..., sprint_duration_weeks=..., sprint_cadence=...,
                          velocity_points=..., estimation_scale=...),
  okrs=ProjectOKRContext(quarter=..., okrs=[ProjectOKR(objective=..., key_results=[...])]),
  metrics_targets=ProjectMetricsTargets(d1_retention=..., d7_retention=..., d30_retention=...,
                                        crash_free_rate=..., app_store_rating=..., activation_rate=...),
  competitors=ProjectCompetitorContext(
    competitors=[ProjectCompetitor(name=..., differentiator=...)],
    main_differentiator=...,
  ),
  monetization=ProjectMonetization(primary_model=..., price_points=[...], currency=...,
                                   store_commission=...,
                                   # fallback figures — only when revenue cannot be measured
                                   arppu_monthly=..., arpu_monthly=...,
                                   subscriber_churn_monthly=..., trial_to_paid_rate=...),
  tech_stack=ProjectTechStack(frontend=..., backend=..., analytics=...,
                              crash_reporting=..., aso_tool=..., ci_cd=...),
  comm_preferences=ProjectCommPreferences(primary_language=..., standup_format=...,
                                          slack_channels=[...]),
  flows=[ProjectFlow(page=..., node_id=..., category=..., status="fresh", is_key_event=...,
                     key_event=[KeyEventPart(event=..., filter=...)],  # list: union where one exists
                     notes=...)],
  notes_markdown=<preserved notes from refresh, or empty for create>,
)
```

Call `save_project_context(context=<obj>, overwrite=<True in refresh and fill mode, False in create mode>)`.

This call is what makes the run real. Every path through this skill — create, refresh, fill — ends here; if you reach the end without having made it, the run accomplished nothing regardless of what was discussed along the way.

On error (file exists with overwrite=False, invalid slug, write error): surface the message, do not proceed.
### Step 8 / 8f: Refresh and fill reports

After saving in `refresh` mode, show the diff report (Step 8); in `fill` mode, the fill report (Step 8f). Both are in [references/refresh-fill.md](references/refresh-fill.md). Create mode goes straight to Step 9.

### Step 9: Point this working directory at the app

In Claude Code the plugin's SessionStart hook loads the PM Assistant rules and the active app at the
start of every session, so there is nothing to paste. It reads the app from
`.claude/astraler-pm.json` in the working directory. Write it (replace `<slug>`):

```bash
set -e
mkdir -p .claude
python3 - "<slug>" "<vi|en from Step 0>" <<'PY'
import json, sys
from pathlib import Path
f = Path(".claude/astraler-pm.json")
data = json.loads(f.read_text()) if f.is_file() else {}
old = data.get("active_app")
data["active_app"] = sys.argv[1]
data["language"] = sys.argv[2]
f.write_text(json.dumps(data, indent=2) + "\n")
print(f"active_app: {old} -> {sys.argv[1]}, language: {sys.argv[2]}  ({f.resolve()})")
PY
```

If the file already pointed at another app, say so — this directory now works on `<slug>`. Then
tell the PM:

```
✅ This folder now works on <slug>. Start a new session (or /clear) to load it —
   the plugin reads .claude/astraler-pm.json at session start.
   One folder = one app. For a second app, use another folder.
```
### Step 9b: Build the project's knowledge (required)

In first-time setup, and in `refresh` when the folder has no `knowledge/` yet, follow [references/project-knowledge.md](references/project-knowledge.md).

### Step 10: Output summary

End with:

```
✅ Project context ready: `~/.claude-astraler-pm/<slug>/project.json`

- App: <name> (<platforms>)
- Your language: <Tiếng Việt | English> (documents for the knowledge base and Confluence stay English)
- Stage: <stage> — waiting on: <items, or "nothing">
- Figma files: N (all-in-one + design-system + ...)
- Flows discovered: N (Key Event: <page name>)
- Analytics: Amplitude=<id>, BigQuery=<dataset>, GA4=<property>   ← print `not set` per field, don't omit the line
- Team: PM=<name>, Jira=<key>, velocity=<pts>/sprint
- Strategy: North Star=<...>, <N> OKRs, <N> competitors

**If anything above reads `not set`, say what it costs and offer to fix it now** — except what the
stage says is not due yet: before `launch`, an empty Figma or analytics line is expected, so say
"comes later" instead of what it costs. For the next steps, follow **What to do next** below
rather than the example list.

> Amplitude project id is not set — the analytics skills will ask you which
> project to query every time. Run `/astra-mobile-setup <slug> fill` when you have it.

Same for an unresolved Key Event: if no flow has `is_key_event: true`, name the
candidate flows and note that `/astra-mobile-weekly-report` will skip its Key Event card and
`/astra-mobile-feature-health-check` loses its anchor until one is chosen.

#### What to do next

Do not suggest document skills from this skill. Print the setup status:

```
Setup:
  1. PM knowledge base: connected
  2. Project knowledge: <built from <folder>, N cards | no documents yet: knowledge/ is ready for them>
  3. Start a new session in this folder to load the settings (Step 9 wrote the pointer)
```

Then call the Skill tool with `astra-mobile-help`. It reads the stage map, the playbook and the
project's documents, and gives the one next step. When Figma or the team changes later,
`/astra-mobile-setup <slug> refresh` records it.

## Tips

- To share an app's context with the team, copy `~/.claude-astraler-pm/<slug>/` into a shared repo or drive. Never share `_shared/` — it points at the App Store key.
- If two apps have near-identical names, use different slugs (`tanning-ios`, `tanning-android` — but usually one manifest per logical app is fine regardless of platform count).
- The manifest is plain JSON — PMs and agents can read or hand-edit any field without running this skill. `_shared/project.schema.json` (referenced by `$schema`) describes every field. Prefer `update_project_context` for single-field changes.
- Schema is versioned (`schema_version: 6`, set by the server). v2 absorbed the former `team-context.md` fields (team, OKRs, metrics targets, competitors, monetization, tech stack, comm prefs) — one manifest now holds everything. Future changes will migrate automatically via `get_project_context`.
