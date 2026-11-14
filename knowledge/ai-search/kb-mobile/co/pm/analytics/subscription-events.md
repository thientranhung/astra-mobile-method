# Subscription events

> **Hướng dẫn · Công ty · v1.0 · final · 2026-09-03**
> Tóm tắt: Trang con của [Playbook] Subscriptions, liệt kê các loại mua ngoài subscription thường và cách track: Subscription Started với product type = non-renewing subscription, Non-Subscription Purchased với product type = lifetime / consumable / non-consumable. Có bảng server notification type của iOS (SUBSCRIBED, DID_RENEW, EXPIRED, DID_FAIL_TO_RENEW, REFUND…) và dẫn tới tài liệu của Apple/Google.
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

> **Fetched from Confluence 2026-09-03**, space `PM`, page `305823765`, author Minh Ho. Child of "[Playbook]Subscriptions" (page 305758227), whose own body is empty.

The subscription lifecycle of "regular" subscriptions is documented in [this Miro board](https://miro.com/app/board/uXjVGlma9C4=/) across iOS and Android.

Aside of regular subscriptions, we offer the following purchase possibilities:

1. `Subscription Started` with `product type` = non-renewing subscription
2. `Non-Subscription Purchased` with `product type` = lifetime
3. `Non-Subscription Purchased` with `product type` = consumable
4. `Non-Subscription Purchased` with `product type` = non-consumable

Our [data taxonomy template](https://docs.google.com/spreadsheets/d/1rxDIZys8qeq1ptgo7CPlz5vhH90-tipFWt1ZGgAVhmI/edit?gid=284776022#gid=284776022) defines how we track subscription and non-subscription related events and event properties.

For more details, read up on:

* iOS documentation: https://developer.apple.com/documentation/appstoreservernotifications/notificationtype
* Android documentation: https://developer.android.com/google/play/billing/rtdn-reference#encoding

| **Internal** | **iOS** | **AOS** | **Description** |
| --- | --- | --- | --- |
|  | SUBSCRIBED |  |  |
|  | DID_CHANGE_RENEWAL_PREF |  | indicates that the customer made a change to their subscription plan |
|  | DID_CHANGE_RENEWAL_STATUS |  | indicates that the customer made a change to the subscription renewal status |
|  | OFFER_REDEEMED |  |  |
|  | DID_RENEW |  |  |
|  | EXPIRED subtype: `VOLUNTARY` `BILLING_RETRY`  |  | indicates that a subscription expired |
|  | DID_FAIL_TO_RENEW | SUBSCRIPTION_ON_HOLD | indicates that the subscription failed to renew due to a billing issue |
|  | GRACE_PERIOD_EXPIRED |  |  |
|  | PRICE_INCREASE |  |  |
|  | REFUND |  |  |
|  | REFUND_DECLINED |  |  |
|  | CONSUMPTION_REQUEST |  | customer initiated a refund request for a consumable in-app purchase or auto-renewable subscription |
|  | RENEWAL_EXTENDED |  |  |
|  | REVOKE |  |  |
|  | TEST |  |  |
|  | RENEWAL_EXTENSION |  |  |
|  | REFUND_REVERSED |  |  |
|  | EXTERNAL_PURCHASE_TOKEN |  |  |
|  | ONE_TIME_CHARGE |  |  |
