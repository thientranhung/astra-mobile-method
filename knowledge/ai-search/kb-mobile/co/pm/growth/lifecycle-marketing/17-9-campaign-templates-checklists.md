# Lifecycle Marketing Campaigns — 9. Campaign templates & checklists; 9.1 New campaign launch checklist; 9.2 Campaign deprecation checklist; 9.3 Weekly operational review

> **Playbook · Công ty · v1.2 · final · 2026-07-10 · phần 17/18**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

## 9. Campaign templates & checklists

### 9.1 New campaign launch checklist

Before launching any new campaign:

* Campaign brief documented in this page (or linked sub-page)
* Target segment exists in companion playbook
* Trigger event verified firing in Amplitude (sample data check)
* Suppression rules applied in marketing tool
* Frequency cap configured
* Channel fallback ladder configured
* Copy reviewed for trial-vs-intro isolation (no mixing)
* A/B test design documented (if P0 or P1)
* Hold-out cohort configured
* Primary + secondary metrics defined and dashboarded
* Alert threshold set in Amplitude
* Stakeholder sign-off (Growth lead, CRM lead, Product Marketing)

### 9.2 Campaign deprecation checklist

Before retiring a campaign:

* Document final performance metrics (last 90 days)
* Note reason for deprecation (negative lift, replaced by new test, etc.)
* Set end date in marketing tool, do NOT delete — preserve history
* Suppress segment from any sequence dependencies
* Update this doc with deprecation note in campaign brief

### 9.3 Weekly operational review

Weekly cadence for lifecycle marketing team:

* Review campaign KPIs vs healthy ranges (section 8.1)
* Investigate any campaign hitting alert threshold
* Review hold-out lift for tests in flight
* Decide on test promotions (treatment becomes default) or kills
* Review suppression rule violations or edge cases
* Plan next week's experiments

---
