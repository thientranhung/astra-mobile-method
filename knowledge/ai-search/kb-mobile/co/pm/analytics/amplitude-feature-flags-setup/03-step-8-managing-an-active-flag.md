# Amplitude - Feature Flags Setup Instruction — Step 8. Managing an Active Flag

> **Hướng dẫn · Công ty · v1.0 · final · 2026-09-03 · phần 3/3**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

## Step 8. Managing an Active Flag

| Action | How |
| --- | --- |
| Switch all users to a new variant | Set current variant to 0%, new variant to 100% |
| Kill switch: instant disable | Set all variants to 0%, or toggle flag Off |
| Add a new country rule | Add targeting rule above the default rule |
| Gradually expand rollout | Increase rollout % incrementally (10% then 50% then 100%) |
| Graduate to Experiment | Clone the flag as an Experiment, add primary metric and guardrails |
