# Lifecycle Marketing Campaigns — 6. Campaign briefs — Subscription (SUB) › 6.1 Subscription campaigns at a glance

> **Playbook · Công ty · v1.2 · final · 2026-07-10 · phần 11/18**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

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
