# Lifecycle Marketing Campaigns — 1. Operating principles › 1.3 Why no campaigns for Dimension C (Access level / ACC)

> **Playbook · Công ty · v1.2 · final · 2026-07-10 · phần 2/18**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

### 1.3 Why no campaigns for Dimension C (Access level / ACC)

The segment library has 3 dimensions (ACT / SUB / ACC), but this doc only contains campaigns for ACT and SUB. **ACC dimension is intentionally a filter/suppression layer, not a campaign trigger.**

Reasons:

* **ACC overlaps with SUB.** `access level` is a flattened view of `subscription status` — ACC-04 Premium Access = SUB-06 (Active Premium) + SUB-07 (Cancelled Paid) + SUB-08 (Grace Period). If we created an ACC-04 campaign, it would overlap with three SUB campaigns and break frequency cap / cohort exclusivity.
* **ACC is used for suppression and cross-tabulation.** Suppression rules in section 4.2 reference ACC-derived states (e.g. SUB-06 Active Premium suppression = effectively ACC-04 logic). For targeting precision, ACC is used as a cross-tab filter on ACT/SUB campaigns (e.g. ACT-09 ∩ SUB-01 ∩ `access level = free` for the highest-intent free conversion target).
* **No unique trigger event.** ACT segments trigger from behavior (paywall views, key events). SUB segments trigger from subscription events. ACC has no unique trigger that isn't already covered by SUB.

If a future campaign genuinely needs an ACC-specific trigger (e.g. premium loyalty rewards, referral asks for premium users, premium-only feature announcements), add it as a new campaign with explicit cohort exclusion against the relevant SUB segments to avoid overlap.

---
