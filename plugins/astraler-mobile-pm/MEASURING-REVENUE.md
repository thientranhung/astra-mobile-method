# Measuring Revenue

The one procedure for turning revenue events into ARPPU, ARPU, churn, and trial-to-paid.

Four skills price their conclusions off these numbers — `/astra-mobile-lean-business-case`, `/astra-mobile-diagnose-monetization`, `/astra-mobile-build-metric-tree`, `/astra-mobile-diagnose-acquisition`. They all read this file rather than each carrying their own version, because a formula rendered four times drifts four ways.

## The rule

**Measure, don't read.** ARPPU, ARPU, churn and trial-to-paid move every month. A figure typed into the manifest is a snapshot with no timestamp on it — three months later a skill will quote it with full confidence and be wrong by whatever the plan mix did in the meantime.

So: if `analytics.amplitude.revenue.events` is configured, compute the figure for the period you are analysing. Fall back to `monetization.arppu_monthly` and friends **only** when there is nothing to query — a pre-launch app, or an app whose revenue is not piped into analytics. When you do fall back, say so and say what period the stored figure claims.

## Step 1: Read the config

`get_project_context` renders it under **Analytics** when it exists:

```
- Revenue events: `Subscription Renewed`, `Trial Converted` — gross `$revenue`, net `net revenue est`, filter `currency` = USD, plan mix `subscription period`
```

Nothing there? Two possibilities, and they need different responses:

- **Revenue exists but isn't configured** — check for yourself with `get_amp_taxonomy(action="events", projectId)`. Subscription pipes emit recognisable names (`Subscription Renewed`, `Trial Converted`, `Introductory Offer Converted`). If you find them, measure anyway *and* tell the PM to run `/astra-mobile-project-init <slug> fill` so the next session doesn't rediscover it.
- **Revenue genuinely isn't in analytics** — fall back to the static figures, and say which ones you used.

**The event list is a claim about completeness, and it is usually wrong in one direction.**
A configured `events` list is written by whoever found the positive events, so it collects
renewals, conversions and purchases and stops there. **Money also leaves.** Look for refunds,
chargebacks and revocations by name in `get_amp_taxonomy(action="events", projectId)` before you sum anything.

> A configured list held six events — renewals, starts, trial and offer conversions,
> non-subscription purchases. `Refund Issued` existed in the same project, live, firing that
> day, and was not in the list. Refunds ran **$11,321 net on 578 users in one week, 4.5% of
> net revenue**. Every revenue figure the project had ever quoted from analytics was
> gross-of-refunds, and nothing in any of them said so — including a weekly report published
> an hour earlier.

Two acceptable outcomes, and picking one is not optional:

- **Include them**, and check the sign. A refund event may carry positive revenue that must
  be subtracted, or already-negative revenue that can be summed. Test with one query before
  trusting either, then **persist the answer**: `analytics.amplitude.revenue.refund_events`
  holds the event names and `refund_sign` holds `positive` (subtract) or `negative` (sum
  straight), so the next run inherits a tested fact instead of re-deriving it.
- **Exclude them and label every downstream figure "gross of refunds"** — in the sentence, not
  in a footnote. ARPPU, LTV and payback all inherit the omission, and LTV divides by churn, so
  a 4.5% overstatement does not stay 4.5%.

**A warehouse is the check that settles it.** If subscription data also lands in a warehouse,
its signed revenue column includes the negatives by construction; reconciling the two systems
turns "is the event list complete" from a judgement into a number. *That reconciliation is how
the case above was found: the leaves summed 4.67% above the root, the pipelines agreed to
0.005% once refunds were stripped, and the entire gap was the missing event.*

## Step 2: Establish that the revenue property has one unit

A revenue total is only a number if every row in it carries the same unit. Find out whether it does before summing anything.

**Test it, don't assume it.** For the two or three currencies with the largest nominal units — IDR, COP, CLP, VND, KRW — compute revenue ÷ transaction count and compare against the same figure for USD:

```
sums of revenue_property, filtered to currency = X   ÷   totals, filtered to currency = X
```

- **All the per-transaction figures land in the same range** → the property is already normalised upstream. The pipe converted it before Amplitude ever saw it, `currency` records only what the user was charged in, and you should sum across **all** currencies. Filtering to one would silently discard the rest of the revenue.
- **The large-unit currencies come back thousands of times bigger** → the property is raw local currency and cannot be summed as it stands.

Do the test even when `currency_filter` is already set in the manifest — a config written under the wrong assumption is exactly what this catches.

**When the property is raw local currency**, there are two fixes, in order of preference: set a target currency in Amplitude's project settings (`get_amplitude_context(projectId)` shows `currencySettings.targetCurrency`), which fixes every chart and every skill at once; or filter to the dominant currency and state what share of transactions that keeps. Note that `currencyLocale` is a *display* setting — it changes the symbol, not the numbers — so seeing `en-us` there says nothing about conversion.

Mixed-currency sums are dangerous precisely because they don't look wrong. The result is merely large, and large is what revenue is supposed to be.

## Step 3: Pick a window the instrumentation didn't change inside

**First read `analytics.migration` from the manifest.** If it carries a `client_plateau` date, the boundary is already known: measure after it, and treat every step change before it as migration rather than as a finding. That is the whole point of storing it — the alternative is rediscovering the same boundary on every run, and missing it on the run that matters.

If there is no migration block, plot the revenue event daily and look for a step change yourself. Tracking rollouts, SDK upgrades and consent-prompt changes move event volume by multiples, and a window that straddles one is not one population — it is two, averaged.

The bias is not symmetric, which is what makes it easy to miss. Under-captured days depress the revenue **sum** in full, while the **deduped payer count** barely moves: a weekly subscriber who renews four times is one unique whether one billing was captured or all four. So a window that straddles a rollout understates ARPPU, and understates it silently.

**Server-side and client-side complete at different times.** Store-notification events — subscriptions, renewals, billing issues — cover every user from the moment the pipe is connected. SDK events cover only users who have updated the app, so they ramp for weeks afterwards. A revenue figure built purely on server-side events is trustworthy from `server_complete`; any *ratio* that puts a client-side event on one side of the division is not trustworthy until `client_plateau`, because its denominator is still growing for reasons that have nothing to do with users.

*Seen on a real app: renewal revenue ran $5.5k/day for the first 19 days of July and $25.9k/day after the rollout on the 20th. Measuring "July, one whole calendar month" gave ARPPU $20.09. The same app measured over the 30 clean days after the rollout gave $33.42 — a 66% understatement, from a window chosen because it was tidy.*

So: **a homogeneous window beats a tidy one.** If the last clean stretch is 23 days, use 23 days and say so, rather than reaching back for a calendar month that crosses the change. Calendar months are only the default when nothing changed inside them.

**But an odd-length window and a non-daily interval do not mix.** `interval: 7` snaps buckets
to Monday and `interval: 30` to the first of the month, and an overlapping bucket comes back
in full — so a 23-day window queried weekly silently measures more than 23 days. Query it at
`interval: 1` and sum (valid for revenue **sums** and **totals**, which are additive), or take
the deduped figure from the query's overall total. Never sum uniques across buckets. See
EVIDENCE.md.

Say which window you used and why. "Jul 2026" reads as a neutral choice; "the 30 days since the tracking rollout on 20 Jul" tells the reader you checked.

## Step 4: ARPPU

Keep the numerator and the denominator on the same events and the same period. The cleanest pairing is renewals against renewers:

```
ARPPU = sum(revenue_property) over the renewal event
        ÷ unique users with that event
```

both over one whole calendar month, across whatever currency scope Step 2 established.

Widening the numerator to new subscriptions and trial conversions while leaving the denominator on renewals inflates the result. If you widen one, widen both — and remember the per-event unique counts **do not add up**, because a user who converts a trial and then renews in the same month appears in both. Amplitude's segmentation gives per-event uniques, not their union, so summing them overstates the denominator and understates ARPPU. Either build a cohort for the union, or stay on the single-event pairing and say that is what you did.

The deduped count for a range comes from the query's overall/total figure, **not** from adding the per-interval buckets — uniques are non-additive across time, so summing four weekly figures counts a weekly subscriber four times.

**And a ratio of two independent unique counts is not a conversion rate.** That rule now lives
in [EVIDENCE.md](EVIDENCE.md), because it is a measurement rule rather than a revenue one and it
reaches every skill from there — including `/astra-mobile-metric-investigation`, which does not link this
file and produced exactly this error. Read it there; do not restate it here.

**But before believing a low funnel result, check the conversion window.** Amplitude's funnel `conversionSeconds` defaults to **86,400 — one day** — and one day is shorter than most things worth measuring. A trial that runs three days converts outside it. A subscription renewal is billed by the store while the app is closed, so the user's next session falls outside it. Every such funnel comes back near zero, and near zero invites a dramatic explanation.

*Two findings on one app were produced this way and both were wrong. A renewal-to-active funnel returned 7.6% at the default and 89.6% at thirty days; it was read as broken identity between the store pipe and the SDK. A trial-to-conversion funnel returned 4 of 32,593 at the default and 27.0% at thirty days; it was read as the same defect. Neither was an identity problem — the window was simply shorter than the behaviour.*

**Set the window from the behaviour, and say what you set it to.** A trial funnel needs the trial length plus a margin; a renewal funnel needs a billing period; a same-visit question needs a session window rather than a time one. A funnel result reported without its window is not interpretable, and a surprisingly low one is a window problem until proven otherwise.

**Gross or net.** `revenue_property` is gross, before the store's cut. `/astra-mobile-lean-business-case` carries a separate `Gross margin` row, so give it **gross** — passing net there subtracts the store commission twice. Use net when the question is cash in the bank.

`net_revenue_property ÷ revenue_property` over the same period is the **measured** store commission. Prefer it to the assumed 30%: apps on the small-business rate, and subscribers past their first year, are charged 15%, so the blended rate usually lands in the low twenties.

## Step 5: Read the plan mix before interpreting ARPPU

Group the renewal event by `period_property`. The mix decides what ARPPU even means:

- **Weekly-dominant** — a subscriber bills 4–5× a month, so monthly ARPPU is close to the true recurring rate. Watch that mid-month joiners drag the average down.
- **Annual-dominant** — a subscriber bills once a year. Monthly revenue ÷ monthly payers is a **cash-basis** figure, not revenue per active subscriber, and it will be far higher than the recurring rate. `LTV = ARPPU / churn` wants the recurring rate, so a cash-basis ARPPU makes LTV wrong in a way that flatters the business. When annual is a meaningful share, normalise: divide each plan's price by its period in months, weight by subscriber count.

Say which case you are in. It changes how every downstream number should be read.

## Step 6: The other three figures

- **ARPU** = the same revenue total ÷ active users over the same period. **"Active users" means Key Event performers** — the portfolio standard, not `_active` and not app opens (see EVIDENCE.md). Check `_active` before using it for anything: on a subscription app the store pipe makes dormant subscribers "active" with no app version set, and one real app had 61.8% of `_active` in that state — an ARPU divided by it is understated by more than half. Filter `_active` to `version = (none)` to size the padding, and say which denominator you used. ARPU and ARPPU differ by the paid-conversion rate; never compare one against a metric built on the other. `/astra-mobile-lean-business-case` Step 4 has the full unit-economics table and the LTV:CAC denominator rule.
- **Subscriber churn (monthly)** = expiries ÷ subscribers active at the start of the month. Cancellation events (`Subscription Cancelled`) fire when auto-renew is turned off, not when access ends — a user who cancels on day 2 still has access for the rest of the period. Count churn on expiry, and treat cancellation as the leading indicator it is.

  **Check the expiry event isn't also firing for trials before you divide by anything.** On a trial-led app it usually is, and then the count is not churn. Two symptoms: expiry uniques exceeding renewal uniques, and a trial-cancellation count of the same order. Split by whatever property carries trial-vs-paid (`purchase type`, `period type`) — and check how *populated* that property is, not just that it exists; one real app had it empty on 86% of expiry events because it was added late, which looks like a clean split until you total the buckets. A funnel from the renewal event to the expiry event does not rescue this: a user who churns this month usually last renewed *before* the window, so they never enter step 1 and the funnel reports near-zero churn.

  If neither split works, say churn is not measurable with current instrumentation and raise it for `/astra-mobile-data-taxonomy`. An LTV built on an unmeasurable churn rate is an assumption wearing a division sign — and since LTV divides by it, the error goes straight into payback.
- **Trial-to-paid** = trial-conversion events ÷ trial starts, **lagged by the trial length**. Dividing this month's conversions by this month's starts on a 7-day trial mixes two different cohorts and reads low during growth, high during decline.

## Step 7: Report the measurement, not just the number

Every figure you measured this way carries its provenance, because the next reader cannot tell a measured number from an assumed one:

```
ARPPU $33.42/month (gross) — the 30 days since the tracking rollout on
20 Jul 2026 (a calendar month would have straddled it and read $20.09).
All currencies; revenue property confirmed USD-normalised upstream.
Renewal revenue $1,221,035 ÷ 36,539 deduped renewers. Store commission
26.8% measured from net/gross → $24.46 net. Plan mix 98.9% weekly.
Refunds included (`Refund Issued`, subtracted); reconciles with the warehouse
to 0.005%.
```

A number without its period, its currency scope, and its denominator is not evidence. It is a rumour with a decimal point.

## Cross-check: Apple's Sales Reports (iOS)

`fetch_app_store_sales_report` reads what Apple itself recorded. It is a cross-check for the iOS share of the figures above, never the source of record. The source of record stays the team's own revenue data: the analytics pipeline this file measures from (named in the manifest's `analytics.amplitude.revenue` — AppsFlyer ROI360 → Amplitude on this team) and, where one exists, the warehouse it reconciles to. Decided 2026-09-22. Before comparing:

- **Pass `app_id`.** Without it the report adds up every app in the team. With it the tool keeps the app's own rows and its in-app purchases (Apple lists those under the app's SKU, not its id).
- **Apple's prices are per unit.** In SALES the tool reports `Developer Proceeds × Units`, with refunds subtracted; never quote a summed `Developer Proceeds` column. SUBSCRIPTION carries no revenue at all — its prices are each plan's price.
- **Proceeds are before Apple's final adjustments.** Only finance reports carry the amounts Apple actually paid out, and the toolkit does not read those. Call the figure "proceeds per Apple Sales Reports", never "revenue received".
- **Currencies stay apart.** The tool groups money by currency on its own; do not add two currencies together to get a total — convert first, and say at what rate. Apple reports each storefront in its own currency (43 of them for one app in one week, 2026-09-20), while the analytics figure is usually USD-normalised upstream — so compare like with like: Apple's USD against the USD share, or a converted total with the rate stated.
- **`Units` in the SALES report mixes product types** — first-time downloads, updates, in-app purchases. Group by `Product Type Identifier` before quoting it.
- **SUBSCRIPTION is a daily snapshot of active subscriptions; SUBSCRIPTION_EVENT is the events (renewals, cancellations, conversions) of that day.** Do not sum a snapshot across days — that counts the same subscriber once per day.

Apple's proceeds are after both its commission and sales taxes such as VAT (Apple: "customer price minus applicable taxes and Apple's commission"). If they and the analytics figure disagree by more than those two explain, that gap is a finding: say which is higher, by how much, for which period, and flag it for `/astra-mobile-data-taxonomy`.
