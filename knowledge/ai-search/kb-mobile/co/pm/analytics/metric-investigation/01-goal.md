# Metric Investigation — Goal; When to use this playbook; Preparation

> **Playbook · Công ty · v1.0 · final · 2026-08-27 · phần 1/3**
> Tóm tắt: Playbook chẩn đoán có hệ thống khi một KPI cốt lõi (conversion, revenue, retention, activation) giảm, khi experiment cho kết quả âm bất ngờ, hoặc khi metric lệch xu hướng lịch sử. PM đi theo cây quyết định (framework của Elena Verna) đúng thứ tự: lỗi dữ liệu, có ý nghĩa thống kê không, seasonality, release lớn, acquisition volume và channel, rồi cohort analysis theo Geo/Channel/Use Case/Device. Kết quả gồm metric và timeframe, root cause, impact, evidence, confidence level và next actions.
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

> **Transcribed from the team's Metric Investigation deck on 2026-08-25.** The original filename
> read `July 26 2007`; the deck is from 2026 and the file has been renamed, since a wrong year in
> a document title is the kind of thing that gets quoted as provenance. The original is
> kept alongside as `.pdf.original`. Text is reproduced from the deck; the decision tree on
> page 2 was an image, so it is transcribed here from the rendered page — that diagram is the
> framework itself, and OCR turned it into unusable text ("Check foc neleines 5 / By Geo rate
> is dowr"), which is why five separate analyses could not retrieve the question ordering.
>
> One discrepancy in the source, left visible rather than silently corrected: the deck heads
> both Q2 and Q3 "Is it a significant trend?". Q3's own checks (year-over-year, weekday
> patterns, Black Friday) and its position in the decision tree are seasonality, so it is
> headed that way here with the deck's wording noted.

## Goal

The goal of this playbook is to systematically diagnose a decline in a key metric
(e.g. conversion rate) to:

- Identify the root cause (e.g. data, product, channel, external)
- Quantify the impact and scope
- Generate clear hypotheses and next actions

## When to use this playbook

Use this playbook when:

- A core KPI declines (e.g. conversion, revenue, retention, activation)
- An experiment shows unexpected negative results
- A metric behaves abnormally vs. historical trends

## Preparation

Before starting:

- Ensure data reliability (tracking, pipelines, definitions).
- Identify:
  - Primary metric (e.g. Install-To-Trial Conversion Rate)
  - Timeframe of decline

👉 Reminder: Metric investigation is a core PM responsibility — understanding why metrics
move is essential.
