# Onboarding Optimization — **Step 3: Tracking Downstream Impact**; **Step 4: The Rollout & Decision**

> **Playbook · Công ty · v1.0 · final · 2026-09-03 · phần 5/5**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

## **Step 3: Tracking Downstream Impact**

We test onboarding to improve the whole app experience, not just the first 60 seconds. Because the Variant ID is tied to the user, the product team can build perfectly clean cohort reports to track the long-term effects.

* **The Conversion Check:** Look at the analytics dashboard and filter by the Variant ID. Did the `onboarding_v2` group complete their first core task at a higher rate than the `onboarding_v1` group?
* **The Churn Check:** Did the new onboarding flow accidentally cause higher drop-offs on Day 3? The Variant ID ensures you can trace later churn directly back to the user's first experience.

## **Step 4: The Rollout & Decision**

Release the app update containing the new Variant ID. Monitor the specific cohort for at least 7 to 14 days to gather statistical significance.

* If the new Variant ID cohort shows a higher conversion to the "Aha!" moment and a better trial start rate, it becomes the new baseline control for the next experiment.
* If the data drops, the variant is killed, and the team moves to the next hypothesis.
