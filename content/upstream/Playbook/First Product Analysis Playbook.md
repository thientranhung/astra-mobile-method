# [Playbook] First Product Analysis

> **Fetched from Confluence 2026-08-27**, space `PM`, page `1299578889`, author Thomas Siegl.
> Replaces a PDF whose OCR split letters in the headings (`usage i nterval`); kept as
> `.pdf.original`.
>
> Quoted text is verbatim. An earlier version of this file lightly reworded step 4 of the usage-
> frequency procedure, and two skills quoting the Confluence original then no longer matched the
> KB copy. A transcription that tidies its source stops being usable as one.
> <https://astralertechnology.atlassian.net/wiki/spaces/PM/pages/1299578889/Playbook+First+Product+Analysis+Playbook>

## Goal

Quickly understand the overall performance of the product and identify the most important
opportunities for improvement. This kind of analysis is often well accompanied by user interviews.

## When to use this playbook

1. Analyzing an app for the first time — after initial launch, after acquisition, after initial
   product instrumentation
2. Launching a new major release with multiple new features
3. Launching the app in a new country or with new localization

## Preparation

### Data taxonomy check

Ensure the full data taxonomy has been implemented correctly (see the Data Taxonomy & Data
Governance playbook). Expected outcome: all core events tracked correctly, event and user
properties populated correctly, events follow the agreed naming conventions.

### Key metrics baseline

Establish a baseline of the key metrics monitored in the weekly and monthly business reviews, and
benchmark them against other apps in the portfolio to spot what works well and what does not yet.
Sample metrics: Onboarding Completion Rate, Install→Trial, Trial→Paid, Install→Paid, ARPU, ARPPU,
ROAS D0.

**Define the Key Event Performed event here.** It may be one event (Lesson Completed) or a
combination (Lesson Completed, Video Viewed, Tutor Called). If it is a combination, define it
directly in Amplitude and document it. *If you are unsure about the Key Event, run the analyses
below — particularly the Engagement Matrix and Retention Driver Analysis — and revisit this step:
your Key Events might be different from what you expected.*

## Natural usage frequency (usage interval)

The frequency with which you expect people to use the product — daily, weekly, monthly. Product
instinct suggests it; the data validates it.

1. Go to retention charts
2. Select **Measured as Usage Interval**
3. Select the app's key event as Repeat Event
4. Look at the last 15 days or 8 weeks depending on your product intuition of whether the app
   should have a daily or weekly frequency
5. Find where the curve begins to flatten — that is how often users naturally perform the event.
   Flattening on day 1 means a daily natural frequency.

If daily retention drops massively after Day 0, the frequency is very likely not daily. Every
later analysis uses this: do not look at daily retention for a weekly-frequency app.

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

## Typical follow-up actions

- Improve onboarding steps with high drop-off
- Increase visibility of core engagement features
- Remove or redesign unused features
- Optimize monetization triggers
- Double down on segments with high retention and/or conversion; ignore or redesign the low ones

## Output of the analysis

**Data validation:** validated data taxonomy; validated key-metric output.

**Product understanding:** the Key Event Performed event defined; the Natural Usage Frequency
defined.

**Product insights:** how the app performs vs benchmarks; which features are adopted as intended;
major onboarding drop-off points; which segments convert and retain best and worst; retention
drivers to double down on; **top 3 product opportunities identified**.
