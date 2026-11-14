# Amplitude Events and Properties Template v3.0 — Amplitude Events

> **Mẫu · Công ty · v3.0 · final · 2026-08-27 · phần 9/68**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

| Category | Event Name (Display) | Scope | Ingested Name | Source | Trigger Description | Event Properties | User Properties to Set | Implementation Notes |
|---|---|---|---|---|---|---|---|---|
| Paywall | Paywall Viewed | template | paywall_viewed | Client (front-end) | User views a paywall screen | 1. paywall id 2. placement 3. from background | 1. onboarding paywall status=viewed (if placement=onboarding) 2. reopen paywall status=viewed (if placement=reopen) | placement: onboarding, limit, reopen, settings, feature_gate |
| Paywall | Paywall Skipped | template | paywall_skipped | Client (front-end) | User closes or skips the paywall without purchasing | 1. paywall id 2. placement 3. from background 4. time on paywall ms | 1. onboarding paywall status=skipped (if placement=onboarding) 2. reopen paywall status=skipped (if placement=reopen) | time_on_paywall_ms = time spent viewing paywall before skip |
| Paywall | Purchase Initiated | template | purchase_initiated | Client (front-end) | User confirms purchase in StoreKit/Google Play dialog | 1. paywall id 2. placement 3. product id 4. product type 5. subscription period 6. $price 7. currency 8. storefront id 9. purchase type 10. obfuscated account id (Android) 11. app account token (iOS) |  | Fires CLIENT-SIDE from app (not server notification) — when StoreKit/Play payment sheet is confirmed by user, before Apple/Google processes the transaction.  • price/currency: raw values from StoreKit/BillingClient (no $ prefix) so Amplitude Revenue charts don't double-count with server-side events. • revenue_est/net_revenue_est: DO NOT send from client. These live only on server events. • Use this event as a funnel step, NOT as revenue source of truth. |
