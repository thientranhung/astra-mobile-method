# Amplitude - Experiment Setup Instruction

> **Fetched from Confluence 2026-09-03**, space `PM`, page `1456439430`, author Truc Tran. Lives in the "Amplitude" folder under Team Playbooks.

This guide covers how to set up a Feature Experiment in Amplitude from scratch — from prerequisites to declaring a winner.

## Prerequisites

* **Deployments** — Create one deployment per platform (e.g. `ios` for iOS, `android` for android) under _Experiment → Deployments_. Each deployment generates a unique key used in the SDK. Name deployments after the platform, not the feature.
* **SDK** — The Experiment SDK must be installed and initialized alongside the Amplitude Analytics SDK.
* **Projects per environment** — Maintain a separate project for dev/staging and production. Flags and experiments only exist within a single project, so duplicate them across projects for the same product.

Amplitude cannot retroactively fix bad data. Always validate instrumentation in staging before running in production.

## Step 1: Create the Experiment

Select **Feature** as the experiment type and fill in the following fields:

| Field | Description | Required |
| --- | --- | --- |
| **Name** | Human-readable label for future reference | ✅ |
| **Project** | Which Amplitude project this experiment lives in | ✅ |
| **Experiment Type** | A/B Test or Multi-Armed Bandit (see below) | ✅ |
| **Key** | Unique code identifier. Auto-generated from name. Editable until experiment starts — locked once running. | Auto/Manual |
| **Evaluation Mode** | Remote (server-side targeting) or Local (device-side, faster) | Optional |
| **Bucketing Unit** | User (default) or Group (e.g. company ID, city) | Optional |

### Experiment Types

| Type | How it works | Use when |
| --- | --- | --- |
| **A/B Test** | Fixed traffic split. You declare a winner at statistical significance. | Testing a specific hypothesis with a clear metric goal |
| **Multi-Armed Bandit** | Amplitude auto-shifts traffic toward the winning variant over time until 100%. | You want fast optimization without waiting for full statistical significance |

## Step 2: Key & Variant Naming Convention

### Experiment Key

The key is the identifier used in code to fetch the variant. Follow this convention:

```
{product key}-{area}-{platform (optional)}-experiment}
```

| Segment | Example values |
| --- | --- |
| `{product key}` | `dmv`, `print`, `carkey` |
| `{area}` | `paywall`, `onboarding`, `pricing` |
| `{platform}` | `ios, android` |

**Examples:**

```
dmv-paywall-layout-experiment / dmv-paywall-layout-ios-experiment
dmv-pricing-experiment
dmv-onboarding-experiment
print-paywall-offer-ios-experiment
print-paywall-layout-aos-experiment
```

Lowercase and hyphens only. Describe what changed, not the expected outcome — avoid "new", "improved", "better". Always prefix with app name. Re-run the same type of experiment with new variants to prevent from creating multiple experiment feature flags.

### Variant Name & Key

Variant names and keys must describe exactly what is being tested — not generic labels like "treatment" or "variant-1".

| Rule | Detail |
| --- | --- |
| **Name, Key** | Lowercase, identical (e.g. `dmv_ob_original`, `dmv_pricing_799monthly`) |

**Examples by experiment:**

| Experiment Key | Variant | Name, Key |
| --- | --- | --- |
| `dmv-pricing-experiment` | Control | `dmv_pricing_month599_year4999` |
| Treatment | `dmv_pricing_month699_year3999` |
| `dmv-onboarding-experiemnt` | Control | `dmv_ob_original` |
| Treatment | `dmv_ob_long_survey` |
| `print-paywall-layout-experiemnt` | Control | `print_pw_toggle_2_reminder` |
| Treatment | `print_pw_toggle_2_default` |

## Step 3: Define Goals (Metrics)

Every experiment needs exactly **one primary metric** and optionally secondary/guardrail metrics.

### Primary Metric

The single metric that determines if the experiment succeeded or failed.

* Choose the event **directly affected** by the variant change
* Do not default to a revenue metric if the change happens earlier in the funnel — pick the closest downstream event instead
* Only one primary metric per experiment

### Metric Types

| Type | When to use |
| --- | --- |
| **Unique conversions** | % of users who completed an action (e.g. Trial Started) |
| **Event totals** | Total count of an event |
| **Formula** | Custom ratio (e.g. revenue / installs) |
| **Funnel conversions** | Multi-step conversion rate |
| **Sum of property value** | Total of a numeric property (e.g. sum of `$revenue`) |
| **Average of property value** | Average of a numeric property (e.g. ARPNPU) |
| **Warehouse Metric** | Precomputed metric from BigQuery — ideal for LTV, churn risk, health scores |

### Success vs Guardrail Metrics

| Type | Purpose | Examples |
| --- | --- | --- |
| **Success** | Metrics you want to improve | Trial Start Rate, Trial → Paid Conversion |
| **Guardrail** | Metrics that must NOT degrade during the experiment | WK0 Cancel Rate, Refund Rate, Churn Rate |

**Example:** Testing a new paywall layout → primary metric = REV-01 Trial Start Rate. Guardrails = REV-21 WK0 Cancel Rate + REV-22 Refund Rate. A layout that converts more but causes buyer remorse is not a win.

## Step 4: Define Variants

Default variants are **control** (existing experience) and **treatment** (new experience). Best practice is one treatment at a time.

Each variant has:

* **Value** — string your SDK reads (e.g. `"on"`, `"off"`, `"v2"`)
* **Payload** — optional JSON for passing config to the client (see Payload Convention below)
* **Traffic %** — default 50/50. Only reduce if limiting exposure of an unproven variant.

## Step 5: Targeting

| Option | Tradeoff |
| --- | --- |
| **All users** | Fastest to reach significance, broadest signal |
| **Specific segment** (e.g. iOS only, new users) | Cleaner signal, slower to reach significance |
| **Rollout %** (e.g. 20% of eligible users) | Limits risk, but extends run time |

Use the **Duration Estimator** in Amplitude before launching to estimate how long the experiment needs to run to reach significance.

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
