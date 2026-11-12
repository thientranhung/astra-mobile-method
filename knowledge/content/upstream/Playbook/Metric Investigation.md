# [Playbook] Metric Investigation

> **Transcribed from the team's Metric Investigation deck on 2026-08-25.** The original filename
> read `July 26 2007`; the deck is from 2026 and the file has been renamed, since a wrong year in
> a document title is the kind of thing that gets quoted as provenance. The original is
> kept alongside as `.pdf.original`. Text is reproduced from the deck; the decision tree on
> page 2 was an image, so it is transcribed here from the rendered page — that diagram is the
> framework itself, and OCR turned it into unusable text ("Check foc neleines 5 / By Geo rate
> is dowr"), which is why five separate analyses could not retrieve the question ordering.
>
> One discrepancy in the source, left visible rather than silently corrected: the deck heads
> both Q2 and Q3 "Is it a significant trend?". Q3's own checks (year-over-year, weekday
> patterns, Black Friday) and its position in the decision tree are seasonality, so it is
> headed that way here with the deck's wording noted.

## Goal

The goal of this playbook is to systematically diagnose a decline in a key metric
(e.g. conversion rate) to:

- Identify the root cause (e.g. data, product, channel, external)
- Quantify the impact and scope
- Generate clear hypotheses and next actions

## When to use this playbook

Use this playbook when:

- A core KPI declines (e.g. conversion, revenue, retention, activation)
- An experiment shows unexpected negative results
- A metric behaves abnormally vs. historical trends

## Preparation

Before starting:

- Ensure data reliability (tracking, pipelines, definitions).
- Identify:
  - Primary metric (e.g. Install-To-Trial Conversion Rate)
  - Timeframe of decline

👉 Reminder: Metric investigation is a core PM responsibility — understanding why metrics
move is essential.

## Analysis — the decision tree

Once we identified a metric declining or behaving abnormally, we use the following framework
created by Elena Verna for metric investigation.

```
Metric/conversion rate is down
├─ No  → Carry on!
└─ Yes → Data issue?
    ├─ Yes → Fix the data :)
    └─ No  → Is it a significant trend?
        ├─ No  → Calculate standard error to prevent future fires. Keep watching the
        │        metric as it may materialize into trend.
        └─ Yes → Is it seasonality?
            ├─ Yes → Educate team on the expected seasonal fluctuations. Look at
            │        'Year over Year' trends going forward.
            └─ No  → Did you have a big release?
                ├─ Yes → Perform release analysis. Instrument post-release 24 hour,
                │        7-day, and 28-day read outs across major KPI's.
                └─ No  → Did acquisition volume change
                         (aka denominator of the conversion rate)?
                    ├─ Yes → Did channel composition change?
                    │   ├─ Yes → Did we lose good channel or do new channels perform
                    │   │        worse? If new channel, optimize user journey.
                    │   └─ No  → Did volume change uniformly across channels?
                    │       ├─ Check external events: market, competitors,
                    │       │  google trends, etc.
                    │       └─ Check for bugs in the user experience.
                    └─ No  → Do cohort analysis. Is the decline gradual across
                             new cohorts?
                        ├─ Yes → Do Segmentation to understand what's different
                        │        across new cohorts:
                        │        By Geo · By Channel · By Use Case · By Device/Browser
                        └─ No  → Is the decline sudden, pronounced across all cohorts?
                            ├─ Check for releases & bugs again.
                            └─ Check for external events.
```

**Read the branches in order.** Each question is a gate: answering it can end the
investigation, and the questions below are only worth asking once the ones above are cleared.

## Q1: Is it a data issue?

Check:

- Tracking changes (events missing / duplicated)
- Schema or taxonomy changes
- Experiment misattribution
- Pipeline delays

If YES ➡ Fix data immediately → stop investigation

If NO ➡ Continue analysis

## Q2: Is it a significant trend?

Check:

- Is the sample size sufficient?
- Have we reached a confidence level?

If YES ➡ Continue analysis

If NO ➡ Monitor, but don't overreact

## Q3: Is it seasonality?

*(The deck heads this "Is it a significant trend?", repeating Q2's title. Its checks and its
place in the decision tree are seasonality.)*

Check:

- Year-over-year trends
- Same weekday patterns
- Known seasonal events (e.g. Black Friday, Valentines Day)

If YES ➡ Document pattern and move on

If NO ➡ Continue analysis

## Q4: Was there a recent release?

Check:

- Product changes
- Pricing changes
- Experiment launches
- Marketing launches

If YES ➡ Perform **release impact analysis**

If NO ➡ Continue analysis

## Q5: Did acquisition volume change?

Check:

- Sudden spike/drop in volume (and per channel)

If YES ➡ Continue with Q6

If NO ➡ Continue with Q7

## Q6: Did channel composition change?

If YES,

- Did we lose a strong channel?
- Is a new channel performing worse?

If NO,

- Check external events (market, google trends, competition)
- Check for bugs in the user experience

## Q7: Is the decline gradual across new cohorts?

If YES,

- Segment the analysis by geography, channel, use case, OS, device… to understand what is
  different with new cohorts

If NO (sudden pronounced decline all cohorts),

- Check for external events (market, google trends, competition)
- Check bugs in the user experience

## Typical follow-up actions

Based on the root cause identified by the questions above, define clear next steps:

- **Data issues:** Fix tracking, validate pipelines, and re-run analysis
- **Product / UX issues:** Address friction points, fix bugs, or roll back releases
- **Acquisition issues:** Optimize or pause low-quality channels, adjust targeting
- **Experiment issues:** Roll back losing variants or iterate with follow-up tests
- **External factors:** Monitor trends and adjust expectations or strategy

Additionally:

- Translate insights into **new experiment hypotheses**
- Improve dashboards or tracking if gaps were identified

## Output of the analysis

Summarize findings in a clear and actionable format:

- **Metric & timeframe:** What declined and when
- **Root cause:** Primary driver of the change
- **Impact:** Size of the decline and affected segments
- **Evidence:** Key supporting analyses (cohorts, segments, funnel)
- **Confidence level:** High / Medium / Low
- **Next actions:** Immediate fixes and follow-up experiments

👉 The goal is to ensure alignment across teams and enable **fast, informed decision-making**.
