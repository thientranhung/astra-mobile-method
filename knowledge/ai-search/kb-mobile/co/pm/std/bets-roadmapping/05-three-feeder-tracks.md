# Bets and Roadmapping v2 — Three feeder tracks; How the two windows relate; PRD stages

> **Chuẩn CPO · Công ty · v2 · final · 2026-09-17 · phần 5/8**
> Nguồn: CPO, Bets and Roadmapping v2 (Confluence PM), qua pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

## Three feeder tracks

PRDs are fed from three tracks, not just selected bets:

| **Track** | **What it covers** |
| --- | --- |
| Bet-derived | A bet selected at the quarterly workshop (see Part 1) needs a PRD before it's ready for dev. This is the largest track. |
| Maintenance / unplanned | Hot fixes, customer feedback, and other urgent or unscheduled work that surfaces outside the quarterly cycle and needs a PRD to be built well rather than ad hoc. |
| Product (in-app) experiments | Onboarding, monetization, and other in-app experiments (see Part 1's continuous experimentation backlog) that sometimes warrant a PRD rather than a lightweight test spec. |

As a rough target, **~70% of PRD work is bet-derived**, in line with the ~70% of development capacity that bets occupy (see Part 1). When the three tracks compete for the same PM's time, the **CPO arbitrates**.

_PRD templates also differ by scope - including for bet-originating PRDs - and are tracked as a separate, ongoing workstream._

## How the two windows relate

The bets pipeline looks ~3 months ahead; the PRD window looks ~1.5 months ahead - half as far, and refreshed weekly rather than monthly. A bet enters the bets pipeline first; only once it's within reach of the PRD window does it get its own PRD. In short: a bet graduates from the 3-month bets pipeline into the 1.5-month PRD window when it's close enough to build that it's worth the thinking-through a PRD requires.

## PRD stages

| **Stage** | **What's true at this stage** |
| --- | --- |
| Identified | The need for a PRD is known (a bet was selected, an urgent issue surfaced, or an experiment needs one) but drafting hasn't started. |
| Drafting | A PM is actively writing the PRD, within the rolling 1.5-month window. |
| Ready for dev | The PRD is reviewed and complete enough to hand off. |
| Handed off | Development is underway or scheduled against the PRD. |
