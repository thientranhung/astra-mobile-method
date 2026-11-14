# Amplitude Events and Properties Template v3.0 — CHANGELOG

> **Mẫu · Công ty · v3.0 · final · 2026-08-27 · phần 5/68**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

| [v2.0→ v3.0] Amplitude Events and Properties — Identity Mapping + Multi-Subscription | - | - | - | - | - | - | - | - | - |
|---|---|---|---|---|---|---|---|---|---|
| 30.0 | EDIT | System Properties | device id | Description updated — Android = GAID → App Set ID → UUID waterfall; SDK init config rule added (init-config, not setDeviceId). | Spec §4.1, §14.6, §14.7 |  |  |  |  |
| 31.0 | NEW | BigQuery Schema | raw_subscription_events columns | 5 new columns: original_transaction_id, obfuscated_account_id, purchase_token, linked_purchase_token, resolved_identity_type. | Spec §13.1 |  |  |  |  |
| 32.0 | NEW | CHANGELOG | New tab (replaces nothing in [Working-Template]) | CHANGELOG tab introduced in v2.1; rebuilt in v2.8 against original [Working-Template] baseline (not v2.0). Tracks all schema/event/property changes through Round-8. | Internal — Round-8 |  |  |  |  |
| 33.0 | EDIT | event properties | $product id -> $productId quantity -> $quantity price -> $price | Subscription events |  |  |  |  |  |
| 34 | NEW | event properties | app account token |  |  |  |  |  |  |
| 35 | NEW | user properties | app account token |  |  |  |  |  |  |
| 36 | EDIT | Subscription Product Changed | update downgrade/upgrade revenue logic |  |  |  |  |  |  |
| 37.0 | EDIT | Subscription Subkit Event | with FAMILY_SHARED notification, do not fire any events, but still set user properties as of the original buỷe |  |  |  |  |  |  |
| 38.0 | NEW | user properties | subscription ownership type | user property to distingush between trial/intro/premium/lifetime access from the original buyers and joined family shared |  |  |  |  |  |
| 39.0 | NEW | event property | subscriber type | event property for Subscription Started event to distingush between new subscriber and returned-subscriber |  |  |  |  |  |
| 40.0 | UPDATE | event property | $price | update $price for monthly commitment subsctiption - event Purchase Completed |  |  |  |  |  |
| Source specs: Confluence pages 1382907905 (User Identity Mapping Strategy) and 1384579175 (Implementation Notes for BE and Mobile). Diff baseline: original [Working-Template] (file ID 1w81xKiH8KNDdfWxmpRQ4iaWSNkChYFsMZj1TSgMWpms). Generated 2026-05-19. |  |  |  |  |  |  |  |  |  |
