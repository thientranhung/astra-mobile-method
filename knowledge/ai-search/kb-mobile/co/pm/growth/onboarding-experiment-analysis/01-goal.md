# Onboarding Experiment Analysis — Goal; When to use this playbook; Data taxonomy; Fair experiment setup; How to declare a winner; Environment Integrity Check

> **Playbook · Công ty · v1.0 · final · 2026-08-27 · phần 1/2**
> Tóm tắt: Playbook phân tích kết quả một onboarding experiment: đánh giá variant, chọn variant thắng và rút bài học kể cả khi thất bại. Fair setup giống paywall experiment: theo vùng giá, chỉ dùng BAU ads, tách iOS và Android, lưu ý chạy song song với paywall experiment tạo bốn segment. Primary metric thường là Install to Aha Moment Conversion Rate hoặc ARPU, conversion window theo Time to Aha Moment; chờ statistical significance, chỉ dừng sớm khi một variant kém liên tục nhiều ngày.
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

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
