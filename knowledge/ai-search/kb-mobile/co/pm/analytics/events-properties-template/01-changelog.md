# Amplitude Events and Properties Template v3.0 — CHANGELOG

> **Mẫu · Công ty · v3.0 · final · 2026-08-27 · phần 1/68**
> Tóm tắt: Data taxonomy template chuẩn cho Amplitude, 10 sheet: CHANGELOG, Amplitude Events, System Properties, Event Properties, User Properties, BigQuery Schema, Net Revenue Calculation, Naming Conventions, Billing Data Flow, Screen Name. PM và dev dùng khi instrument app mới hoặc thêm event; display name dạng Title Case Noun + Verb, ingested name snake_case; BigQuery là source of truth cho doanh thu đã đối soát.
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

## CHANGELOG

| [v2.0→ v3.0] Amplitude Events and Properties — Identity Mapping + Multi-Subscription | - | - | - | - | - | - | - | - | - |
|---|---|---|---|---|---|---|---|---|---|
| # | Type | Tab | Target | Change | Rationale / Source |  | Key note for iOS <-> Android name synchronization |  |  |
| 1.0 | NEW | Amplitude Events | Purchase Restored | New event — fires on manual or auto purchase restore (iOS receipt restore / Android queryPurchasesAsync). Covers subscriptions and non-consumable lifetime purchases. | Spec §5.3.4, §6.4 |  | Field name used | iOS | Android |
| 2.0 | NEW | Amplitude Events | Sign Out Completed | New event — preserves identity (user_id, device_id, CleverTap Identity, AppsFlyer CUID); only flips is_logged_out=true. No identity reset. | Spec §10.1; Impl Notes §9 |  | transaction id | transaction id | orderId |
| 3.0 | EDIT | Amplitude Events | Application Opened | Implementation Notes appended with identity mapping init rules (Android AD_ID permission, GAID→App Set ID→UUID waterfall, SDK init config — not setDeviceId). Event Properties appended `subscription status at event 2` and `access level at event 2` (Round-8). | Spec §4.1, §6.8, §14.6, §14.7 |  | subscription group id | subscription group id | productId |
| 4.0 | EDIT | Amplitude Events | Signup Completed | Implementation Notes appended with 4-SDK identity stitch sequence (Amplitude setUserId → CleverTap onUserLogin → AppsFlyer setCustomerUserId → backend). | Spec §8.1, §12 |  | product id | product id | planId Now use productId directly but it needs re-organizing later |
| 5.0 | EDIT | Amplitude Events | Sign In Completed | Implementation Notes appended with 4-SDK stitch sequence + multi-user-device note (regenerate deviceId on different-user login). | Spec §10.3, §14.6 |  |  |  |  |
| 6.0 | EDIT | Amplitude Events | Subscription Product Changed | Event Properties appended: linked purchase token, transaction id, obfuscated account id, subscription group id (Round-8 rename). | Spec §6.7; Impl Notes §7 |  |  |  |  |
| 7.0 | EDIT | Amplitude Events | All backend subscription/purchase events (20 events + Purchase Restored) | Event Properties: appended `obfuscated account id` and `subscription group id` (Round-8 rename from `current subscription group id`). Restore-specific: `restore trigger`, `resolved identity type` added to Purchase Restored. | Spec §6.2.1, §6.8; Round-8 rename |  |  |  |  |
