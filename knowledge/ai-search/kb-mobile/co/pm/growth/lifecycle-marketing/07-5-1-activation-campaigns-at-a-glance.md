# Lifecycle Marketing Campaigns — 5. Campaign briefs — Activation (ACT) › 5.1 Activation campaigns at a glance

> **Playbook · Công ty · v1.2 · final · 2026-07-10 · phần 7/18**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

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
