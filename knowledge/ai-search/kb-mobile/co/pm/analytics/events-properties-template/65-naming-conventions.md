# Amplitude Events and Properties Template v3.0 — Naming Conventions

> **Mẫu · Công ty · v3.0 · final · 2026-08-27 · phần 65/68**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

| Rule | Convention | Example Good | Example Bad | Notes |
|---|---|---|---|---|
| Date properties | _date suffix, ISO 8601 UTC | purchase_date, expiration_date | purchaseDate, date_purchased | 2025-03-15T10:30:00Z |
| Duration properties | _seconds or _ms suffix | duration_seconds, time_on_paywall_ms | duration, time_on_paywall | Always specify unit in name |
| Rate/percentage properties | _rate suffix, 0-1 float | completion_rate, trial_start_rate | completion_percent, TSR | Store as decimal, display as % |
| Revenue properties (default = USD) | No currency suffix | revenue, net_revenue | revenue_usd, net_revenue_usd | Default unit is USD. Always normalize before storing. |
| Estimated values | _est suffix when value is estimated | revenue_est, net_revenue_est | estimated_revenue, est_revenue | Default (no suffix) = actual/reconciled. _est = estimated, will be reconciled later. |
| Count properties | total_ prefix for lifetime counts | total_key_events, total_net_revenue_est | key_event_count, rev | Increment via Amplitude identify API |
| BigQuery table prefix | raw_ for raw, dim_ for dimension, fact_ for fact, stg_ for staging | raw_subscription_events, dim_products, fact_daily_metrics, stg_amplitude_events | subscription_events, products | Standard data warehouse naming |
| Placement values | snake_case, FLEXIBLE enum | onboarding, reopen, settings, limit_reach, feature_gate, push_notification, promotion_offer | ob, lim, re, set | Used across Paywall Viewed, Paywall Skipped, Purchase events. Flexible enum — can be extended. |
| Platform values | Capitalize first letter | iOS, Android | ios, ANDROID, Ios |  |
| Country values | ISO 3166-1 alpha-2 | US, GB, CA, AU, VN | United States, usa |  |
| Currency values | ISO 4217 | USD, EUR, GBP, VND | usd, dollars |  |
| Campaign naming | AppName_Platform_Targeting_Country_Date | DMV_iOS_Broad_US_20250301 | spring campaign 2025 | Consistent across ad platforms |
