# Metric Investigation — Q3: Is it seasonality?; Q4: Was there a recent release?; Q5: Did acquisition volume change?; Q6: Did channel composition change?; Q7: Is the decline gradual across new cohorts?; Typical follow-up actions; Output of the analysis

> **Playbook · Công ty · v1.0 · final · 2026-08-27 · phần 3/3**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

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
