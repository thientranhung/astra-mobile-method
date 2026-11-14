# Amplitude Events and Properties Template v3.0 — Net Revenue Calculation

> **Mẫu · Công ty · v3.0 · final · 2026-08-27 · phần 62/68**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

| - | How to calculate revenue_est and net_revenue_est | - |
|---|---|---|
|  | Step 2: Apply commission (estimated) |  |
|  | Standard Apple commission | 30% in year 1 of subscription (renewal_number 1-12 for monthly). 15% from year 2+ (renewal_number 13+ for monthly) IF user subscribed continuously without lapse. |
|  | Apple Small Business Program | 15% from day 1 if your company earns < $1M/year on App Store. Most indie/small developers qualify. |
|  | Google Play standard | 15% on first $1M earnings per developer per year, 30% on earnings above $1M. For subscriptions: 15% from day 1 (changed from 30%/15% rule in 2022). |
|  | Output | net_revenue_est = revenue_est × (1 - commission_rate) |
|  | Backend pseudocode |  |
|  |  | def calculate_revenue(notification): |
|  |  | price_local = notification.price |
|  |  | currency = notification.currency |
|  |  | # Step 1: Convert to USD (estimated) |
|  |  | if currency == "USD": |
|  |  | rate_est = 1.0 |
|  |  | else: |
|  |  | rate_est = exchange_rate_api.get_rate(currency, "USD", at=notification.purchase_date) |
|  |  | revenue_est = price_local * rate_est |
|  |  | # Step 2: Determine commission rate |
|  |  | if SMALL_BUSINESS_PROGRAM: |
|  |  | commission_rate = 0.15 |
|  |  | elif notification.platform == "android": |
|  |  | commission_rate = 0.15 |
|  |  | else: |
|  |  | if notification.event_type == "subscription_renewed": |
|  |  | renewal_number = get_renewal_count(notification.original_transaction_id) |
|  |  | commission_rate = 0.15 if renewal_number > 12 else 0.30 |
|  |  | else: |
|  |  | commission_rate = 0.30 |
|  |  | # Step 3: Calculate net (estimated) |
|  |  | net_revenue_est = revenue_est * (1 - commission_rate) |
|  |  | return { |
|  |  | "price": price_local, |
|  |  | "currency": currency, |
|  |  | "exchange_rate_to_usd_est": rate_est, |
|  |  | "revenue_est": revenue_est, |
|  |  | "commission_rate": commission_rate, |
|  |  | "net_revenue_est": net_revenue_est, |
|  |  | "revenue": None,           # Filled in monthly reconciliation |
|  |  | "net_revenue": None,       # Filled in monthly reconciliation |
|  |  | "exchange_rate_to_usd": None |
|  |  | } |
