# Metric Investigation — Analysis — the decision tree; Q1: Is it a data issue?; Q2: Is it a significant trend?

> **Playbook · Công ty · v1.0 · final · 2026-08-27 · phần 2/3**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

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
