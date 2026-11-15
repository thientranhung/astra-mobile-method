# Mode A: New Feature Taxonomy

> Read from `/astra-mobile-data-taxonomy` (SKILL.md § Workflow). The Template Structure, Naming Rules,
> Event Categories, the Amplitude QA and Next step in SKILL.md apply here too.

**Trigger:** `<feature name>` mode

When PM says "define tracking for [feature]":

**Step 1: Load project context first, then discover the feature flow**

Before any Figma work, read the **project context manifest** — it probably already contains the Figma file and the flow you need:

**1a. Call `get_project_context(slug=<active_app>)`** (slug comes from the `active_app:` pointer the plugin loads at session start from `.claude/astraler-pm.json`). The returned manifest gives you:
- `figma.files[]` — Figma file URLs + fileKeys, already parsed, already validated
- `flows[]` — pages already discovered with `{page, node_id, category, is_key_event}` — **the flow the PM is asking about is likely already here**
- `staleness_days` — warn if > 30

If the manifest has a matching flow (page name or category matches the PM's request), **use the stored `node_id` directly** and skip straight to Step 1d (per-screen detail). No need to re-run `get_metadata`.

If the manifest is missing entirely: **stop and ask the PM to run `/astra-mobile-setup <slug>` first**. Taxonomy output is noticeably worse without stored flows + analytics IDs + team info (can't cross-reference existing events, can't validate against BigQuery dataset, no persisted categories for future skills). Only fall back to ad-hoc Figma discovery (Step 1b) if the PM explicitly says "proceed without project context".

If the manifest exists but the flow isn't in it: proceed with Step 1b-1c to discover just this feature, then suggest running `/astra-mobile-setup <slug> refresh` after to persist the new flow.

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

**Cache-first strategy** — check `flow.screens[]` in the manifest (populated by `/astra-mobile-setup` Step 5b):

- **If `flow.screens` is populated** (`screens_cached_at` set, list not empty) → **use cache**. Zero Figma call. Each cached screen already has `name`, `node_id`, `summary`, `user_actions` — everything Step 2 needs for event derivation. If cache is older than 30 days, surface a note ("Screen cache is X days old — run `/astra-mobile-setup <slug> refresh` for latest") but proceed with cached data.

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
