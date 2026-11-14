# Lifecycle Marketing Campaigns — 5. Campaign briefs — Activation (ACT) › 5.2 Detailed briefs; ACT-06 Returning Rejecters (3d); ACT-07 Active Free Users (7d); ACT-08 Power Free Users (14d); ACT-09 Limit Paywall Hesitant (1d window)

> **Playbook · Công ty · v1.2 · final · 2026-07-10 · phần 9/18**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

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
