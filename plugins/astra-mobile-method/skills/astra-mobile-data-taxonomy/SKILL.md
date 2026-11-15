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

**When not to use:** to record app-level config like analytics ids and Figma files, use `/astra-mobile-setup`. To read a live metric rather than design its event, use `/astra-mobile-metrics-review`.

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
> To close this properly, add the template to the knowledge base (Astraler knowledge; the knowledge admin adds it with `/astraler-knowledge-ingest`).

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

Each run uses one mode. Pick it from the argument (see Usage), then read **only** that mode's file.
Each file keeps its step numbers and its first step calls `get_project_context`, so links such as "Mode D" from other skills still land in the right place.

### Mode A: New Feature Taxonomy

**Trigger:** `<feature name>` mode

Read [references/mode-a-new-feature.md](references/mode-a-new-feature.md) and follow it. Steps 1-9: project context and Figma flow, events, properties, user properties, naming check, xlsx export, markdown output.

### Mode B: New App Taxonomy

**Trigger:** `new app` mode

Read [references/mode-b-new-app.md](references/mode-b-new-app.md) and follow it. Steps 1-5: manifest or bootstrap, template events, mandatory events, the app's Key Event, export.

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

Read [references/mode-d-audit-live-data.md](references/mode-d-audit-live-data.md) and follow it. Steps 1-7: window and boundary, value variants, fill rate, declared vs firing, identity stitching, breaks, output, follow up.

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

## After implementation: QA in Amplitude

Playbook procedure. Share the taxonomy with engineering (`~~project tracker` tickets for the tracking work; `search_knowledge("data governance")` for the add/change review process). Once events are built:
1. Perform the newly tracked event in the mobile app
2. In Amplitude, confirm you are in the **right environment** — development/staging, not production
3. Find the data via user lookup (events triggered by you or a colleague)
4. Check each event and property:
   - is the event triggered as intended?
   - does the event follow governance rules — Title Case, Noun + Verb, description present?
   - does the property follow governance rules — lower case, description present?

## Next step

Events are live and pass QA → `/astra-mobile-first-product-analysis`. Otherwise: ask `/astra-mobile-help`.

## Tips

- Define questions BEFORE defining events — "what do we want to learn?" drives what to track
- Less is more — every event adds cost. Focus on events that drive business decisions
- Always include event properties: paywall_id, placement, from_background are standard
- Key Events are the foundation for retention and activation metrics
- Test tracking in dev environment before shipping to production
- Document everything — future PMs will thank you
