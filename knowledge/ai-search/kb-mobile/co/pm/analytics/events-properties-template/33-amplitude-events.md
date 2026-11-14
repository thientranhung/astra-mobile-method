# Amplitude Events and Properties Template v3.0 — Amplitude Events

> **Mẫu · Công ty · v3.0 · final · 2026-08-27 · phần 33/68**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

| Category | Event Name (Display) | Scope | Ingested Name | Source | Trigger Description | Event Properties | User Properties to Set | Implementation Notes |
|---|---|---|---|---|---|---|---|---|
| Auth | Sign In Completed | template | signin_completed | Backend → Amplitude HTTP API | User successfully signed into existing account | 1. auth method | 1. user type=user 2. is logged out=false 3. clevertap identity 4. user id | signin_method: apple, google, email  [IDENTITY STITCH]: On success, call in order: (1) Amplitude.setUserId(userId); (2) Amplitude.identify({ CleverTap_Identity: userId, is_logged_out: false }); (3) CleverTap.onUserLogin({ Identity: userId }); (4) AppsFlyer.setCustomerUserId(userId). Backend should also send server-side identify to Amplitude/CleverTap as dual-delivery safety net. If a DIFFERENT userId logs in on the same device, additionally call Amplitude.reset() / regenerateDeviceId() to isolate the new user — but NOT in the normal first-login or same-user re-login case. |
| Auth | Sign In Failed | template | signin_failed | Backend → Amplitude HTTP API | Sign in attempt failed | 1. error code 2. error description |  |  |
| PUSH NOTIFICATIONS |  |  |  |  |  |  |  |  |
| Notification | Push Notification Received | template | push_received | Client (front-end) | Push notification delivered to device | 1. notification id 2. notification type 3. campaign id |  | notification_type: engagement, winback, promo, transactional |
| Notification | Push Notification Opened | template | push_opened | Client (front-end) | User tapped on a push notification | 1. notification id 2. notification type 3. campaign id |  |  |
| EXPERIMENTATION |  |  |  |  |  |  |  |  |
| Experiment | Experiment Enrolled | template | experiment_enrolled | Client / Amplitude | User is enrolled in an experiment variant | 1. experiment id 2. experiment name 3. variant id 4. variant name |  | Can come from Amplitude Feature Flags or custom system (Compello) |
| NEW EVENTS — added per User Identity Mapping Spec |  |  |  |  |  |  |  |  |
