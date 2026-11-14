# PRD Guideline and Template — Process integration; Readiness gate

> **Chuẩn CPO · Công ty · v1.0 · final · 2026-09-17 · phần 6/13**
> Nguồn: CPO, PRD Guideline & Template (Confluence PM), qua pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

## Process integration

- **Confluence** stays the home for the PRD itself, linked to the release. This isn't changing to Jira epics — Jira is a work-tracking unit, not a document, and Confluence is where the review/iteration loop below naturally happens (page history, comments).
- **Design linking:** Figma links live in the Experience section. Default to one link for the whole feature; where the file is large enough that a single link makes the relevant frame hard to find, link at the requirement or sub-feature level instead, referencing the REQ-ID so it's unambiguous. Don't split links out of habit — only when it actually helps someone navigate the file.
- **Jira linking:** tickets reference the specific REQ-ID(s) they implement (e.g. "Implements REQ-3"), not just the PRD page generally. This makes an uncovered requirement visible and gives an AI dev agent — or a human — a precise trace from doc to ticket to code.
- Where practical, the Confluence PRD page embeds Jira's live-status macro, so the doc reflects real build progress without manual syncing.

## Readiness gate

Every PRD moves through **Drafting → Ready for dev → Handed off** (the same stage names as the PRD Rolling Pipeline). "Ready for dev" is earned, not assumed — a **distinct review pass**, separate from drafting, checks the finished draft fresh against the PRD Quality Bar review rubric, the way a second reviewer would rather than the same reasoning that wrote it grading itself.

Beyond the structural checklist, the rubric also runs a deeper *Scope Review* — competitive, technical, and UX gap analysis on Scope specifically, since Scope is the core of the PRD, plus optional coaching notes for the PM that never block anything. Gaps come back tagged **Blocking** or **Advisory**. Blocking gaps must be fixed, or overridden by the PM with a one-line justification recorded in the FAQ / Decision log — visible for CPO review. Advisory gaps are suggestions, not blockers. A PRD only reaches Ready for dev, and only then reaches the CPO, once there are no unresolved blocking gaps. The gate stands in for a first read — not an extra step before one.
