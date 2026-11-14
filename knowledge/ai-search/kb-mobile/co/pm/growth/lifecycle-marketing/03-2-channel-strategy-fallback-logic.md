# Lifecycle Marketing Campaigns — 2. Channel strategy & fallback logic; 3. Cadence & sequencing; 3. Cadence & sequencing › 3.1 Frequency cap; 2.1 Channel characteristics; 2.2 Channel fallback ladder; 2.3 Channel-by-priority matrix

> **Playbook · Công ty · v1.2 · final · 2026-07-10 · phần 3/18**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

## 2. Channel strategy & fallback logic

### 2.1 Channel characteristics

| Channel | Latency | Cost | Reach (typical) | User control | Best for |
| --- | --- | --- | --- | --- | --- |
| Push notification | Seconds | Free | 30-60% (gated by `push permission`) | Hard opt-out | Time-sensitive, billing recovery, urgent conversion |
| Email | Minutes | $$ | 60-80% (gated by verified email + deliverability) | Soft opt-out | Long-form winback, plan comparison, service recovery |
| In-app message | At next session | Free | 100% (active users only) | Cannot opt out | Onboarding nudges, feature discovery, paywall reminders |
| Modal blocking | Immediate at open | Free | 100% (active users) | Cannot dismiss without action | Billing failures, mandatory updates only |

### 2.2 Channel fallback ladder

Per campaign, define a primary channel and a fallback ladder. Run the fallback only if primary cannot deliver.

```
Primary: Push
  → Fallback 1: Email (if `push permission = false` OR no engagement in 6h)
    → Fallback 2: In-app (if neither push nor email available)
```

> **Channel prerequisites enforced at marketing tool**:
>
> * Push requires `push permission = true`
> * Email requires verified email + `email opt-in = true`
> * In-app requires user opens the app (passive — no triggering)
> * Modal blocking requires app open AND active session

### 2.3 Channel-by-priority matrix

| Priority | Recommended channels | Rationale |
| --- | --- | --- |
| P0 (critical) | Modal blocking → Push → Email | Time-sensitive, billing recovery, near-irreversible state — use heavy channels |
| P1 (high) | Push → Email | Conversion / save-the-trial — important but not blocking |
| P2 (medium) | Email → In-app | Educational, browse / nurture |
| P3 (nice to have) | Email → In-app | Service recovery, survey, low-urgency |

---

## 3. Cadence & sequencing

### 3.1 Frequency cap

* **Per user, per channel**: max 1 lifecycle push per 24h, max 3 lifecycle emails per 7d, max 1 in-app message per session
* **Exemption**: P0 billing recovery (SUB-08 Grace Period, SUB-09 Billing Issue) — exempt from push cap because lapsed users lose premium access if not actioned
