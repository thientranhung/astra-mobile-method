# Amplitude Events and Properties Template v3.0 — User Properties

> **Mẫu · Công ty · v3.0 · final · 2026-08-27 · phần 50/68**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

## User Properties

| Property Name | Ingested Name | Source | Scope | Data Type | Description | Sample Values | Set By Events | - |
|---|---|---|---|---|---|---|---|---|
| AMPLITUDE DEFAULT USER PROPERTIES |  |  |  |  |  |  |  |  |
| amplitude id | amplitude_id | Amplitude | template | string | Amplitude internal user identifier | amp-1234567890 | Auto-set |  |
| device id | device_id | Amplitude | template | string | Amplitude device identifier. Same value as backend deviceId and CleverTap backend_deviceId (cross-platform identity bridge). iOS = IDFV. Android = GAID → App Set ID → UUID waterfall. Preserved through logout; regenerated only when a different userId logs in on the same device. | R7V2B3E1-... | Auto-set | IDFA for iOS, AdID for Android |
| user id | user_id | Amplitude | template | string | Your custom user identifier (set after signup/signin) | usr_abc123 | Signup Completed, Sign In Completed |  |
| platform | platform | Amplitude | template | string | Device platform | iOS, Android | Auto-set |  |
| os name | os_name | Amplitude | template | string | Operating system and version | ios 17.4, android 14 | Auto-set |  |
| device family | device_family | Amplitude | template | string | Device manufacturer/family | Apple iPhone, Samsung Galaxy | Auto-set |  |
| device type | device_type | Amplitude | template | string | Specific device model | iPhone 15 Pro, Pixel 8 | Auto-set |  |
| country | country | Amplitude | template | string | User country from GeoIP | United States, United Kingdom | Auto-set |  |
| city | city | Amplitude | template | string | User city from GeoIP | San Francisco, London | Auto-set |  |
| language | language | Amplitude | template | string | Device language setting | en, es, fr, de | Auto-set |  |
| carrier | carrier | Amplitude | template | string | Mobile carrier | Verizon, AT&T, T-Mobile | Auto-set |  |
| start version | start_version | Amplitude | template | string | First app version seen for this user | 1.0.0, 2.3.1 | Auto-set |  |
| version | version | Amplitude | template | string | Current app version | 2.5.0, 3.0.1 | Auto-set |  |
| first seen | first_seen | Amplitude | template | datetime | Timestamp of user first event (first open) | 2025-03-15T10:30:00Z | Auto-set | is not a default property by Amplitude |
| CUSTOM USER PROPERTIES |  |  |  |  |  |  |  |  |
