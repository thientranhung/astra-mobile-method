# PRD Guideline and Template — Appendix: Sample PRDs (illustrative — dummy data) › Sample 2: Onboarding Revamp — Personalized Setup, Social Proof & Progress Nudges; FAQ / Decision log

> **Chuẩn CPO · Công ty · v1.0 · final · 2026-09-17 · phần 13/13**
> Nguồn: CPO, PRD Guideline & Template (Confluence PM), qua pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

- `onboarding_goal_selected` (user_id, goal)
- `onboarding_checklist_reordered` (user_id, order)
- `onboarding_social_proof_viewed` (user_id, stat_shown)
- `onboarding_nudge_sent` (user_id, step_stopped_at)
- `onboarding_nudge_opened`
- Existing `core_action_completed` event needs no change — used as-is for the activation metric.

#### FAQ / Decision log

- **Why bundle three sub-features into one PRD instead of three separate ones?** They share the same first-session surface and the same activation metric — shipping and measuring them together avoids three small rollouts touching the same screens in the same sprint, and lets us read combined impact against one metric.
- **Why a static config for social proof instead of a live query?** Faster to ship, and the numbers only need to be directionally accurate, not real-time. Self-serve tooling is a Later idea, not committed, until we know the stat placement actually moves the metric.
