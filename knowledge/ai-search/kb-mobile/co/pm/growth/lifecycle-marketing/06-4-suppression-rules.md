# Lifecycle Marketing Campaigns — 4. Suppression rules; 5. Campaign briefs — Activation (ACT); 4.1 Global suppressions; 4.2 Per-segment suppressions; 4.3 Trial vs intro isolation

> **Playbook · Công ty · v1.2 · final · 2026-07-10 · phần 6/18**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

## 4. Suppression rules

These rules apply globally across all campaigns. They are enforced at the marketing tool level, not just at Amplitude cohort level.

### 4.1 Global suppressions

| Rule | Suppressed campaigns | Why |
| --- | --- | --- |
| Recent refund (SUB-12 within 30 days) | All except SUB-12 service recovery | Sales-tone messages to refunded users feel tone-deaf and may trigger chargeback escalation |
| User reported spam in last 90 days | All | Compliance — additional sends may violate platform policies |
| Email bounce ≥ 3 times in 30 days | All email | Protect sender reputation |
| Push uninstall signal | All push | App was uninstalled; sends are wasted |
| `subscription status = paused` AND auto-resume > 14 days away | All (except SUB-10 resume reminder) | User on long-term break; reduce noise |
| Inactive ≥ 90 days AND no email | All push, in-app | User is gone; only email has chance to reactivate |

### 4.2 Per-segment suppressions

| Segment | Suppressed campaigns | Why |
| --- | --- | --- |
| SUB-02 Trial Active | All ACT free-conversion campaigns | User is in trial; pushing free-conversion creates confusion |
| SUB-04 Intro Active | All ACT free-conversion campaigns + trial sequence (SUB-02) | User already paid for intro — mixing with trial creative breaks logic |
| SUB-06 Active Premium | All conversion campaigns (any ACT campaign with conversion CTA) | Already premium |
| SUB-08 Grace Period | All non-billing campaigns | Time-critical billing recovery takes priority |
| SUB-12 Refunded (30d window) | All except SUB-12 | See above |

### 4.3 Trial vs intro isolation

Critical: SUB-02 / SUB-03 (trial) and SUB-04 / SUB-05 (intro) creative must NEVER reach the same user simultaneously. They describe fundamentally different commercial situations:

* **Trial user**: hasn't paid anything; messaging is about convincing to pay
* **Intro user**: already paid the intro price; messaging is about not cancelling before full-price billing

Enforce isolation at cohort level (cohorts must be mutually exclusive by `subscription status`) and audit weekly.

---

## 5. Campaign briefs — Activation (ACT)
