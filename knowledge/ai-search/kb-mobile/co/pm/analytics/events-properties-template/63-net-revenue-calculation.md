# Amplitude Events and Properties Template v3.0 — Net Revenue Calculation

> **Mẫu · Công ty · v3.0 · final · 2026-08-27 · phần 63/68**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

| - | How to calculate revenue_est and net_revenue_est | - |
|---|---|---|
|  | Why store all the intermediate values? |  |
|  |  | The raw_subscription_events table stores all 8 revenue-related fields (price, currency, exchange_rate_to_usd_est, exchange_rate_to_usd, revenue_est, revenue, net_revenue_est, net_revenue, commission_rate). Reasons: |
|  | 1. Audit trail | If you find a bug in calculation logic, you can recompute from price + rate without losing the original Apple data. |
|  | 2. Reconciliation | Monthly Apple Financial Report gives the actual exchange rate. Update revenue and net_revenue without touching price or _est columns. |
|  | 3. Multi-currency reporting | Some stakeholders want revenue in local currency (e.g., revenue from VN market in VND). Keep price + currency. |
|  | 4. Debugging refunds | When refund happens months later, you need the original commission_rate to calculate the refund net amount correctly. |
|  | Reconciliation flow (monthly) |  |
|  |  | 1. Download Apple Financial Report from App Store Connect (available ~5 days after month end) |
|  |  | 2. Parse the report: each row has product_id, country, units, customer_price, developer_proceeds |
|  |  | 3. Calculate actual_rate = developer_proceeds_usd / (customer_price_local × (1 - commission_rate)) |
|  |  | 4. UPDATE raw_subscription_events SET |
|  |  | exchange_rate_to_usd = actual_rate, |
|  |  | revenue = price × actual_rate, |
|  |  | net_revenue = price × actual_rate × (1 - commission_rate) |
|  |  | WHERE event_timestamp BETWEEN month_start AND month_end |
|  |  | 5. Refresh fact tables to use actual values for the reconciled month |
|  | Dashboard guidance |  |
|  |  | When showing revenue in dashboards, use COALESCE(net_revenue, net_revenue_est). This way: |
|  |  | • For dates older than 1 month: shows reconciled actual values (accurate) |
|  |  | • For recent dates: shows estimated values (good enough for daily decisions) |
|  |  | • Add a small badge "estimated" next to recent revenue numbers so stakeholders know. |
