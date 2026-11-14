# Operational Playbooks for Product Analytics

> **Mục lục · Công ty · v1.0 · final · 2026-08-25**
> Tóm tắt: Trang mục lục của nhóm playbook phân tích vận hành, cho các workflow mà dashboard chuẩn không bao; insight dùng cho weekly business review. Bảng routing: app mới dùng First Product Analysis, onboarding experiment dùng Onboarding Experiment Analysis, paywall experiment dùng Paywall Experiment Analysis, ship tính năng mới dùng Feature Launch Analysis (chưa có trong kho), key metric biến động dùng Metric Investigation.
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

> **Transcribed from `Operational Playbooks for Product Analytics.pdf` on 2026-08-25.** The
> original is kept alongside as `.pdf.original`.
>
> This document is one page and that is correct — it is the index for the playbook family,
> not a truncated export. Its value is the routing table below, which was the part that did
> not survive extraction cleanly.
>
> **One entry has no playbook in this knowledge base: `Feature Launch Analysis`.** Searched
> every raw source on 2026-08-25 and found nothing under that name or covering it —
> `Feature Strategy` is a different document (TARS, Feature Map, feature-vs-product), not a
> launch-analysis playbook. So the trigger "shipping new features" routes to a document the
> KB does not contain. Either add it or drop the row.

The following pages contain operational playbooks for the most common analytical workflows
that are not covered by our standard product analytics dashboards.

Each playbook outlines a recommended approach for analyzing data in these situations. The
goal is to ensure consistent, high-quality analysis across all apps while making it easier to
get started quickly.

The playbooks define the **minimum set of analyses that should be performed**. You should
always complement them with your own product judgment and additional analyses when needed.

In weekly business reviews, insights from these analyses should inform follow-up
investigations, experiments, or product decisions.

## Which playbook to use — routing table

| Trigger in the org | Playbook |
|---|---|
| New app / new analytics setup | **First Product Analysis** |
| Running onboarding experiments | **Onboarding Experiment Analysis** |
| Running paywall experiments | **Paywall Experiment Analysis** |
| Shipping new features | **Feature Launch Analysis** — *not present in this knowledge base* |
| One of the key metrics moves | **Metric Investigation** |
