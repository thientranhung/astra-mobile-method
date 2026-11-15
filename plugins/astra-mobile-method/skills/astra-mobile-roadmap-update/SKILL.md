---
name: astra-mobile-roadmap-update
description: Update, create, or reprioritize your product roadmap. Use when adding a new initiative and deciding what moves to make room, shifting priorities after new information comes in, moving timelines due to a dependency slip, or building a Now/Next/Later view from scratch.
argument-hint: "<update description>"
---

# Roadmap Update

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Update, create, or reprioritize a product roadmap.

> **Every number in this skill's output carries a link to the query that produced it, or a label saying it was assumed.** See [EVIDENCE.md](../../EVIDENCE.md).

## Usage

```
/astra-mobile-roadmap-update $ARGUMENTS
```

**When not to use:** to fit one sprint to capacity, use `/astra-mobile-sprint-planning`. To specify an initiative in detail, use `/astra-mobile-write-prd`. To draft or score a quarterly bet candidate for the rolling pipeline, use `/astra-mobile-write-bet`. RICE Reach should come from a `/astra-mobile-build-metric-tree` node rather than a guess.

## Workflow

### 1. Understand Current State

Ask by [CHALLENGE.md § 1](../../CHALLENGE.md#1-ask-before-drafting): first take what the manifest, the tools and earlier documents already say, then ask in one batch only the two to four things that would change this document, each with your recommended answer.

Call `get_project_context` first — anchor every roadmap decision to the manifest's current-quarter `okrs`, `team.north_star`, and `metrics_targets`, and use `team.jira_project` as the tracker project to pull from. A roadmap item that doesn't ladder up to an OKR or the North Star is a candidate to cut.

If **~~project tracker** is connected:
- Pull current roadmap items with their statuses, assignees, and dates
- Identify items that are overdue, at risk, or recently completed
- Surface any items without clear owners or dates

If no project management tool is connected:
- Ask the user to describe their current roadmap or paste/upload it
- Accept any format: list, table, spreadsheet, screenshot, or prose description

### 2. Determine the Operation

Ask what the user wants to do:

**Add item**: New feature, initiative, or work item to the roadmap
- Gather: name, description, priority, estimated effort, target timeframe, owner, dependencies
- Suggest where it fits based on current priorities and capacity

**Update status**: Change status of existing items
- Options: not started, in progress, at risk, blocked, completed, cut
- For "at risk" or "blocked": ask for the blocker and mitigation plan

**Reprioritize**: Change the order or priority of items
- Ask what changed (new information, strategy shift, resource change, customer feedback)
- Apply a prioritization framework if helpful — see **Prioritization** below for the team's rules on RICE and ICE
- Show before/after comparison

**Move timeline**: Shift dates for items
- Ask why (scope change, dependency slip, resource constraint)
- Identify downstream impacts on dependent items
- Flag items that move past hard deadlines

**Create new roadmap**: Build a roadmap from scratch
- Ask about timeframe (quarter, half, year)
- Ask about format preference (Now/Next/Later, quarterly columns, OKR-aligned)
- Gather the list of initiatives to include

### 3. Generate Roadmap Summary

Produce a roadmap view with:

#### Status Overview
Quick summary: X items in progress, Y completed this period, Z at risk.

#### Roadmap Items
For each item, show:
- Name and one-line description
- Status indicator (on track / at risk / blocked / completed / not started)
- Target timeframe or date
- Owner
- Key dependencies

Group items by:
- Timeframe (Now / Next / Later) or quarter, depending on format
- Or by theme/goal if the user prefers

#### Risks and Dependencies
- Items that are blocked or at risk, with details
- Cross-team dependencies and their status
- Items approaching hard deadlines

#### Changes This Update
If this is an update to an existing roadmap, summarize what changed:
- Items added, removed, or reprioritized
- Timeline shifts
- Status changes

### 4. Next step

One next step:

- The roadmap changed and people need to hear it → `/astra-mobile-stakeholder-update`, for the audience that asked.
- Items moved into Now → `/astra-mobile-sprint-planning`; if `~~project tracker` is connected, offer to update the ticket statuses.

Otherwise: ask `/astra-mobile-help`.

## Prioritization

Use whichever framework the PM asks for (RICE, MoSCoW, ICE, value vs effort). Two team rules:

- **RICE Reach is counted, not guessed.** A `/astra-mobile-build-metric-tree` node gives it directly. Otherwise state who the change touches as a rule ("users who hit the paywall from the editor"), turn that into a cohort, and read its size off `~~product analytics` for the period (in Amplitude: `use_amplitude_cohorts`, or `query_amplitude_data` with the segment applied). Confidence is 100% when Reach came from a cohort count and Impact from a past experiment, 50% when either was a guess.
- **ICE uses the same formula and scales as `/astra-mobile-write-bet`** (Impact × Confidence / Effort, each 1-10, Effort never 0), so a roadmap item and a quarterly bet candidate rank in one list.

## Output Format

Use a clear, scannable format. Tables work well for roadmap items. Use text status labels: **Done**, **On Track**, **At Risk**, **Blocked**, **Not Started**.

## Tips

- A roadmap is a communication tool, not a project plan. Keep it at the right altitude — themes and outcomes, not tasks.
- When reprioritizing, always ask what changed. Priority shifts should be driven by new information, not whim.
- Flag capacity issues early. If the roadmap has more work than the team can handle, say so.
- Dependencies are the biggest risk to roadmaps. Surface them explicitly.
- If the user asks to add something, always ask what comes off or moves. Roadmaps are zero-sum against capacity.
