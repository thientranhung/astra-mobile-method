# Lifecycle Marketing Campaigns — 5. Campaign briefs — Activation (ACT) › 5.2 Detailed briefs; ACT-01 Pre-Onboarding; ACT-02 Onboarding In-Progress (1d window); ACT-03 Onboarding Quitters (3d / 7d windows); ACT-04 Paywall Wall-Hitters (3d, 7d, 14d windows); ACT-05 Curiou…

> **Playbook · Công ty · v1.2 · final · 2026-07-10 · phần 8/18**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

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
