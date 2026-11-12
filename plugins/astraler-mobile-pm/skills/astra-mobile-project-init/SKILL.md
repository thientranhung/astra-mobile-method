---
name: astra-mobile-project-init
description: Create or refresh the per-app project context manifest. Populates `~/.claude-astraler-pm/<slug>/project.json` with Figma files (discovered via `mcp__figma-astraler-mcp__get_metadata`), analytics IDs (Amplitude, BigQuery, GA4), and team info. Every other skill that needs app-level context reads this manifest via `get_project_context` — so running this once eliminates re-pasting the Figma URL and re-running discovery on every conversation.
argument-hint: "<app-slug> [refresh]"
---

# Project Init

> Creates the single source of truth for an app's context: Figma file URLs + discovered flows, analytics IDs, team metadata. Written via the `save_project_context` MCP tool to `~/.claude-astraler-pm/<slug>/project.json` — one folder per project, outside the plugin, so it survives plugin updates. Manifests from the old `~/.claude-pm-data/` are copied there automatically on first start. Report the path the tool returns rather than assuming one. Other skills read this via `get_project_context` instead of re-asking the PM.

> Based on team playbook: Events and Properties Template v3.0 (event and property naming, the CHANGELOG rows this skill cites). Uses `search_knowledge` for team standards.

> If you see unfamiliar placeholders, or need the rules for reading a connected tool correctly, see [CONNECTORS.md](../../CONNECTORS.md).

> **Every number in this skill's output carries a link to the query that produced it, or a label saying it was assumed.** See [EVIDENCE.md](../../EVIDENCE.md).

## Usage

```
/astra-mobile-project-init <app-slug>          # first-time setup for an app
/astra-mobile-project-init <app-slug> refresh  # re-run Figma discovery, preserve PM notes
/astra-mobile-project-init <app-slug> fill      # fill only what's missing — no Figma calls
```

Examples: `/astra-mobile-project-init tanning-app`, `/astra-mobile-project-init dmv refresh`, `/astra-mobile-project-init dmv fill`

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

### Step 0b: Check the PM knowledge base

The session hook stays quiet until this folder has `.claude/astraler-pm.json`, so on a first init
nothing has told the PM yet. Check it here: call `list_documents` on `astraler-pm-kb`.

- **It answers:** say so in one line ("PM knowledge base: connected, N documents") and go on.
- **The tool is missing or fails:** tell the PM, in their language, that skills draft PRDs, bets,
  experiments and analyses from the team playbooks in that knowledge base, so without it the
  answers fall back to general knowledge and do not follow Astraler's way of working. Give the
  install command, to run in a terminal **in this folder** (never `--scope user`):
  ```
  claude mcp add --scope local --transport http astraler-pm-kb https://pm.kb.astraler.com/mcp
  ```
  then `/mcp` → `astraler-pm-kb` → Authenticate with the team key, and restart Claude Code.
  Continue the init: it does not need the knowledge base. Step 10 repeats the status.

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
- **Before `launch`**, missing Figma, analytics or a tracker is normal. Ask for them as optional,
  accept "not yet" without a warning, and don't tell the PM that skills degrade.
- **Waiting on** (optional): anything the project is blocked on outside the team, such as "Figma
  from the designer". Record `what`, `who`, `since` (today if unsure) and `expected` if the PM
  knows it. The session hook shows it every session and flags it once it is overdue.

**Figma** (flexible — pick the mode that matches the team's Figma organization)

Ask PM which layout they use, then branch:

**Mode A — single all-in-one file** (small apps, all flows in 1 Figma file):
- **Figma URL** (1 URL, label = `all-in-one`). All flows discovered from this one file.

**Mode B — separated by functional area** (common for larger apps):
- **Onboarding Figma URL** (optional, label = `onboarding`)
- **Paywall Figma URL** (optional, label = `paywall`)
- **Feature Figma URLs** (1 or more, label = `feature`) — home, session, feed, profile, settings, etc. Ask PM one URL at a time, loop until they say "done" or paste multiple URLs at once.

**Optional supplementary** (either mode):
- **Design system Figma URL** (label = `design-system`)
- **Wireframes Figma URL** (label = `wireframes`)

At least ONE URL is required for flow discovery. PM can also skip all Figma URLs — manifest will be saved without flows, they run `/astra-mobile-project-init <slug> refresh` later.

**Analytics** — for a pre-launch stage, ask once as optional and move on: there is nothing to
measure yet, and `fill` adds it when the project exists. For `launch` and `growth`: technically
optional, but **nine skills degrade without it**. Skipping here is the single most common reason a later skill asks the PM for something the manifest was supposed to hold. Say so when the PM tries to skip, and offer `fill` mode for later rather than treating it as settled.

- **Amplitude project ID** — numeric project id. Without it: `/astra-mobile-metrics-review`, `/astra-mobile-metric-investigation`, `/astra-mobile-retention-deep-dive`, `/astra-mobile-activation-audit`, `/astra-mobile-feature-health-check`, `/astra-mobile-experiment-analysis`, `/astra-mobile-ab-test-analysis`, `/astra-mobile-diagnose-monetization`, `/astra-mobile-diagnose-acquisition` all fall back to asking which project to query
- **GA4 property id** — legacy, safe to skip. Acquisition comes from `~~attribution` (AppsFlyer); `/astra-mobile-weekly-report` moved to Amplitude in v0.10.0. Only `/astra-mobile-first-product-analysis` still touches GA4, as its third choice
- **BigQuery dataset** — e.g. `analytics_123456789`. Without it, revenue and cost figures have no source of truth; the monetization and acquisition diagnostics lose their reconciliation step
- **BigQuery GCP project**
- **App Store Connect API key** (iOS apps; not stored in the manifest — one key per machine, for the whole team). Eleven tools use it: reviews and Apple's review summaries, the store funnel from Analytics Reports, Sales Reports, store text, review replies. Check it in every mode, including `refresh` and `fill`, because it is per machine, not per app:
  1. Call `configure_app_store_connect()` with no arguments, and read its answer. Decide from what it returns, never from the tool's listed parameters — a conversation that began before an update still shows the old list.
     - **No `vendor_number` field in the answer at all** (not even `null`): the plugin's `astraler-pm` server is out of date. Say exactly one thing: update the plugin (`/plugin marketplace update astraler-pm`), then restart Claude Code (`/exit`, then `claude`) so the MCP server reloads. Then stop this sub-step and continue the wizard.
  2. **Configured** (one of the two branches of step 1) — say which key, and confirm this app's App Store id is in the apps it lists (if not, the key is from another team: say so). If `vendor_number` is empty, ask for it — Sales Reports need it — and save it with `configure_app_store_connect(vendor_number=...)`.
  3. **Not configured** (the other branch) — walk the PM through it, one step at a time, instead of skipping:
     - Ask whether they received the team's App Store Connect key message (Key ID, Issuer ID, vendor number, and a file named `AuthKey_<KeyID>.p8`). If not, tell them to ask whoever manages the team's Apple account, and move on — nothing else in this wizard depends on it.
     - Ask them to save the attached file (Downloads is fine) and paste the message text here. Never ask them to open or paste the file itself.
     - Call `configure_app_store_connect(key_id, issuer_id, vendor_number=...)` with the values from the message. The tool finds the file, checks it with Apple, and copies it into the data folder. If it answers with `delete_original`, tell the PM they can delete the file from Downloads now.
     - If it reports the file was not found, ask the PM where they saved it and pass `private_key_path`.
  4. **In every case, including when the key is already configured:** never suggest editing `app-store-connect.json` by hand, and never put the key, Key ID or vendor number in the manifest or PM Notes. The tool is the only writer of that file, and a hand edit with the wrong field name silently does nothing.

**Revenue instrumentation** — ARPPU, churn and trial-to-paid all move every month. Storing the *figure* goes stale silently; storing *how to measure it* does not. So configure the query here and let the skills compute the numbers at read time.

Discover this rather than asking for it. With the Amplitude project id in hand:

1. `get_amp_taxonomy(action="events", projectId)` — look for revenue-bearing events. Store-subscription pipes (AppsFlyer ROI360, RevenueCat, Adapty, or a server-side App Store Server Notifications / Play RTDN integration) produce names like `Subscription Started`, `Subscription Renewed`, `Trial Converted`, `Introductory Offer Converted`, `Non-Subscription Purchased`
2. `get_amp_taxonomy(action="properties", propertyType="event", eventType="<the renewal event>")` — look for `$revenue`, a net-revenue property, `currency`, and a billing-period property
3. Show the PM what you found and let them correct it — they know which events are real revenue and which are duplicates

Record under `analytics.amplitude.revenue`:
- **`events[]`** — the revenue-bearing events, in the app's own naming
- **`revenue_property`** — usually `$revenue` (gross, before store commission)
- **`net_revenue_property`** — if the pipe supplies one (AppsFlyer emits `net revenue est`). Its ratio to gross *is* the measured store commission — better than assuming 30%
- **`currency_property`** and **`currency_filter`**
- **`period_property`** — the billing period, so the plan mix is readable
- **`source`** — what pipes the events in, so a break is traceable

**Tracking migration — detect it, don't ask for it.** An app moving between analytics stacks is the most common reason a later skill reports a step change as a finding. The dates are recoverable from the data in two queries, and a PM rarely remembers them precisely.

Plot weekly uniques for `_active` and for the main server-side event (a subscription renewal, if there is one) back far enough to see the start:

- **`client_start`** — the first week `_active` is non-trivial. Nothing in the new stack exists before it.
- **`client_plateau`** — the week `_active` stops climbing. This is the one that matters: it is the earliest date from which comparisons are safe.
- **`server_complete`** — the week the server-side event goes flat. It is usually *weeks earlier* than `client_plateau`, because store notifications cover every user immediately while the SDK only covers users who updated.

Two shapes tell you which case you are in. If both series plateau together, the pipe is one source and one date covers it. If the server-side series flattens early while `_active` keeps climbing, you have the split above, and any ratio mixing the two is unusable until `client_plateau`.

Record it under `analytics.migration`, and put anything that shifted mid-flight in `notes` — a renamed property, an enum value whose spelling changed, a property added late and therefore empty on older events. Those are the defects that later read as findings.

Set `status: complete` once `client_plateau` has passed and the old stack is switched off; the block stays, because the boundary still matters for any historical comparison.

**Test whether the revenue property has one unit, and only set `currency_filter` if it doesn't.** Pick the currencies with the largest nominal units (IDR, COP, CLP, VND) and compare revenue ÷ transactions against the same figure in USD. Land in the same range → the pipe already normalised it upstream, so leave `currency_filter` unset and let skills sum across every currency. Come back thousands of times bigger → it is raw local currency; ask the PM to set a target currency in Amplitude's project settings, and set `currency_filter` to the dominant currency as the interim measure.

`currencySettings.currencyLocale` is a display setting and says nothing about conversion — only `targetCurrency` does, and a pipe that converts before ingestion makes both irrelevant. Setting `currency_filter` on a normalised pipe is not a harmless precaution: it silently discards every non-matching transaction from every revenue figure the toolkit produces.

**Static figures — fallback only.** Ask for these only when there is no revenue instrumentation to configure (pre-launch app, or events not piped in). They are what `/astra-mobile-lean-business-case` uses to size an app that does not exist yet.
- **Price points** — as actually sold, e.g. `$4.99/week`, `$29.99/year`
- **ARPPU (monthly)** — revenue per *paying* user
- **ARPU (monthly)** — revenue per user across all active users
- **Subscriber churn (monthly)** — the denominator of LTV
- **Trial-to-paid rate** — the measured number and its month only. Do not copy the 40-60% healthy band into the manifest: it is a playbook benchmark that lives in `/astra-mobile-diagnose-monetization`, and a skill reading the manifest later cannot tell a benchmark from a team target — one review labelled every baseline "not a gate" and then flagged trial-to-paid against an "alert line" it found in this field
- **Store commission** — blended; measure it from net/gross rather than assuming 30%, since the small-business and second-year-subscriber rates are 15%

Stamp any figure written here with the month it was measured (`$19.81 (Jul 2026, gross)`), so a later reader can see how old it is.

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

**Fill mode only. Skip this in create and refresh mode.**

Fill mode exists because analytics IDs and revenue figures arrive after the Figma work is done, and re-running discovery to add one number wastes both time and tokens. It is also the repair path every other skill points the PM at when it finds a manifest gap, so it has to actually persist — a fill run that ends without calling `save_project_context` is a silent failure that looks like success.

**Step 3f.1 — List what's empty.** Walk the loaded manifest and collect every unset field a downstream skill depends on. Show the PM the list *before* asking anything, with what each gap costs, so they can decide where to spend the effort:

| Gap | What stays broken |
|-----|-------------------|
| `stage` | skills assume a live app and treat missing Figma or analytics as gaps |
| `analytics.amplitude.project_id` | nine skills ask which project to query |
| `analytics.amplitude.revenue` | ARPPU, churn and trial-to-paid can't be measured — every money conclusion stays a range |
| `analytics.bigquery.dataset` | no reconciliation source for revenue and no cost data, so no CAC |
| `analytics.ga4.property_id` | **legacy, usually skip.** Acquisition now comes from `~~attribution`; GA4 is the third-choice source in `/astra-mobile-first-product-analysis` and nothing else reads it. On a multi-platform app also check the property covers every platform — a single-platform one silently halves the base |
| `team.north_star` | `/astra-mobile-build-metric-tree` has no root; `/astra-mobile-pre-mortem` can't say which failure matters |
| `metrics_targets.*` | gates with no threshold — they can't fail, so they're decorative |
| no flow with `is_key_event: true` | "active user" is undefined, and every retention and activation number rests on it |
| `monetization.primary_model` | monetization diagnostics can't pick a playbook |

Only list the ones actually empty. **Skip the rows the stage says are not due yet**: before `launch`,
leave out the analytics, revenue, targets and Key Event rows, and mention them in one line
("analytics comes after build; run fill again then"). Also offer to update `stage` and
`waiting_on` if they have changed. If nothing is empty, say so and stop — don't invent work.

**Step 3f.2 — Discover before asking.** Several gaps can be closed by querying rather than interviewing, and a discovered value is more reliable than a remembered one:

- **Revenue config** — with the Amplitude project id in hand, run the discovery in the *Revenue instrumentation* part of Step 3: `get_amp_taxonomy(action="events")`, then `get_amp_taxonomy(action="properties")` on the renewal event. Show what you found and let the PM correct it.
- **Currency** — `get_amplitude_context(projectId)`; if `currencySettings.targetCurrency` is null and the app sells in several currencies, raise it, and set `currency_filter` as the interim measure.
- **Key Event** — the flow notes often already name a candidate. Propose it rather than asking cold.

**Step 3f.3 — Ask for the rest**, one gap at a time, in the order of the table above. Accept "skip" for any of them and move on; note what was skipped so Step 8f can report it.

**Step 3f.4 — Save.** Go directly to **Step 7** with `overwrite=True`, rebuilding the full `ProjectContext` from the loaded manifest plus the new values. **Do not run Steps 4, 5, 5b or 6** — no `get_metadata`, no `get_design_context`, no flow re-selection. Flows, notes and Figma files carry over untouched.

Then do **Step 8f**, and skip Step 9 unless `.claude/astraler-pm.json` is missing, points at another app, or has no `language`.

### Step 4: Parse each Figma URL

**Create and refresh mode only** — fill mode reached Step 7 already and must not enter here. Steps 4 through 6 are the expensive half of this skill, and running them to add one analytics id is exactly what fill mode exists to avoid.

For every Figma URL the PM provided, extract `fileKey`:

- `figma.com/design/<fileKey>/<fileName>?node-id=<nodeId>` → `fileKey` is the path segment after `design/`
- `figma.com/design/<fileKey>/branch/<branchKey>/<fileName>` → `branchKey` is the live key; set `is_branch=true` and store both
- Non-Figma URLs → reject and re-ask

Build a list of `{label, file_url, file_key, is_branch, branch_key}` tuples. **Label values** the PM chose in Step 3:
- `all-in-one` — single file covering everything (Mode A)
- `onboarding`, `paywall`, `feature` — functional areas (Mode B; `feature` may appear multiple times)
- `design-system`, `wireframes` — supplementary
- Any custom label the PM prefers (e.g., `android-specific`, `tablet-layout`)

Note: if Mode B and PM pasted the same URL for multiple labels (e.g., onboarding + paywall are both in 1 file but PM didn't realize), dedupe by `file_key` and merge labels into a single entry with comma-separated label like `onboarding+paywall`.

### Step 5: Discover flows via Figma connector

Run discovery on **every flow-bearing file** (any file with label `all-in-one`, `onboarding`, `paywall`, or `feature`). Skip `design-system` and `wireframes` — those rarely contain trackable flows.

For each target file:

1. Call `mcp__figma-astraler-mcp__get_metadata` with `fileKey`. This returns the page/frame hierarchy without the expensive code-gen payload.
2. Parse the response into a list of candidate flows — one entry per top-level page (or per large frame inside a page, if the file uses one page with many frames).
3. For each candidate, guess a taxonomy category from the page name:
   - `onboarding*` → `Onboarding`
   - `paywall*`, `upgrade*` → `Paywall`; `subscribe*`, `manage subscription`, `billing` → `Subscription`
   - `home`, `dashboard`, `session*`, `main*` → `In-App`
   - `settings`, `profile`, `account` → `In-App`
   - `login`, `sign up`, `signup`, `signin` → `Auth`
   - `push*`, `permission*` → `Notification`
   - anything else → `In-App` with a note asking PM to confirm

These are the Events & Properties Template's own Category cell values — `/astra-mobile-data-taxonomy` Mode B
reads `flows[]` in as its checklist, so a different spelling here puts two vocabularies in one
column of the exported sheet.

`Subscription Lifecycle` also appears, once, on `Purchase Restored` — every other subscription event reads `Subscription`, so it looks like a slip in the template. The CHANGELOG (row 7.0) counts these as **20 backend events + Purchase Restored**, which reconciles: 20 rows are `Backend → Amplitude HTTP API`, Purchase Restored is `Client → Backend → …`, and one further row — `Subscription Instalment` — has an **empty Source cell** and is not in the CHANGELOG's count. Treat that row as incomplete rather than as a 21st backend event. Never emit it from here, but expect to see it when reading.

If the file's label hints the category (e.g., label=`onboarding` → bias candidates toward `Onboarding` when page name is ambiguous), use that as tiebreaker. Collect flows across all files into a single deduped list — if same page name appears in 2 files, keep the one from the more specific label (`onboarding` > `all-in-one`).

Present the discovered flows as a numbered checklist so the PM can:
- confirm the suggested category or override it
- mark the Key Event flow (⭐) — exactly one flow should be flagged as the app's Aha moment
- add free-form notes per flow
- drop flows that shouldn't be tracked (UI explorations, internal screens, deprecated)

If `get_metadata` fails (Figma connector not authed, file private, network error): surface the exact error, then offer two options — (a) fix access and retry, or (b) skip flow discovery and create the manifest with an empty Flows table (PM can run `refresh` later). Do NOT silently pretend discovery succeeded.

### Step 5b: Cache screen details per flow (saves tokens in downstream skills)

After the PM confirms the flow selection in Step 5, fetch screen-level details ONCE and cache them in the manifest. This eliminates repeat `get_design_context` calls from `/astra-mobile-data-taxonomy`, `/astra-mobile-user-persona`, `/astra-mobile-feature-health-check`, etc.

For each **selected** flow:

1. Call `mcp__figma-astraler-mcp__get_design_context` with the flow's `nodeId`.
2. Extract a compact summary per screen — these four fields only, nothing more:
   - `name` — screen display name
   - `node_id` — Figma nodeId for clickable links
   - `summary` — 1-2 sentence description of what the screen shows / does
   - `user_actions` — list of tap/swipe/view interactions (e.g., `["tap Get Started", "tap Skip"]`). These become the seed for event definitions in `/astra-mobile-data-taxonomy`.
3. Populate `flow.screens[]` + `flow.screens_cached_at = <today ISO>`.

Ask PM: "Cache screen details now? (~2 min per flow, then downstream skills are instant)". Default **yes** unless PM says skip. If skipped, leave `flow.screens = []` — consumers will fetch on demand and save back.

If `get_design_context` fails for a specific flow (timeout, access): surface the error, leave that flow's `screens = []`, continue with others. Don't block the whole Step 5b on one failure.

**Downstream skills (for maintainer reference):**
- `/astra-mobile-data-taxonomy` reads `flow.screens[].user_actions` → auto-derives `Screen Viewed`, `Button Tapped`, `Permission Granted` events
- `/astra-mobile-user-persona` reads `flow.screens[].summary` → grounds personas in actual flow
- `/astra-mobile-feature-health-check` reads `flow.screens[].name` → maps Adoption metric to specific screens

### Step 6: Identify the Key Event — and verify the event exists

The Key Event is the single action that defines activation, and almost every retention and activation number in this toolkit is measured against it. It has two parts, and conflating them is how it goes wrong:

- **the flow** it lives in — a Figma page, recorded with `is_key_event`
- **the event** that fires — an analytics event name, recorded in `key_event`

**Never write an event name without checking the project fires it.** Call `get_amp_taxonomy(action="events", projectId)` and confirm the exact string. A plausible name that does not exist leaves activation and "active user" undefined while looking defined in the manifest, and nothing downstream will error — every query just returns nothing, and someone reads that as bad performance.

*Seen on this toolkit's own reference app: a Key Event was recorded as `Printer Connected` after the PM chose it from a list of flows. No such event existed in the project. Neither did `Print Job Completed`, the other candidate that had been weighed for weeks. Both were plausible; neither was real.*

Work it in this order:

1. Ask which flow holds the Aha moment
2. `get_amp_taxonomy(action="events", projectId)` and show the PM the events that actually fire in that flow's area — chosen from the data, not from memory
3. Confirm the exact event names with them, and set `key_event`. **It takes a list, because the behaviour often has more than one path.** *Seen on this toolkit's reference app: a completed setup flow and an auto-discovered in-network connection are both "connected a printer", and recording only the first undercounted the Key Event 4.4-fold — 4,379 users against 19,303.* Check for a second path before settling on one, and record the union where one exists
4. **Check the event means success on its own.** Many outcome events fire on failure too. If `get_amp_taxonomy(action="properties")` shows a status or result property, the Key Event needs the filter as well — record it in `key_event_filter`. An unfiltered outcome event counts failures as activations
5. Set `is_key_event=true` on exactly one flow

**If no event in the project fits, that is the finding.** Say so, leave `key_event` unset, and route to `/astra-mobile-data-taxonomy` — the event has to be instrumented before activation can be measured at all. Do not record the closest-sounding name to fill the field; an unset Key Event is visibly missing, while a wrong one is invisibly wrong.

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

### Step 8: Refresh-mode diff report

In refresh mode only, after saving, show a diff summary to the PM:

```
📝 Refresh summary for `<slug>`:

Flows:
  ✓ Onboarding (42:156) — unchanged
  ✓ Paywall (42:200) — unchanged
  ⚠️  Home (42:300 → 42:301) — node id changed, marked status=stale
  🆕 Referral (99:1) — new page, suggest category In-App
  ❌ Old Onboarding (42:100) — no longer in Figma, marked status=missing

Analytics / team / notes: preserved unchanged
```

Stale/missing flows remain in the manifest so history isn't lost — they just get a status flag. PM can edit the manifest by hand to remove them.

### Step 8f: Fill-mode report

In fill mode, after saving, report what actually landed — and confirm it landed, by naming the path `save_project_context` returned:

```
📝 Filled `<slug>` → `<path returned by the tool>`

  ✅ analytics.amplitude.revenue — 2 events, gross `$revenue`, net `net revenue est`
  ✅ team.north_star — "..."
  ⏭️  metrics_targets — skipped, still unset
  ⏭️  Key Event — skipped, still unset

Flows, Figma files and notes: preserved unchanged (<n> flows).
Still open: <the skipped gaps, and what each one costs>
```

**If you did not call `save_project_context`, do not print this block.** A fill run that asks questions and never writes leaves the PM believing the manifest changed when it did not — the next skill then asks for the same thing again and the PM has no reason to suspect the save was the problem. Verify by reading back with `get_project_context` when anything about the write was ambiguous.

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

### Step 9b: Connect the project knowledge base (required)

Every project has its own project knowledge base: an MCP server named `astraler-<slug>-kb`, at
`https://<slug>.kb.astraler.com`. The team, designers and other tools read the project's knowledge
from it. The PM does not create it; the **Tech lead** does (it is a Cloudflare instance). Run this
step in first-time setup, and in `refresh` when the folder has no `kb/` yet.

1. **Is it connected?** Call `list_documents` on the `astraler-<slug>-kb` server (its tools appear
   as `mcp__astraler-<slug>-kb__…`).
   - **Answers:** go to 3.
   - **The server is not configured:** ask the PM whether the Tech lead has already sent the project knowledge base
     address and keys. **Yes:** go to 2. **No:** the PM cannot build the project's knowledge yet.
     Tell them, in their language, to ask the Tech lead, and give a message they can paste:

     > Project <name> (`<slug>`) needs its project knowledge base. Please create `astraler-<slug>-kb` and send me:
     > the address, a write token for me, and a read key for the team.

     Then one line on what comes after: when the Tech lead replies, run `/astra-mobile-project-kb`
     and paste the address; it connects and builds from there. No terminal commands here, and no
     second init. Finish the rest of setup, and list the project knowledge base as **missing,
     waiting on the Tech lead** in the summary. Do not build `kb/` before it exists.
   - **Configured but the call fails** (sign-in, 401, unreachable): say which, and ask the PM to
     sign in through `/mcp` or check the address with the Tech lead.
2. **Connect it.** Follow `/astra-mobile-project-kb` `connect` with the address: you add the MCP,
   the PM stores the write token with the one command it gives, restarts, signs in through `/mcp`
   and runs `/astra-mobile-project-kb`, which carries on from step 3.
3. **Build the markdown underneath.** Look for the project's documents: the folder with the most
   `.md` files carrying a `status:` frontmatter (often `docs/` or `docs/<version>/`). Then follow
   `/astra-mobile-project-kb` `init` with that folder and the project knowledge base address, and its first `update`.
   No documents yet: create `kb/` anyway with `docs/` as the source; documents the skills write
   later go there (`standards/README.md` § Filing a document, step 6).
4. **Publish.** Show what the first `update` produced, then `push` once the PM approves.

Explain it to the PM in plain words, without `kb/`, cards or hashes: the project's knowledge lives in
markdown in the repo, gets checked and summarised, and is published to the project's KB for
everyone who works on the app.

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

> Amplitude project id is not set — the nine analytics skills will ask you which
> project to query every time. Run `/astra-mobile-project-init <slug> fill` when you have it.

Same for an unresolved Key Event: if no flow has `is_key_event: true`, name the
candidate flows and note that `/astra-mobile-weekly-report` will skip its Key Event card and
`/astra-mobile-feature-health-check` loses its anchor until one is chosen.

#### What to do next

Do not jump to a document skill. What a project needs next comes from the team's way of working,
which lives in the PM knowledge base, and from what the project already has.

- **PM knowledge base not installed:** step 1 is installing it (Step 0b). Say plainly that the next
  documents are chosen from its playbooks, so they come after. Give only the stage's goal from
  `setup/stages.json`, no skill list.
- **Installed:** `search_knowledge` for what the team's process asks at this stage (the PM Workflow
  stage in `setup/stages.json`'s `workflow`, the gate in `exit`): which documents, in which order,
  approved by whom. Then look at the project's own documents (the folder with `status:`
  frontmatter, and `kb/` if built) and give a short gap list: what exists and at what status
  ("PRD overview: in review"), what is missing, and for each missing one the playbook section that
  asks for it and the skill that drafts it. Something that exists but is not approved comes before
  anything new: getting the PRD approved beats writing a second one.

Keep it to three to five items, in the order the playbook gives.

Next steps (example):
  1. PM knowledge base (astraler-pm-kb): <connected | not installed: run the Step 0b command in this folder, then restart>
  2. Project knowledge base: <connected, built from <folder> | waiting on the Tech lead: send the message above; when the address comes, run /astra-mobile-project-kb>
  3. Next documents, from the team playbook: <the gap list from "What to do next", or "after step 1">
  4. Start a new session in this folder to load the settings (Step 9 wrote the pointer)
  5. When Figma or team/OKRs change, run `/astra-mobile-project-init <slug> refresh`
```

## Refresh semantics

- Figma discovery re-runs — new pages added, renamed pages flagged `stale`, deleted pages flagged `missing`.
- PM Notes section preserved verbatim.
- Analytics / team fields preserved unless PM overrides this session.
- `last_refreshed_at` updated to today.
- `stage` and `waiting_on` preserved. If the refresh brought in something the project was waiting on
  (the designer's Figma), remove that `waiting_on` entry and offer to move `stage` on (design → build).
- `save_project_context` is called with `overwrite=True`.

## Fill semantics

- No Figma calls at all — flows, files and `last_refreshed_at` carry over byte for byte.
- Only fields that were empty get written; an existing value is never overwritten without the PM saying so.
- Discovery beats interviewing: revenue events, currency settings and Key Event candidates are looked up before being asked about.
- `save_project_context` is called with `overwrite=True`, and the run reports the path it returned.
- A fill run that changes nothing says so plainly. It does not print a success summary it didn't earn.

## Tips

- To share an app's context with the team, copy `~/.claude-astraler-pm/<slug>/` into a shared repo or drive. Never share `_shared/` — it points at the App Store key.
- If two apps have near-identical names, use different slugs (`tanning-ios`, `tanning-android` — but usually one manifest per logical app is fine regardless of platform count).
- The manifest is plain JSON — PMs and agents can read or hand-edit any field without running this skill. `_shared/project.schema.json` (referenced by `$schema`) describes every field. Prefer `update_project_context` for single-field changes.
- Schema is versioned (`schema_version: 2`). v2 absorbed the former `team-context.md` fields (team, OKRs, metrics targets, competitors, monetization, tech stack, comm prefs) — one manifest now holds everything. Future changes will migrate automatically via `get_project_context`.
