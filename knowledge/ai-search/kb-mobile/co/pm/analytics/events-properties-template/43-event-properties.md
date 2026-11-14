# Amplitude Events and Properties Template v3.0 — Event Properties

> **Mẫu · Công ty · v3.0 · final · 2026-08-27 · phần 43/68**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

| Property Name | Ingested Name | Scope | Data Type | Description | Sample Values | Used By Events |
|---|---|---|---|---|---|---|
| transaction id | transaction_id | template | string | iOS: Apple's transactionIdentifier for this specific transaction. Android: Google's orderId (re-named as transaction_id for cross-platform DA consistency). Always present on purchase events. | GPA.1234-5678-9012, 1000000123456789 | Purchase Completed, Trial Started, Trial Converted, Trial Cancelled, Subscription Started, Subscription Renewed, Subscription Cancelled, Subscription Expired, Refund Issued |
| original transaction id | original_transaction_id | template | string | iOS only. The transaction ID of the first purchase of a subscription group. Links all renewals, cancellations, réubscribes, and refunds to the original subscription. NULL for Android | 1000000123456789 | Purchase Completed, Trial Started, Trial Converted, Trial Cancelled, Subscription Started, Subscription Renewed, Subscription Cancelled, Subscription Expired, Refund Issued, Non-Subscription Purchased |
| purchase date | purchase_date | template | datetime | UTC timestamp when the purchase/renewal was processed | 2025-03-15T10:30:00Z | Trial Started, Trial Converted, Subscription Started, Subscription Renewed, Non-Subscription Purchased |
| expiration date | expiration_date | template | datetime | UTC timestamp when the current subscription period expires | 2025-03-22T10:30:00Z | Trial Started, Trial Converted, Subscription Started, Subscription Renewed, Subscription Cancelled |
| grace period expiration | grace_period_expiration | template | datetime | UTC timestamp when the grace period ends. Apple: from signedRenewalInfo.gracePeriodExpiresDate. Google: compute from RTDN + purchases.subscriptionsv2.get. | 2025-03-25T10:30:00Z | Billing Issue Occurred |
| pause expiration | pause_expiration | template | datetime | UTC timestamp when the subscription pause will auto-resume. Google Play only (iOS does not support pause). From purchases.subscriptionsv2.get → pausedStateContext.autoResumeTime. | 2025-04-15T10:30:00Z | Subscription Paused |
| $quantity | quantity | template | integer | Indicates the quantity of items the user is purchasing. | 1, 2, 3, 4 | Non-Subscription Purchased |
| trial duration | trial_duration | template | string | Duration of the trial period | 3_days, 7_days, 14_days | Trial Started |
| cancel reason | cancel_reason | template | string | Reason for subscription cancellation | voluntary, billing_error, developer_initiated, price_increase, customer_support, unknown | Trial Cancelled, Subscription Cancelled |
| expiration reason | expiration_reason | template | string | Reason the subscription expired | voluntary_churn, billing_failure, price_increase, product_unavailable | Subscription Expired |
| refund reason | refund_reason | template | string | Reason for the refund (mapped from Apple revocationReason: 0=other, 1=app_issue) | app_issue, other | Refund Issued |
