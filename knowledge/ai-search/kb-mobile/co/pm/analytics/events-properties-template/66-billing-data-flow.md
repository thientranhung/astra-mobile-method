# Amplitude Events and Properties Template v3.0 — Billing Data Flow

> **Mẫu · Công ty · v3.0 · final · 2026-08-27 · phần 66/68**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

## Billing Data Flow

| - | BILLING DATA PIPELINE | - | - | - | - | - |
|---|---|---|---|---|---|---|
|  | App Store & Play Console  →  Backend  →  Amplitude S2S |  |  |  |  |  |
|  | Pipeline Summary |  |  |  |  |  |
|  | Step | Name | Action | Key Output | Key Consideration |  |
|  | 1 | Ingest | Pull billing events from Apple & Google | Unified billing event format | Webhooks + scheduled reconciliation | Consider webhooks or scheduled jobs (hourly) to get data from stores as we do not need real-time |
|  | 2 | Validate & Dedup | Verify signatures, check fields, deduplicate | Clean, verified events | Composite key: transaction_id + event_type |  |
|  | 3 | Mask PII | Strip/hash personal data | PII-free events | Never send PII to Amplitude | PII events can be: device_id, ip_address, billing_address, bank_account, etc |
|  | 4 | Convert to USD | Apply exchange rate from trusted API | USD-denominated amounts | Daily cached rates; never guess on missing rates | Net Revenue Calculation sheet |
|  | 5 | Compute Revenue | Calculate gross/net, tag renewals | Business-ready revenue fields | Consistent logic with BigQuery | Net Revenue Calculation sheet |
|  | 6 | Send to Amplitude | Push via HTTP API v2 (S2S) | Events in Amplitude | Batch up to 2000, retry with backoff |  |
|  | Note: Pulling exchange rate 1 or 2 times a day from public trusted resource is recommended. |  |  |  |  |  |
|  | Why? |  |  |  |  |  |
|  | Single Source of Truth | Billing events currently go raw into storage. We need validated, USD-normalised data in Amplitude for Product & Growth. |  |  |  |  |
|  | Backend Owns Validation | PII masking, dedup, and revenue logic happen once in the Backend — not scattered across consumers. |  |  |  |  |
|  | Server-to-Server Delivery | We use Amplitude's HTTP API (S2S), not the client SDK. Full control and reliability. |  |  |  |  |
