# Amplitude - Experiment Setup Instruction — Step 6: Exposure Event; Step 7: Launch & Monitor; Step 8: Declare Winner & Graduate; Reference: Experiment Examples; Payload Convention; When to use; Rules

> **Hướng dẫn · Công ty · v1.0 · final · 2026-09-03 · phần 4/4**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

## Step 6: Exposure Event

The exposure event buckets a user into the experiment. Use the default **Amplitude Exposure** event, which fired automatically when your app calls `.variant()`.

Custom exposure events risk firing at the wrong time, causing **Sample Ratio Mismatch (SRM)** — meaning the traffic split is not actually 50/50, which invalidates results. Avoid unless you have a specific reason.

## Step 7: Launch & Monitor

* Do not stop the experiment early based on promising early results — this is the **peeking problem** and inflates false positive rate
* Monitor guardrail metrics throughout the run, not just at the end
* Amplitude surfaces p-value, confidence intervals, and a winner recommendation when significance is reached
* Do not rely on the dashboard provided by Amplitude, treat it as a data validation only. For each experiment, build its own dashboard for deep analytics. There should be one new folder for one experiment

## Step 8: Declare Winner & Graduate

1. Declare the winning variant once statistically significant
2. Graduate to a **Feature Flag** for controlled rollout to 100% (optional)
3. Archive the experiment, the key becomes a historical record

---

## Reference: Experiment Examples

| Experiment | Key | Primary Metric | Guardrail Metrics |
| --- | --- | --- | --- |
| myDMV paywall layout | `dmv-paywall-experiment` | Trial Start Rate | WK0 Cancel Rate, Refund Rate |
| myDMV Price Monthly | `dmv-pricing-experiment` | ARPNPU | Trial → Paid, Churn Rate |
| myDMV Onboarding | `dmv-onboarding-experiment` | Trial → Paid (Onboarding) | WK0 Cancel Rate |

---

## Payload Convention

The payload is an optional JSON object on each variant that passes structured config to the client, so your code doesn't hardcode variant-specific values.

### When to use

* The variant involves **multiple config values**, not just on/off
* You want to **avoid hardcoding** variant details in client code
* The same experiment controls **several UI or behavior parameters** at once

### Rules

* **Control and treatment must have identical key structure** — same keys, different values. Never add a key in treatment that doesn't exist in control.
* **No logic in payload** — payload is data, not instructions. Pass config values, not actions.
* **Keep it flat where possible** — avoid deep nesting
* **Always include a fallback in client code** — treat missing payload as control behavior
