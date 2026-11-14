# Product Retention — 32. Different ways to view cohort data; 33. How to analyze a cohort heat map; 32.1. Percentage; 32.2. Absolute; 32.3. Absolute Relative; 32.4. Percentage Relative; 32.5. Average Relative; The practical lesson; 33.1. Vertical stripes; 33.…

> **Playbook · Công ty · v1.0 · final · 2026-04-17 · phần 15/18**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

## 32. Different ways to view cohort data

The deck explains that retention cohorts can be viewed in multiple ways, each answering a different question.

### 32.1. Percentage

Question:

> What percentage of the starting cohort is still active in period X?

Formula:

> Users remaining / Initial cohort size

Use case:

- spotting overall trends and outliers in a heat map.

### 32.2. Absolute

Question:

> How many users are still active?

Use case:

- comparing cohort sizes,
- identifying intervention points with high potential ROI.

### 32.3. Absolute Relative

Question:

> How many users went dormant in that period?

Use case:

- understanding the raw impact of experiments or lifecycle issues.

### 32.4. Percentage Relative

Question:

> What percentage of the cohort went dormant in that period?

Use case:

- finding where drop-off is highest in the lifecycle.

### 32.5. Average Relative

Question:

> How is one cohort performing relative to the overall average?

Use case:

- identifying unusually strong or weak cohorts for deeper investigation.

### The practical lesson

There is no single “correct” view for every question.

Strong cohort analysis requires switching views depending on what you are trying to learn.

---

## 33. How to analyze a cohort heat map

The deck recommends watching for four recurring patterns:

1. Vertical stripes
2. Horizontal stripes
3. Diagonal stripes
4. Outlier blocks

### 33.1. Vertical stripes

A vertical stripe suggests:

- something is affecting all cohorts at the same point in their lifecycle.

Example:

- a paywall introduced at month 2 causes a drop in retention for every cohort at that same column.

### 33.2. Horizontal stripes

A horizontal stripe suggests:

- one specific cohort is unusually good or unusually bad.

Example:

- a poorly retained cohort may have come from a lower-quality paid acquisition source instead of organic acquisition.

### 33.3. Diagonal stripes

A diagonal stripe suggests:

- a calendar-time event hit all cohorts at once.

Example:

- a server outage,
- a large bug,
- a broad product issue,

that affected everyone during the same date range.

### 33.4. Outlier blocks

An outlier block suggests:

- a localized event affecting only a few cohorts.

Example:

- a successful experiment improved retention for two cohorts out of eleven.

### Best practices from the deck

- always verify surprising results in case the issue is faulty data or a broken formula
- use weighted averages so small cohorts do not distort your conclusions

The deck specifically warns against letting tiny “friends and family” cohorts skew the picture.

---
