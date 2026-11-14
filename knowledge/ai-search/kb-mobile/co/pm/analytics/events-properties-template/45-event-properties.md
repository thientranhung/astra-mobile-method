# Amplitude Events and Properties Template v3.0 — Event Properties

> **Mẫu · Công ty · v3.0 · final · 2026-08-27 · phần 45/68**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

| Property Name | Ingested Name | Scope | Data Type | Description | Sample Values | Used By Events |
|---|---|---|---|---|---|---|
| error description | error_description | template | string | Human-readable error description | Example: payment method declined, network timeout  Purchase Failed: From StoreKit / Billing Client  Signup / In Failed, Error Occurred: From local / server returned | Purchase Failed, Signup Failed, Sign In Failed, Error Occurred |
| auth method | auth_method | template | string | Authentication method used for signup or sign in | apple, google, email, facebook | Signup Completed, Sign In Completed |
| experiment id | experiment_id | template | string | Unique identifier for the experiment | dmv_onboarding_v3, printer_paywall_price_test | Experiment Enrolled |
| experiment name | experiment_name | template | string | Human-readable name of the experiment | DMV Onboarding Flow Test | Experiment Enrolled |
| variant id | variant_id | template | string | Identifier for the experiment variant | control, variant_a, variant_b | Experiment Enrolled |
| variant name | variant_name | template | string | Human-readable name of the variant | Original flow, Animated flow, Short flow | Experiment Enrolled |
| content id | content_id | template | string | Unique identifier for the content item | lesson_001, test_road_signs, chapter_3 | Content Viewed, Content Completed, Key Event Performed, share_event |
| content name | content_name | template | string | Human-readable name of the content | Road Signs Practice, Chapter 3: Highway Rules | Content Viewed, Content Completed, Key Event Performed |
| content type | content_type | template | string | Type of content | lesson, article, video, test, quiz, practice | Content Viewed, Content Completed, Content Shared |
| content category | content_category | template | string | Category of content | road_signs, highway_rules, parking | Content Viewed, Content Completed |
| duration seconds | duration_seconds | template | integer | Time spent on the content/action in seconds | 45, 120, 300 | Content Completed, Key Event Performed |
| completion rate | completion_rate | template | float | Fraction of content completed (0-1) | 0.25, 0.5, 1.00 | Content Completed |
| screen name | screen_name | template | string | Name of the screen where the event occurred | home, lesson_detail, settings, paywall | Error Occurred |
| search query | search_query | template | string | The search term entered by the user | road signs, parking rules | Search Performed |
| results count | results_count | template | integer | Number of results returned from search | 0, 5, 15 | Search Performed |
| share method | share_method | template | string | How the user shared the content | copy_link, social, message, email | Content Shared |
| notification id | notification_id | template | string | Unique identifier for the push notification | notif_20250315_engage_001 | Push Notification Received, Push Notification Opened |
| notification type | notification_type | template | string | Category of push notification | engagement, winback, promo, transactional | Push Notification Received, Push Notification Opened |
