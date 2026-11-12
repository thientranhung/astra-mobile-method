# Lifecycle Marketing Campaigns

> **Status**: v1.2 — May 2026
> **Owners**: Growth / CRM / Lifecycle Marketing
> **Source**: Confluence — Team PM space, "[Playbook] Lifecycle Marketing Campaigns"
> **Companion docs**:
>
> * Segment definitions and dimensions → Playbook User Segmentation & Lifecycle Campaigns
> * Event schema → `Amplitude_Events_&_Properties_Template.xlsx`
> * Metrics framework → `Product_Metrics.xlsx`

> **Scope**: This document covers operational details for running lifecycle marketing campaigns — cadence, channel logic, copy guidelines, KPI thresholds, A/B test methodology, and per-campaign briefs. Segment definitions live in the companion playbook; this doc does not redefine them.

## Table of contents

* Operating principles
* Channel strategy & fallback logic
* Cadence & sequencing
* Suppression rules
* Campaign briefs — Activation (ACT)
* Campaign briefs — Subscription (SUB)
* A/B testing methodology
* KPI thresholds & alerting
* Campaign templates & checklists
* Changelog

---

## 1. Operating principles

### 1.1 Five rules of lifecycle marketing

* **Trigger from event, target by segment.** Every campaign has a clear trigger event (e.g. `Trial Started`, segment entry) and a target segment from the companion playbook. Never target by ad-hoc filters that aren't in the segment library.
* **One message per moment.** A user qualifying for multiple campaigns receives only the highest-priority one in any 24h window (see priority ordering in section 3).
* **Pre-purchase ≠ post-purchase.** Trial / intro users are NOT free users; they paid attention (and possibly money). Never lump them into "free user" campaigns.
* **Channel costs more than copy.** Push is intrusive, email is opt-out, in-app is captive. Match channel to urgency and irreversibility — see section 2.
* **Measure incremental lift, not raw conversion.** Every P0 campaign requires a hold-out group. Conversion-among-recipients is not lift; it's correlation.

### 1.2 What this doc is NOT

* **Not a creative brief**: copy variants, hero images, CTA buttons live in the marketing tool (Braze / OneSignal / etc.), not here.
* **Not a segment definition source**: definitions live in the companion playbook. This doc references segments by ID (e.g. ACT-09).
* **Not a measurement framework**: campaign KPI computation lives in `Product_Metrics.xlsx`.

### 1.3 Why no campaigns for Dimension C (Access level / ACC)

The segment library has 3 dimensions (ACT / SUB / ACC), but this doc only contains campaigns for ACT and SUB. **ACC dimension is intentionally a filter/suppression layer, not a campaign trigger.**

Reasons:

* **ACC overlaps with SUB.** `access level` is a flattened view of `subscription status` — ACC-04 Premium Access = SUB-06 (Active Premium) + SUB-07 (Cancelled Paid) + SUB-08 (Grace Period). If we created an ACC-04 campaign, it would overlap with three SUB campaigns and break frequency cap / cohort exclusivity.
* **ACC is used for suppression and cross-tabulation.** Suppression rules in section 4.2 reference ACC-derived states (e.g. SUB-06 Active Premium suppression = effectively ACC-04 logic). For targeting precision, ACC is used as a cross-tab filter on ACT/SUB campaigns (e.g. ACT-09 ∩ SUB-01 ∩ `access level = free` for the highest-intent free conversion target).
* **No unique trigger event.** ACT segments trigger from behavior (paywall views, key events). SUB segments trigger from subscription events. ACC has no unique trigger that isn't already covered by SUB.

If a future campaign genuinely needs an ACC-specific trigger (e.g. premium loyalty rewards, referral asks for premium users, premium-only feature announcements), add it as a new campaign with explicit cohort exclusion against the relevant SUB segments to avoid overlap.

---

## 2. Channel strategy & fallback logic

### 2.1 Channel characteristics

| Channel | Latency | Cost | Reach (typical) | User control | Best for |
| --- | --- | --- | --- | --- | --- |
| Push notification | Seconds | Free | 30-60% (gated by `push permission`) | Hard opt-out | Time-sensitive, billing recovery, urgent conversion |
| Email | Minutes | $$ | 60-80% (gated by verified email + deliverability) | Soft opt-out | Long-form winback, plan comparison, service recovery |
| In-app message | At next session | Free | 100% (active users only) | Cannot opt out | Onboarding nudges, feature discovery, paywall reminders |
| Modal blocking | Immediate at open | Free | 100% (active users) | Cannot dismiss without action | Billing failures, mandatory updates only |

### 2.2 Channel fallback ladder

Per campaign, define a primary channel and a fallback ladder. Run the fallback only if primary cannot deliver.

```
Primary: Push
  → Fallback 1: Email (if `push permission = false` OR no engagement in 6h)
    → Fallback 2: In-app (if neither push nor email available)
```

> **Channel prerequisites enforced at marketing tool**:
>
> * Push requires `push permission = true`
> * Email requires verified email + `email opt-in = true`
> * In-app requires user opens the app (passive — no triggering)
> * Modal blocking requires app open AND active session

### 2.3 Channel-by-priority matrix

| Priority | Recommended channels | Rationale |
| --- | --- | --- |
| P0 (critical) | Modal blocking → Push → Email | Time-sensitive, billing recovery, near-irreversible state — use heavy channels |
| P1 (high) | Push → Email | Conversion / save-the-trial — important but not blocking |
| P2 (medium) | Email → In-app | Educational, browse / nurture |
| P3 (nice to have) | Email → In-app | Service recovery, survey, low-urgency |

---

## 3. Cadence & sequencing

### 3.1 Frequency cap

* **Per user, per channel**: max 1 lifecycle push per 24h, max 3 lifecycle emails per 7d, max 1 in-app message per session
* **Exemption**: P0 billing recovery (SUB-08 Grace Period, SUB-09 Billing Issue) — exempt from push cap because lapsed users lose premium access if not actioned

### 3.2 Priority ordering when a user qualifies for multiple campaigns

If a user is eligible for multiple campaigns in the same window, pick by descending priority:

| Order | Tier | Example |
| --- | --- | --- |
| 1 | P0 retention (time-sensitive) | SUB-08 Grace Period, SUB-09 Billing Issue |
| 2 | P0 conversion | ACT-09 Limit Hesitant 1d, SUB-07 Save Subscriber |
| 3 | Activation 3d windows (fresh intent) | ACT-03 Onboarding Quitters, ACT-05 Curious Explorers |
| 4 | Activation 7d / 14d + standard conversion | ACT-04, ACT-07, SUB-11 |
| 5 | Retention engagement | SUB-06 Active Premium nurture |
| 6 | Long-tail / nurture | ACT-08, ACT-10, SUB-10 |

### 3.3 Sequence templates

Campaigns that span multiple touches use sequence templates. Day numbers are relative to segment entry (Day 0 = the day user enters the segment).

**Trial conversion sequence (SUB-02)**:

* Day 1: Push — "Welcome to your trial — here's what to do today"
* Day 3: Email — "How [feature] helps you achieve [goal]"
* Day 5: Push — "Your trial ends in 2 days — here's what you'll keep with premium"
* Day 6: In-app — paywall preview on next app open
* Day 7: Push (final) — "Your trial ends today"

**Winback sequence (SUB-11)**:

* Day 30 post-expiration: Email — "We miss you" + 20% off
* Day 60: Email — testimonials + value reminder
* Day 90: Email — final 40% off offer (last touchpoint)
* After Day 90: drop from active sequence; user enters dormant pool

**Onboarding rescue (ACT-03 Onboarding Quitters)**:

* 3d after drop: Push — "Pick up where you left off, just 2 steps remain"
* 7d after drop (if still in segment): Email — simplified onboarding walkthrough
* 14d after drop: drop from sequence; user enters long-term dormancy pool

### 3.4 Sequence-vs-trigger campaigns

| Type | Definition | Examples |
| --- | --- | --- |
| Triggered (one-shot) | Fires once on a specific event | SUB-07 on `Subscription Cancelled`, SUB-09 on `Billing Issue Occurred` |
| Sequenced (multi-touch) | Day 1, 3, 7 cadence triggered by segment entry | SUB-02, SUB-11, ACT-03 |
| Continuous (always-on) | Re-checks segment membership periodically and re-sends if user re-qualifies | ACT-09 Limit Hesitant (each new feature_limit hit re-triggers) |

---

## 4. Suppression rules

These rules apply globally across all campaigns. They are enforced at the marketing tool level, not just at Amplitude cohort level.

### 4.1 Global suppressions

| Rule | Suppressed campaigns | Why |
| --- | --- | --- |
| Recent refund (SUB-12 within 30 days) | All except SUB-12 service recovery | Sales-tone messages to refunded users feel tone-deaf and may trigger chargeback escalation |
| User reported spam in last 90 days | All | Compliance — additional sends may violate platform policies |
| Email bounce ≥ 3 times in 30 days | All email | Protect sender reputation |
| Push uninstall signal | All push | App was uninstalled; sends are wasted |
| `subscription status = paused` AND auto-resume > 14 days away | All (except SUB-10 resume reminder) | User on long-term break; reduce noise |
| Inactive ≥ 90 days AND no email | All push, in-app | User is gone; only email has chance to reactivate |

### 4.2 Per-segment suppressions

| Segment | Suppressed campaigns | Why |
| --- | --- | --- |
| SUB-02 Trial Active | All ACT free-conversion campaigns | User is in trial; pushing free-conversion creates confusion |
| SUB-04 Intro Active | All ACT free-conversion campaigns + trial sequence (SUB-02) | User already paid for intro — mixing with trial creative breaks logic |
| SUB-06 Active Premium | All conversion campaigns (any ACT campaign with conversion CTA) | Already premium |
| SUB-08 Grace Period | All non-billing campaigns | Time-critical billing recovery takes priority |
| SUB-12 Refunded (30d window) | All except SUB-12 | See above |

### 4.3 Trial vs intro isolation

Critical: SUB-02 / SUB-03 (trial) and SUB-04 / SUB-05 (intro) creative must NEVER reach the same user simultaneously. They describe fundamentally different commercial situations:

* **Trial user**: hasn't paid anything; messaging is about convincing to pay
* **Intro user**: already paid the intro price; messaging is about not cancelling before full-price billing

Enforce isolation at cohort level (cohorts must be mutually exclusive by `subscription status`) and audit weekly.

---

## 5. Campaign briefs — Activation (ACT)

### 5.1 Activation campaigns at a glance

| Segment | Trigger | Channel | Message theme | KPI | Priority |
| --- | --- | --- | --- | --- | --- |
| ACT-01 Pre-Onboarding | `Application Installed` AND no onboarding started | Push | "Tap to get started" | Onboarding-start rate | P1 |
| ACT-02 Onboarding In-Progress (1d) | `onboarding status = in_progress` AND inactive 24h | Push | "You're 2 steps from setup" | Onboarding completion rate | P1 |
| ACT-03 Onboarding Quitters (3d / 7d) | enters segment | Push + email | Simplified onboarding offer | Reactivation rate | P1 |
| ACT-04 Paywall Wall-Hitters (3d / 7d / 14d) | enters segment | Push + email | First-time discount or extended trial | Reactivation + paywall conversion | P0 |
| ACT-05 Curious Explorers (3d / 7d) | enters segment | Push + in-app | Content re-hook, "new content available" | Reactivation rate | P1 |
| ACT-06 Returning Rejecters (3d) | enters segment | Email | Reduced-friction offer (intro, lifetime) | Reactivation + conversion | P1 |
| ACT-07 Active Free Users (7d) | enters segment | In-app + push | Premium feature unlock preview | Free→paid conversion | P1 |
| ACT-08 Power Free Users (14d) | enters segment | In-app + email | Yearly / lifetime offer | Conversion (low rate, high ARPU) | P2 |
| ACT-09 Limit Paywall Hesitant (1d) | hits feature limit `≥ 2` times | Push | Time-limited discount, "30% off, 24h" | Conversion within 48h | P0 |
| ACT-10 Settings Paywall Browsers (14d) | enters segment | Email | Plan comparison, testimonials | Conversion within 7d | P2 |

### 5.2 Detailed briefs

> **Format**: Each brief lists trigger, channels, message guideline, KPI, priority, and any specific notes. Detailed copy lives in the marketing tool.

#### ACT-01 Pre-Onboarding

| Field | Value |
| --- | --- |
| Trigger | `Application Installed` AND `onboarding status = not_started` AND inactive 24h |
| Channels | Push (primary) → In-app on next open |
| Message theme | "Tap to get started — 60-second setup unlocks [main feature]" |
| KPI | Onboarding-start rate within 7d of install |
| Priority | P1 |
| Notes | First-touch; no discount, no salesy tone. Focus on activation, not conversion. |

#### ACT-02 Onboarding In-Progress (1d window)

| Field | Value |
| --- | --- |
| Trigger | `onboarding status = in_progress` AND inactive 24h |
| Channels | Push (primary) → In-app on next open |
| Message theme | "You're 2 steps from finishing setup — pick up where you left off" |
| KPI | Onboarding completion rate within 48h of trigger |
| Priority | P1 |

#### ACT-03 Onboarding Quitters (3d / 7d windows)

| Field | Value |
| --- | --- |
| Trigger | Enters segment (onboarding abandoned + never entered app) |
| Channels | Push (3d) → Email (7d) |
| Message theme | 3d: "Quick 2-minute setup waiting for you". 7d: simplified onboarding offer |
| KPI | Reactivation rate within 14d (returns to onboarding flow) |
| Priority | P1 |
| Notes | After 14d in segment, move to long-term dormant pool (no further sends) |

#### ACT-04 Paywall Wall-Hitters (3d, 7d, 14d windows)

| Field | Value |
| --- | --- |
| Trigger | Enters segment (saw onboarding paywall, never entered app) |
| Channels | Push (3d) → Email (7d) → Email + in-app (14d) |
| Message theme | 3d: "Try without committing — explore [free features]". 7d: extended trial offer. 14d: first-time discount (30%) |
| KPI | Reactivation + paywall conversion within 21d |
| Priority | P0 |
| Notes | High-value segment — these users had clear intent to install but hit price wall. Test trial vs discount vs lifetime in parallel. |

#### ACT-05 Curious Explorers (3d / 7d windows)

| Field | Value |
| --- | --- |
| Trigger | Enters segment (entered app, skipped onboarding paywall, no reopen paywall yet) |
| Channels | Push (3d) + In-app (next session) |
| Message theme | Content re-hook — "Today's [free content]" or "What's new since you visited" |
| KPI | Reactivation within 7d (return to app) |
| Priority | P1 |
| Notes | Don't push paywall yet — these users need engagement first. Save the paywall for when they trigger feature_limit. |

#### ACT-06 Returning Rejecters (3d)

| Field | Value |
| --- | --- |
| Trigger | Enters segment (skipped onboarding paywall, viewed reopen paywall, no purchase) |
| Channels | Email (primary) → Push backup |
| Message theme | Reduced-friction offer — intro pricing, lifetime, or extended trial. NOT a higher discount than they already saw. |
| KPI | Conversion within 14d of segment entry |
| Priority | P1 |
| Notes | These users said no twice. Don't repeat the same offer. Switch the offer mechanic, not just the price. |

#### ACT-07 Active Free Users (7d)

| Field | Value |
| --- | --- |
| Trigger | Enters segment (entered app, free access, ≥3 key events in last 7d) |
| Channels | In-app (primary) → Push |
| Message theme | Premium feature unlock preview — show what they're missing in their current workflow |
| KPI | Free→paid conversion within 14d |
| Priority | P1 |
| Notes | Pair with limit-tightening A/B test (cohort A: stricter free limits + this campaign; cohort B: control). |

#### ACT-08 Power Free Users (14d)

| Field | Value |
| --- | --- |
| Trigger | Enters segment (≥5 key events in last 14d, no purchase) |
| Channels | In-app + Email |
| Message theme | Yearly / lifetime offer — pitched as "you use this enough to save with yearly" |
| KPI | Conversion to yearly or lifetime SKU within 30d (track separately from monthly conversion) |
| Priority | P2 |
| Notes | Low conversion rate but high ARPU. Frame as savings, not upsell. |

#### ACT-09 Limit Paywall Hesitant (1d window)

| Field | Value |
| --- | --- |
| Trigger | Hits `feature_limit` paywall ≥ 2 times in last 24h, free access, no purchase |
| Channels | Push (within 4h of last hit) → In-app on next open |
| Message theme | Time-limited discount, "30% off, expires in 24h" — urgency-driven |
| KPI | Conversion within 48h of trigger |
| Priority | P0 |
| Notes | Highest-intent free conversion target. Test discount depth (20% vs 30% vs 40%) and urgency framing. Re-trigger if user hits limit again 7d later. |

#### ACT-10 Settings Paywall Browsers (14d)

| Field | Value |
| --- | --- |
| Trigger | Enters segment (≥2 settings-placement paywall views in 14d, no purchase) |
| Channels | Email (primary) |
| Message theme | Plan comparison, FAQ, testimonials. Educational, not urgent. |
| KPI | Conversion within 7d of email send |
| Priority | P2 |
| Notes | These users are researching, not ready to buy. Don't push — inform. |

---

## 6. Campaign briefs — Subscription (SUB)

### 6.1 Subscription campaigns at a glance

| Segment | Trigger | Channel | Message theme | KPI | Priority |
| --- | --- | --- | --- | --- | --- |
| SUB-01 Free / Non-payer | `Application Installed` AND no trial / intro / purchase in 24h | Push + in-app | Activation drip — value props, social proof | Activation rate | P0 |
| SUB-02 Trial Active | `Trial Started` | Push + email + in-app | Trial onboarding, day-1 / day-3 / day-5 | Trial conversion rate | P0 |
| SUB-03 Trial Cancelled | `Trial Cancelled` | Push + in-app | Save-the-trial: re-enable, downgrade, or intro offer | Re-conversion rate | P1 |
| SUB-04 Intro Active | `Introductory Offer Started` | Push + email + in-app | Intro onboarding + transparency reminder before full-price bill | Intro conversion rate | P0 |
| SUB-05 Intro Cancelled | `Introductory Offer Cancelled` | Push + in-app + email | Save-the-intro: short survey → branched offer (no double-discount) | Intro re-conversion rate | P1 |
| SUB-06 Active Premium | `Subscription Started` OR `Introductory Offer Converted` AND low `total key events` | Push + in-app | Feature adoption, weekly tips, monthly→annual upsell | WAU, key-event frequency, monthly→annual upgrade rate | P1 |
| SUB-07 Cancelled Paid | `Subscription Cancelled` | Email + push + in-app | Save subscriber: survey → pause / discount / downgrade | Uncancel rate | P0 |
| SUB-08 Grace Period | enters `grace_period` | Push + email + in-app blocking modal | "Update payment method to keep premium access" | Resolution rate within grace window | P0 |
| SUB-09 Billing Issue | `Billing Issue Occurred` | Push + email | "Your card failed — tap to update" | Payment update rate | P0 |
| SUB-10 Paused (Android) | approaching auto-resume date | Push + email | "Your subscription resumes soon — what's new" | Resume rate | P2 |
| SUB-11 Expired / Churned | `Subscription Expired` AND no new purchase | Push + email | 30/60/90 day winback with discount or returning-user intro | Resurrection rate | P1 |
| SUB-12 Refunded | `Refund Issued` | Email only | Apology + feedback survey, **no sales ask** | Survey completion, qualitative NPS | P3 |

> **Experimentation**: Every P0 campaign must launch behind an A/B test using the `Experiment Enrolled` event. Control = no message; treatment = the campaign. Hold-out at least 10% of the audience to measure incremental lift versus natural reactivation. See section 7 for the full A/B methodology.

### 6.2 Detailed briefs

#### SUB-01 Free / Non-payer

| Field | Value |
| --- | --- |
| Trigger | `Application Installed` AND no trial / intro / purchase in 24h |
| Channels | Push + In-app + Email |
| Message theme | Activation drip — value props, social proof, "what users like you achieve" |
| KPI | Activation rate (any conversion event) within 30d |
| Priority | P0 |
| Notes | Foundation campaign. Most users start here. Branch into specific ACT campaigns once user enters specific segments. |

#### SUB-02 Trial Active

| Field | Value |
| --- | --- |
| Trigger | `Trial Started` |
| Channels | Sequenced — Push + Email + In-app |
| Message theme | See sequence in section 3.3 (Day 1, 3, 5, 6, 7) |
| KPI | Trial conversion rate (trial → active) |
| Priority | P0 |
| Notes | Hold-out 10% for incremental lift measurement. Trial conversion is the single most impactful campaign — invest in copy testing here. |

#### SUB-03 Trial Cancelled

| Field | Value |
| --- | --- |
| Trigger | `Trial Cancelled` |
| Channels | Push (within 2h) → In-app on next open → Email at 24h |
| Message theme | Save-the-trial: "Your trial continues until [date] — here's what you'll lose". Branch by reason if cancellation survey collected. Options: re-enable, downgrade, or switch to intro. |
| KPI | Trial re-conversion rate (`Trial Cancelled` → `Trial Converted`) within trial window |
| Priority | P1 |
| Notes | Do NOT offer additional discount — they already had free trial. Switch mechanic (intro offer, downgrade) instead. |

#### SUB-04 Intro Active

| Field | Value |
| --- | --- |
| Trigger | `Introductory Offer Started` |
| Channels | Sequenced — Push + Email + In-app |
| Message theme | Intro onboarding (Day 1) + transparency reminder 48h before full-price billing |
| KPI | Intro → standard conversion rate (`Introductory Offer Converted`) |
| Priority | P0 |
| Notes | Pre-bill transparency is critical — surprising users with full-price bill triggers refunds and chargebacks. Send 48h notice with exact charge amount. |

#### SUB-05 Intro Cancelled

| Field | Value |
| --- | --- |
| Trigger | `Introductory Offer Cancelled` |
| Channels | Push → In-app → Email |
| Message theme | Save-the-intro: short survey → branched offer. Options: re-enable, switch SKU, pause. NO double-discount (they already got intro price). |
| KPI | Intro re-conversion rate within intro period |
| Priority | P1 |
| Notes | Different psychology from trial save — they already paid once. Lead with continuity of access, not price. |

#### SUB-06 Active Premium (engagement nurture)

| Field | Value |
| --- | --- |
| Trigger | `Subscription Started` OR `Introductory Offer Converted` AND low `total key events` in last 14d |
| Channels | Push + In-app |
| Message theme | Feature adoption, weekly tips, monthly→annual upsell after 60d |
| KPI | WAU, key-event frequency, monthly→annual upgrade rate |
| Priority | P1 |
| Notes | Goal is retention, not conversion. Disengaged premium → predictor of cancel. Cross-tab with low key-event count for "Disengaged Premium" sub-segment. |

#### SUB-07 Cancelled Paid

| Field | Value |
| --- | --- |
| Trigger | `Subscription Cancelled` |
| Channels | Modal in-app (immediate save attempt) → Email + Push (within 24h) |
| Message theme | Save subscriber: cancel-flow survey → branched response. Options: pause, downgrade, discount. |
| KPI | Uncancel rate (`Subscription Uncancelled`) within 7d |
| Priority | P0 |
| Notes | Best save happens at cancel click — implement cancel-flow modal in-app first. Email is fallback. |

#### SUB-08 Grace Period

| Field | Value |
| --- | --- |
| Trigger | Enters `grace_period` |
| Channels | Modal blocking (in-app) + Push (immediate) + Email |
| Message theme | "Update payment method to keep premium access — your card was declined" |
| KPI | Resolution rate (`Billing Issue Resolved` within grace window) |
| Priority | P0 |
| Notes | Highest urgency. Exempt from push frequency cap. Send daily until resolved or grace expires. Modal should NOT be dismissable without action. |

#### SUB-09 Billing Issue

| Field | Value |
| --- | --- |
| Trigger | `Billing Issue Occurred` |
| Channels | Push (immediate) → Email (within 1h) |
| Message theme | "Your card failed — tap to update payment" — direct deeplink to payment update screen |
| KPI | Payment update rate within 7d |
| Priority | P0 |
| Notes | Exempt from frequency cap. Re-send daily for 7 days, then escalate to SUB-08 grace messaging if applicable. |

#### SUB-10 Paused (Android)

| Field | Value |
| --- | --- |
| Trigger | Approaching auto-resume date (within 7d) |
| Channels | Email + Push |
| Message theme | "Your subscription resumes [date] — here's what's new since you paused" |
| KPI | Resume rate (no immediate cancel after auto-resume) |
| Priority | P2 |
| Notes | Android-only feature. iOS users skip this entirely. |

#### SUB-11 Expired / Churned

| Field | Value |
| --- | --- |
| Trigger | `Subscription Expired` AND no new purchase in 14d |
| Channels | Email (primary) + Push (if still has app) |
| Message theme | Sequenced winback at Day 30 / 60 / 90 post-expiration (see section 3.3) |
| KPI | Resurrection rate (`Subscription Started` post-segment-entry) |
| Priority | P1 |
| Notes | After Day 90: drop from active sequence. User enters long-term dormant pool with quarterly check-ins only. |

#### SUB-12 Refunded

| Field | Value |
| --- | --- |
| Trigger | `Refund Issued` |
| Channels | Email ONLY |
| Message theme | Apology + feedback survey. **No sales ask. No discount. No retry.** |
| KPI | Survey completion rate, qualitative NPS |
| Priority | P3 |
| Notes | Service recovery is the goal. Refunded users are sensitive; pushing sales risks chargeback escalation. Suppress from all other campaigns for 30 days. |

---

## 7. A/B testing methodology

### 7.1 When to A/B test

| Campaign type | Test required? | Hold-out size |
| --- | --- | --- |
| P0 conversion | Yes | 10% |
| P0 retention (billing) | Yes (only after baseline established) | 5% — keep most users in treatment due to high stakes |
| P1 | Yes for first 30d, then default-on if positive lift | 10% |
| P2 / P3 | Optional | n/a |

### 7.2 Test design template

For every test, document the following before launch:

| Field | Example |
| --- | --- |
| Hypothesis | "Adding urgency ('expires in 24h') to ACT-09 push increases 48h conversion vs control" |
| Treatment | Push copy with countdown timer + "expires today" |
| Control | Push copy without urgency framing |
| Hold-out | 10% of segment entries receive nothing |
| Primary metric | Conversion within 48h |
| Secondary metrics | Unsubscribe rate, push opt-out rate, 7d revenue |
| Sample size target | Based on baseline conversion rate; aim for 95% confidence on ±5% relative lift |
| Test duration | Minimum 14 days OR until sample size reached, whichever later |
| Success criteria | Treatment beats control by ≥5% relative lift on primary metric, no significant degradation on secondary metrics |

### 7.3 Measurement

Use the `Experiment Enrolled` event (already in schema) to mark cohort membership:

```
Experiment Enrolled
  experiment_id: "act09_urgency_v1"
  variant: "treatment" | "control" | "holdout"
  enrolled_at: <timestamp>
```

Downstream analysis compares treatment vs control vs holdout on the primary metric over the test window. Incremental lift = (treatment conversion rate) − (holdout conversion rate). Treatment-vs-control isolates the creative effect; treatment-vs-holdout measures total campaign value.

### 7.4 Common pitfalls

* **Comparing conversion among recipients vs non-recipients** — non-recipients self-select (didn't get push because no permission). Use random hold-out instead.
* **Stopping test early on noisy result** — wait for sample size target; don't peek and ship.
* **Measuring only short-term conversion** — also track 30d revenue per user to catch cannibalization (e.g. discount-driven conversion but lower LTV).
* **Treatment leaking into control** — verify mutual exclusivity via Amplitude cohort overlap check.

---

## 8. KPI thresholds & alerting

### 8.1 Per-campaign healthy ranges

These are **directional ranges**, not hard targets. Adjust based on app maturity and segment-specific benchmarks.

| Campaign | KPI | Healthy range | Alert threshold |
| --- | --- | --- | --- |
| ACT-09 Limit Hesitant | 48h conversion | 8-15% | < 5% |
| SUB-02 Trial Active | Trial→paid conversion | 40-60% | < 30% |
| SUB-04 Intro Active | Intro→standard conversion | 60-80% | < 50% |
| SUB-07 Cancelled Paid | Uncancel rate | 15-25% | < 10% |
| SUB-08 Grace Period | Resolution rate | 50-70% | < 35% |
| SUB-09 Billing Issue | Payment update 7d | 40-60% | < 25% |
| SUB-11 Expired (30d) | 30d resurrection rate | 3-8% | < 1% |
| All push campaigns | Push opt-out rate (post-campaign) | 0-2% | 5% |
| All email campaigns | Unsubscribe rate (post-campaign) | 0.1-0.5% | 1% |

### 8.2 Alerting

Set Amplitude alerts on:

* Per-campaign conversion drop > 30% week-over-week
* Push opt-out spike > 5% (signals creative or frequency issue)
* Email unsubscribe spike > 1% (signals deliverability or relevance issue)
* Hold-out conversion rising while treatment flat (signals creative fatigue)

### 8.3 Quarterly review

Every quarter, audit:

* Campaigns with conversion < alert threshold for 4+ consecutive weeks → kill or rebuild
* Campaigns with no measurable lift over hold-out for 60+ days → kill
* Top 3 campaigns by absolute revenue impact → invest in further testing
* Suppression rules: have new edge cases emerged? Update rules.

---

## 9. Campaign templates & checklists

### 9.1 New campaign launch checklist

Before launching any new campaign:

* Campaign brief documented in this page (or linked sub-page)
* Target segment exists in companion playbook
* Trigger event verified firing in Amplitude (sample data check)
* Suppression rules applied in marketing tool
* Frequency cap configured
* Channel fallback ladder configured
* Copy reviewed for trial-vs-intro isolation (no mixing)
* A/B test design documented (if P0 or P1)
* Hold-out cohort configured
* Primary + secondary metrics defined and dashboarded
* Alert threshold set in Amplitude
* Stakeholder sign-off (Growth lead, CRM lead, Product Marketing)

### 9.2 Campaign deprecation checklist

Before retiring a campaign:

* Document final performance metrics (last 90 days)
* Note reason for deprecation (negative lift, replaced by new test, etc.)
* Set end date in marketing tool, do NOT delete — preserve history
* Suppress segment from any sequence dependencies
* Update this doc with deprecation note in campaign brief

### 9.3 Weekly operational review

Weekly cadence for lifecycle marketing team:

* Review campaign KPIs vs healthy ranges (section 8.1)
* Investigate any campaign hitting alert threshold
* Review hold-out lift for tests in flight
* Decide on test promotions (treatment becomes default) or kills
* Review suppression rule violations or edge cases
* Plan next week's experiments

---

## 10. Changelog

### v1.2 — 12 May 2026

* Added section 1.3 "Why no campaigns for Dimension C (Access level / ACC)" — documents the design intent that ACC is a filter/suppression layer rather than a campaign trigger. Explains the overlap with SUB, the suppression and cross-tabulation uses, and the path forward if a future ACC-specific campaign is genuinely needed.

### v1.1 — 12 May 2026

* Added "campaigns at a glance" summary tables to the top of section 5 (Activation) and section 6 (Subscription), consolidated from the companion playbook §6.1 and §6.2 before its lifecycle marketing section was removed. Detailed per-campaign briefs unchanged.
* Added experimentation principle note at the end of §6.1 (Subscription overview), linking to the A/B methodology in section 7.
* Existing section structure preserved (10 sections, same numbering).

### v1.0 — 12 May 2026

* Initial standalone Lifecycle Marketing Campaigns document.
* Operational details extracted from companion playbook §6: per-campaign briefs with trigger, channels, message, KPI, priority, notes.
* Added new operational sections not in companion playbook: Channel strategy & fallback logic (section 2), Cadence templates and sequence definitions (section 3), Full suppression rules with per-segment matrix (section 4), A/B testing methodology with test design template (section 7), KPI thresholds and alerting (section 8), Campaign launch / deprecation / weekly review checklists (section 9).
* All segment references link to companion playbook for definitions — no segment redefinition in this doc.
