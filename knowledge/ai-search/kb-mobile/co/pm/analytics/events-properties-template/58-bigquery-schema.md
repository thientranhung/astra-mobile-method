# Amplitude Events and Properties Template v3.0 — BigQuery Schema

> **Mẫu · Công ty · v3.0 · final · 2026-08-27 · phần 58/68**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

| Table Name | Column Name | Data Type | Mode | Description | Source | Notes | - | - |
|---|---|---|---|---|---|---|---|---|
| raw_subscription_events | exchange_rate_to_usd_est | FLOAT64 | NULLABLE | Estimated exchange rate (real-time API) used at event time | Backend (exchange rate API) | Lookup at event time. Stored for audit trail. |  |  |
| raw_subscription_events | exchange_rate_to_usd | FLOAT64 | NULLABLE | Actual exchange rate from Apple Financial Report (reconciled monthly) | Apple Financial Reports | NULL until reconciled. |  |  |
| raw_subscription_events | revenue_est | FLOAT64 | NULLABLE | Estimated gross revenue in USD before commission. Negative for refund events. | Backend calculation | price × exchange_rate_to_usd_est. Default unit is USD. |  |  |
| raw_subscription_events | revenue | FLOAT64 | NULLABLE | Actual gross revenue in USD (reconciled from Apple Financial Reports) | Backend (monthly batch) | NULL until reconciled. $price × exchange_rate_to_usd. |  |  |
| raw_subscription_events | commission_rate | FLOAT64 | NULLABLE | Commission rate applied (Apple/Google take rate) | Backend logic | 0.30 (year 1, standard) / 0.15 (year 2+ or Small Business Program) |  |  |
| raw_subscription_events | net_revenue_est | FLOAT64 | NULLABLE | Estimated net revenue in USD after commission. Negative for refund events. | Backend calculation | revenue_est × (1 - commission_rate). Default unit is USD. |  |  |
| raw_subscription_events | net_revenue | FLOAT64 | NULLABLE | Actual net revenue in USD (reconciled) | Backend (monthly batch) | NULL until reconciled. |  |  |
| raw_subscription_events | purchase_date | TIMESTAMP | NULLABLE | When this period was purchased/renewed | Apple S2S V2 |  |  |  |
| raw_subscription_events | expiration_date | TIMESTAMP | NULLABLE | When this period expires | Apple S2S V2 |  |  |  |
| raw_subscription_events | refund_date | TIMESTAMP | NULLABLE | When refund was processed | Apple S2S V2 | For refund events only |  |  |
| raw_subscription_events | refund_reason | STRING | NULLABLE | Reason for refund (mapped from Apple revocationReason) | Apple S2S V2 | 0=other, 1=app_issue. For refund events only. |  |  |
| raw_subscription_events | is_trial | BOOLEAN | NULLABLE | Whether this is a trial period | Backend logic |  |  |  |
| raw_subscription_events | is_introductory | BOOLEAN | NULLABLE | Whether this is an introductory offer period | Backend logic | offerDiscountType = INTRODUCTORY |  |  |
| raw_subscription_events | offer_type | STRING | NULLABLE | Type of offer applied | Apple S2S V2 | FREE_TRIAL, PAY_AS_YOU_GO, PAY_UP_FRONT, null |  |  |
