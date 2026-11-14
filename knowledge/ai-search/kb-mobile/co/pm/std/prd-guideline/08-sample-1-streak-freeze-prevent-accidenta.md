# PRD Guideline and Template — Appendix: Sample PRDs (illustrative — dummy data) › Sample 1: Streak Freeze — Prevent accidental streak loss; Context; Scope

> **Chuẩn CPO · Công ty · v1.0 · final · 2026-09-17 · phần 8/13**
> Nguồn: CPO, PRD Guideline & Template (Confluence PM), qua pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

### Sample 1: Streak Freeze — Prevent accidental streak loss

- **Status:** Ready for dev
- **Owner (PM):** Priya Nair
- **Originating bet:** Q3 Retention bet — "Reduce Day-7 churn from broken streaks" (link)
- **Target release:** 4.12 (Sept 2026)
- **Design:** Figma — Streak Freeze flow (link)
- **Related Jira:** FOCUS-2201 (Epic)

*(Design already complete — the template section above shows how the Experience section reads instead when design isn't ready yet: marked TBD with an owner and date.)*

#### Context

**Problem / Opportunity.** Users who miss a single day currently lose their entire streak. This is the #1 reason cited in cancellation surveys for "the app stopped feeling worth it" — 34% of users who churn between Day 7 and Day 14 mention a broken streak specifically. Streaks are our primary retention loop; one missed day shouldn't erase weeks of progress and push a user to give up entirely.

**Target audience.** Users with an active streak of 7+ days who miss exactly one day — roughly 18% of active streakers in a given month.

**Customer insights.** "I had a 40-day streak and missed one day because I was sick. I just deleted the app after that." — support ticket, June 2026. Five similar tickets in the last quarter.

**Competitive insights.** Duolingo's "Streak Freeze" (earned or purchased) is the direct precedent and is already a well-understood mechanic for users coming from other habit apps.

**Success metrics.** Day-30 retention among affected users (streak 7+, one missed day) increases from 41% to 50%+. Owner: Priya Nair (PM) — measured in Amplitude, reviewed monthly against the bet's retention goal. Guardrail: streak-repair purchase revenue should not drop more than 10% — freezes may cannibalize paid streak-repair purchases; tracked in the same monthly review.

#### Scope

This gives users a safety net that protects the progress they've already built, without requiring any action or thought — one bad day no longer costs them their streak.
