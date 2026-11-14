# Amplitude - Experiment Setup Instruction — Step 3: Define Goals (Metrics); Step 4: Define Variants; Step 5: Targeting; Primary Metric; Metric Types; Success vs Guardrail Metrics

> **Hướng dẫn · Công ty · v1.0 · final · 2026-09-03 · phần 3/4**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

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
