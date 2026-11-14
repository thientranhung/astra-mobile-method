# Amplitude - Feature Flags Setup Instruction — Prerequisites; Step 1. Create the Flag; Step 2. Key Naming Convention; Step 3. Evaluation Mode

> **Hướng dẫn · Công ty · v1.0 · final · 2026-09-03 · phần 1/3**
> Tóm tắt: Hướng dẫn dựng và quản lý Feature Flag trong Amplitude: tạo flag, đặt key ({app}-{area}-{platform}, không chứa on/off), chọn Evaluation Mode, định nghĩa variant, targeting rules, rollout % và activate. Paywall switching và country targeting luôn dùng Remote; rule đầu tiên khớp sẽ thắng; rollout % không phải A/B test. Có bảng thao tác cho flag đang chạy: chuyển variant, kill switch, thêm country rule, tăng rollout dần, graduate sang Experiment.
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

> **Fetched from Confluence 2026-09-03**, space `PM`, page `1458864151`, author Truc Tran. Lives in the "Amplitude" folder under Team Playbooks.

This guide covers how to set up a Feature Flag in Amplitude from scratch — from prerequisites to managing an active flag.

## Prerequisites

* **Deployments**: Same deployments used for Experiments (`API key, ios`, `android`) apply here. No separate setup needed if already done.
* **SDK**: Experiment SDK must be initialized alongside Amplitude Analytics SDK.
* **Evaluation mode decision**: Decide Remote or Local before creating the flag (see Step 3).
* **Implementation**: Draft the new variants (if having) and handle to the developers before building a new version.

## Step 1. Create the Flag

Select **Feature Flag** and fill in the following fields:

| Field | Description | Required |
| --- | --- | --- |
| **Name** | Human-readable label for future reference | ✅ |
| **Project** | Which Amplitude project this flag lives in | ✅ |
| **Key** | Code identifier used in SDK. Auto-generated from name, editable until flag is activated. Locked once turned on. | Auto |
| **Evaluation Mode** | Remote or Local (see Step 3) | ✅ |
| **Bucketing Unit** | User (default) or Group (e.g. company ID, city) | Optional |

## Step 2. Key Naming Convention

```
{app}-{area}-{platform (optional)}

dmv-paywall-id
print-paywall-id-aos
print-paywall-offer-aos
print-onboarding-id-aos
```

**Rules:** Lowercase with hyphens only. Describe what is controlled, not the state (not `dmv_paywall_enabled`). Always prefix with app name. No `on`/`off` in the key — that is what variants are for.

## Step 3. Evaluation Mode

|  | Remote | Local |
| --- | --- | --- |
| **Evaluation runs on** | Amplitude servers | Client device |
| **Network call** | ✅ on first fetch, cached after | ❌ rules downloaded once at startup |
| **Targeting** | Full: cohorts, user properties, country, behavioral segments | Limited: device ID, app version, platform, country |
| **Real-time rule updates** | ✅ immediate | ⚠️ periodic sync only |
| **Best for** | User-level personalization, paywall control, country targeting | Flags checked on every render, performance-sensitive cases |

For paywall switching and country-based targeting, always use **Remote**.
