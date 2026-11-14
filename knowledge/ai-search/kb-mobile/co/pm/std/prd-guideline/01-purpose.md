# PRD Guideline and Template — Purpose; Principles; Applies across all three PRD-pipeline tracks; Template

> **Chuẩn CPO · Công ty · v1.0 · final · 2026-09-17 · phần 1/13**
> Tóm tắt: Tài liệu chuẩn của team về cách viết PRD (snapshot từ Confluence, space PM, 2026-09-17): một template và một bộ guardrail chung cho mọi PM, viết cho cả developer lẫn AI coding agent, áp dụng cho ba nguồn PRD (bet-derived, maintenance/urgent, experiment-derived). Khung gồm metadata block, Context, Scope (requirement REQ-# dạng khai báo), Technical Scope / Non-Functional Requirements, Non-goals, Experience, Launch plan, Instrumentation, FAQ / Decision log. PRD chỉ sang 'Ready for dev' sau một lượt review riêng theo PRD Quality Bar, khi không còn Blocking gap.
> Nguồn: CPO, PRD Guideline & Template (Confluence PM), qua pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

> **Fetched from Confluence 2026-09-17**, space `PM`, page `1510309889`, author Thomas Siegl, folder *Bets, requirements, roadmapping*. Confluence is authoritative — this copy is a snapshot for offline search. The companion review rubric ("PRD Quality Bar — Review Rubric") is not included here; it ships inside the `/write-prd` skill.

## Purpose

PMs have very different levels of PRD-writing experience, and heavy LLM use is amplifying rather than smoothing over the resulting inconsistency. This doc defines one template and one set of guardrails so that, regardless of who wrote it or which LLM helped:

1. PRDs come together fast, without adding process overhead.
2. PRDs are consistently structured and easy to follow — for developers, and increasingly for the AI coding agents working alongside them.
3. Important edge cases and user segments don't get missed, without turning the PRD into an exhaustive checklist.

## Principles

- **One skeleton, flexible depth.** Every PRD uses the same section structure. A section can be one line, or "N/A" — that's a complete answer, not a shortcut. Padding a thin section to look thorough fails the concision guardrail just as much as skipping it.
- **Written for two readers.** The developer, and the AI coding agent that may be drafting tickets, tests, or code from it. Structure that helps one usually helps the other.
- **Empowering, not exhaustive.** Provide context and rationale; don't try to enumerate every use case or edge case. (This is the "empowering product specs" model already in the team's PM library — more contextual information, less implementation information.)
- **Decisions are visible.** Anything cut, deferred, or overridden gets written down in the FAQ / Decision log, not silently dropped.
- **Same bar for everyone.** No junior/senior mode. Coaching on PRD quality is a human job (review conversations), not something the template or the skill does differently by seniority.

## Applies across all three PRD-pipeline tracks

Per the Rolling Pipeline notes, PRDs come from three feeder tracks: bet-derived (~70%, full-strength case), maintenance/urgent (reactive, often lighter), and experiment-derived (occasional). All three use this same template — a maintenance PRD is expected to come in thinner across most sections, not structured differently. The "Originating bet" field is left blank when there isn't one.

## Template
