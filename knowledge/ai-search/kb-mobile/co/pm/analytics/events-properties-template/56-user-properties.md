# Amplitude Events and Properties Template v3.0 — User Properties

> **Mẫu · Công ty · v3.0 · final · 2026-08-27 · phần 56/68**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

| Property Name | Ingested Name | Source | Scope | Data Type | Description | Sample Values | Set By Events | - |
|---|---|---|---|---|---|---|---|---|
| current subscription product id 2 | current_subscription_product_id_2 | Custom (set by backend) | identity | string | Product ID của slot-2 (secondary) subscription. Parallel với current_subscription_product_id. | dmv_addon_799_1m_0d, premium_special_1999_1y_7d | Subscription Started, Subscription Renewed, Subscription Product Changed (cho secondary group) |  |
| account type 2 | account_type_2 | Custom (set by app) | identity | string | Account tier cho slot-2 subscription. Parallel với account_type. Combined auth + sub status for the secondary group. | free, trial, intro, premium | Signup Completed, subscription events (cho secondary group) |  |
| first purchase date 2 | first_purchase_date_2 | Custom (set once) | identity | datetime | Date of user's first purchase trong slot-2 (secondary) subscription group. Set once when secondary group first purchased, never overwrite. Parallel với first_purchase_date. | 2026-03-15T10:30:00Z | Purchase Completed (first time for secondary group, set once) |  |
| original transaction id 2 | original_transaction_id_2 | Custom (set by client + backend) | identity | string | iOS only. Apple's originalTransactionId cho slot-2 (secondary) subscription group. Parallel với original_transaction_id. SeeFormat spec §6.1 and §6.8. | 1000000987654321 | Purchase Completed (iOS), Trial Started (iOS), Trial Converted (iOS), Subscription Started (iOS), Subscription Renewed (iOS), Subscription Cancelled (iOS), Subscription Expired (iOS), Refund Issued (iOS) — cho secondary group |  |
| subscription ownership type {2} |  | Custom (set by backend) | template | string | Trial/Intro/Premium/Lifetime access by original buyer or via family shared. Default value: purchased | purchased, family_shared | Subscription Events |  |
