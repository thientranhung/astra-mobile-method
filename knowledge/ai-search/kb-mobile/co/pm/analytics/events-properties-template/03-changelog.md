# Amplitude Events and Properties Template v3.0 — CHANGELOG

> **Mẫu · Công ty · v3.0 · final · 2026-08-27 · phần 3/68**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

| [v2.0→ v3.0] Amplitude Events and Properties — Identity Mapping + Multi-Subscription | - | - | - | - | - | - | - | - | - |
|---|---|---|---|---|---|---|---|---|---|
| 15.0 | NEW | Event Properties | restore trigger | New event property — auto vs manual restore source for Purchase Restored. | Spec §5.3.4 |  |  |  |  |
| 16.0 | NEW | Event Properties | resolved identity type | New event property — DA waterfall result key (which identifier successfully resolved the user). | Spec §11.1 / DA Mapping Expectation |  |  |  |  |
| 17.0 | NEW | Event Properties | subscription status at event 2 | New snapshot event property — parallel to subscription_status_at_event for slot-2. Added to Application Opened (Round-8). | Spec §6.8 |  |  |  |  |
| 18.0 | NEW | Event Properties | access level at event 2 | New snapshot event property — parallel to access_level_at_event for slot-2. Added to Application Opened (Round-8). | Spec §6.8 |  |  |  |  |
| 19.0 | EDIT | Event Properties | transaction id | Description normalized — iOS = Apple transactionIdentifier; Android = OrderId pointing to the specific transaction itself. | Spec §3, §6.2.1; Impl Notes §Purchase Event Field Contract |  |  |  |  |
| 20.0 | NEW | Event Properties | subscription group id | New event property — identifies which subscription group THIS event is about. Single-valued per event (no `_2` variant) since each event is per-transaction. Round-8: renamed from `current subscription group id` to drop misleading "current" prefix. | Spec §6.8; Round-8 decision |  |  |  |  |
| 21.0 | NEW | User Properties | original transaction id | New user property — iOS only. Apple originalTransactionId; durable purchase key surviving renewals, reinstalls, Apple ID cross-device. Set via identify() on every iOS subscription/non-consumable purchase. | Spec §6.1, §6.2.1 |  |  |  |  |
| 22.0 | NEW | User Properties | obfuscated account id | New user property — Android only. SHA-256(salt + rawId) hash where rawId=deviceId when anonymous / userId when signed in. Mirrors event property for user-level identity. | Spec §6.2.1; Impl Notes §6 |  |  |  |  |
| 23.0 | NEW | User Properties | is logged out | New user property — boolean flag. True after Sign Out Completed; false after next login. Identity preserved on logout. | Spec §10.1; Impl Notes §9 |  |  |  |  |
