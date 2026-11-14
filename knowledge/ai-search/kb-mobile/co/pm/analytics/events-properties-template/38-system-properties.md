# Amplitude Events and Properties Template v3.0 — System Properties; Event Properties

> **Mẫu · Công ty · v3.0 · final · 2026-08-27 · phần 38/68**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

| Global attributes tracked by the SDK (universal for all events) | - | - | - | - | - | - | - |
|---|---|---|---|---|---|---|---|
| dma | dma | string | Designated Market Area — a US-specific geographic region used for media and advertising. Derived from IP. Mostly relevant for US-based users. | "San Francisco-Oakland-San Jose, CA" | disableable→ UP: DMA | disabled |  |
| language | language | string | Language setting of the device or browser. Uses the ISO 639 language code. Examples: "en", "vi", "ja", "zh". | "vi" | disableable→ UP: Language |  |  |
| latitude | latitude | float | Approximate latitude of the user, derived from IP address via GeoIP. Not GPS-level precision. On Android v1.20.7+, device location tracking is disabled by default. | 16.0544 | disableable→ UP: Latitude | disabled |  |
| longitude | longitude | float | Approximate longitude of the user, derived from IP address via GeoIP. Same precision caveats as latitude. | 108.2022 | disableable→ UP: Longitude | disabled |  |
| app version | app_version | string | Current version of your application as reported by the app's metadata (e.g., CFBundleShortVersionString on iOS, versionName on Android). Maps to the Version user property. | "3.2.1" | disableable→ UP: Version |  |  |
| idfa | idfa | string | iOS Advertising Identifier (Identifier for Advertisers). Requires user permission via App Tracking Transparency. Disabled by default on most setups. | "6D92078A-8246-4BA4-AE5B-76104861E7DC" | disableable |  |  |
| idfv | idfv | string | iOS Vendor Identifier. Unique per device per vendor (app publisher). Used as default device_id on iOS. Resets if all vendor apps are uninstalled. | "A1B2C3D4-E5F6-7890-ABCD-1234567890AB" | disableable |  |  |
| adid | adid | string | Android Advertising ID (Google Play advertising identifier). Requires Google Play Services. Can be reset by the user in device settings. Disabled by default. | "cdda802e-fb9c-47ad-0794d394fbbd" | disableable |  |  |

## Event Properties
