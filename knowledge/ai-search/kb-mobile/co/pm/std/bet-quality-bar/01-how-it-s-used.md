# Bet Quality Bar — Review Rubric — How it's used; Severity guidance

> **Chuẩn · Công ty · v1.1 · review · 2026-09-29 · phần 1/5**
> Tóm tắt: Rubric review đi kèm Bets and Roadmapping v2: một lượt review riêng đọc lại bet đã viết xong trước khi bet được coi là vetted và vào 'Next' trong rolling pipeline. Gồm 8 Blocking check (đúng là bet, Header SMART theo outcome, điểm xuất phát, Expected Impact dựa trên model, Confidence có lý do, Effort cho PM/Designer/Developer, ICE tính đúng, một owner), 7 Advisory check và phần Critical review bốn lăng kính. Blocking gap phải sửa hoặc được PM override bằng một dòng lý do; v1 được CPO duyệt, check tự mâu thuẫn ở v1.1 do toolkit thêm.
> Nguồn: standards/bet/quality-bar.md (v1 CPO duyệt; v1.1 toolkit thêm, chưa trình CPO) · Owner: anh Thiện

Companion to **Bets and Roadmapping v2** (Confluence, space PM, folder *Bets, requirements, roadmapping*). This is the checklist the **distinct review pass** runs against before a bet candidate counts as vetted — ready to sit in **Next** in the rolling pipeline and be considered for the pre-work shortlist. It's kept as its own doc, like the PRD Quality Bar, so the bar can be tightened, loosened, or rebalanced without touching the bets doc or rebuilding the skill.

## How it's used

1. The PM drafts (or revises) a bet in the format from Bets and Roadmapping v2 — Header, Narrative, Owner.
2. A **separate review pass** — not a continuation of the drafting reasoning — reads the finished bet fresh: first against the checks below, then against the *Critical review* further down.
3. Each check and each Critical review gap comes back **Pass**, **Blocking gap**, or **Advisory gap**, pointing at the line in the bet that earned the verdict.
4. Blocking gaps must be fixed, or overridden by the PM with a one-line justification written into the bet, visible at pre-work and the Quarterly Bet Workshop.
5. Advisory gaps and coaching notes are surfaced but don't block.
6. A bet with no unresolved blocking gaps is vetted and belongs in **Next**. One that isn't vetted, or can't be scored yet, belongs in **Future** — which the bets doc defines as "not yet fully scoped or scored".

The review gate mirrors the PRD Quality Bar; Bets and Roadmapping v2 itself defines none for bets.

## Severity guidance

- **Blocking** = Leadership and PMs could not honestly compare this bet against other candidates at pre-work or the workshop, or the Weekly Business Review and End-of-Quarter Bet Review would have nothing concrete to measure it against.
- **Advisory** = would improve comparability, traceability, or the quality of the decision, but doesn't stop the bet being compared, selected, tracked, or reviewed.

Move a check between tiers, or add/remove checks, directly in this doc — the review pass always reads the current version.
