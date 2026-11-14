# Amplitude Events and Properties Template v3.0 — User Properties

> **Mẫu · Công ty · v3.0 · final · 2026-08-27 · phần 52/68**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

| Property Name | Ingested Name | Source | Scope | Data Type | Description | Sample Values | Set By Events | - |
|---|---|---|---|---|---|---|---|---|
| channel | channel | Custom (set by app or AppsFlyer) | template | string | Acquisition channel (if known). May be null for ATT opt-out users. | organic, facebook, google, apple_search, tiktok | Application Installed (if ATT consented) or set via AppsFlyer integration |  |
| campaign | campaign | Custom (set by app or AppsFlyer) | template | string | Acquisition campaign name | DMV_iOS_US_Broad_20250301 | Same as channel |  |
| total key events | total_key_events | Custom (increment) | template | integer | Lifetime count of key events performed by this user | 0, 5, 15, 100 | Key Event Performed (increment by 1) |  |
| total net revenue est | total_net_revenue_est | Custom (set by backend) | template | float | Lifetime estimated net revenue from this user (USD) | 0, 5.59, 27.97, 119.88 | Trial Converted, Subscription Started, Subscription Renewed (cumulative) |  |
| first purchase date | first_purchase_date | Custom (set once) | template | datetime | Date of user's first purchase ever (subscription start, trial start, intro start, or non-consumable). Set ONCE on Purchase Completed via Amplitude setOnce() — never overwritten on subsequent purchases. NULL until first purchase. Used for cohort segmentation by acquisition recency and revenue waterfall analysis. | 2025-03-15T10:30:00Z | Purchase Completed (setOnce — never overwrite) |  |
| current subscription product id | current_subscription_product_id | Custom (set by backend) | template | string | Product ID of current active subscription | dmv_799_1w_3d, printer_999_1m_0d | Subscription Started, Subscription Renewed, Subscription Product Changed |  |
| LIFECYCLE STATE PROPERTIES (set via identify() alongside their trigger events) |  |  |  |  |  |  |  |  |
| onboarding status | onboarding_status | Custom (set by app) | template | string | Current state of user in the onboarding flow. Updated via identify() in the same code path as the corresponding event. Used to build re-engagement and conversion segments. | not_started, in_progress, completed | Onboarding Started (→ in_progress), Onboarding Finished (→ completed). Default: not_started on Application Installed. |  |
| onboarding paywall status | onboarding_paywall_status | Custom (set by app) | template | string | Current state of user with respect to the onboarding-placement paywall. Tracks whether the user has seen, skipped, or converted on the onboarding paywall. Last-write-wins. | not_seen, viewed, skipped, converted | Paywall Viewed [placement=onboarding] (→ viewed), Paywall Skipped [placement=onboarding] (→ skipped), Purchase Completed [placement=onboarding] (→ converted). Default: not_seen. |  |
