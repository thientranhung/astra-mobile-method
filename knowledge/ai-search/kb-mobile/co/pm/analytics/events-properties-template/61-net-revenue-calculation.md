# Amplitude Events and Properties Template v3.0 — Net Revenue Calculation

> **Mẫu · Công ty · v3.0 · final · 2026-08-27 · phần 61/68**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

## Net Revenue Calculation

| - | How to calculate revenue_est and net_revenue_est | - |
|---|---|---|
|  | Where revenue lives: Amplitude vs BigQuery |  |
|  |  | Amplitude only uses $revenue (gross USD, magic property) for Revenue LTV / Revenue Analysis charts. $revenue is implicitly estimated — Amplitude does NOT have reconciled actual values. If you need accurate reconciled revenue, query BigQuery raw_subscription_events table which keeps the full audit trail (revenue_est, revenue, net_revenue_est, net_revenue, exchange_rate_to_usd_est, exchange_rate_to_usd, commission_rate). Why this split: $revenue is a fixed magic property name in Amplitude — cannot be renamed to $revenue_est. So instead of having both $revenue and revenue_est in Amplitude (redundant), we keep Amplitude lean and use BigQuery as source of truth for reconciliation. |
|  | Naming convention (BigQuery) |  |
|  |  | _est suffix = estimated value (calculated using real-time exchange rate API). Default field name (no suffix) = actual value (reconciled monthly from Apple Financial Reports). Both gross and net have est and actual versions in BigQuery. |
|  | revenue_est | Estimated gross revenue (USD) using real-time exchange rate |
|  | revenue | Actual gross revenue (USD) reconciled from Apple Financial Reports |
|  | net_revenue_est | Estimated net revenue after commission |
|  | net_revenue | Actual net revenue after commission (reconciled) |
|  | The problem |  |
|  |  | Apple/Google server notifications return only "price" (in micro-units) and "currency" (ISO code). They do NOT return USD-converted value, and they do NOT return the net amount after commission. Backend must calculate both — and both are estimated until reconciled. |
|  | Step 1: Convert price to USD (estimated) |  |
|  | Input from Apple | price (e.g., 199000), currency (e.g., VND) |
|  | What you need | Exchange rate from local currency to USD at the time of the transaction |
|  | Output | revenue_est (USD) = price × exchange_rate_to_usd_est |
|  | Three approaches to get exchange rate |  |
|  | A. Real-time API | Call exchange rate API (openexchangerates.org, exchangerate-api.com, fixer.io) at the moment notification arrives. Pros: real-time, accurate at event time. Cons: third-party dependency, API cost, may fail. |
|  | B. Apple Financial Reports | Apple publishes monthly Financial Reports in App Store Connect with the actual exchange rate Apple uses to pay you. Pros: matches what Apple actually pays (most accurate). Cons: only monthly, not real-time. |
|  | C. Hybrid (recommended) | Use real-time API immediately → store as revenue_est and net_revenue_est. Each month when Apple Financial Report is available, run reconciliation job → store as revenue and net_revenue. Dashboards use COALESCE(revenue, revenue_est) to show actual when available, estimated otherwise. |
