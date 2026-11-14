# Lifecycle Marketing Campaigns — 6. Campaign briefs — Subscription (SUB) › 6.2 Detailed briefs; SUB-06 Active Premium (engagement nurture); SUB-07 Cancelled Paid; SUB-08 Grace Period; SUB-09 Billing Issue; SUB-10 Paused (Android)

> **Playbook · Công ty · v1.2 · final · 2026-07-10 · phần 13/18**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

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
