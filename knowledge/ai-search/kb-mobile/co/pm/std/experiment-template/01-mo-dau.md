# Experiment page — from the Experiments Template — Mở đầu

> **Chuẩn CPO · Công ty · v1.0 · review · 2026-11-10 · phần 1/2**
> Tóm tắt: Snapshot Experiments Template của CPO (Confluence, space PM), chưa đối chiếu với trang gốc: mười mục theo thứ tự gốc là Background, Hypothesis, Estimate, Targeting, Allocation, Expected start & end date, Variants, Expected impact, Results, Learnings. PM dùng khi viết trang thí nghiệm in-app; baseline KPI và bảng impact tách theo từng platform. Phần 'Toolkit additions' (Guardrail, điều kiện dừng sớm, link Amplitude) là của toolkit, không thuộc template của team.
> Nguồn: CPO, Experiments Template (Confluence PM), bản chụp chưa đối chiếu · Owner: anh Thiện

Snapshot of the CPO's *Experiments Template* (Confluence, space PM, page *Experiments Template*):
its ten sections, in its order, with its headings. Status and source: see the `experiment` entry in
[registry.yaml](../registry.yaml). The block after "Toolkit additions" is the toolkit's.

The template's sections, in its order, with its headings. The italic prompts are the template's;
answer each, don't reproduce it.

```markdown
## Background
<Why we want to run this experiment. Include baseline KPIs — per platform, each with its chart
link. Link the bet if this experiment belongs to one.>

## Hypothesis
Because <insight / learnings / data / evidence>, we believe that <doing this thing> will result in
<some change to this metric>.
**Confidence:** <level>, because <the reason — the template asks how confident we are>

## Estimate
<Effort to implement: who, how long. Flag a dependency on an app release — the variant can only
reach users on a build that reads the payload.>

## Targeting
| **Parameters** | **Targeting details** |
| --- | --- |
| Where | <platforms; one experiment per platform — see Step 7> |
| Who | <audience, e.g. new users who install after launch> |
| When | <the point in the user's journey where they hit the change, and the launch date> |
| Size | <users per day reaching the surface, per platform — from Step 1> |

## Allocation
|   | **Overall traffic allocation** | **Baseline allocation** | **New variant allocation** |
| --- | --- | --- | --- |
| Phase 1 | <100%> | <50%> | <50%> |
<A row per phase if the allocation expands gradually, with what has to be true to move to the next.>

## Expected start & end date
<Start date, end date, and the reasoning from Step 3: required sample per variant, daily users,
days to reach significance.>

## Variants
**Baseline**
<What users see today. Screenshot, Figma link.>

**New variant**
<What changes. Screenshot, Figma link. One block per new variant.>

## Expected impact
<How the key metric(s) should move, and how we track it: owner, tool, frequency.>
|   | **Baseline (iOS)** | **New variant (iOS)** |
| --- | --- | --- |
| <key metric> | <baseline, linked> | <expected> |
<Same table for Android when it is targeted — the template's table is per platform.>

## Results
<Left empty — filled after the run by /astra-mobile-experiment-analysis.>

## Learnings
<Left empty — what we learned, how to iterate, next steps.>
```
