# Lifecycle Marketing Campaigns — 7. A/B testing methodology; 7.1 When to A/B test; 7.2 Test design template; 7.3 Measurement; 7.4 Common pitfalls

> **Playbook · Công ty · v1.2 · final · 2026-07-10 · phần 15/18**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

## 7. A/B testing methodology

### 7.1 When to A/B test

| Campaign type | Test required? | Hold-out size |
| --- | --- | --- |
| P0 conversion | Yes | 10% |
| P0 retention (billing) | Yes (only after baseline established) | 5% — keep most users in treatment due to high stakes |
| P1 | Yes for first 30d, then default-on if positive lift | 10% |
| P2 / P3 | Optional | n/a |

### 7.2 Test design template

For every test, document the following before launch:

| Field | Example |
| --- | --- |
| Hypothesis | "Adding urgency ('expires in 24h') to ACT-09 push increases 48h conversion vs control" |
| Treatment | Push copy with countdown timer + "expires today" |
| Control | Push copy without urgency framing |
| Hold-out | 10% of segment entries receive nothing |
| Primary metric | Conversion within 48h |
| Secondary metrics | Unsubscribe rate, push opt-out rate, 7d revenue |
| Sample size target | Based on baseline conversion rate; aim for 95% confidence on ±5% relative lift |
| Test duration | Minimum 14 days OR until sample size reached, whichever later |
| Success criteria | Treatment beats control by ≥5% relative lift on primary metric, no significant degradation on secondary metrics |

### 7.3 Measurement

Use the `Experiment Enrolled` event (already in schema) to mark cohort membership:

```
Experiment Enrolled
  experiment_id: "act09_urgency_v1"
  variant: "treatment" | "control" | "holdout"
  enrolled_at: <timestamp>
```

Downstream analysis compares treatment vs control vs holdout on the primary metric over the test window. Incremental lift = (treatment conversion rate) − (holdout conversion rate). Treatment-vs-control isolates the creative effect; treatment-vs-holdout measures total campaign value.

### 7.4 Common pitfalls

* **Comparing conversion among recipients vs non-recipients** — non-recipients self-select (didn't get push because no permission). Use random hold-out instead.
* **Stopping test early on noisy result** — wait for sample size target; don't peek and ship.
* **Measuring only short-term conversion** — also track 30d revenue per user to catch cannibalization (e.g. discount-driven conversion but lower LTV).
* **Treatment leaking into control** — verify mutual exclusivity via Amplitude cohort overlap check.

---
