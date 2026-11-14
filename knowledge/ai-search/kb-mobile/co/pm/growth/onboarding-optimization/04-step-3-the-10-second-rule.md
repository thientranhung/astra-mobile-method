# Onboarding Optimization — **Step 3: The 10-Second Rule**; **The Golden Rule**; **Step 1: The Variant ID System**; **Step 2: Engineering Implementation**

> **Playbook · Công ty · v1.0 · final · 2026-09-03 · phần 4/5**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

## **Step 3: The 10-Second Rule**

If any single screen requires the user to read for more than 10 seconds or figure out a complex UI element, it is a churn risk and must be simplified or removed.

# 6. Phase 4: Optimization Strategies

Once the team finds the bottleneck, use these proven strategies to run A/B tests and fix the leak.

**Don't Ask Everything at Once**

Only ask questions necessary to customize the user's immediate first session. If you need to know their age, goal, and study habits, ask for their goal _now_ to customize the first screen, and ask the other questions tomorrow after they trust the app.

**The "Blank Slate" Fix**

Never drop a user onto an empty dashboard after onboarding. If they skip the paywall, immediately land them on a screen with a single, unmissable button that triggers the core action (e.g., "Take your first 5-minute quiz").

**Paywall Placement Testing**

Test showing the paywall _before_ the first core action (High Friction, often higher immediate revenue) versus showing it _after_ they experience the "Aha!" moment (Low Friction, often higher long-term retention and trust).

**Permission Ask**

Never ask for camera or notification access blindly. Show a custom screen or put user into a proper context first explaining _why_ you need it (e.g., "We need camera access so you can instantly scan your math problems").

# 7. Phase 5: Executing Tests & Ensuring Data Integrity

## **The Golden Rule**

To protect data hygiene, major onboarding experiments are shipped as dedicated app updates. We do not risk mixing cohort data. Every variation of the onboarding flow must be strictly isolated using a unique Identification ID.

## **Step 1: The Variant ID System**

Before writing any code, the product team must define a clear, easily readable Variant ID for the new onboarding flow (e.g., `onboarding_v2_paywall_first` or `onboarding_v3_short_questions`).

* **The Control:** The existing, current onboarding flow must also be actively tracked with its own baseline ID (e.g., `onboarding_v1_baseline`).

## **Step 2: Engineering Implementation**

When the engineering team builds the new onboarding update, they must hardcode this Variant ID into the app's analytics framework.

* **The User Property Tag:** The moment a new user opens the app and enters a specific onboarding flow, the app must permanently tag that user's profile with the respective Variant ID.
* **Event Binding:** Every subsequent action that user takes—from tapping "continue" to completing the core "Aha!" moment—must carry this ID so the data never gets mixed up.
