# Amplitude Events and Properties Template v3.0 — Event Properties

> **Mẫu · Công ty · v3.0 · final · 2026-08-27 · phần 48/68**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

| Property Name | Ingested Name | Scope | Data Type | Description | Sample Values | Used By Events |
|---|---|---|---|---|---|---|
| exam date | exam_date | app_specific | date | Date of the user's upcoming exam. Specific to myDMV / exam prep apps. ISO 8601 date format. | 2025-06-15, 2025-08-30 | Exam Date Selected |
| days until exam | days_until_exam | app_specific | integer | Number of days between now and the user's exam_date. Calculated client-side at moment of selection. Useful for urgency segmentation: <7 = high urgency, 7-30 = medium, >30 = low. Backend should periodically recompute. | 3, 14, 45, 90 | Exam Date Selected |
| print type | print_type | app_specific | string | Primary type of content the user wants to print. Specific to Smart Printer app. Used to personalize home screen and feature recommendations. | photo, document, label, receipt, other | Print Type Selected |
| IDENTITY EVENT PROPERTIES (NEW — added per User Identity Mapping Spec) |  |  |  |  |  |  |
| obfuscated account id | obfuscated_account_id | template | string | Android only. SHA-256(salt + rawId) where rawId = deviceId when anonymous, userId when signed in. Same value passed to Google's BillingFlowParams.setObfuscatedAccountId() on every purchase (subscription AND non-consumable). Used as the durable Android purchase key. NULL on iOS. | a3f8c91e... (64-char hex) | Purchase Completed, Non-Subscription Purchased, Trial Started, Trial Converted, Trial Cancelled, Subscription Started, Subscription Renewed, Subscription Cancelled, Subscription Expired, Refund Issued, Subscription Product Changed, Billing Issue Occurred/Resolved, Grace Period Expired, Subscription Uncancelled, Subscription Paused, Offer Redeemed, Introductory Offer Started/Converted/Cancelled, Purchase Restored |
| linked purchase token | linked_purchase_token | template | string | Android-only. Google's purchaseToken. | cnjbgemjcamnjbgemjcamnjbgemj... | Subscription Product Changed, Trial Started, Trial Converted, Subscription Started, Subscription Renewed, Offer Rendeemed, Introductory Offer Started, Introductory Offer Converted, Purchase Restored |
| purchase token | linked_purchase_token | template | string | purchase token | cnjbgemjcamnjbgemjcamnjbgemj... | Subscription Product Changed, Trial Started (trial from other groups), Trial Converted, Subscription Started (Android resubscribe), Subscription Renewed, Offer Rendeemed, Introductory Offer Started, Introductory Offer Converted, Purchase Restored |
| restore trigger | restore_trigger | template | string | Whether the restore was initiated manually by the user (settings) or automatically (iOS app launch for anonymous users). | auto, manual | Purchase Restored |
