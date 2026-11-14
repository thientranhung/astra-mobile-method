# Amplitude Events and Properties Template v3.0 — Event Properties

> **Mẫu · Công ty · v3.0 · final · 2026-08-27 · phần 39/68**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

| Property Name | Ingested Name | Scope | Data Type | Description | Sample Values | Used By Events |
|---|---|---|---|---|---|---|
| DEFAULT EVENT PROPERTIES |  |  |  |  |  |  |
| event day of week | event_day_of_week | template | string | The day of the week when the event was triggered. Server-side | Monday | all events |
| event hour of day | event_hour_of_day | template | integer | The hour of the day (0-23) when the event was triggered. Server-side | 14 (meaning 2PM) | all events |
| event historical count | event_historical_count | template | integer | How many time this specific user has performed this exact event type, counting from their very first instance. This count is applied before any other filters in the query, so it reflects the absolute Nth time regardless of segmentation. | 5 (mening the user's 5th time doing this action overall) | all events |
| historical count | historical_count | template | integer | Same concept as Event Historical Count but applied after other filters in your query. If you filter by a specific property value, this count only reflects instances that match that filter. | 3 (meaning the 3rd time within your filtered criteria) | all events |
| page counter | page_counter | template | integer | The user's Nth Page Viewed event within the current session. | 1 (first page in session = landing page) 4 (fourth page visited) | Page Viewed |
| page domain | page_domain | template | string | The full hostname from the URL where the event was triggered, including any subdomains. | "app.amplitude.com" | webapps/webpages events |
| page location | page_location | template | string | The full URL of the page where the event occured, including query string params. This differs from Page URL in that preserves query params. | "https://analytics.amplitude.com/login?q=home&ref=nav" |  |
| page path | page_path | template | string | The pathname portion of the URL only. Excludes the domain, query patams and fragments. | "/signup", "/dashboard/settings", "blog/post-123" |  |
| page title | page_title | template | string | The title of the page where the event was triggered, taken from the HTML <title> element. Can be masked with data-amp-mask on the <title> tag. | "Cohorts - Amplitude", "Sign up \| MyApp" |  |
| page url | page_url | template | string | The URL of the page where the event was triggered, without query params. | "https://analytics.amplitude.com/login" |  |
| server upload delay time | server_upload_delay_time | template | integer | The difference in milliseconds between when the event actually occured on the client and when AMplitude's server received it. Useful for detecting instrumentation lag or network delays. Intended for use with property aggregation metrics. | 500, 1200, 45 | all events |
| session recorded | session_recorded | template | boolean | A boolean indicating whether this event was part of a session that was recorded by Amplitude Session Replay. | true, false | all events |
