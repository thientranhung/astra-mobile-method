# Amplitude Events and Properties Template v3.0 — Amplitude Events

> **Mẫu · Công ty · v3.0 · final · 2026-08-27 · phần 35/68**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

| Category | Event Name (Display) | Scope | Ingested Name | Source | Trigger Description | Event Properties | User Properties to Set | Implementation Notes |
|---|---|---|---|---|---|---|---|---|
| Auth | Account Deleted | template |  | Client → Backend → Amplitude HTTP API | Identified account is deleted. Identity (user_id, CleverTap Identity, Appsflyer CUID) is set to null | 1. delete reason 2. onboarding status at event 3. onboarding paywall status at event 4. reopen paywall status at event 5. app entry status at event 6. subscription status at event 7. access level at event 8. subscription status at event 2 9. access level at event 2 | 1. is deleted = true 2. user type = 'anonymous' 3. original transaction id = null (iOS) 4. obfuscated account id = null (Android) 5. original transaction id 2 = null (if applicable) 6. app account token = null (iOS) | Call Appsflyer CUID anonymization Submit deletion job API |
