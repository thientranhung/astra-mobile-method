# Amplitude Events and Properties Template v3.0 — Event Properties

> **Mẫu · Công ty · v3.0 · final · 2026-08-27 · phần 44/68**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

| Property Name | Ingested Name | Scope | Data Type | Description | Sample Values | Used By Events |
|---|---|---|---|---|---|---|
| refund date | refund_date | template | datetime | UTC timestamp when refund was processed | 2025-03-20T14:00:00Z | Refund Issued |
| previous product id | previous_product_id | template | string | Product ID before an upgrade/downgrade | dmv_799_1w_3d | Subscription Product Changed |
| new product id | new_product_id | template | string | Product ID after an upgrade/downgrade | dmv_3999_1y_0d | Subscription Product Changed |
| new currency | new_currency | template | string | Currency of the new product after upgrade/downgrade | USD, EUR, GBP, CAD, VND | Subscription Product Changed |
| new price | new_price | template | float | Price of the new product after upgrade/downgrade | 7.99, 19.99, 49.99, 199000 (VND) | Subscription Product Changed |
| offer id | offer_id | template | string | Identifier for the promotional offer | winback_50off_yearly, promo_trial_7d | Offer Redeemed |
| offer type | offer_type | template | string | Type of offer. For Offer Redeemed: promotional (Apple offerType=2), win_back (Apple offerType=4), introductory (Apple offerType=1). For Introductory Offer Started / Cancelled: maps from Apple offerDiscountType (PAY_AS_YOU_GO → pay_as_you_go, PAY_UP_FRONT → pay_up_front). | promotional, win_back, introductory, pay_as_you_go, pay_up_front | Offer Redeemed, Introductory Offer Cancelled, Introductory Offer Started |
| offer price | offer_price | template | float | Price of offer | 7.99, 19.99, 49.99, 199000 (VND) | Offer Redeemed |
| intro price | intro_price | template | float | Price of the introductory offer | 7.99, 19.99, 49.99, 199000 (VND) | Introductory Offer Started, Introductory Offer Renewed |
| intro duration | intro_duration | template | integer | Duration of the introductory offer | 1, 2, 3, 4 | Introductory Offer Started, Introductory Offer Renewed |
| standard price | standard_price | template | float | Regular price | 7.99, 19.99, 49.99, 199000 (VND) | Introductory Offer Started, Introductory Offer Renewed |
| error code | error_code | template | string | Error identifier code | Example: user_canceled, payment_failed, network_error, e001, e002  Purchase Failed: From StoreKit / Billing Client  Signup / In Failed, Error Occurred: From local / server returned | Purchase Failed, Signup Failed, Sign In Failed, Error Occurred |
