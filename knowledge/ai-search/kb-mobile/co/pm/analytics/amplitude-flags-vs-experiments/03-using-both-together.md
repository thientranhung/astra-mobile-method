# Amplitude - Feature Flags vs Experiments — Using Both Together; Decision Guide (myDMV / KeyConnect context)

> **Hướng dẫn · Công ty · v1.0 · final · 2026-09-03 · phần 3/3**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

## Using Both Together

A common pattern is to combine both tools in a single lifecycle:

```
1. Create Experiment  →  A/B test new paywall design
         ↓
2. Declare winner     →  Variant B wins
         ↓
3. Graduate to Flag   →  Controlled rollout to 100%
         ↓
4. Keep as kill switch → Disable instantly if issues arise
```

---

## Decision Guide (myDMV / KeyConnect context)

| Scenario | Tool | Mode |
| --- | --- | --- |
| Testing new paywall placement | Experiment | — |
| Rolling out AppsFlyer V2 integration gradually | Feature Flag | Remote |
| Trying $5.99 vs $7.99 monthly price | Experiment | — |
| Enabling commitment subscription for non-SG/US users | Feature Flag | Remote (country targeting) |
| Testing 3-day vs 7-day trial (REV-01) | Experiment | — |
| Kill switch for broken subscription flow | Feature Flag | Remote |
| Flag checked on every paywall render | Feature Flag | Local |
| Beta flag for internal team cohort | Feature Flag | Remote (cohort targeting) |
