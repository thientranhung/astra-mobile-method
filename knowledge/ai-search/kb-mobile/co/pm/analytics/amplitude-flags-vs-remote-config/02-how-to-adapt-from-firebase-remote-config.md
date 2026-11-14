# Amplitude Feature Flags vs Firebase Remote Config — How to Adapt from Firebase Remote Config to Amplitude Feature Flag; 1. Identify what you are currently controlling in Firebase; 2. Create a Feature Flag in Amplitude; 3. Switch paywalls from the Amplitude dashboard; 4. What the dev team …

> **Hướng dẫn · Công ty · v1.0 · final · 2026-09-03 · phần 2/2**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

## How to Adapt from Firebase Remote Config to Amplitude Feature Flag

### 1. Identify what you are currently controlling in Firebase

List all Remote Config keys your team actively changes. For the paywall example:

| Firebase Key | Current Value | What it controls |
| --- | --- | --- |
| `active_paywall` | `"A"` | Which paywall layout to show |
| `paywall_cta_text` | `"Start Free Trial"` | Button text on paywall |
| `product_id` | `"dmv_599_1m_3d"` | Which subscription product to purchase |

### 2. Create a Feature Flag in Amplitude

In Amplitude, create one flag that groups all related config into variants instead of separate keys:

```
Flag key: dmv-paywall-active
```

Each variant carries all related config together as a payload, for example:

| Variant | Key | Payload |
| --- | --- | --- |
| Paywall A (control) | `paywall-a` | `{"paywall_id": "A", "cta_text": "Start Free Trial", "trial_days": 3, "product_id": "dmv_599_1m_3d"}` |
| Paywall B | `paywall-b` | `{"paywall_id": "B", "cta_text": "Try Free for 3 Days", "trial_days": 3, "product_id": "dmv_599_1m_3d"}` |
| Paywall C | `paywall-c` | `{"paywall_id": "C", "cta_text": "Get Started", "trial_days": 7, "product_id": "dmv_599_1m_7d"}` |

### 3. Switch paywalls from the Amplitude dashboard

**To switch all users from Paywall A to B** (same as Firebase behavior):

* Open the flag → set `control` traffic to 0%, set `paywall-b` to 100% → Save

**To show different paywalls by country:**

* Add a targeting rule → condition: `country = VN` → assign `paywall-c`
* All other users stay on `control`

**To A/B test before committing:**

* Convert the flag into an Experiment
* Set 50% to `paywall-a`, 50% to `paywall-b`
* Set primary metric (Trial Start Rate) and guardrails (WK0 Cancel Rate, Refund Rate)
* Let it run → Amplitude declares winner → roll out to 100%

### 4. What the dev team sets up once

The dev team replaces the Firebase fetch with the Amplitude Experiment SDK fetch, reading paywall type, CTA text, trial days, and product ID from the flag payload instead. They also set Paywall A as the fallback if the flag fails to load. After this one-time change, the dashboard is fully in PM/marketing hands.

After the one-time dev setup, PM and marketing can switch, test, and roll out paywalls entirely from the Amplitude dashboard.
