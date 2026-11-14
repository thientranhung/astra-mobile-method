# Amplitude Events and Properties Template v3.0 — Naming Conventions

> **Mẫu · Công ty · v3.0 · final · 2026-08-27 · phần 64/68**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

## Naming Conventions

| Rule | Convention | Example Good | Example Bad | Notes |
|---|---|---|---|---|
| Event names (Display) | Title Case, Noun + Verb | Paywall Viewed, Subscription Renewed | paywall_view, sub_renew | Human-friendly in Amplitude UI |
| Event names (Ingested) | snake_case, lowercase | paywall_viewed, subscription_renewed | PaywallViewed, paywall-viewed | Consistent across platforms |
| Subscription event prefix | No prefix needed | Trial Started, Subscription Renewed | server_trial_started | Self-explanatory from context. Keep names concise. |
| Event properties (display) | lowercase, no underscore | product id, from background | product_id, productId, FromBackground | Display name shown in Amplitude UI. Ingested name (used in code/queries) is snake_case: product_id, from_background. |
| User properties (display) | lowercase, no underscore | access level, subscription status | access_level, accessLevel, sub_status | Display name shown in Amplitude UI. Ingested name is snake_case: access_level, subscription_status. |
| Product ID — Subscription | {product_key}_{tier}_{price}_{duration}_{trial_duration}_{intro_price} | dmv_1999_1w_0d \| print_photo_999_1w_3d \| print_doc_999_1w_3d | com.astralerstudio.dmv.week3 | For subscription products. tier=optional plan tier. $price in cents (no decimal). duration: 1w/1m/3m/6m/1y. trial_duration: 0d if no trial. intro_price: 0 if none. |
| Product ID — Consumable | {product_key}_cons_{price}_{description} | dmv_cons_399_coins100 | dmv_399_coins | For consumable IAPs (e.g., coins, credits). |
| Product ID — Non-consumable | {product_key}_noncons_{price}_{description} | dmv_noncons_999_noads | remove_ads_dmv | For non-consumable IAPs (e.g., remove ads, unlock feature). |
| Product ID — One-time purchase | {product_key}_otp_{price}_{description} | dmv_otp_5999_lifetime \| dmv_otp_2999_upgrade | lifetime_dmv | For non-renewing one-time purchases (e.g., lifetime access, upgrades). |
| Product type enum | snake_case, fixed enum | weekly, monthly, bi_monthly, quarterly, semi_annual, yearly, lifetime, non_consumable, consumable, non_renewing_subscription | sub_weekly, OneTime | Use exactly these values across all events. |
| Placement enum | snake_case, FLEXIBLE enum | onboarding, reopen, settings, limit_reach, feature_gate, push_notification, promotion_offer | ob, lim, re | Used across paywall and signup events. This enum is flexible — new values can be added as new placements are introduced. |
| Boolean properties | is_ or has_ prefix, or question form | is_trial, has_trial, from_background | trial, trialStatus | Values: true/false only |
