# Amplitude Events and Properties Template v3.0 — BigQuery Schema

> **Mẫu · Công ty · v3.0 · final · 2026-08-27 · phần 60/68**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

| Table Name | Column Name | Data Type | Mode | Description | Source | Notes | - | - |
|---|---|---|---|---|---|---|---|---|
| stg_amplitude_events | event_type | STRING | REQUIRED | Amplitude event name | Amplitude Export | paywall_viewed, purchase_completed, trial_started, etc. |  |  |
| stg_amplitude_events | event_time | TIMESTAMP | REQUIRED | Event timestamp | Amplitude Export | Partition column |  |  |
| stg_amplitude_events | event_properties | JSON | NULLABLE | All event properties as JSON | Amplitude Export | Parse with JSON_EXTRACT_SCALAR() |  |  |
| stg_amplitude_events | user_properties | JSON | NULLABLE | User properties at time of event | Amplitude Export |  |  |  |
| stg_amplitude_events | session_id | INT64 | NULLABLE | Session identifier | Amplitude Export |  |  |  |
| stg_amplitude_events | platform | STRING | NULLABLE | iOS, Android | Amplitude Export |  |  |  |
| stg_amplitude_events | os_name | STRING | NULLABLE | Operating system | Amplitude Export |  |  |  |
| stg_amplitude_events | device_type | STRING | NULLABLE | Device model | Amplitude Export |  |  |  |
| stg_amplitude_events | country | STRING | NULLABLE | Country | Amplitude Export |  |  |  |
| stg_amplitude_events | city | STRING | NULLABLE | City | Amplitude Export |  |  |  |
| stg_amplitude_events | app_version | STRING | NULLABLE | App version | Amplitude Export |  |  |  |
