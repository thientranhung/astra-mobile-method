# Lifecycle Marketing Campaigns — 6. Campaign briefs — Subscription (SUB) › 6.2 Detailed briefs; SUB-11 Expired / Churned; SUB-12 Refunded

> **Playbook · Công ty · v1.2 · final · 2026-07-10 · phần 14/18**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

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
