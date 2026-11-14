# Amplitude Events and Properties Template v3.0 — User Properties

> **Mẫu · Công ty · v3.0 · final · 2026-08-27 · phần 53/68**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

| Property Name | Ingested Name | Source | Scope | Data Type | Description | Sample Values | Set By Events | - |
|---|---|---|---|---|---|---|---|---|
| reopen paywall status | reopen_paywall_status | Custom (set by app) | template | string | Current state of user with respect to the reopen-placement paywall. Same semantics as onboarding_paywall_status but for the reopen placement. | not_seen, viewed, skipped, converted | Paywall Viewed [placement=reopen] (→ viewed), Paywall Skipped [placement=reopen] (→ skipped), Purchase Completed [placement=reopen] (→ converted). Default: not_seen. |  |
| app entry status |  | Custom (set by app) | template | string | Whether the user has ever reached the home screen (i.e., entered the app interior). Once entered, never reverts. The identify() call is idempotent and safe to fire on every Home Screen Viewed event even though the event itself fires only once per session. | never entered, entered | Home Screen Viewed (→ entered). Default: never_entered. |  |
| APP-SPECIFIC USER PROPERTIES (set via dual-write pattern alongside their trigger events) |  |  |  |  |  |  |  |  |
| goal | goal | Custom (set by app) | app_specific | string | Primary goal selected by user during onboarding. Set via dual-write alongside Goal Selected event. Used for cohort segmentation and personalization. Values are app-defined. | drivers_license, motorcycle_license, commercial_license (myDMV); lose_weight, build_muscle (fitness app) | Goal Selected (→ value of goal property) |  |
| license type | license_type | Custom (set by app) | app_specific | string | License type the user is studying for. Specific to myDMV. Set via dual-write alongside License Type Selected. | drivers_license, motorcycle, commercial, learners_permit | License Type Selected |  |
| state | state | Custom (set by app) | app_specific | string | US state code (2-letter) the user is studying for. Specific to myDMV / state-specific exam apps. | CA, TX, NY, FL, IL | License Type Selected |  |
| exam date | exam_date | Custom (set by app) | app_specific | date | Date of the user's upcoming exam. Specific to exam prep apps. ISO 8601 format. Used as input for days_until_exam computation. | 2025-06-15, 2025-08-30 | Exam Date Selected |  |
| days until exam | days_until_exam | Custom (set by app or backend) | app_specific | integer | Days remaining until user's exam date. Set by client at selection time, then periodically recomputed by backend job (daily) so value stays accurate as time passes. Critical for urgency-based campaigns. | 3, 14, 45, 90 | Exam Date Selected (initial set), backend daily recompute |  |
