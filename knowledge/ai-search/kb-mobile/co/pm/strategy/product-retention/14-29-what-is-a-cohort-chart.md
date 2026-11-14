# Product Retention — 29. What is a cohort chart?; 30. How to build a cohort chart; 31. Cohort examples from the deck; Benefits of cohort analysis; Two common visualizations; 30.1. Define Frequency; 30.2. Layer on Core Action; 30.3. Determine who qualifies; F…

> **Playbook · Công ty · v1.0 · final · 2026-04-17 · phần 14/18**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

## 29. What is a cohort chart?

The deck defines a cohort chart as:

> A chart that looks at a fixed group of users and measures their behavior across different time periods, usually since sign-up.

Cohort charts can be used for:

- retention,
- engagement,
- conversion,
- contribution margins.

In this deck, the primary focus is:

- retention cohort charts.

### Benefits of cohort analysis

The deck lists several important uses:

- identifying features that drive retention,
- detecting drop-off points,
- comparing cohorts to find high-performing groups,
- revealing technical problems that affect retention.

### Two common visualizations

1. **Cohort heat map**
2. **Retention curve**

---

## 30. How to build a cohort chart

The deck breaks this into three steps:

1. Define Frequency
2. Layer on Core Action
3. Determine who qualifies

### 30.1. Define Frequency

In a cohort chart:

- the left-hand column tracks sign-up date,
- the top row tracks time increments since sign-up.

Example:

- week 0, week 1, week 2, and so on.

### 30.2. Layer on Core Action

Use the core action to decide:

- who still counts as active in each subsequent period.

### 30.3. Determine who qualifies

The deck makes an important point:

> Do not automatically start the cohort at every signup.

For some products, a user should enter the cohort only after the point where they are actually ready to engage.

Examples:

- Reddit: after account creation and the ability to interact with content
- Netflix: after setting preferences, not merely after creating an account

### Final structure

- each row = one signup cohort
- each column = how that cohort performs over time
- each cell = the measured metric, such as retention %

---

## 31. Cohort examples from the deck

### 31.1. Pinterest

- Retention metric: Weekly Active Repinners
- Frequency: weekly
- each cohort = users who signed up in a given week
- the chart tracks retention after 1 week, 2 weeks, and so on
- only users who created an account and can pin/repin qualify

### 31.2. SurveyMonkey

- Retention metric: Monthly Active Surveyor
- Frequency: monthly
- each cohort = users who signed up in a given month
- the chart tracks retention after 1 month, 2 months, and so on
- users should create an account and begin creating their first survey before being included

### Practical tips from the deck

- use self-serve tools like Amplitude or Mixpanel to export CSVs
- work with a data analyst for raw data and pivot tables
- use heat maps and conditional formatting for clearer pattern detection

---
