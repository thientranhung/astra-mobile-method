# Amplitude Events and Properties Template v3.0 — Amplitude Events

> **Mẫu · Công ty · v3.0 · final · 2026-08-27 · phần 32/68**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

| Category | Event Name (Display) | Scope | Ingested Name | Source | Trigger Description | Event Properties | User Properties to Set | Implementation Notes |
|---|---|---|---|---|---|---|---|---|
| In-App | Content Completed | template | content_completed | Client (front-end) | User finishes consuming a piece of content | 1. content id 2. content name 3. content type 4. content category 5. duration seconds 6. completion rate |  | completion_rate: 0-1 |
| In-App | Search Performed | template | search_performed | Client (front-end) | User performs a search within the app | 1. search query 2. results count 3. search category |  | Track for content discovery analysis |
| In-App | Content Shared | template | content_shared | Client (front-end) | User shares content from the app | 1. content id 2. share method 3. content type |  | share_method: copy_link, social, message. For K-factor tracking. |
| In-App | Error Occurred | template | error_occurred | Client (front-end) | An error is displayed to the user | 1. error code 2. error description 3. screen name |  | Only user-visible errors, not background errors |
| SIGNUP & SIGN IN |  |  |  |  |  |  |  |  |
| Auth | Signup Viewed | template | signup_viewed | Client (front-end) | User sees the signup screen | 1. placement |  |  |
| Auth | Signup Completed | template | signup_completed | Backend → Amplitude HTTP API | User successfully created a new account | 1. auth method | 1. user type=user 2. account type=free 3. is logged out=false 4. clevertap identity 5. user id | signup_method: apple, google, email  [IDENTITY STITCH]: On success, call in order: (1) Amplitude.setUserId(userId); (2) Amplitude.identify({ CleverTap_Identity: userId, is_logged_out: false }); (3) CleverTap.onUserLogin({ Identity: userId }); (4) AppsFlyer.setCustomerUserId(userId). Backend should also send server-side identify to Amplitude/CleverTap as dual-delivery safety net. |
| Auth | Signup Failed | template | signup_failed | Backend → Amplitude HTTP API | Account creation failed | 1. error code 2. error description |  |  |
| Auth | Sign In Viewed | template | signin_viewed | Client (front-end) | User sees the sign in screen | 1. placement |  |  |
