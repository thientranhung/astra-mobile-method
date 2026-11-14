# PRD Guideline and Template — Appendix: Sample PRDs (illustrative — dummy data) › Sample 1: Streak Freeze — Prevent accidental streak loss; Technical Scope / Non-Functional Requirements; Non-goals; Experience; Launch plan; Instrumentation; FAQ / Decision log

> **Chuẩn CPO · Công ty · v1.0 · final · 2026-09-17 · phần 9/13**
> Nguồn: CPO, PRD Guideline & Template (Confluence PM), qua pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

- REQ-1: Users earn one Streak Freeze automatically for every 10 consecutive days completed, up to a max of 2 banked at once.
- REQ-2: If a user misses a day and has a banked Freeze, it's applied automatically as part of the existing nightly streak-calculation job (not real-time) — the streak continues, no user action required, consistent with how streak breaks are already detected today.
- REQ-3: Users see a one-time notification the morning after a Freeze was used, explaining what happened.
- REQ-4: Freeze balance is visible on the streak screen at all times.

**Later (idea, not committed):**

- Purchasable additional Freezes, if usage data shows demand beyond the automatic mechanic.

#### Technical Scope / Non-Functional Requirements

- Freeze application runs inside the existing nightly streak-calculation job — no new real-time service; up to a 24h delay between a missed day and the freeze being applied is acceptable and matches how streak breaks are already detected.
- Banked-freeze count is stored on the existing user-profile record — no new data store needed.
- No change to data retention — freeze events follow the same retention policy already applied to other streak events.

#### Non-goals

- No manual "activate my freeze" flow in v1 — automatic only, to keep the interaction invisible and low-friction. May revisit if user feedback wants more control.
- Not extending to multi-day gaps — a Freeze only ever covers exactly one missed day; a 2+ day gap still breaks the streak.
- No Freeze-purchase flow yet — tracked separately under Later, above.

#### Experience

Owned by design. Figma: Streak Freeze flow (link) — covers the banked-freeze indicator, the "freeze used" notification, and the zero-freeze state.

Design goal: the mechanic should feel earned and reassuring, not like a gotcha or a monetization hook — no upsell messaging inside the "freeze used" notification itself.

#### Launch plan

Feature-flagged, 10% rollout for one week monitoring the guardrail metric, then ramp to 100% if there's no negative signal. Purely additive — no backwards-compatibility concerns.

#### Instrumentation

Checked against the existing Amplitude taxonomy first — no existing event covers the Freeze mechanic, so these are new, named to match the product's established snake_case, past-tense event convention:

- `streak_freeze_earned` (user_id, streak_length_at_earn)
- `streak_freeze_applied` (user_id, streak_length_at_use)
- `streak_freeze_notification_viewed`
- Existing `streak_repair_purchased` event already covers the guardrail metric — reused as-is rather than adding a near-duplicate.

#### FAQ / Decision log
