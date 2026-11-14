# Amplitude - Experiment Setup Instruction — Prerequisites; Step 1: Create the Experiment; Experiment Types

> **Hướng dẫn · Công ty · v1.0 · final · 2026-09-03 · phần 1/4**
> Tóm tắt: Hướng dẫn từng bước dựng một Feature Experiment trong Amplitude, từ prerequisites đến declare winner và graduate sang Feature Flag. Quy tắc chính: experiment key theo {product key}-{area}-{platform}-experiment, lowercase gạch nối; đúng một primary metric kèm guardrail metrics; mặc định 50/50; dùng Duration Estimator; exposure event mặc định để tránh SRM; không dừng sớm; mỗi experiment một dashboard. Có Payload Convention: control và treatment cùng cấu trúc key, payload phẳng, client luôn có fallback.
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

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
