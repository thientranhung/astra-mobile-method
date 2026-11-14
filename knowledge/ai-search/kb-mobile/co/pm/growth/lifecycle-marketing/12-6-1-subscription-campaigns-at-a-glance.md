# Lifecycle Marketing Campaigns — 6. Campaign briefs — Subscription (SUB) › 6.1 Subscription campaigns at a glance; 6. Campaign briefs — Subscription (SUB) › 6.2 Detailed briefs; SUB-01 Free / Non-payer; SUB-02 Trial Active; SUB-03 Trial Cancelled; SUB-04 Intro Active; S…

> **Playbook · Công ty · v1.2 · final · 2026-07-10 · phần 12/18**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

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
