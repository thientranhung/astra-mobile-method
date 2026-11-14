# First Product Analysis — Engagement matrix; Full onboarding funnel analysis; Monetization conversion drivers; Retention driver analysis

> **Playbook · Công ty · v1.0 · final · 2026-08-28 · phần 2/3**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

## Engagement matrix

Understand which events represent core product value. The matrix plots each event on:

- **Frequency** — average times an event was triggered per day/week/month
- **Adoption** — % of DAU/WAU/MAU who performed it

Set the chart's grain from the natural usage frequency. Events in the top right are heavily used;
events in the bottom left are hardly used at all — an expensive feature sitting there should be
re-evaluated. **Events in the top right quadrant should be considered as Key Event.**

## Full onboarding funnel analysis

Identify the major drop-off points across the complete onboarding funnel.

1. Create a funnel chart
2. Add every tracked onboarding event in order — often 10+ steps
3. Analyze the drop between each step. Do they make sense? Any larger than expected?
4. View it as **Over Time** to see whether conversion differs by day of week
5. Segment by event properties (signup method, onboarding answers) and user properties (country,
   OS, age range) and compare

Overall Onboarding Completion Rate, Paywall View Rate and Install→Trial/Paid also fall out of this
chart, but they are already covered by the key metrics baseline.

## Monetization conversion drivers

Identify behaviors that increase the probability of converting to trial or paid.

1. **Segment a regular funnel chart.** Build install→trial/paid, then compare segments against
   "All users" — signup method, onboarding answer, country, OS, age range, channel, campaign.
   *Example: users who answered that their goal was "work or school" may convert far better.*
2. **Conversion Drivers.** On the funnel's bar chart, click the converted-users bar and choose
   **Conversion Drivers** — it shows which events correlate positively or negatively with the
   target conversion.

## Retention driver analysis

Identify actions that correlate with higher retention. Three charts:

1. **Retention chart** — the core. Use the Key Performance Event as the return event. Start event
   may be the Key Performance Event, Application Installed or Signup Completed (historical count
   1). Measure as **Return On** by default — the tougher definition — rather than Return On or
   After. Segment to find patterns: users who performed the Key Event 3 times within day 1 may
   retain far better, and that is exactly the pattern worth finding.
2. **Compass chart** — a shortcut to the same answer. Define a cohort that represents the ideal
   state (very high WK3 retention, renewed a 1-month subscription), then ask how performing the
   Key Event within *x* days predicts landing in it. *No event with high correlation means either
   not enough data or a need for detailed Retention charts — not that no drivers exist.*
3. **Lifecycle chart** — new, current, dormant and resurrected users. Harder for finding true
   drivers, but good for monitoring what a product change did to retention mechanics.
