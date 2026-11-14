# Amplitude Events and Properties Template v3.0 — BigQuery Schema

> **Mẫu · Công ty · v3.0 · final · 2026-08-27 · phần 59/68**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

| Table Name | Column Name | Data Type | Mode | Description | Source | Notes | - | - |
|---|---|---|---|---|---|---|---|---|
| raw_subscription_events | cancel_reason | STRING | NULLABLE | Why subscription was cancelled/expired | Backend mapping | voluntary, billing_error, price_increase, etc. |  |  |
| raw_subscription_events | renewal_number | INT64 | NULLABLE | Which renewal (1=original, 2=first renewal, etc.) | Backend calculation | Calculated from count of DID_RENEW per original_transaction_id. Used to determine commission rate. |  |  |
| raw_subscription_events | previous_product_id | STRING | NULLABLE | Product before upgrade/downgrade | Apple S2S V2 | For product_changed events only |  |  |
| raw_subscription_events | environment | STRING | REQUIRED | Production or Sandbox | Apple S2S V2 | Production, Sandbox. Filter sandbox for analysis. |  |  |
| raw_subscription_events | raw_payload | JSON | NULLABLE | Full raw Apple notification JSON for debugging | Apple S2S V2 | Store for 90 days, then archive/delete |  |  |
| raw_subscription_events | original_transaction_id | STRING | NULLABLE | Apple's original transaction ID — durable iOS purchase key (subscription AND non-consumable). NULL on Android. | Apple S2S V2 | Join key with stg_amplitude_events user property |  |  |
| raw_subscription_events | obfuscated_account_id | STRING | NULLABLE | SHA-256(salt + deviceId or userId) — durable Android purchase key. Same value stored on Amplitude/CleverTap user profile. NULL on iOS. | Google RTDN | Join key with stg_amplitude_events user property |  |  |
| raw_subscription_events | purchase_token | STRING | NULLABLE | Internal alias for Android's Google purchase token (also sent as event-level transaction_id). NULL on iOS. | Google RTDN | Backend internal use; DA prefers transaction_id |  |  |
| raw_subscription_events | linked_purchase_token | STRING | NULLABLE | Google's linkedPurchaseToken — chains an Android purchase to its predecessor (upgrade/downgrade chain). | Google RTDN | Resolved recursively backend-side (up to depth 10) |  |  |
| raw_subscription_events | resolved_identity_type | STRING | NULLABLE | Which key resolved this purchase's identity. | Backend | Mirrors the DA waterfall |  |  |
| TABLE: stg_amplitude_events — Amplitude event export (daily sync) |  |  |  |  |  |  |  |  |
| stg_amplitude_events | amplitude_id | STRING | NULLABLE | Amplitude internal user ID | Amplitude Export |  |  |  |
| stg_amplitude_events | device_id | STRING | NULLABLE | Amplitude device ID | Amplitude Export | JOIN key with raw_subscription_events.amplitude_device_id |  | excluded this property |
| stg_amplitude_events | user_id | STRING | NULLABLE | Custom user ID | Amplitude Export |  |  |  |
