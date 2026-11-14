# Amplitude Events and Properties Template v3.0 — System Properties

> **Mẫu · Công ty · v3.0 · final · 2026-08-27 · phần 36/68**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

## System Properties

| Global attributes tracked by the SDK (universal for all events) | - | - | - | - | - | - | - |
|---|---|---|---|---|---|---|---|
| Property Name | Ingested Name | Data Type | Description | Sample Values | Flags | Note |  |
| DEFAULT SYSTEM FIELDS BY AMPLITUDE SDK |  |  |  |  |  |  |  |
| event type | event_type | string | The name/type of the event. This is what you pass as the first argument to amplitude.track(). Required for every event. | "Purchase Completed" | required |  | UP: user properties |
| user id | user_id | string | Your custom user identifier, set via setUserId(). Not auto-populated — you must set it explicitly. At least one of user_id or device_id is required. | "user-abc-9821" | → UP: User ID |  |  |
| device id | device_id | string | Auto-generated unique device identifier. iOS = IDFV. Android = GAID → App Set ID → app-generated UUID (resolved by client before SDK init and passed to Amplitude via init Configuration; NEVER set later via setDeviceId() after init, or early events will fire with random UUID and split the user profile). Persists across logout — only regenerated on a different-user re-login. At least one of user_id or device_id is required. | "C8F9E604-F01A-4BD9-95C6-8E5357DF265D" | → UP: Device ID |  |  |
| session id | session_id | long | Session start timestamp in milliseconds since Unix epoch. All events in the same session share this value. Set to -1 for out-of-session events. SDK manages this automatically. | 1713012345678.0 | required |  |  |
| time | time | long | Event timestamp in milliseconds since Unix epoch. Represents when the event actually occurred on the client device. | 1713012399000.0 | required |  |  |
| event id | event_id | int | Sequential counter that increments for each event on a given device. Resets to 1 if the app is reinstalled. Used internally for ordering. | 47.0 | required |  |  |
| insert id | insert_id | string | UUID generated per event for server-side deduplication. If Amplitude receives two events with the same insert_id within 7 days, the duplicate is dropped. | "a1b2c3d4-e5f6-7890-abcd-1234567890ab" | required |  |  |
| library | library | string | The SDK name and version that sent the event. Useful for debugging which SDK version generated the data. | "amplitude-android/1.21.0" | required→ UP: Library |  |  |
| platform | platform | string | High-level platform identifier. Values are "iOS", "Android", or "Web". Used to segment users by platform in charts. | "Android" | disableable→ UP: Platform |  |  |
