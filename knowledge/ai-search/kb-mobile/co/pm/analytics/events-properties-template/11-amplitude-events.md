# Amplitude Events and Properties Template v3.0 — Amplitude Events

> **Mẫu · Công ty · v3.0 · final · 2026-08-27 · phần 11/68**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

| Category | Event Name (Display) | Scope | Ingested Name | Source | Trigger Description | Event Properties | User Properties to Set | Implementation Notes |
|---|---|---|---|---|---|---|---|---|
| Paywall | Purchase Failed | template | purchase_failed | Client (front-end) | StoreKit/Play returns error (user cancelled, payment failed, etc.) | 1. paywall id 2. placement 3. $productId 4. error code 5. error description 6. obfuscated account id (Android) 7. app account token (iOS) |  | Fires CLIENT-SIDE from app (not server notification) — when StoreKit/Play returns an error.  • error_code examples: user_cancelled, payment_failed, network_error, product_not_available, store_unavailable. • No server-side equivalent — Apple/Google do not send notifications for failed purchases. |
| SUBSCRIPTION LIFECYCLE (Backend → Amplitude HTTP API) |  |  |  |  |  |  |  |  |
