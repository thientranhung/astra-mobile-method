# [Playbook] Onboarding Experiment Analysis

> **Fetched from Confluence 2026-08-27**, space `PM`, page `1328709665`, author Thomas Siegl.
> Replaces a PDF whose OCR split letters in the headings; that file is kept as
> `Onboarding Experiment Analysis Jul 26.pdf.original`.
> <https://astralertechnology.atlassian.net/wiki/spaces/PM/pages/1328709665/Playbook+Onboarding+Experiment+Analysis>

## Goal

Evaluate the performance of variants in an onboarding experiment, identify the winning variant,
and derive learnings for future experiments (even if the experiment fails).

## When to use this playbook

1. Analyzing the results of a new onboarding experiment
2. Re-evaluating historical onboarding experiments

## Data taxonomy

1. `Experiment Enrolled` including its event properties for experiment id, variant id, paywall id
2. All events from the Monetization category with their event properties

## Fair experiment setup

As for paywall experiments:

1. **Localization** — evaluate per region where pricing differs; tier countries if traffic is thin
2. **Acquisition** — exclude campaigns with wild performance swings; BAU ads only
3. **Platform** — always evaluate per platform (iOS, Android)
4. **Concurrent onboarding and paywall experiments** — running both in parallel *increases the
   time needed to evaluate either*, because there are now four segments: onboarding A × paywall A,
   A × B, B × A, B × B.

## How to declare a winner

ARPU decides most experiments, **but Install to Aha Moment Conversion Rate will often be the
primary metric for onboarding experiments**. Read the other metrics to understand why a variant
won or lost — a variant losing on ARPU with a much better ARPPU converts fewer users at a higher
price point, which is a failed experiment that still suggests the next one.

Review results daily. Wait for statistical significance before declaring a winner; Amplitude's
Funnel Charts offer a "measured as Significance" option.

**However, experiments may be stopped early if:**

- One variant **consistently underperforms across multiple days and across multiple key metrics**.
- **No meaningful pattern emerges after sufficient traffic.**

## Environment Integrity Check

1. Users were distributed to the variants as intended
2. Sample size matches expectations

## Metrics

Primary metrics are Install to Aha Moment Conversion Rate and ARPU, depending on the nature of
the experiment. An onboarding experiment may also carry a very concrete hypothesis — raising the
share of 1yr plan users (New Subscriber Share), or the conversion of one persona (primary metrics
filtered to that persona).

Set the conversion window from the behaviour: **if Time to Aha Moment is usually 3 days, a 4-day
window makes sense** for Install to Aha Moment Conversion Rate.

### Activation-related primary metrics

1. Full Funnel Analysis
2. Onboarding Completion Rate
3. Install to Aha Moment Conversion Rate
4. Time to Aha Moment
5. Install to Habit Moment Conversion Rate

### Monetization-related primary metrics

1. Paywall View Rate — Onboarding
2. Install-to-Trial Conversion Rate
3. Trial-to-Paid Conversion Rate
4. Install-to-Paid Conversion Rate
5. New Subscriber Share
6. ARPPU (Average Revenue Per Paying User)
7. ARPU (Average Revenue Per User)
8. D0 Subscription Cancellation Rate

### Secondary metrics

Engagement and retention. These take time, so they may only be evaluable after the experiment has
already been finalized.

1. New User Key Event Retention — D7
2. New User Key Event Retention — WK2

## Typical follow-up actions

- Roll out the winning variant
- Document results and learnings, share with the team
- Add new onboarding experiments to the backlog based on the findings

## Output of the analysis

- Documentation of the experiment including results and learnings, shared with the team
- Decision to continue with the baseline or switch to the new variant
- Proposal for the next onboarding experiment — we want to run onboarding experiments at all times
