---
name: astra-mobile-sprint-planning
description: Plan a sprint — scope work, estimate capacity, set goals, and draft a sprint plan. Use when kicking off a new sprint, sizing a backlog against team availability (accounting for PTO and meetings), deciding what's P0 vs. stretch, or handling carryover from the last sprint.
argument-hint: "[sprint name or date range]"
---

# Sprint Planning

> Uses the `plan_sprint` MCP tool from PM Assistant for capacity planning, item selection, utilization %, and dependency warnings.
>
> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Plan a sprint by scoping work, estimating capacity, and setting clear goals.

## Usage

```
/astra-mobile-sprint-planning $ARGUMENTS
```

## How It Works

```
┌─────────────────────────────────────────────────────────────────┐
│                    SPRINT PLANNING                                 │
├─────────────────────────────────────────────────────────────────┤
│  STANDALONE (always works)                                       │
│  ✓ Define sprint goals and success criteria                     │
│  ✓ Estimate team capacity (accounting for PTO, meetings)        │
│  ✓ Scope and prioritize backlog items                           │
│  ✓ Identify dependencies and risks                              │
│  ✓ Generate sprint plan document                                │
├─────────────────────────────────────────────────────────────────┤
│  SUPERCHARGED (when you connect your tools)                      │
│  + Project tracker: Pull backlog, create sprint, assign items   │
│  + Calendar: Account for PTO and meetings in capacity           │
│  + Chat: Share sprint plan with the team                        │
└─────────────────────────────────────────────────────────────────┘
```

## What I Need From You

- **Team**: Who's on the team and their availability this sprint?
- **Sprint length**: How many days/weeks?
- **Backlog**: What's prioritized? (Pull from tracker, paste, or describe)
- **Carryover**: Anything unfinished from last sprint?
- **Dependencies**: Anything blocked on other teams?


**When not to use:** to decide what belongs in the plan at all, use `/astra-mobile-roadmap-update`. To specify one item properly, use `/astra-mobile-write-prd`. This skill fits already-agreed work to real capacity; it does not prioritise, and feeding it an unprioritised backlog produces a plan nobody agreed to.

## Workflow

### 1. Load team defaults from the manifest

Call `get_project_context` for the active app. If it returns team data, use it to pre-fill capacity so the PM doesn't re-type it:
- `team.velocity_points` → baseline capacity (story points per sprint)
- `team.sprint_duration_weeks` → sprint length
- `team.estimation_scale` → how items are sized (Fibonacci, T-shirt, hours)
- `team.jira_project` → which tracker project to pull the backlog from

Ask the PM only for what's missing or what changed this sprint (PTO, on-call, holidays).

### 2. Gather the backlog and true capacity

- If **~~project tracker** is connected, pull the prioritized backlog for this sprint, with each item's estimate and any blocking links. Otherwise ask the PM to paste or describe the prioritized items with estimates.
- **List the project's statuses and their categories first, and filter by status name.** Do not scope the backlog with `statusCategory != Done` — approval gates and QA holds are commonly categorised Done, so that filter silently drops them. *On a real project it returned 52 items while 54 more sat in "Waiting for Approval", categorised Done.* Report which statuses you counted as open. See [EVIDENCE.md](../../EVIDENCE.md).
- If **~~calendar** is connected, subtract PTO / holidays / large meetings from each person's available days to get true capacity (don't plan against raw velocity if the team is short days).

### 3. Compute the plan with `plan_sprint`

Call the `plan_sprint` tool with the gathered data — total available capacity (velocity adjusted for PTO/meetings), the one-sentence sprint goal, and the prioritized backlog items (each with an estimate, priority, and any dependencies). The tool returns:
- the **selected** sprint backlog — items that fit within capacity, in priority order
- **utilization %** (sprint load ÷ capacity) with an over/under-commit warning
- **dependency warnings** — items blocked by other items or teams
- **deferred** items that didn't fit

Let `plan_sprint` do the selection and capacity math — don't hand-pick items or eyeball utilization, so the numbers stay consistent across sprints.

### 4. Format the result

Render the tool output into the **Output** template below. Fold in any carryover the PM flagged, and surface deferred items explicitly so the team knows what was cut.

### 5. (Optional) Write back

- If **~~project tracker** is connected and the PM confirms, create/assign the sprint and move the selected items into it.
- If **~~chat** is connected, offer to share the final plan with the team.

## Output

```markdown
## Sprint Plan: [Sprint Name]
**Dates:** [Start] — [End] | **Team:** [X] engineers
**Sprint Goal:** [One clear sentence about what success looks like]

### Capacity
| Person | Available Days | Allocation | Notes |
|--------|---------------|------------|-------|
| [Name] | [X] of [Y] | [X] points/hours | [PTO, on-call, etc.] |
| **Total** | **[X]** | **[X] points** | |

### Sprint Backlog
| Priority | Item | Estimate | Owner | Dependencies |
|----------|------|----------|-------|--------------|
| P0 | [Must ship] | [X] pts | [Person] | [None / Blocked by X] |
| P1 | [Should ship] | [X] pts | [Person] | [None] |
| P2 | [Stretch] | [X] pts | [Person] | [None] |

### Planned Capacity: [X] points | Sprint Load: [X] points ([X]% of capacity)

### Risks
| Risk | Impact | Mitigation |
|------|--------|------------|
| [Risk] | [What happens] | [What to do] |

### Definition of Done
- [ ] Code reviewed and merged
- [ ] Tests passing
- [ ] Documentation updated (if applicable)
- [ ] Product sign-off

### Key Dates
| Date | Event |
|------|-------|
| [Date] | Sprint start |
| [Date] | Mid-sprint check-in |
| [Date] | Sprint end / Demo |
| [Date] | Retro |
```

## Tips

1. **Leave buffer** — Plan to 70-80% capacity. You will get interrupts.
2. **One clear sprint goal** — If you can't state it in one sentence, the sprint is unfocused.
3. **Identify stretch items** — Know what to cut if things take longer than expected.
4. **Carry over honestly** — If something didn't ship, understand why before re-committing.
