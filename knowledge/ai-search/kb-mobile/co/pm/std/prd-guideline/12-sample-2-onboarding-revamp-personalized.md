# PRD Guideline and Template — Appendix: Sample PRDs (illustrative — dummy data) › Sample 2: Onboarding Revamp — Personalized Setup, Social Proof & Progress Nudges; Technical Scope / Non-Functional Requirements; Non-goals; Experience; Launch plan; Instrumentation

> **Chuẩn CPO · Công ty · v1.0 · final · 2026-09-17 · phần 12/13**
> Nguồn: CPO, PRD Guideline & Template (Confluence PM), qua pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

- REQ-3: Setup screens show a stat tied to the user's selected goal (e.g. "Join 40,000+ people building a reading habit"), sourced from a static, manually-updated config rather than computed live.
- REQ-4: Stats update via a config file the growth team can edit without a release.

**Progress nudges**

- REQ-5: If a user starts setup but doesn't complete a core action within 24 hours, send one push notification referencing the specific step they stopped on.
- REQ-6: Users who've disabled push notifications don't receive this — no in-app or email fallback in v1.

**Later (ideas, not committed):**

- Self-serve tooling for the social-proof stats, replacing the static config in REQ-3/4.
- A second nudge for users still inactive at Day 3.

#### Technical Scope / Non-Functional Requirements

- Progress-nudge sends (REQ-5) must stay within existing push-infrastructure rate limits — no dedicated send capacity requested; flag to Platform before launch if daily nudge volume looks like it'll approach ~50k.
- Social-proof stats (REQ-3/4) are read from a static config file at app-config refresh, not a live query — no new backend endpoint, and edits go through the existing config-deploy pipeline.
- No new PII collected — the goal-selection answer (REQ-1) is stored the same way other onboarding responses already are.

#### Non-goals

- No onboarding personalization beyond the single first-session question — not building a multi-step quiz. Considered and cut for scope; revisit if the single question underperforms.
- No nudge channel beyond push in v1 — users without push enabled get no equivalent treatment. Known gap, not solved here.
- Not changing the standard checklist shown from session 2 onward — personalization is first-session only.

#### Experience

Owned by design. Figma — Onboarding Revamp (link). The file is large enough that a single link isn't enough to navigate, so it's linked by sub-feature/requirement instead:

- Personalized setup (REQ-1, REQ-2): [frame link]
- Social proof (REQ-3, REQ-4): [frame link]
- Progress nudges (REQ-5, REQ-6): [frame link]

Design goal: personalization should feel like the app noticed what the user wants, not like a quiz gating access to the product.

#### Launch plan

Feature-flagged, staged by sub-feature: personalized setup and social proof ship together (they share the first-session screens), progress nudges ships a week later once the nightly job that detects 24-hour-inactive setups is confirmed reliable. 20% rollout per stage before ramping to 100%.

#### Instrumentation
