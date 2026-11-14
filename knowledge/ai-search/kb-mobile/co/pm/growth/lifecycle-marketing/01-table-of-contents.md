# Lifecycle Marketing Campaigns — Table of contents; 1. Operating principles; 1. Operating principles › 1.1 Five rules of lifecycle marketing; 1. Operating principles › 1.2 What this doc is NOT

> **Playbook · Công ty · v1.2 · final · 2026-07-10 · phần 1/18**
> Tóm tắt: Tài liệu vận hành cho team Growth, CRM và Lifecycle Marketing: cadence, channel logic, suppression, brief từng campaign Activation (ACT-01 đến ACT-10) và Subscription (SUB-01 đến SUB-12), phương pháp A/B test và ngưỡng KPI. Năm nguyên tắc: trigger từ event, mỗi thời điểm một message, tách trial/intro user khỏi free user, chọn channel theo mức khẩn cấp, đo incremental lift bằng hold-out. Frequency cap tối đa 1 push mỗi 24h, 3 email mỗi 7 ngày; thành công khi lift tương đối ít nhất 5%, test tối thiểu 14 ngày.
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

> **Status**: v1.2 — May 2026
> **Owners**: Growth / CRM / Lifecycle Marketing
> **Source**: Confluence — Team PM space, "[Playbook] Lifecycle Marketing Campaigns"
> **Companion docs**:
>
> * Segment definitions and dimensions → Playbook User Segmentation & Lifecycle Campaigns
> * Event schema → `Amplitude_Events_&_Properties_Template.xlsx`
> * Metrics framework → `Product_Metrics.xlsx`

> **Scope**: This document covers operational details for running lifecycle marketing campaigns — cadence, channel logic, copy guidelines, KPI thresholds, A/B test methodology, and per-campaign briefs. Segment definitions live in the companion playbook; this doc does not redefine them.

## Table of contents

* Operating principles
* Channel strategy & fallback logic
* Cadence & sequencing
* Suppression rules
* Campaign briefs — Activation (ACT)
* Campaign briefs — Subscription (SUB)
* A/B testing methodology
* KPI thresholds & alerting
* Campaign templates & checklists
* Changelog

---

## 1. Operating principles

### 1.1 Five rules of lifecycle marketing

* **Trigger from event, target by segment.** Every campaign has a clear trigger event (e.g. `Trial Started`, segment entry) and a target segment from the companion playbook. Never target by ad-hoc filters that aren't in the segment library.
* **One message per moment.** A user qualifying for multiple campaigns receives only the highest-priority one in any 24h window (see priority ordering in section 3).
* **Pre-purchase ≠ post-purchase.** Trial / intro users are NOT free users; they paid attention (and possibly money). Never lump them into "free user" campaigns.
* **Channel costs more than copy.** Push is intrusive, email is opt-out, in-app is captive. Match channel to urgency and irreversibility — see section 2.
* **Measure incremental lift, not raw conversion.** Every P0 campaign requires a hold-out group. Conversion-among-recipients is not lift; it's correlation.

### 1.2 What this doc is NOT

* **Not a creative brief**: copy variants, hero images, CTA buttons live in the marketing tool (Braze / OneSignal / etc.), not here.
* **Not a segment definition source**: definitions live in the companion playbook. This doc references segments by ID (e.g. ACT-09).
* **Not a measurement framework**: campaign KPI computation lives in `Product_Metrics.xlsx`.
