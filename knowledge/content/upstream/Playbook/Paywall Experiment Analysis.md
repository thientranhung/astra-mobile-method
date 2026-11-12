# [Playbook] Paywall Experiment Analysis

> **Fetched from Confluence 2026-08-27**, space `PM`, page `1309573172`, author Thomas Siegl.
> Replaces a PDF whose OCR split letters in the headings; that file is kept as `.pdf.original`.
> <https://astralertechnology.atlassian.net/wiki/spaces/PM/pages/1309573172/Playbook+Paywall+Experiment+Analysis>

## Goal

Evaluate the performance of variants in a paywall experiment, identify the winning variant, and
derive learnings for future experiments (even if the experiment fails).

## When to use this playbook

1. Analyzing the results of a new paywall experiment
2. Re-evaluating historical paywall experiments

## Data taxonomy

Ensure these events reach Amplitude, so results can be segmented by variant:

1. `Experiment Enrolled` including its event properties for experiment id, variant id, paywall id
2. All events from the Monetization category (e.g. Initial Subscription Purchased) with their
   event properties

## Fair experiment setup

1. **Localization.** If the product is priced differently per region, evaluate per region.
   *Example: by coincidence the baseline receives a high share of users from Germany where the
   subscription converts poorly, and the new variant a high share from the US where it converts
   strongly. The result would show the new variant winning when the baseline may be better.*
   If the product is global but thin per market, cluster countries into tiers (Tier 1 = US, CA;
   Tier 2 = AUS, EU; Tier 3 = ROW) with similar price points per tier.
2. **Acquisition.** If ad performance swings hard, run the analysis only on traffic without those
   campaigns — e.g. BAU ads only.
3. **Platform.** Always evaluate per platform (iOS, Android); subscription differences between
   them can be very large.

## How to declare a winner

**ARPU is the main metric that decides the winner** for the majority of experiments. Read the
other metrics to understand *why*: a variant can lose on ARPU despite a much better ARPPU, which
says it converts fewer users but at a higher price point — a failed experiment that still points
at a next one.

Review results **daily**, so an experiment that has already collected enough data is not left
running. Wait for statistical significance before declaring a winner; Amplitude's Funnel Charts
offer a "measured as Significance" option.

**However, experiments may be stopped early if:**

- One variant **consistently underperforms across multiple days and across multiple key metrics**.
- **No meaningful pattern emerges after sufficient traffic.**

## Environment Integrity Check

1. Users were distributed to the variants as intended (a 50:50 test really is ~50:50)
2. Users were **evenly exposed to the paywall** — paywall view rate is equal among variants
3. Sample size matches expectations

## Primary metrics

ARPU and its leading indicators. For each analysis consider a reasonable conversion window —
e.g. for onboarding flows without trials, up to 1 day makes sense.

1. Paywall View Rate — Onboarding
2. Install-to-Trial Conversion Rate
3. Trial-to-Paid Conversion Rate
4. Install-to-Paid Conversion Rate
5. New Subscriber Share
6. ARPPU (Average Revenue Per Paying User)
7. ARPU (Average Revenue Per User)
8. D0 Subscription Cancellation Rate

## Secondary metrics

Engagement and retention rather than monetization. A paywall can change how well users reach the
Aha moment or retain, and that has to be weighed before a final decision.

1. Install to Aha-Moment Conversion Rate
2. Retention

## Typical follow-up actions

- Roll out the winning variant
- Document results and learnings, share with the team
- Add new paywall experiments to the backlog based on the findings

## Output of the analysis

- Documentation of the experiment including results and learnings, shared with the team
- Decision to continue with the baseline or switch to the new variant
- Proposal for the next paywall experiment — we want to run paywall experiments at all times
