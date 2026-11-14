# PRD Guideline and Template — Template › 4. Non-goals; Template › 5. Experience; Template › 6. Launch plan; Template › 7. Instrumentation; Template › 8. FAQ / Decision log; Guardrails; Guardrails › Depth

> **Chuẩn CPO · Công ty · v1.0 · final · 2026-09-17 · phần 4/13**
> Nguồn: CPO, PRD Guideline & Template (Confluence PM), qua pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

### 4. Non-goals

What's explicitly excluded from this feature, and why — one line each is enough. Two kinds of things land here: deliberate scope cuts (something considered but not built this time) and edge cases you decided not to support (see *Edge-case handling* below — e.g. "multi-day gaps are not covered by Streak Freeze; only a single missed day is repaired"). Skipping this section is a common failure mode, not a neutral omission: a PRD that only says what's included leaves the boundary open to interpretation, which is exactly what causes scope creep and rework once development starts.

### 5. Experience

Owned by design. If design hasn't started yet when the PRD is written, mark this section **TBD — owner: [name], expected: [date]** rather than leaving it blank or writing placeholder prose. Describe design goals and outcomes; let the designer own the how. Figma links go here — one link for the whole feature by default; link at the requirement or sub-feature level instead where the Figma file is large enough that a single link makes the right frame hard to find (see *Design linking* below).

### 6. Launch plan

Rollout approach (feature flags, A/B, beta, staged rollout, backwards compatibility) and a rough timeline.

### 7. Instrumentation

What needs to be tracked so the success metrics — and guardrails — are actually measurable after launch. If Context names a metric with no corresponding event here, the PRD isn't ready. Before naming new events or properties, check the product's existing Amplitude taxonomy and reuse what's already there — see *Amplitude data taxonomy* below.

### 8. FAQ / Decision log

Major decisions made while writing the PRD, and the rationale. This is also where a PM records an override of a flagged readiness-check gap: what was flagged, and why it's fine to ship anyway. Visible to the CPO on review.

## Guardrails

### Depth

No section is required to be long. "N/A" or one line is complete where a section doesn't apply. Bet-derived PRDs typically warrant full treatment of every section; maintenance/urgent and experiment-derived PRDs are usually lighter — same skeleton, thinner content, never a different template.
