# Lifecycle Marketing Campaigns — 8. KPI thresholds & alerting; 8.1 Per-campaign healthy ranges; 8.2 Alerting; 8.3 Quarterly review

> **Playbook · Công ty · v1.2 · final · 2026-07-10 · phần 16/18**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

## 8. KPI thresholds & alerting

### 8.1 Per-campaign healthy ranges

These are **directional ranges**, not hard targets. Adjust based on app maturity and segment-specific benchmarks.

| Campaign | KPI | Healthy range | Alert threshold |
| --- | --- | --- | --- |
| ACT-09 Limit Hesitant | 48h conversion | 8-15% | < 5% |
| SUB-02 Trial Active | Trial→paid conversion | 40-60% | < 30% |
| SUB-04 Intro Active | Intro→standard conversion | 60-80% | < 50% |
| SUB-07 Cancelled Paid | Uncancel rate | 15-25% | < 10% |
| SUB-08 Grace Period | Resolution rate | 50-70% | < 35% |
| SUB-09 Billing Issue | Payment update 7d | 40-60% | < 25% |
| SUB-11 Expired (30d) | 30d resurrection rate | 3-8% | < 1% |
| All push campaigns | Push opt-out rate (post-campaign) | 0-2% | 5% |
| All email campaigns | Unsubscribe rate (post-campaign) | 0.1-0.5% | 1% |

### 8.2 Alerting

Set Amplitude alerts on:

* Per-campaign conversion drop > 30% week-over-week
* Push opt-out spike > 5% (signals creative or frequency issue)
* Email unsubscribe spike > 1% (signals deliverability or relevance issue)
* Hold-out conversion rising while treatment flat (signals creative fatigue)

### 8.3 Quarterly review

Every quarter, audit:

* Campaigns with conversion < alert threshold for 4+ consecutive weeks → kill or rebuild
* Campaigns with no measurable lift over hold-out for 60+ days → kill
* Top 3 campaigns by absolute revenue impact → invest in further testing
* Suppression rules: have new edge cases emerged? Update rules.

---
