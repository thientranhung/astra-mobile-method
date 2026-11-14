# Amplitude Events and Properties Template v3.0 — System Properties

> **Mẫu · Công ty · v3.0 · final · 2026-08-27 · phần 37/68**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

| Global attributes tracked by the SDK (universal for all events) | - | - | - | - | - | - | - |
|---|---|---|---|---|---|---|---|
| os name | os_name | string | Operating system name (mobile) or browser name (web). Examples: "Android", "ios", "Chrome", "Firefox". Combined with os_version to form the OS user property. | "Android" | disableable→ UP: OS (combined) |  |  |
| os version | os_version | string | OS version (mobile) or browser version (web). Examples: "14", "17.2", "120". Combined with os_name to form the OS user property like "Android 14" or "Chrome 120". | "14" |  |  |  |
| device brand | device_brand | string | Brand name of the device manufacturer. Examples: "Samsung", "Apple", "Google". Maps to the Device Family user property. | "Samsung" | disableable→ UP: Device Family |  |  |
| device manufacturer | device_manufacturer | string | Manufacturer of the device. Often the same as device_brand but can differ (e.g., brand "Google" with manufacturer "Foxconn"). | "Samsung" |  |  |  |
| device model | device_model | string | Specific model of the device. Examples: "Galaxy S24", "iPhone 15 Pro", "Pixel 8". Maps to the Device Type user property. | "Galaxy S24" | disableable→ UP: Device Type |  |  |
| carrier | carrier | string | Mobile network carrier name, detected from the device's telephony manager (Android) or CTTelephonyNetworkInfo (iOS). Null on web. | "Viettel" | disableable→ UP: Carrier |  |  |
| ip | ip | string | IP address of the device at the time of the event. Used server-side by Amplitude to derive location properties (country, city, region, DMA, lat/long) via MaxMind GeoIP. Disabling this also disables all derived location fields. | "113.185.72.xxx" | disableable→ UP: IP Address | Collect to derive country, region, etc but do not save in Amplitude |  |
| country | country | string | Country of the user, derived server-side from the IP address using MaxMind GeoIP database. Not collected by the SDK directly. | "Vietnam" | disableable→ UP: Country |  |  |
| city | city | string | City of the user, derived server-side from the IP address using MaxMind GeoIP database. | "Da Nang" | disableable→ UP: City |  |  |
| region | region | string | State, province, or administrative region of the user. Derived from IP via MaxMind. Examples: "California", "Da Nang City", "England". | "Da Nang City" | disableable→ UP: Region |  |  |
