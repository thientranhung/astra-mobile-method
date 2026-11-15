# Setup: Figma

> Part of `/astra-mobile-setup`. Read it in create or refresh mode when the PM has Figma files to record. Never in fill mode.

## Figma in the Step 3 wizard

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

At least ONE URL is required for flow discovery. PM can also skip all Figma URLs — manifest will be saved without flows, they run `/astra-mobile-setup <slug> refresh` later.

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
