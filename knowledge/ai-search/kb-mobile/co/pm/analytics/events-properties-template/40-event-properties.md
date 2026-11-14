# Amplitude Events and Properties Template v3.0 — Event Properties

> **Mẫu · Công ty · v3.0 · final · 2026-08-27 · phần 40/68**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

| Property Name | Ingested Name | Scope | Data Type | Description | Sample Values | Used By Events |
|---|---|---|---|---|---|---|
| session replay id | session_replay_id | template | string | The unique identifier for the Session Replay recording that contains this event. Only populated if Session Replay is enabled and the session was sampled for recording. | "c2e7e321-9a83-4c46-b889-244a92741b96/1703121610776" | all events |
| CUSTOM EVENT PROPERTIES |  |  |  |  |  |  |
| from background | from_background | template | boolean | Whether the event was triggered after the user re-opened the app from background state | true, false | Application Opened, Onboarding Started, Onboarding Step Viewed, Onboarding Finished, Paywall Viewed, Paywall Skipped |
| is reopen | is_reopen | template | boolean | Computed flag indicating the Application Opened event represents a 'real reopen' (user returning after state was lost or after a session gap) vs a 'resume' (user briefly switched away with process still alive). Formula: is_reopen = (event_historical_count ≥ 2) AND (from_background = false OR new session_id). Drives UX triggers like reopen paywall, interstitial ads, and onboarding resume. See Application Opened Implementation Notes for the full 5-case decision table. | true, false | Application Opened |
| onboarding id | onboarding_id | template | string | Unique identifier for the onboarding flow variant being shown | dmv_animated_v2, printer_simple_v1 | Onboarding Started, Onboarding Step Viewed, Onboarding Finished |
| step number | step_number | template | integer | The sequential number of the onboarding step (1-indexed) | 1, 2, 3, 4, 5 | Onboarding Step Viewed |
| step name | step_name | template | string | Human-readable name of the onboarding step | welcome, benefits, permission, paywall | Onboarding Step Viewed |
| paywall id | paywall_id | template | string | Unique identifier for the paywall variant being shown | dmv_long_v3, printer_toggle_v2 | Paywall Viewed, Paywall Skipped, Purchase Initiated, Purchase Completed, Purchase Failed |
| placement | placement | template | string | Where the screen is placed in the user journey. Critical for segmenting monetization metrics. | onboarding, limit, reopen, settings, feature_gate, deep_link | Paywall Viewed, Paywall Skipped, Purchase Initiated, Purchase Completed, Signup Viewed, Sign In Viewed |
| time on paywall ms | time_on_paywall_ms | template | integer | Time in milliseconds spent viewing the paywall before skip/purchase | 3200, 15800, 45000 | Paywall Skipped |
