# PRD Guideline and Template — Implementation notes (for building the skill); Appendix: Sample PRDs (illustrative — dummy data)

> **Chuẩn CPO · Công ty · v1.0 · final · 2026-09-17 · phần 7/13**
> Nguồn: CPO, PRD Guideline & Template (Confluence PM), qua pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

## Implementation notes (for building the skill)

Not PM-facing guardrails — prerequisites for the skill itself to work as designed:

- **Confluence write access** (via the Atlassian Rovo connector) to publish PRDs directly, per Process integration above.
- **Amplitude read access**, so Success metrics are grounded in real current performance rather than invented targets, so Scope Review's gap analysis has real data to reason from, and so the skill can look up the product's existing taxonomy (events, properties, metrics) before proposing new ones, per *Amplitude data taxonomy* above.
- **Confluence read access** to prior PRDs and product history, so Scope Review's competitive/technical/UX findings — and the "personalized to the product" requirement in the rubric — are grounded in what this team has actually built and learned, not generic commentary.

---

## Appendix: Sample PRDs (illustrative — dummy data)

Two fictional examples for the same app ("Focusly," a habit-tracking app): a small, single-feature PRD, and a larger PRD bundling several related features into one release. Both show the same skeleton — the second is simply fuller, with Scope and Experience grouped by sub-feature rather than a flat list, and demonstrates linking Figma at the requirement level where the file is large enough to need it.
