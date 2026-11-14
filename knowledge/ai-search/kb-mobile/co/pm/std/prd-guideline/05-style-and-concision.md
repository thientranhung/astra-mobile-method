# PRD Guideline and Template — Guardrails › Style and concision; Guardrails › Edge-case handling; Guardrails › Amplitude data taxonomy; Guardrails › AI-readability

> **Chuẩn CPO · Công ty · v1.0 · final · 2026-09-17 · phần 5/13**
> Nguồn: CPO, PRD Guideline & Template (Confluence PM), qua pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

### Style and concision

- Prose for narrative sections (Problem, Customer insights); bullets for lists (Requirements, Non-goals).
- Hard caps where they've proven necessary — e.g. Problem/Opportunity is one concise paragraph: not a single bullet point, not three paragraphs.
- Don't restate information already covered in another section.
- No unmeasurable language in Success metrics or Requirements ("should improve," "faster," "better") — replace with a number, a threshold, or a specific observable behavior.
- Requirements are direct, declarative statements of system behavior, not full user-story scaffolding ("As a ⟨user⟩, I want ⟨goal⟩, so that ⟨benefit⟩") — that repeats what Target audience and the Scope benefit paragraph already say.

### Edge-case handling

No dedicated "Edge Cases" section — a forced section like this tends to become either boilerplate padding or a false sense of coverage. Instead, while drafting, run the standard checklist: error/empty states, permissions & roles, localization, accessibility, offline/degraded states, platform differences, rollback. Only the items that actually changed a decision get written down — as a Scope inclusion, a Non-goals exclusion, or a Technical Scope / Non-Functional Requirements constraint where the item is a system-level limit rather than a user-facing decision. The checklist is a drafting discipline, not a section to fill in for its own sake.

### Amplitude data taxonomy

Before naming a new event, property, or metric anywhere in the PRD (Success metrics, Instrumentation), check what already exists: the product's current Amplitude taxonomy, and the team's internally defined naming-convention best practices for it. Reuse an existing event, property, or metric wherever one already captures what's needed — a new near-duplicate (a second event for something already tracked, a metric that's a slight rewording of an existing one) fragments the data and breaks downstream analysis and dashboards. Only define something new when nothing existing covers it, and name it consistent with the established conventions (naming pattern, casing, tense).

If the internal naming-convention best-practices doc isn't available in a given session, say so explicitly in the PRD's FAQ / Decision log rather than guessing at conventions or inventing a plausible-looking one.

### AI-readability

- Consistent section names and order across every PRD, so a human or an AI coding agent can reliably find "Scope" or "Non-goals" without guessing.
- Requirement IDs (REQ-#) for unambiguous reference from Jira tickets, tests, a specific Figma frame, or an agent's own task breakdown.
- The metadata block surfaces status/ownership/links without parsing prose.
- Plain, literal language over hedged or clever phrasing — "the export must complete within 5 seconds for files under 10MB," not "exports should feel fast."
