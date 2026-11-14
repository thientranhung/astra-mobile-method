# Amplitude Events and Properties Template v3.0 — Event Properties

> **Mẫu · Công ty · v3.0 · final · 2026-08-27 · phần 49/68**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

| Property Name | Ingested Name | Scope | Data Type | Description | Sample Values | Used By Events |
|---|---|---|---|---|---|---|
| resolved identity type | resolved_identity_type | template | string | Which identity key was used by backend to resolve this purchase. Mirrors the DA waterfall. | user_id, original_transaction_id, obfuscated_account_id, linked_purchase_token, out_of_app_context, current_obfuscated_account_id, device_id, unresolved | Purchase Restored, Subscription Product Changed |
| delete reason |  | template | string | Account deletion reason | user requested, account banned, .... | Account Deleted |
| subscriber type |  | template | string | New subscriber or return subscriber | initial_buy, resubscribe | Subscription Started |
