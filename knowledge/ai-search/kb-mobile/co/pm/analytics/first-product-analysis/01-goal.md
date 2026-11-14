# First Product Analysis — Goal; When to use this playbook; Preparation; Natural usage frequency (usage interval); Data taxonomy check; Key metrics baseline

> **Playbook · Công ty · v1.0 · final · 2026-08-28 · phần 1/3**
> Tóm tắt: Playbook giúp PM nắm nhanh hiệu suất tổng thể của app và tìm các cơ hội cải thiện lớn nhất; dùng khi phân tích app lần đầu, khi ra major release, hoặc khi launch ở quốc gia mới. Các bước: kiểm data taxonomy, lập baseline key metrics và Key Event Performed, xác định natural usage frequency, Engagement matrix, full onboarding funnel, monetization conversion drivers và retention driver analysis. Đầu ra phải có top 3 product opportunities.
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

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
