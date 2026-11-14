# In-app Rating And Review — Mở đầu

> **Playbook · Công ty · v1.0 · final · 2026-09-03 · phần 1/6**
> Tóm tắt: Playbook tăng in-app star rating và khuyến khích viết review trên App Store và Play Store; mục tiêu rating trung bình trên 4.5 sao và 100% review mới được phản hồi trong 7 ngày. Tách In-App Rating (pre-rating popup, sentiment gate, dialog native; iOS giới hạn 3 lần mỗi năm) khỏi In-App Review (prompt deep-link vào form viết review). Phần quản lý review gồm nguyên tắc (trả lời mọi review, không incentivize), sáu response template A đến F, SLA theo loại review và triage hằng tuần vào thứ Hai.
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

> **Fetched from Confluence 2026-09-03**, space `PM`, page `1363804316`, author Minh Ho.

# 1. Goal

This playbook defines how to maximize in-app star ratings and motivates users to leave written reviews on the App Store and Play Store.

# 2. When to use this playbook

Product manager use this playbook when

* Before launching an app
* Improve store rating
* Maximize 4 - 5 star ratings
* Maximize positive user reviews

# 3. Strategic objectives

* Increase the volume of 4-5 star reviews on both the App Store and Play Store.
* Improve the store rating average above 4.5 stars
* Build a structured system for capturing and acting on user feedback.
* Achieve 100% developer response coverage on all new reviews within 7 days.
* Reduce negative review volume by resolving top complaint drivers.

# **4. Overall In-App Rating & Review Goals**

The strategy separates two distinct objectives that are often conflated.

In-app rating maximises the volume and speed of star-rating submissions through the OS-native dialog.

In-app review motivates users who are already satisfied to go further and write a public, text-based review on the App Store or Play Store.

Both are necessary but require different triggers, UX, and success metrics.

|  | **In-App Rating** | **In-App Review** |
| --- | --- | --- |
| **Objective** | Maximise volume & speed of star-rating submissions | Motivate satisfied users to write a public text review |
| **Mechanism** | Pre-rating popup → OS native dialog (SKStoreReviewRequest / In-App Review API) | Custom branded prompt → deep-links to App Store / Play Store review form |
| **Primary KPI** | Store rating average; rating submission rate | Monthly written review count; % 4-5 star written reviews |
| **Frequency control** | OS-enforced cap (iOS: 3×/year). | Fully custom. Show multiple times along the user core-app experience |
