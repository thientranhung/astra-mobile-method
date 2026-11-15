# Setup: analytics, revenue and the Key Event

> Part of `/astra-mobile-setup`. Read it when the PM has an analytics project to record: in create or refresh mode at `launch` or `growth`, earlier only if the PM offers an Amplitude id, and in fill mode for the revenue, currency and Key Event gaps.

## Analytics in the Step 3 wizard

**Analytics** — for a pre-launch stage, don't ask (see [ANALYTICS-SETUP.md](../../../ANALYTICS-SETUP.md)); record what the PM offers. There is nothing to
measure yet, and `fill` adds it when the project exists. For `launch` and `growth`: technically
optional, but **the analytics skills degrade without it**. Skipping here is the single most common reason a later skill asks the PM for something the manifest was supposed to hold. Say so when the PM tries to skip, and offer `fill` mode for later rather than treating it as settled.

- **Amplitude project ID** — numeric project id. Without it: `/astra-mobile-metrics-review`, `/astra-mobile-metric-investigation`, `/astra-mobile-retention-deep-dive`, `/astra-mobile-activation-audit`, `/astra-mobile-feature-health-check`, `/astra-mobile-experiment-analysis`, `/astra-mobile-ab-test-analysis`, `/astra-mobile-diagnose-monetization`, `/astra-mobile-diagnose-acquisition` all fall back to asking which project to query
- **GA4 property id** — legacy, safe to skip. Acquisition comes from `~~attribution` (AppsFlyer); `/astra-mobile-weekly-report` moved to Amplitude in v0.10.0. Only `/astra-mobile-first-product-analysis` still touches GA4, as its third choice
- **BigQuery dataset** — e.g. `analytics_123456789`. Without it, revenue and cost figures have no source of truth; the monetization and acquisition diagnostics lose their reconciliation step
- **BigQuery GCP project**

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
