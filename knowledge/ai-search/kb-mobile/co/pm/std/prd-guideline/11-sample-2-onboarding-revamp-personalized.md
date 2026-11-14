# PRD Guideline and Template — Appendix: Sample PRDs (illustrative — dummy data) › Sample 2: Onboarding Revamp — Personalized Setup, Social Proof & Progress Nudges; Context; Scope

> **Chuẩn CPO · Công ty · v1.0 · final · 2026-09-17 · phần 11/13**
> Nguồn: CPO, PRD Guideline & Template (Confluence PM), qua pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

### Sample 2: Onboarding Revamp — Personalized Setup, Social Proof & Progress Nudges

*A larger, bet-derived PRD bundling three related sub-features into one release because they share the same first-session screens and the same success metric — Scope and Experience are grouped by sub-feature rather than flat, but the section skeleton itself is unchanged.*

- **Status:** Ready for dev
- **Owner (PM):** Marcus Ito
- **Originating bet:** Q3 Activation bet — "Fix Day-1 drop-off in onboarding" (link)
- **Target release:** 4.13 (Oct 2026)
- **Design:** Figma — Onboarding Revamp (link), linked per sub-feature/requirement below
- **Related Jira:** FOCUS-2260 (Epic)

#### Context

**Problem / Opportunity.** 61% of new users who create an account never complete a single core action ("win") in their first session, and Day-1 retention for that group is 9% versus 47% for users who complete one. Today's onboarding is a single generic checklist: it doesn't adapt to why someone downloaded the app, shows no evidence that other people succeed with it, and gives no nudge to return if someone leaves mid-setup.

**Target audience.** New users, first session through Day 7.

**Customer insights.** "I didn't know what to do first, it just threw five options at me." — usability test, July 2026. Three of five test participants abandoned setup before finishing.

**Competitive insights.** N/A — this closes a gap against category-standard onboarding UX rather than differentiating on it.

**Success metrics.** Day-1 to Day-7 activation rate (users completing 3+ core actions) increases from 22% to 30%. Owner: Marcus Ito (PM) — measured in Amplitude, reviewed weekly in the Weekly PM Meeting. Guardrail: median onboarding completion time should not increase by more than 15% — personalization shouldn't come at the cost of a longer setup; tracked in the same weekly review.

#### Scope

Together, these three changes get new users to a meaningful first win faster, give them early evidence that other people succeed with the product, and give people who get interrupted mid-setup a way back in — the three onboarding drop-off patterns named in Customer insights above.

**Personalized setup**

- REQ-1: First-session question ("What brings you to Focusly?") with 4 options, used to reorder the setup checklist to lead with the most relevant action for that goal.
- REQ-2: Reordering applies only to the first session's checklist — later sessions show the standard, unpersonalized checklist.

**Social proof**
