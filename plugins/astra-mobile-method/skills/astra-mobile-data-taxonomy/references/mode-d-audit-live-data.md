# Mode D: Audit Live Data

> Read from `/astra-mobile-data-taxonomy` (SKILL.md § Workflow). The Template Structure, Naming Rules,
> Event Categories, the Amplitude QA and Next step in SKILL.md apply here too.

**Trigger:** `audit data` mode

When PM says "audit the data", "is the tracking healthy", or after any migration, SDK change, or release that touched instrumentation.

Mode C asks whether the spec matches the standard. **Mode D asks whether the data matches the spec** — and the two fail independently. A property can be named correctly, documented, approved, and empty on most of the events that carry it.

**Step 1 — Establish the window and the boundary**

Call `get_project_context`. If `analytics.migration` is present and `status` is `in_progress`, run the checks **after `client_plateau`** and again on the period before it. The comparison is the point: a defect that appears only on one side of the boundary is a migration artefact and needs a backfill decision, while one on both sides is a live bug.

**Step 1b — When an event's name doesn't tell you what it means, read the screen, not the data**

An event called `X Started` may fire when the user opens the X tab or when they begin an X job,
and those are different metrics wearing one name. Every rate built on it inherits the ambiguity,
and comparing two features whose `Started` events sit at different depths compares nothing.

Try the properties first: an event that carries the job's parameters (a recipient, a source, a
file) is a job event; one carrying only session-level context is probably a surface. If that is
inconclusive, **go to `~~design` and find the screen the event sits on.** The layout settles it
in a way no query can — a tab whose root screen *is* the compose form has no separate "started"
moment to instrument, so its entry event and its job event are the same event by construction.

> *Resolved this way on a real app: a fax `Started` event looked catastrophic at 2.96%
> start-to-preview. The fax tab's root screen turned out to be the composer itself, so the event
> was a surface event by position and a job event by name. The comparison feature instrumented
> the two separately, so the original matrix had been comparing one feature's surface against
> another's job. Re-anchored on a common surface, the ordering inverted.*

**One heuristic that sounds right and is not:** "surface events fire more times per user."
Measured on that app, the suspected surface event fired **1.38×** per user against a confirmed
surface event's **1.70×** — the wrong way round. Frequency reflects how often people revisit a
screen, not how deep the screen is. Record the negative when you test it, so the next run does
not spend the query.

**Step 2 — Value variants**

For each property that behaves like an enum, group events by it and list every distinct value with its count.

Flag values that differ only by spelling, case, separator or locale — `user_cancelled` / `user_canceled`, `iOS` / `ios`, `sign_up` / `signup`. These pass every naming rule in Mode C, because the *property* is named correctly; it is the *values* that split.

**This is the highest-severity check in Mode D**, because the failure is silent and directional: every chart filtered to one spelling quietly drops the other, and the loss looks like a decline rather than an error. Report the split as a share of total, and say which analyses are currently wrong because of it.

Fix in the analytics tool with a value merge where one is available, so history is repaired rather than only the future.

**Step 3 — Fill rate**

For each declared property, measure what share of its events actually carry it, and plot that share over time.

- **Uniformly low** → the property was specified but never implemented, or is only sent on some code paths. Find which.
- **Low early, high later** → added mid-flight. Everything before the change is unusable for any analysis that splits on it, and nobody will notice unless it is written down.
- **High early, low later** → it broke. This is the urgent shape.

State the fill rate next to any property a downstream skill relies on. A property populated on 14% of events does not divide a population; it selects a biased sixth of it.

**Step 4 — Declared vs firing**

`get_amp_taxonomy(action="events", projectId)` reports plan membership and ingestion as a `status` per event — `live` (in the plan and arriving), `unexpected` (arriving but never added to the plan), `blocked` (in the taxonomy but dropped at ingestion). Ask for `volume` and `lastSeen` in `fields` to tell "declared, never fired" apart from "fired once, long ago". The three findings:

- **Declared, never fired** — specified and not implemented, or implemented and broken. Every plan built on it is waiting on work nobody scheduled.
- **Firing, not declared** (`unexpected`) — shipping events nobody reviewed. Occasionally a PII finding, always a sign the spec and the app have diverged. **Report the ratio, not the list.** A handful of unexpected events is normal drift; a taxonomy where nearly everything is unexpected means there is no governed plan at all, and saying that once is more useful than listing eighty events.
- **Blocked** — in the taxonomy and being discarded at ingestion. This is the quietest of the three: the event looks defined, dashboards built on it return nothing, and nobody connects the two. Check session events specifically, since blocking those silently disables every session-based metric.

Also read `lastSeen` per event. An event whose `lastSeen` is weeks old has stopped, and that belongs in Step 5 — but it is cheapest to spot here, in a list you already have.

**Step 4b — Identity stitching across sources**

If the app has more than one event source — an SDK plus a server-side store pipe — check they resolve to the same user, because a broken join silently caps every funnel that crosses the boundary.

**Measure it with a conversion window long enough for the behaviour, or you will find a defect that isn't there.** Take a pair that must connect — a subscriber who renewed has opened the app since — and give the funnel a window of weeks, not the one-day default. *Seen on a real app: the same pair returned 7.6% at the default and 89.6% at thirty days. The first number was reported as broken identity and propagated into three skills before a second run caught it.*

A genuinely low result at a generous window is identity, and then it is the most consequential defect in this mode: it breaks every cross-boundary funnel at once, silently, always downward. The fix is usually one line — set the analytics user id to the identifier the server pipe already sends, which subscription events normally carry as an account token.

A low result at the default window is a window problem. Rule that out first; it is cheaper and far more common.

**Step 5 — Breaks over time**

For the events and properties the app's key metrics rest on, plot volume daily and look for step changes, cliffs, and events that stop.

Separate the three causes before reporting, because they lead to different people: a migration boundary (expected, and `analytics.migration` should already name it), an app release (check the date against release history), and a genuine break (neither of the above).

**Step 6 — Output**

```markdown
# Live Data Audit: [App]

**Window:** [range] · **Migration boundary:** [client_plateau, or none]

## Blocked analyses — ranked by what they cost
| Missing | Blocked | Skills | Question it stops |
_From `blocked_analyses` in the manifest, sorted by `hit_count` descending. This is the
only section here whose priority is measured rather than judged: a gap that has stopped six
analyses outranks one that has stopped one, whatever either looks like in isolation. If the
list is empty, say so — and note that empty may mean nothing is blocked or may mean nothing
has been recorded yet._

## Value variants — fix first
| Property | Values that should be one | Split | Analyses currently wrong |

## Fill rate
| Property | Fill % | Shape over time | Who depends on it |

## Declared but never fired
| Event | In plan since | Owner |

## Firing but not declared
| Event | Volume | PII risk |

## Breaks
| Event | When | Migration / release / genuine |

## Healthy
[Checked and fine — so the next audit can see what was already confirmed]
```

**Step 7 — Next step**, by what the audit found:

- Value variants → merge in the analytics tool, then re-run any analysis that filtered on the affected property
- Property added mid-flight → record it in `analytics.migration.notes` via `/astra-mobile-setup <slug> fill`, so every later skill knows the data before that date cannot be split on it
- Declared but never fired → `/astra-mobile-sprint-planning`, it is engineering work
- A break that is neither migration nor release → `/astra-mobile-metric-investigation`

Otherwise: ask `/astra-mobile-help`.
