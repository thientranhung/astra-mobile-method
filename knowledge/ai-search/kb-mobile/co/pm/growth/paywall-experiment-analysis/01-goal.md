# Paywall Experiment Analysis — Goal; When to use this playbook; Data taxonomy; Fair experiment setup; How to declare a winner; Environment Integrity Check

> **Playbook · Công ty · v1.0 · final · 2026-08-27 · phần 1/2**
> Tóm tắt: Playbook phân tích kết quả paywall experiment để chọn variant thắng và rút bài học. Điều kiện: event `Experiment Enrolled` và các event Monetization phải về Amplitude. Fair setup theo vùng giá (Tier 1 = US, CA; Tier 2 = AUS, EU; Tier 3 = ROW), chỉ BAU ads, tách iOS và Android. ARPU là metric chính quyết định variant thắng; ARPPU, trial và paid conversion, New Subscriber Share, D0 Subscription Cancellation Rate dùng để giải thích; kiểm phân bổ variant và paywall view rate trước khi quyết định.
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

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
