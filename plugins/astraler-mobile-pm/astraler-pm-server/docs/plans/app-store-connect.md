# App Store Connect — plan

Status: approved 2026-09-22. Phase 1a shipped in v1.36.0, Phase 1b in v1.37.0. Phases 2 and 3 built on branch asc-remaining-phases, previews verified, no live write yet. Everything else ships in one release.

## Goal

Give the PM toolkit four App Store Connect areas: analytics reports, sales reports, customer
reviews (read and reply), and App Store information and versions (metadata). Finance reports are
out — see Phase 1c.

## Approach: extend the Python client, use asc-cli as a reference

All calls go through `src/pm_assistant/tools/app_store_connect.py`, which already signs requests
with the one key in `<data dir>/app-store-connect.json` and tells a wrong-team 403 from a
wrong-role 403.

[asc-cli](https://github.com/rudrankriyam/App-Store-Connect-CLI) (MIT) is **not** a runtime
dependency. We read its Go source to learn the endpoints, parameters and parsing, then write the
Python ourselves. If a piece is copied close to verbatim, credit it in a comment.

Why not depend on asc-cli:

1. **One more install for every PM.** Installation is where PMs already get stuck.
2. **Credential resolution we don't control.** On 2026-09-22 the `asc` bundled with Orbit ignored
   the key passed by environment and used Orbit's stored default key — a different team. For a
   read that is a 403. For a write it would be a reply or a metadata change on another team's
   app, with no error.
3. **The base already exists.** Auth, JWT and the 403 diagnosis are written and tested in use.

The Orbit MCP (`asc_*` tools) is not used either: it is built for submission (create app, create
version, set price, submit), needs the Orbit app running, and covers the high-risk writes this
plan leaves out on purpose.

## Rules for every tool

- **Read and write are separate tools.** A write tool never also reads-and-acts.
- **Every write is two steps.** Called without `confirm=True` it returns a preview of exactly what
  would change and does nothing. With `confirm=True` it acts, and returns what it did. Apple has no
  sandbox for review replies or metadata, so the preview is the only safety net.
- **Verify the key before a write.** The write tool checks that the app belongs to the team of the
  configured key before sending anything.
- **Least privilege.** Reading reports needs a key with role Admin, Sales and Reports, or Finance
  (Apple docs, *Analytics*). Writes need a role that can edit the app. Plan for two keys: one
  read key, one write key. The config holds one key today — Phase 2 extends it.
- **Out of scope, on purpose:** submit for review, pricing, in-app purchases and subscriptions,
  screenshots, TestFlight.

## Phases

### Phase 1a — ratings and review summaries (read) — works with today's key

| Tool | Source | Notes |
|---|---|---|
| `fetch_app_store_ratings` | Public iTunes lookup (`itunes.apple.com/lookup`) — no key | Average rating and rating count per storefront. **No star histogram:** asc-cli scrapes one from an HTML page (`internal/itunes/ratings.go`) and its own code calls that best-effort, so it is left out rather than shipped fragile |
| `fetch_app_store_review_summaries` | `GET /v1/apps/{id}/customerReviewSummarizations`, `filter[platform]`, `filter[territory]`, `include=territory` | Apple's own summary of reviews. Without `include=territory` the territory relationship comes back empty. Reference: `internal/asc/customer_review_summarizations.go` |

Verified 2026-09-22 against Smart Printer (1597439129): summaries HTTP 200 with the current key
(one summary, USA); lookup returns US 4.20824 from 77,698 ratings, GB 3.95116 from 3,522, VN
4.68851 from 122; an invalid country code is reported in `errors`, and an app outside the key's
team gets the existing 403 team-or-role diagnosis.

Plugin side: `/app-review-analysis` uses both as context before it analyses individual reviews.

### Phase 1b — analytics reports (read) — shipped in v1.37.0

Shipped as `list_app_store_analytics_reports`, `fetch_app_store_analytics` and
`create_app_store_analytics_request` (preview unless `confirm=True`, refuses a duplicate ONGOING
request). Verified on Smart Printer, 2026-09-22, with key `2JD9V949YV`:

- An ONGOING request already existed (156 reports), so data was available at once — the 1–2 day
  wait only applies to a new request.
- **Late data is real.** Impressions for 2026-09-18 arrived in three instances as 152,845, then
  152,978, then 153,035. Summing instances gives 458,858. Per date, the latest instance wins.
- **Unique columns are not additive** across rows; they are returned as "summed — overcounts".
- **Downloads skip the product page.** 14–20 Sep: 44,930 first-time downloads against 27,172
  product-page views — most downloads come straight from search results (`Page Type = No page`).
  A single "page view → download" ratio passes 100%; the skills use two ratios instead.
- Segment checksum is the MD5 of the gzip file.
- Speed: first call for a 7-day window 6.2 s (8 instances, 6 parallel downloads); a second call on
  the same report 0.8 s (parsed instances cached in memory — they never change once published).

Original notes:

- `create_app_store_analytics_request` — once per app, ongoing access
- `fetch_app_store_analytics_report` — list reports, pick instances by granularity (daily /
  weekly / monthly), download and join segments, return a summary

From Apple's docs: the first report takes **1–2 days**; after that, reports update daily; some
reports have Standard and Detailed levels; a report instance can span several segment files.
Apple adds noise or withholds small totals for privacy. **Before writing code, read Apple's
analytics reports glossary** to choose which reports to use.
Reference: `internal/asc/analytics.go`, `cmd/ascd/analytics.go`.

Plugin side: `/aso-keywords`, `/diagnose-acquisition`, `/weekly-report`.

### Phase 1c — sales (read) — needs a Sales and Reports key and the vendor number

- `fetch_app_store_sales_report` — `GET /v1/salesReports` (gzip TSV). Types `SALES`,
  `SUBSCRIPTION`, `SUBSCRIPTION_EVENT` (also `PRE_ORDER`, `NEWSSTAND`, not relevant to this team);
  subtypes `SUMMARY` / `DETAILED`; frequency daily, weekly, monthly, yearly. Reference:
  `internal/asc/analytics.go`, asc-cli `commands/analytics.mdx`.

Team key only (Apple docs, *Sales and Finance*); the Sales and Reports role reads sales reports
(Apple docs, *Analytics*).

**Finance reports are out of scope (decided 2026-09-22).** They are monthly aggregates of what
Apple actually paid — proceeds, regional taxes, commission adjustments, currency conversion,
settlement dates — which is accounting reconciliation, not a PM question, and too slow for one
(monthly only). They also need Account Holder, Admin or Finance (asc-cli `commands/finance.mdx`),
a role PMs should not hold.

Proceeds in sales reports come before the final adjustments only finance reports carry. Label them
"proceeds per Apple Sales Reports", never "revenue received". **Decided 2026-09-22: the source of
record stays AppsFlyer ROI360 → Amplitude; Apple's Sales Reports are a cross-check for the iOS
share.** Apple's definitions are in the plugin's `MEASURING-REVENUE.md`, *Cross-check*.

Plugin side: `/diagnose-monetization`, `/weekly-report`, `/metrics-review`.

**Status 2026-09-22: built on branch `asc-remaining-phases`, not released.** Read-only test against
real SALES, SUBSCRIPTION and SUBSCRIPTION_EVENT reports of the Account 1 team (its own vendor
number), then Kainsuite (vendor 92905214). Findings the synthetic tests missed:
- Apple had moved SUBSCRIPTION and SUBSCRIPTION_EVENT to format `1_4` (asc-cli lists up to `1_3`);
  `1_0` gets a 400 naming the latest version. The tool retries once with the version Apple names.
- Text columns that are empty on a quiet day (offer names, cancellation reason, CMB, Client…)
  looked numeric; a measure now needs at least one non-empty value, all numeric.
- Currency is a single space where there is no money (free downloads); grouped as `(none)`.
- `Units` in SALES mixes downloads, updates and in-app purchases — the result warns unless grouped
  by `Product Type Identifier`.
- A wrong vendor number once gave a 500, not a 400; the error says to check it first.
- **Prices are per unit, not totals** (Apple, *Summary Sales Report*: "Developer Proceeds (per
  unit)"; *Subscription Report*: "The proceeds for each subscription"). The first build summed them,
  which is meaningless. SALES now reports `Developer Proceeds × Units` and `Customer Price × Units`;
  SUBSCRIPTION drops the prices and says it is a snapshot of active subscriptions, not revenue.
  Caught on the Kainsuite reports (vendor 92905214, key 2JD9V949YV), 2026-09-22.
- **Independent verification (2026-09-22) found two more, both fixed and re-checked live:**
  - *Filtering SALES by app id dropped every in-app purchase.* An IAP row's Apple Identifier is its
    own id; the app appears only as its SKU in Parent Identifier. The filter now adds rows whose
    Parent Identifier is the app's SKU. Smart Printer, week to 2026-09-20: USD IAP proceeds went
    from 0 to 156,558.09 (IAY 156,425.09 + IA1 133.00), matching a direct count.
  - *Refunds added to spend.* A refund row has negative Units and negative Customer Price; their
    product is positive. Now |price| × Units. Kainsuite, August 2026, USD: 2,081,387.54 → 1,909,031.20.
  - Also: Grace Period and Offer Code columns were being dropped as non-measures; an ungrouped
    SUBSCRIPTION_EVENT summed all event kinds silently (now warns); TSV parsed without quoting;
    403/404 messages named reviews for every tool; write previews could claim "no existing reply"
    when the check itself failed (now refuses); a network error mid-write skipped the audit line.

### Phase 2 — review replies (write)

Built as `respond_to_app_store_review` and `delete_app_store_review_response`; payload follows
asc-cli `internal/asc/review_responses.go`. Every write appends to
`<data dir>/app-store-connect-writes.jsonl`. Found in testing: the newest 1-star review on Smart
Printer already had a team reply pending publication — the preview shows the reply it would
replace, and the skill leaves answered reviews alone unless the PM asks.


- `respond_to_app_store_review(review_id, text, confirm=False)` — `POST /v1/customerReviewResponses`
- `delete_app_store_review_response(response_id, confirm=False)`

Apple allows **at most one response per review**; posting again replaces it. Reference:
`internal/asc/review_responses.go`.

Plugin side: `/app-review-analysis` drafts replies by theme, in the review's language, following
`LANGUAGE.md`. The PM approves **each** reply.

### Phase 3 — App Store information and versions (write)

Built as `fetch_app_store_metadata` (read) and `update_app_store_metadata` (write). Following
asc-cli: writes take an **explicit version** (its `metadata push` requires `--version`), the app
info to edit is chosen by its `SelectBestAppInfoID`, and character limits come from its
`internal/validation/limits.go` — a change over a limit is refused before anything is sent.
Verified by preview on Smart Printer 4.1.4 (READY_FOR_SALE, 50 locales); no write sent.


- `fetch_app_store_metadata(app_id, version)` — version localizations (description, keywords,
  promotional text, what's new, marketing and support URL) and app info localizations (name,
  subtitle)
- `update_app_store_metadata(..., confirm=False)`

From Apple's docs: **promotional text can change at any time**; other fields only while the
version is in an editable state — the tool checks that first. Reference:
`internal/asc/client_queries.go`, `internal/asc/client_app_info_relationships.go`.

Plugin side: `/release-notes` pushes what's new; `/aso-keywords` proposes keywords and subtitle.

## Every phase also changes the plugin

- Add the new tool names to the `PM_ASSISTANT` set in `scripts/validate-skills.py` — otherwise the
  validator fails as soon as a skill mentions them.
- Record App Store Connect in `CONNECTORS.md` as the source of record for what it owns.
- Update the tool list in the system prompt and the user guides.
- One MCP release per phase, with the plugin in step.

## Testing

This repo has no automated tests. Read tools are tested against live apps. Write tools are tested
only on a version that is not released yet, or on the promotional text of a low-traffic app —
never on a real customer review.

## Keys (decided 2026-09-22)

All production apps are in the Kainsuite team. Requested from its Admin, in one request: a Team
key with Sales and Reports (reports), a Team key with Customer Support (reviews) — or one key with
both roles if the key-creation screen allows several — and an App Manager key for Phase 3, held
by one person. No Admin or Finance key on PM machines. The existing Kainsuite key `PUUG454598`
reads reviews but not analytics (403), so it is App Manager or Customer Support.

## Decisions still open

1. Whether a key can hold more than one role — seen on the key-creation screen.
2. ~~Apple or Amplitude as the source of record for revenue~~ — decided 2026-09-22, see Phase 1c.
3. ~~Vendor number for the team~~ — Kainsuite 92905214, 2026-09-22.

## Live write test — 2026-09-22

Approved by the user, one change: promotional text of Charging Play Color My Battery (1571844337),
version 1.0 (live), en-US, from empty to a 113-character line taken from its own description.
Preview first, then confirm=True: Apple answered 200, the read-back showed the new text, es-MX was
untouched, and one audit line was written with before/after and key 2JD9V949YV. The test showed
the tool could not put an empty field back, so `clear` was added for the optional fields
(promotional_text, whats_new, marketing_url); required fields cannot be cleared.

