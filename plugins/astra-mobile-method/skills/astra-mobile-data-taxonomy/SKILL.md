---
name: astra-mobile-data-taxonomy
description: Design and audit event tracking for mobile apps. Four modes — define events for a new feature or a whole new app, audit the taxonomy against team standards, or audit the live data itself for split values, unfilled properties, events firing that nobody declared, and events silently blocked at ingestion. Use when adding tracking, before trusting a number, or after any migration or SDK change.
argument-hint: "<feature name | 'new app' | 'audit spec' | 'audit data'>"
---

# Data Taxonomy

> Based on team playbooks: Data Taxonomy Governance Playbook + Events and Properties Template. Uses `search_knowledge` for team standards and existing taxonomy.

Build and manage data taxonomy for product analytics.


> **Every number in this skill's output carries a link to the query that produced it, or a label saying it was assumed.** See [EVIDENCE.md](../../EVIDENCE.md).

> If you see unfamiliar placeholders, or need the rules for reading a connected tool correctly, see [CONNECTORS.md](../../CONNECTORS.md).

## Usage

```
/astra-mobile-data-taxonomy <feature name>     # Mode A — design events for one feature
/astra-mobile-data-taxonomy new app            # Mode B — design the whole taxonomy
/astra-mobile-data-taxonomy audit spec         # Mode C — does the taxonomy match team standards
/astra-mobile-data-taxonomy audit data         # Mode D — does the live data match the taxonomy
```

**The two audits answer different questions and fail independently.** Mode C reads the specification: names, mandatory events, descriptions, PII. Mode D reads what is actually flowing: values split across two spellings, properties declared and empty, events firing that nobody declared, events blocked at ingestion, events that quietly stopped.

A taxonomy can pass Mode C completely while the data underneath is unusable — a property correctly named, documented and approved, and absent from 86% of the events that carry it. If you are unsure which you want, and something you measured looks wrong, you want Mode D.

## When to Use

- **New app**: Set up initial tracking (start from template)
- **New feature**: Define events/properties for a feature being built
- **Audit**: Review existing taxonomy for consistency and gaps
- **Onboarding**: Understand the current tracking setup


**When not to use:** to record app-level config like analytics ids and Figma files, use `/astra-mobile-project-init`. To read a live metric rather than design its event, use `/astra-mobile-metrics-review`.

## Template Structure

The **Amplitude Events & Properties Template** (v3.0) has 10 sheets. PM fills 3 output sheets, the other 7 are reference only. Every sheet ships **app-agnostic** — generic skeleton + section banners, no other app's events/properties/sample-values seeded in, so an export never carries another app's rows. v3.0 adds backend identity-mapping events (`Purchase Restored`, `Sign Out Completed`, `Account Deleted`), multi-subscription support, and a `CHANGELOG` sheet.

### OUTPUT SHEETS (PM creates/fills)

**Sheet 1: `Amplitude Events`** — What user actions to track

| Column | Description | Example |
|--------|------------|---------|
| Category | Event group — use the template's own cell values, Title Case | `Onboarding`, `Paywall`, `Subscription`, `In-App`, `Auth`, `Notification`, `Amplitude Default`, `Experiment` (plus `Subscription Lifecycle`, once, on `Purchase Restored` — a slip; write `Subscription`) |
| Event Name (Display) | Human name shown in Amplitude UI (Title Case, Noun + Verb) | Paywall Viewed, Subscription Renewed |
| Scope | Where this event comes from | template, app-specific |
| Ingested Name | Technical name sent to SDK (snake_case) | paywall_viewed, subscription_renewed |
| Source | Where the event is fired | Amplitude SDK, Front end, Back end |
| Trigger Description | Exactly when the event fires | Fired when user views a paywall screen |
| Event Properties | Numbered list of properties sent with event | 1. paywall id<br>2. placement<br>3. from background |
| User Properties to Set | User properties updated by this event | subscription status, access level |
| Implementation Notes | Dev-facing notes, edge cases | Auto-tracked by SDK. Session timeout = 5 min |

**Sheet 2: `Event Properties`** — Attributes of events

| Column | Description | Example |
|--------|------------|---------|
| Property Name | Display name (lowercase, no underscore) | paywall id, from background |
| Ingested Name | Technical name (snake_case) | paywall_id, from_background |
| Scope | Source of definition | template, app-specific |
| Data Type | Type | string, boolean, integer, float |
| Description | What it contains | Unique id assigned to each paywall variant |
| Sample Values | 2-3 realistic examples | "myDMV_longpaywall", "myDMV_togglepaywall" |
| Used By Events | Which events send this property | Paywall Viewed, Trial Started, all events |

**Sheet 3: `User Properties`** — Attributes of users

| Column | Description | Example |
|--------|------------|---------|
| Property Name | Display name (lowercase, no underscore) | subscription status, access level |
| Ingested Name | Technical name (snake_case) | subscription_status, access_level |
| Source | Who sets it | Amplitude, App, Backend |
| Scope | Source of definition | template, app-specific |
| Data Type | Type | string, boolean, integer |
| Description | What it tracks about the user | Current subscription state |
| Sample Values | Examples | active, cancelled, expired, never_subscribed |
| Set By Events | Events that update this user property | trial_started, subscription_renewed, Auto-set |

### REFERENCE SHEETS (do not recreate — search KB)

These sheets are reference knowledge. Do NOT generate them; search the knowledge base when needed.

> **Check the search actually returned the sheet before using it.** Verified 2026-08-27: the
> Events & Properties Template is **not in the bundled knowledge base** — only the Data Taxonomy
> Governance Playbook and the Product Index & Naming Convention are. So the four sheet lookups
> below (System Properties, BigQuery Schema, Net Revenue Calculation, Billing Data Flow) return
> nothing today, and an empty `search_knowledge` result looks exactly like a result with nothing
> relevant in it.
>
> **When a lookup comes back empty, say which sheet is missing and what it would have settled —
> then ask the PM for it or proceed without and mark that section unverified.** Do not fill the
> gap from memory: these sheets are the authority precisely because the values are app-specific
> and change between template versions. `naming conventions data taxonomy` and
> `data governance` do resolve, against the Governance Playbook and the naming-convention doc.
>
> To close this properly, add the template to the knowledge base (`astra-mobile-knowledge`; the KB admin adds it in the `knowledge/` folder of the astra-mobile-method repo).

- **`System Properties`** — Default fields auto-set by Amplitude SDK (event_type, user_id, device_id, session_id, time, event_id, platform, os_name, country, city…). PM never defines these. Use `search_knowledge("system fields amplitude SDK")`. *(Renamed from `System Fields` in v3.0.)*
- **`BigQuery Schema`** — Backend table schemas for `raw_subscription_events` and related billing tables (event_id, event_timestamp, event_type, apple_notification_type, apple_subtype, app_id…). Use `search_knowledge("bigquery schema raw_subscription_events")` when discussing revenue/subscription analytics.
- **`Net Revenue Calculation`** — Formulas for `revenue_est` and `net_revenue_est`, Amplitude vs BigQuery revenue sources, `_est` naming convention. Use `search_knowledge("net revenue calculation")` for revenue metrics questions.
- **`Billing Data Flow`** — End-to-end pipeline (App Store/Play Console → Backend → BigQuery → Amplitude). Use `search_knowledge("billing data flow pipeline")` for attribution/reconciliation questions.
- **`Naming Conventions`** — Authoritative naming rules (event display/ingested, property display/ingested, product ID format for subscriptions vs consumables). Use `search_knowledge("naming conventions data taxonomy")` to look up a specific rule.
- **`Screen Name`** — Screen-name + action + ingested-string mapping for a flow (v3.0). Ships as a neutral header + example pattern; the PM fills it with their own app's screens.
- **`CHANGELOG`** — Version history of the template (v3.0).

### TEMPLATE-ONLY CATEGORIES (do not regenerate)

**MONETIZATION** and **SUBSCRIPTION LIFECYCLE** are fully covered by the Amplitude Events & Properties Template — every paywall, trial, purchase, and server-side billing event is already defined with the correct properties, source, and user-properties wiring. `export_taxonomy_to_xlsx` loads these rows from the template verbatim.

**Do NOT** generate, rewrite, or extend events/properties for these two categories in Mode A or Mode B output. If the PM asks about paywall or subscription tracking, point them at the template (`search_knowledge("events template monetization")` / `search_knowledge("events template subscription lifecycle")`). If the live taxonomy is missing events here, treat it as a **template-import gap** (re-run export), not a new-event gap.

## Workflow

### Mode A: New Feature Taxonomy

**Trigger:** `<feature name>` mode

When PM says "define tracking for [feature]":

**Step 1: Load project context first, then discover the feature flow**

Before any Figma work, read the **project context manifest** — it probably already contains the Figma file and the flow you need:

**1a. Call `get_project_context(slug=<active_app>)`** (slug comes from the `active_app:` pointer the plugin loads at session start from `.claude/astraler-pm.json`). The returned manifest gives you:
- `figma.files[]` — Figma file URLs + fileKeys, already parsed, already validated
- `flows[]` — pages already discovered with `{page, node_id, category, is_key_event}` — **the flow the PM is asking about is likely already here**
- `staleness_days` — warn if > 30

If the manifest has a matching flow (page name or category matches the PM's request), **use the stored `node_id` directly** and skip straight to Step 1d (per-screen detail). No need to re-run `get_metadata`.

If the manifest is missing entirely: **stop and ask the PM to run `/astra-mobile-project-init <slug>` first**. Taxonomy output is noticeably worse without stored flows + analytics IDs + team info (can't cross-reference existing events, can't validate against BigQuery dataset, no persisted categories for future skills). Only fall back to ad-hoc Figma discovery (Step 1b) if the PM explicitly says "proceed without project context".

If the manifest exists but the flow isn't in it: proceed with Step 1b-1c to discover just this feature, then suggest running `/astra-mobile-project-init <slug> refresh` after to persist the new flow.

**1b. Parse the Figma URL** (only if PM provided a new link, not already in manifest). From `figma.com/design/<fileKey>/<fileName>?node-id=<nodeId>`:
- Extract `fileKey`
- If `node-id` is present, convert `-` back to `:` (e.g. `42-156` → `42:156`) and use as the starting node
- If the URL is `figma.com/design/<fileKey>/branch/<branchKey>/...`, use `branchKey` as `fileKey`

**1c. Call `mcp__figma-astraler-mcp__get_metadata`** with the parsed `fileKey` (and `nodeId` if provided) to get the file's page/frame hierarchy. This is the **cheap discovery call** — returns just the structure, no code-gen. Skip this call entirely if the flow is already in the manifest.

**1c-list. Present the discovered flows as a numbered checklist** for PM to select (whether from manifest or fresh `get_metadata`). Format:
```
Figma loaded. Discovered the following flows in [fileName]:

  [ ] 1. Page "Onboarding" (5 frames) → likely `Onboarding` category
  [ ] 2. Page "Home" (3 frames) → likely `In-App`
  [ ] 3. Page "Paywall" (4 frames) → likely `Paywall`
  [ ] 4. Page "Settings" (6 frames) → likely `In-App`
  [ ] 5. Page "Tanning Session" (8 frames) → likely `In-App` (Key Event?)
  ...

Select flows to add tracking for (e.g. "1,3,5" or "all"):
```
The checklist MUST be populated from the `get_metadata` response — never list generic placeholder flows. If the metadata returns pages but no meaningful frame names, list just the page names and note "(frame names not descriptive — will inspect screens in Step 1d)".

**1d. Get screen details for each selected flow.**

**Cache-first strategy** — check `flow.screens[]` in the manifest (populated by `/astra-mobile-project-init` Step 5b):

- **If `flow.screens` is populated** (`screens_cached_at` set, list not empty) → **use cache**. Zero Figma call. Each cached screen already has `name`, `node_id`, `summary`, `user_actions` — everything Step 2 needs for event derivation. If cache is older than 30 days, surface a note ("Screen cache is X days old — run `/astra-mobile-project-init <slug> refresh` for latest") but proceed with cached data.

- **If `flow.screens` is empty** → fallback: call `mcp__figma-astraler-mcp__get_design_context` with that flow's `nodeId`, extract screens + user_actions, then **write back** to manifest via `save_project_context` so next run hits cache. Notify PM: "Cached N screens for flow X — future runs will be instant."

For each screen (from cache or fresh fetch):
- Review sequentially
- Identify every user action (tap, swipe, view, submit, skip, close) — already in `user_actions` if cached
- Map the flow: Screen 1 → Screen 2 → ... → Completion
- Note branching paths (e.g., user skips vs completes, success vs error)

**Fallback only if `get_metadata` fails** (Figma connector not authed, file not accessible, URL malformed): tell the PM exactly which error you got, then ask them to either (a) fix access and retry, or (b) paste screenshots / describe the flow manually. Do NOT silently skip Figma and ask for a verbal description.

Example — Onboarding flow after Step 1d:
```
Screen 1: Welcome → user views → Event: Onboarding Started
Screen 2: Value prop slides (info-only, no dedicated event) → user swipes → Event: Onboarding Step Viewed (step_name="safe_glow_2x_faster", "personalized_tan_schedule")
Screen 3: Permission request → user taps Allow/Deny → Event: Permission Requested (type=notification, granted=true/false)
Screen 4: Paywall → user views → Event: Paywall Viewed (placement=onboarding, paywall_id=xxx)
  → user taps Subscribe → Event: Trial Started
  → user taps Skip → Event: Paywall Skipped
Screen 5: Home → Event: Onboarding Finished
```

**Step 2: Map screens to categories**

Each Figma flow maps to a category:

| Figma Flow | Category | Example Events |
|-----------|----------|---------------|
| Onboarding screens | `Onboarding` | Onboarding Started/Finished, Step Viewed |
| Paywall screens | `Paywall` | Paywall Viewed/Skipped, Trial Started |
| Core feature screens | `In-App` | Key Event Performed, Feature Viewed |
| Settings screens | `In-App` | Settings Opened, Setting Changed |
| Auth screens | `Auth` | Signup Completed, Login Completed |
| Push permission | `Notification` | Permission Requested, Permission Granted |
| Rating prompt | `In-App` | Rating Prompted, Rating Submitted |

> Note: the `Paywall` row is for **categorizing** a discovered flow only — do not define paywall/subscription events yourself.
>
> The template has **no rating category**; rating prompts sit under `In-App`. A screen whose flow is
> about managing a subscription rather than selling one is `Subscription`, not `Paywall`. They are template-only (see "TEMPLATE-ONLY CATEGORIES" above); pull them via `export_taxonomy_to_xlsx` / `search_knowledge`.

**Step 3: Search existing taxonomy**
Call `search_knowledge("events template [feature area]")` to check:
- Does a similar event already exist? (don't duplicate)
- What's the naming pattern for this category?
- What properties are standard?

**Step 4: Define events**
For each user action worth tracking, define:

```
Event:
  Category: [match the template's Category cells: Onboarding, Paywall, Subscription, In-App, Auth, Notification, Amplitude Default, Experiment. The ALL-CAPS strings in the template are section banner rows, not category values — using them puts two spellings in one column]
  Event Name (Display): [Title Case, Noun + Verb — e.g., "Video Watched", "Product Viewed"]
  Scope: app-specific
  Ingested Name: [snake_case — e.g., "video_watched", "product_viewed"]
  Source: [Front end / Back end / Amplitude SDK]
  Trigger Description: [When exactly this event fires]
  Event Properties: [numbered list of properties sent with this event]
  User Properties to Set: [list of user properties updated by this event]
  Implementation Notes: [dev-facing notes, edge cases]
```

**Step 5: Define event properties**
For each new property:

```
Property:
  Property Name: [lowercase no underscore — e.g., "video duration"]
  Ingested Name: [snake_case — e.g., "video_duration"]
  Scope: app-specific
  Data Type: [string / boolean / integer / float / array<string>]
  Description: [what this property contains]
  Sample Values: [2-3 realistic examples]
  Used By Events: [which events send this property]
```

#### Data Type Guidance

- **Multi-select UI** (user can pick >1 option) → `array<string>`. Never flatten multiple selections into a comma-separated string.
  - Example: "What's your goal?" screen where user checks several → `goal_name: ["tan_faster", "even_tone"]`, not `"tan_faster,even_tone"`.
- **Single-select** → `string` holding the chosen value itself (`goal_name: "tan_faster"`). Not a boolean.
- **No redundant booleans.** `is_selected: true` on a selection event is a tautology — the event firing *is* the selection; carry the value (`goal_name`, `option_name`) instead. Booleans earn their place only when they add independent state (`is_retake`, `from_background`, `has_photo`).
- **Entry / re-entry context.** When one action is reachable via multiple paths (first-time vs retake, onboarding vs settings, success vs retry), add a property (`is_retake`, `entry_source`, `placement`) rather than splitting into separate events.
  - Example: `Skin Scan Initiated` must include `is_retake: boolean` so first scan vs user-triggered retake is distinguishable without a second event.

**Step 6: Define user properties (if needed)**
For properties that describe the user state:

```
User Property:
  Property Name: [lowercase no underscore]
  Ingested Name: [snake_case]
  Source: [App / Backend / Amplitude]
  Scope: app-specific
  Data Type: [string / boolean / integer / float]
  Description: [what it tracks about the user]
  Sample Values: [examples]
  Set By Events: [events that update this property]
```

**Step 7: Validate against Naming Conventions sheet**

Checklist:
- [ ] Event Name (Display): Title Case, Noun + Verb?
- [ ] Event Ingested Name: snake_case, lowercase?
- [ ] Property Name (display): lowercase, **no underscore**?
- [ ] Property Ingested Name: snake_case?
- [ ] Product ID follows format? Four separate formats in the template — subs `{product_key}_{tier}_{price}_{duration}_{trial_duration}_{intro_price}`, consumable `{product_key}_cons_{price}_{description}`, non-consumable `{product_key}_noncons_{price}_{description}`, one-time `{product_key}_otp_{price}_{description}`
- [ ] Product type uses the fixed enum? `weekly`, `monthly`, `bi_monthly`, `quarterly`, `semi_annual`, `yearly`, `lifetime`, `non_consumable`, `consumable`, `non_renewing_subscription` — the template says use exactly these across all events
- [ ] No PII tracked?
- [ ] Could this be an event property instead of a new event?
  - Example: "Settings Paywall Viewed" → use "Paywall Viewed" with property `placement = settings`
- [ ] Event already exists in template? Don't create duplicate
- [ ] All properties have `Scope`, `Data Type`, `Description`, `Sample Values`, `Used By Events`?
- [ ] Key Events identified for Aha/Habit moments?

**Step 8: Export to xlsx (recommended)**

After PM reviews the markdown output and approves:

1. Call the MCP tool `export_taxonomy_to_xlsx` with the same data. It loads the bundled Amplitude template (preserving SDK defaults, system fields, BigQuery schema, naming conventions) and appends the new rows into `Amplitude Events`, `Event Properties`, and `User Properties` sheets. The file is generated in a **system temp path** and returned in the tool result.
2. **Copy the file into the working directory** as `./pm-docs/data-taxonomy/<YYYY-MM-DD>-<feature-slug>.xlsx`. The temp path doesn't last.
3. Give the PM that path so they can open it in Excel, Numbers or Sheets.

Skip this step only if PM explicitly wants markdown-only output.

**Step 9: Markdown output (3 output sheets)**

```markdown
# Data Taxonomy: [Feature Name]

## 1. Amplitude Events

| Category | Event Name (Display) | Scope | Ingested Name | Source | Trigger Description | Event Properties | User Properties to Set | Implementation Notes |
|----------|---------------------|-------|---------------|--------|--------------------|-----------------|------------------------|----------------------|
| [cat] | [Title Case] | app-specific | [snake_case] | [Front end/Back end] | [trigger desc] | 1. prop1<br>2. prop2 | [user prop] | [dev notes] |

## 2. Event Properties

| Property Name | Ingested Name | Scope | Data Type | Description | Sample Values | Used By Events |
|--------------|---------------|-------|-----------|-------------|---------------|----------------|
| [lowercase] | [snake_case] | app-specific | [string/boolean/integer/float] | [what it contains] | [2-3 examples] | [event1, event2] |

## 3. User Properties

| Property Name | Ingested Name | Source | Scope | Data Type | Description | Sample Values | Set By Events |
|--------------|---------------|--------|-------|-----------|-------------|---------------|---------------|
| [lowercase] | [snake_case] | [App/Backend] | app-specific | [string/boolean] | [user attribute] | [examples] | [event1] |

## Validation Checklist
- [ ] Event Name (Display): Title Case, Noun + Verb
- [ ] Property Name: lowercase, no underscore
- [ ] Ingested names: snake_case
- [ ] Product ID format matches Naming Conventions sheet
- [ ] No PII tracked
- [ ] No duplicate events (checked against existing taxonomy via KB)
- [ ] Properties reused instead of new events where possible
- [ ] All rows have Scope, Data Type, Description, Sample Values
- [ ] Key Events identified for Aha/Habit moments
- [ ] Figma flow reviewed — every key screen has tracking

## Related Reference (in Knowledge Base — do not recreate)
- System Fields (SDK defaults): `search_knowledge("system fields amplitude SDK")`
- BigQuery Schema: `search_knowledge("bigquery schema raw_subscription_events")`
- Net Revenue formulas: `search_knowledge("net revenue calculation")`
- Billing Data Flow: `search_knowledge("billing data flow pipeline")`
- Naming Conventions: `search_knowledge("naming conventions data taxonomy")`
```

### Mode B: New App Taxonomy

**Trigger:** `new app` mode

When PM says "set up tracking for new app":

**Step 1: Load project context, or bootstrap if missing**

Call `get_project_context(slug=<active_app>)` first.

- **If manifest exists with flows:** use `flows[]` directly as the checklist — each entry already has page name, node_id, category, and the Key Event flag. Present to PM and skip to Step 2. No Figma connector calls needed.
  - **Manifests written before 2026-08-27 hold ALL-CAPS categories.** Map them before use, or the
    export puts two spellings in one column: `ONBOARDING`→`Onboarding`, `IN APP EXPERIENCE`→`In-App`,
    `SIGNUP / SIGN IN`→`Auth`, `NOTIFICATIONS & PERMISSIONS`→`Notification`, `EXPERIMENTATION`→`Experiment`.
    **`MONETIZATION` is one-to-many** — a paywall screen is `Paywall`, a manage-subscription or billing
    screen is `Subscription`. Only the flow's content decides, so ask rather than guess.
- **If manifest exists but has no flows** (empty table): the PM ran `/astra-mobile-project-init` without completing discovery. Tell them to run `/astra-mobile-project-init <slug> refresh` first, or fall back to manual `get_metadata` + checklist (same as Mode A Step 1c).
- **If no manifest exists:** for a "new app taxonomy" workflow, **the right action is to run `/astra-mobile-project-init <slug>` first** — it does exactly the "ask Figma URL + discover flows + classify categories" dance and persists it. Tell the PM to run it, then come back to `/astra-mobile-data-taxonomy`. Only fall back to inline `get_metadata` discovery if the PM insists on skipping `/astra-mobile-project-init`.

Rationale: Mode B is the widest-scope use of this skill; caching the discovery in the manifest means subsequent skills (user-persona, feature-health-check, etc.) all get the same flows for free.

**Step 2:** Pull the full template events from KB: `search_knowledge("events template")`

**Step 3:** List mandatory events from template:
- AMPLITUDE DEFAULT EVENTS (auto-tracked)
- ONBOARDING events (Onboarding Started/Finished, Onboarding Step Viewed — see guidance below before emitting)
- **Home Screen Viewed** (fires when the main/home screen first appears post-onboarding — baseline for engagement funnel; do NOT omit)
- MONETIZATION events — **use template verbatim, do NOT redefine** (see "Template-only categories")
- SUBSCRIPTION LIFECYCLE events — **use template verbatim, do NOT redefine**
- IN-APP EXPERIENCE (Key Event — app-specific)
- EXPERIMENTATION (Experiment Enrolled)

#### Guidance: Onboarding Step Viewed

Do NOT fire `Onboarding Step Viewed` for steps that already have a dedicated event (e.g., `Paywall Viewed`, `Permission Requested`, `Goal Selected`, `Skin Scan Initiated`, `Home Screen Viewed`). Doubling up breaks funnel math.

Keep `Onboarding Step Viewed` only for **informational / non-interactive screens that don't need their own event** — e.g., "Your personalized tan schedule is ready", "Get a safe glow 2x faster". Pass `step_name` so each info screen is distinguishable.

If every onboarding screen already has a dedicated event, **drop `Onboarding Step Viewed` from the taxonomy entirely** and replace with the standalone events.

**Step 4:** Define app-specific Key Event
- What is this app's Aha moment action? The Key Event is the event (or events) that constitute the Aha moment
- A Key Event **can be a combination** — e.g. "Lesson Completed" OR "Test Completed" both count. Don't force a single event if the app's value arrives through more than one action
- Define as "Key Event Performed" with relevant properties

> **Governance rule — Key Events define active users.** Per the playbook, a weekly active user is someone who performed the **Key Event** that week, and retention is measured on Key Event repetition. Active users and retention are **never** computed from app opens alone. Flag this to the PM when setting the Key Event: it is the number every downstream metric inherits.

**Step 5:** Output full taxonomy using template format, then call `export_taxonomy_to_xlsx`

### Mode C: Audit Existing Taxonomy

**Trigger:** `audit spec` mode

When PM says "audit taxonomy" or "check tracking":

**Step 1:** Ask PM to provide current event list or pull from Amplitude

**Step 2:** Check against template:
- Missing mandatory events?
- Naming violations? (not Title Case, not Noun+Verb)
- Properties without descriptions?
- Duplicate events that should be properties?
- PII being tracked?

**Step 3:** Output audit report with findings and fixes

**Mode C reads the specification.** It answers "does the taxonomy match the standard" — names, mandatory events, descriptions, PII. It does not look at the data flowing through those events, so a perfectly well-formed taxonomy can pass it while the data underneath is unusable. That is Mode D.

### Mode D: Audit Live Data

**Trigger:** `audit data` mode

When PM says "audit the data", "is the tracking healthy", or after any migration, SDK change, or release that touched instrumentation.

Mode C asks whether the spec matches the standard. **Mode D asks whether the data matches the spec** — and the two fail independently. A property can be named correctly, documented, approved, and empty on most of the events that carry it.

**Step 1 — Establish the window and the boundary**

Call `get_project_context`. If `analytics.migration` is present and `status` is `in_progress`, run the checks **after `client_plateau`** and again on the period before it. The comparison is the point: a defect that appears only on one side of the boundary is a migration artefact and needs a backfill decision, while one on both sides is a live bug.

**Step 1b — When an event's name doesn't tell you what it means, read the screen, not the data**

An event called `X Started` may fire when the user opens the X tab or when they begin an X job,
and those are different metrics wearing one name. Every rate built on it inherits the ambiguity,
and comparing two features whose `Started` events sit at different depths compares nothing.

Try the properties first: an event that carries the job's parameters (a recipient, a source, a
file) is a job event; one carrying only session-level context is probably a surface. If that is
inconclusive, **go to `~~design` and find the screen the event sits on.** The layout settles it
in a way no query can — a tab whose root screen *is* the compose form has no separate "started"
moment to instrument, so its entry event and its job event are the same event by construction.

> *Resolved this way on a real app: a fax `Started` event looked catastrophic at 2.96%
> start-to-preview. The fax tab's root screen turned out to be the composer itself, so the event
> was a surface event by position and a job event by name. The comparison feature instrumented
> the two separately, so the original matrix had been comparing one feature's surface against
> another's job. Re-anchored on a common surface, the ordering inverted.*

**One heuristic that sounds right and is not:** "surface events fire more times per user."
Measured on that app, the suspected surface event fired **1.38×** per user against a confirmed
surface event's **1.70×** — the wrong way round. Frequency reflects how often people revisit a
screen, not how deep the screen is. Record the negative when you test it, so the next run does
not spend the query.

**Step 2 — Value variants**

For each property that behaves like an enum, group events by it and list every distinct value with its count.

Flag values that differ only by spelling, case, separator or locale — `user_cancelled` / `user_canceled`, `iOS` / `ios`, `sign_up` / `signup`. These pass every naming rule in Mode C, because the *property* is named correctly; it is the *values* that split.

**This is the highest-severity check in Mode D**, because the failure is silent and directional: every chart filtered to one spelling quietly drops the other, and the loss looks like a decline rather than an error. Report the split as a share of total, and say which analyses are currently wrong because of it.

Fix in the analytics tool with a value merge where one is available, so history is repaired rather than only the future.

**Step 3 — Fill rate**

For each declared property, measure what share of its events actually carry it, and plot that share over time.

- **Uniformly low** → the property was specified but never implemented, or is only sent on some code paths. Find which.
- **Low early, high later** → added mid-flight. Everything before the change is unusable for any analysis that splits on it, and nobody will notice unless it is written down.
- **High early, low later** → it broke. This is the urgent shape.

State the fill rate next to any property a downstream skill relies on. A property populated on 14% of events does not divide a population; it selects a biased sixth of it.

**Step 4 — Declared vs firing**

`get_amp_taxonomy(action="events", projectId)` reports plan membership and ingestion as a `status` per event — `live` (in the plan and arriving), `unexpected` (arriving but never added to the plan), `blocked` (in the taxonomy but dropped at ingestion). Ask for `volume` and `lastSeen` in `fields` to tell "declared, never fired" apart from "fired once, long ago". The three findings:

- **Declared, never fired** — specified and not implemented, or implemented and broken. Every plan built on it is waiting on work nobody scheduled.
- **Firing, not declared** (`unexpected`) — shipping events nobody reviewed. Occasionally a PII finding, always a sign the spec and the app have diverged. **Report the ratio, not the list.** A handful of unexpected events is normal drift; a taxonomy where nearly everything is unexpected means there is no governed plan at all, and saying that once is more useful than listing eighty events.
- **Blocked** — in the taxonomy and being discarded at ingestion. This is the quietest of the three: the event looks defined, dashboards built on it return nothing, and nobody connects the two. Check session events specifically, since blocking those silently disables every session-based metric.

Also read `lastSeen` per event. An event whose `lastSeen` is weeks old has stopped, and that belongs in Step 5 — but it is cheapest to spot here, in a list you already have.

**Step 4b — Identity stitching across sources**

If the app has more than one event source — an SDK plus a server-side store pipe — check they resolve to the same user, because a broken join silently caps every funnel that crosses the boundary.

**Measure it with a conversion window long enough for the behaviour, or you will find a defect that isn't there.** Take a pair that must connect — a subscriber who renewed has opened the app since — and give the funnel a window of weeks, not the one-day default. *Seen on a real app: the same pair returned 7.6% at the default and 89.6% at thirty days. The first number was reported as broken identity and propagated into three skills before a second run caught it.*

A genuinely low result at a generous window is identity, and then it is the most consequential defect in this mode: it breaks every cross-boundary funnel at once, silently, always downward. The fix is usually one line — set the analytics user id to the identifier the server pipe already sends, which subscription events normally carry as an account token.

A low result at the default window is a window problem. Rule that out first; it is cheaper and far more common.

**Step 5 — Breaks over time**

For the events and properties the app's key metrics rest on, plot volume daily and look for step changes, cliffs, and events that stop.

Separate the three causes before reporting, because they lead to different people: a migration boundary (expected, and `analytics.migration` should already name it), an app release (check the date against release history), and a genuine break (neither of the above).

**Step 6 — Output**

```markdown
# Live Data Audit: [App]

**Window:** [range] · **Migration boundary:** [client_plateau, or none]

## Blocked analyses — ranked by what they cost
| Missing | Blocked | Skills | Question it stops |
_From `blocked_analyses` in the manifest, sorted by `hit_count` descending. This is the
only section here whose priority is measured rather than judged: a gap that has stopped six
analyses outranks one that has stopped one, whatever either looks like in isolation. If the
list is empty, say so — and note that empty may mean nothing is blocked or may mean nothing
has been recorded yet._

## Value variants — fix first
| Property | Values that should be one | Split | Analyses currently wrong |

## Fill rate
| Property | Fill % | Shape over time | Who depends on it |

## Declared but never fired
| Event | In plan since | Owner |

## Firing but not declared
| Event | Volume | PII risk |

## Breaks
| Event | When | Migration / release / genuine |

## Healthy
[Checked and fine — so the next audit can see what was already confirmed]
```

**Step 7 — Follow Up**

- Value variants → merge in the analytics tool, then re-run any analysis that filtered on the affected property
- Property added mid-flight → record it in `analytics.migration.notes` via `/astra-mobile-project-init <slug> fill`, so every later skill knows the data before that date cannot be split on it
- Declared but never fired → `/astra-mobile-sprint-planning`, it is engineering work
- A break that is neither migration nor release → `/astra-mobile-metric-investigation`

## Naming Rules (from `Naming Conventions` sheet)

| Rule | Convention | Good | Bad |
|------|-----------|------|-----|
| Event Name (Display) | Title Case, Noun + Verb | Paywall Viewed, Subscription Renewed | paywall_view, sub_renew |
| Event Name (Ingested) | snake_case, lowercase | paywall_viewed, subscription_renewed | PaywallViewed, paywall-viewed |
| Subscription event prefix | No prefix | trial_started, subscription_renewed | server_trial_started |
| Event Property (Display) | lowercase, **no underscore** | product id, from background | product_id, productId, FromBackground |
| Event Property (Ingested) | snake_case | product_id, from_background | productId, product-id |
| User Property (Display) | lowercase, no underscore | access level, subscription status | access_level, AccessLevel, sub_status |
| Product ID — Subscription | `{product_key}_{tier}_{price}_{duration}_{trial_duration}_{intro_price}` | `dmv_1999_1w_0d`, `print_photo_999_1w_3d` | `com.astralerstudio.dmv.week3` |
| Product ID — Consumable | `{product_key}_cons_{price}_{description}` | `dmv_cons_399_coins100` | `dmv_399_coins` |
| Product ID — Non-consumable | `{product_key}_noncons_{price}_{description}` | `dmv_noncons_999_noads` | `remove_ads_dmv` |
| Product ID — One-time purchase | `{product_key}_otp_{price}_{description}` | `dmv_otp_5999_lifetime`, `dmv_otp_2999_upgrade` | `lifetime_dmv` |
| Product type enum | `weekly`, `monthly`, `bi_monthly`, `quarterly`, `semi_annual`, `yearly`, `lifetime`, `non_consumable`, `consumable`, `non_renewing_subscription` | `yearly` | `sub_weekly`, `OneTime` |
| No PII | Use abstracted segments | `user_segment = premium` | `email`, `phone_number` |
| Use properties, not new events | `Paywall Viewed` + `placement=settings` | — | `Settings Paywall Viewed` |

**Common Verbs:** Completed, Failed, Tapped (not Clicked!), Viewed, Selected, Submitted, Performed, Skipped, Closed, Started, Purchased, Expired, Renewed, Cancelled

## Event Categories (from template)

> These ALL-CAPS names are the template's **section banner rows**. They are not the values that
> go in the `Category` column — those are Title Case (`Onboarding`, `Paywall`, `Subscription`,
> `In-App`, `Auth`, `Notification`, `Amplitude Default`, `Experiment`). Verified by reading
> every Category cell in v3.0. `Subscription Lifecycle` also appears, once, on `Purchase Restored` — every other subscription event reads `Subscription`, so it looks like a slip in the template. The CHANGELOG (row 7.0) counts these as **20 backend events + Purchase Restored**, which reconciles: 20 rows are `Backend → Amplitude HTTP API`, Purchase Restored is `Client → Backend → …`, and one further row — `Subscription Instalment` — has an **empty Source cell** and is not in the CHANGELOG's count. Treat that row as incomplete rather than as a 21st backend event — it is missing its **Ingested Name** as well. Like the banner list, this is verified by reading the workbook: the Source column *is* indexed, but one row inside a chunk of many will not surface for a query about it, so an empty search result here is the retrieval limit and not a refutation. Use `Subscription` for new rows, but expect to see it when reading.

The nine banner rows in v3.0, verbatim. **Verified by reading the workbook, not by
`search_knowledge`** — a banner is a single string inside a chunk of table rows, so it is
indexed but will not rank for a query naming it. If you try to confirm this list by search
and only half of it comes back, that is the retrieval limit, not a missing row.

- **AMPLITUDE DEFAULT EVENTS** — Auto-tracked by SDK
- **ONBOARDING** — Onboarding flow tracking
- **PAYWALL & MONETIZATION (CLIENT-SIDE)** — Paywall, trial, purchase — **template-only, do not regenerate**
- **SUBSCRIPTION LIFECYCLE (Backend → Amplitude HTTP API)** — Server-side subscription events — **template-only, do not regenerate**
- **IN-APP EXPERIENCE** — Core app functionality, Key Events (must include `Home Screen Viewed`)
- **SIGNUP & SIGN IN** — Authentication events
- **PUSH NOTIFICATIONS** — Push and permission events
- **EXPERIMENTATION** — A/B test enrollment
- **NEW EVENTS — added per User Identity Mapping Spec** — identity events added in v3.0

*Three names previously listed here are not in the template and have been removed:
`ACQUISITION SIGNALS`, `RATING & REVIEW`, and a bare `MONETIZATION`. `SIGNUP / SIGN IN` and
`NOTIFICATIONS & PERMISSIONS` were the wrong wording for `SIGNUP & SIGN IN` and
`PUSH NOTIFICATIONS`. Rating prompts have no section of their own; they are `In-App` events.*

## Follow Up

- Share taxonomy with engineering for implementation
- Use `search_knowledge("data governance")` for the add/change review process

**After implementation — QA in Amplitude** (playbook procedure):
1. Perform the newly tracked event in the mobile app
2. In Amplitude, confirm you are in the **right environment** — development/staging, not production
3. Find the data via user lookup (events triggered by you or a colleague)
4. Check each event and property:
   - is the event triggered as intended?
   - does the event follow governance rules — Title Case, Noun + Verb, description present?
   - does the property follow governance rules — lower case, description present?
- Create `~~project tracker` tickets for tracking implementation
- Set up `/astra-mobile-first-product-analysis` after events are live

## Tips

- Define questions BEFORE defining events — "what do we want to learn?" drives what to track
- Less is more — every event adds cost. Focus on events that drive business decisions
- Always include event properties: paywall_id, placement, from_background are standard
- Key Events are the foundation for retention and activation metrics
- Test tracking in dev environment before shipping to production
- Document everything — future PMs will thank you
