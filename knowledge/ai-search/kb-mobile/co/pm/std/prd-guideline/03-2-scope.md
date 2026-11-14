# PRD Guideline and Template — Template › 2. Scope; Template › 3. Technical Scope / Non-Functional Requirements

> **Chuẩn CPO · Công ty · v1.0 · final · 2026-09-17 · phần 3/13**
> Nguồn: CPO, PRD Guideline & Template (Confluence PM), qua pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

### 2. Scope

Open with one short paragraph stating the user benefit — the pain relieved or the gain created, using the pain-reliever / gain-creator language from the team's Value Proposition Design material. This is the one and only place benefit lives: not per requirement, not duplicated in Context. A single fixed location means anyone — or any coding agent — scanning a PRD always knows exactly where to look for it.

Then the numbered functional requirements — lightweight, only what's needed for this release, written as direct, declarative statements of system behavior rather than full user-story scaffolding ("As a ⟨user⟩, I want ⟨goal⟩, so that ⟨benefit⟩"). User stories repeat the persona and benefit that Target audience and the paragraph above already cover, and the "so that" clause doesn't fit requirements that aren't user-facing wants (a technical constraint, a boundary condition). When a PRD covers more than one persona, tag the actor briefly instead of writing a full user-story sentence — "REQ-3 (Admin): …".

- REQ-1: …
- REQ-2: …

If there's an idea for something beyond this release, list it under a lightweight **Later** bullet — an idea, not a commitment, so it doesn't need Scope-level detail. (This is separate from the bets pipeline's own Now/Next/Future — that's the portfolio-level view; this is just a PRD noting a follow-on idea it ran into while scoping.)

Requirement IDs exist so Jira tickets — and coding agents — can reference one requirement precisely; they're not an invitation to turn this into a formal clause-by-clause spec. One or two sentences per requirement. If a technical detail affects user experience or how a requirement behaves, note it directly under that requirement rather than in a separate section — keeping it with the requirement it affects is what keeps the two from drifting apart as the PRD gets revised.

### 3. Technical Scope / Non-Functional Requirements

Constraints and non-functional requirements that shape the feature but don't belong to one specific requirement: performance or latency targets, scale/load expectations, data storage and retention, security/privacy/compliance constraints, dependencies on other services and their limits (rate limits, SLAs), backwards-compatibility requirements, and platform-specific constraints. This is different from the technical detail called out under a single REQ above — that's a detail affecting how one requirement behaves; this section is for constraints that apply across the feature as a whole, or that a developer needs to know before scoping the work at all.

This section exists because scope- and UI-focused thinking tends to under-surface these constraints — write it with an engineer if they aren't obvious to the PM alone. "N/A" is a fine answer when there's genuinely nothing beyond what Scope already covers, but treat that as a conclusion to check for, not a default to reach for.
