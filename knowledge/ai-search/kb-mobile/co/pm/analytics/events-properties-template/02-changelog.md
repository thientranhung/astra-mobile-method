# Amplitude Events and Properties Template v3.0 — CHANGELOG

> **Mẫu · Công ty · v3.0 · final · 2026-08-27 · phần 2/68**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

| [v2.0→ v3.0] Amplitude Events and Properties — Identity Mapping + Multi-Subscription | - | - | - | - | - | - | - | - | - |
|---|---|---|---|---|---|---|---|---|---|
| 8.0 | REWRITE | Amplitude Events | User Properties to Set — 20+ backend subscription events | Canonical 12-item ordered list (Round-8): slot-1 + slot-2 parallel — access level, subscription status, current subscription period, original transaction id (iOS), obfuscated account id (Android), current subscription product id, plus slot-2 mirrors. `=value` notation for state transitions only. `account_type` and `first_purchase_date` dropped from default set. `current_subscription_group_id` (and _2) REMOVED in Round-8 — derivable from subscription_status presence. | Spec §6.1, §6.2.1, §6.8, §11.1; Round-8 decision |  |  |  |  |
| 9.0 | EDIT | Amplitude Events | Purchase Initiated, Purchase Completed, Purchase Failed | User Properties to Set cleaned of subscription state props — client-side events should not write backend-owned subscription state. Backend webhook events are authoritative. | User clarification 2026-05-19 |  |  |  |  |
| 10.0 | EDIT | Amplitude Events | Purchase Completed | Added 'first purchase date (set once)' to User Properties to Set. Only event that sets first_purchase_date with setOnce semantics — never overwrites on subsequent purchases. | User clarification 2026-05-19 |  |  |  |  |
| 11.0 | EDIT | Amplitude Events | Non-Subscription Purchased | Event Properties + User Properties to Set updated for identity IDs (original transaction id iOS / obfuscated account id Android). Only IDs in UPS — no subscription state changes since it's a lifetime purchase. | Spec §6.1, §6.2.1; Apple StoreKit non-consumable originalTransactionId == transactionIdentifier |  |  |  |  |
| 12.0 | EDIT | Amplitude Events | Subscription Expired, Grace Period Expired, Refund Issued | User Properties to Set sets `access level=free` (in addition to subscription_status transition). Terminal loss of entitlement. Cancellation events keep access level unchanged (user retains entitlement until expiry). | User direction 2026-05-19 |  |  |  |  |
| 13.0 | NEW | Event Properties | obfuscated account id | New event property — Android purchase key, SHA-256(salt + rawId), set on every Android purchase (subscription + non-consumable). | Spec §6.2.1; Impl Notes §6 |  |  |  |  |
| 14.0 | NEW | Event Properties | linked purchase token | New event property — Android upgrade/downgrade chain within the same subscription group. | Spec §6.7; Impl Notes §7 |  |  |  |  |
