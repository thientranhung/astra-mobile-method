# Amplitude - Feature Flags vs Experiments — Feature Flags; Experiments; What it is; Use when; Evaluation Modes; Remote Evaluation; Local Evaluation; Remote vs Local Comparison; What it is; Use when

> **Hướng dẫn · Công ty · v1.0 · final · 2026-09-03 · phần 2/3**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

## Feature Flags

### What it is

Controls **who sees a feature** without measuring impact. The question being answered is: _"Is this feature on or off for this user?"_

### Use when

* **Gradual rollout** — release to 10% → 50% → 100% of users safely
* **Kill switch** — instantly disable a broken feature without a deploy
* **Beta access** — enable only for internal team or specific user cohort
* **Environment targeting** — on in staging, off in production

### Evaluation Modes

Feature flags have two evaluation modes that determine **where the flag logic runs**.

#### Remote Evaluation

The flag decision is made on **Amplitude's servers**.

```
User opens app
      ↓
App calls Amplitude SDK → request sent to Amplitude servers
      ↓
Amplitude evaluates: "should this user see the flag?"
      ↓
Returns true/false to your app
```

| Property | Detail |
| --- | --- |
| Network call | ✅ required (cached after first fetch) |
| Latency | \~100–300ms on first fetch |
| Targeting | Full — user properties, cohorts, segments |
| Rule updates | ✅ real-time, no redeployment needed |

**Use when:** targeting depends on user properties or cohorts, or when rollout % needs dynamic adjustment.

#### Local Evaluation

The flag decision is made **on the device/client**.

```
User opens app
      ↓
SDK downloads flag rules once at startup
      ↓
All evaluation happens locally — no network call per check
      ↓
Returns true/false instantly
```

| Property | Detail |
| --- | --- |
| Network call | ❌ none per evaluation |
| Latency | Near zero |
| Targeting | Limited — device ID, app version, platform, country |
| Rule updates | ⚠️ periodic background sync only |

**Use when:** flag is checked frequently (e.g. every screen render), or targeting is simple (platform, app version, device type).

#### Remote vs Local Comparison

|  | Remote | Local |
| --- | --- | --- |
| Evaluation location | Amplitude servers | Client device |
| Network call per check | ✅ (cached after first) | ❌ |
| Latency | Higher (first fetch) | Near zero |
| Targeting complexity | Full — cohorts, user props | Limited — device props only |
| Real-time rule updates | ✅ immediate | ⚠️ periodic sync |
| Best for | User-level personalization | Performance-sensitive flags |

---

## Experiments

### What it is

Proves that a change **causally improves a metric**. Requires a control group and statistical analysis. The question being answered is: _"Does this change improve my metric?"_

### Use when

* **A/B test a paywall** — does layout A convert better than layout B?
* **Price testing** — does $4.99 vs $6.99 affect trial conversion?
* **Onboarding flow** — does a 3-step vs 5-step onboarding improve \[\[REV-02\]\]?
* **Feature impact** — does a new feature increase D7 retention?

---
