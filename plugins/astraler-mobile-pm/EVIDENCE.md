# Evidence

Every measured number a skill reports must be traceable to the query that produced it.

## Why this rule exists

A number in a PM's document gets read, quoted, and acted on. By the time it reaches a decision, nobody remembers where it came from — and there is no way to tell three things apart:

- a number that was **measured**
- a number that was **assumed**
- a number that was **invented**

The third is not hypothetical. A real run of `/astra-mobile-campaign-audit` named a messaging vendor that appears nowhere in the knowledge base, the manifest, or the app, and the recommendation built on it went one step from a stakeholder before anyone checked.

The second is more common and harder to spot, because it looks identical to the first. A real resolution rate reported as 54% came from an actual query — it was simply the wrong arithmetic on the right data, and no reader could have known.

A link fixes both, and the second one specifically: opening the chart shows the *definition*, not just the result. A wrong denominator is visible there and invisible in prose.

## The rule

**Every figure that came from a query carries a link to that query.** Every figure that did not is labelled as an assumption, next to it — in the same sentence in chat, in the same row in a table.

**In a document a person reads, the attribution is short and it comes last**: `67.1% — Amplitude, 10-16/08/2026`, `8.2% — assumed, no cohort yet`. The window, the denominator and the parameters live in the chart the link opens; repeating them inside the sentence is what makes a paragraph unreadable, and a reader who wants them clicks. In chat, where there is no link to click, say more.

Ad-hoc queries return an edit id. Turn it into a link:

```
https://app.amplitude.com/analytics/<org>/chart/new/<chartEditId>
```

The org slug lives in the manifest at `analytics.amplitude.org_slug`. If it is unset, take it from the project URL that `get_amplitude_context` returns and offer to persist it — every skill needs it, and it never changes. Saved charts have their own ids and link the same way.

For a recurring report, save the charts once and reuse the links — a weekly report whose links change every week teaches people to stop clicking them.

## What this looks like in output

Put the link on the number, not in a footnote:

```markdown
| Model | Attempts | Success | Source |
|-------|----------|---------|--------|
| DeskJet 2800 | 4,374 | 24.9% | [chart](https://…/chart/new/rmu5ga91) |
| Canon 3700 | 1,819 | 0% | [attempts](…/rmu5ga91) · [successes](…/eci3yhxg) — absent from the second, which is the finding |
```

Two figures with different provenance never share a formatting style. If ARPPU was measured and the lift was assumed, the reader must be able to see that at a glance rather than by reading carefully.

## Three cases that need saying out loud

**A figure reconstructed from two queries** — like an entity with attempts and no successes, which no single query returns — cites both, and says which comparison produced it. This is the most valuable kind of finding and the least self-evident, so it needs the most explanation.

**A figure that could not be measured** is reported as unmeasurable, with what would have to change. Never substitute a plausible number to keep a table complete. An empty cell that says "not measurable — identity not stitched" is worth more than a filled one that is wrong.

> **A lesson goes where the next reader will look.** A measurement trap that would catch any
> skill belongs in this file; a fact about this app — a control with no traffic, an id that
> means two things, a table mid-rebuild — belongs in the manifest, as a `blocked_analyses`
> entry or a note, written with `update_project_context`. An assistant's private memory is
> neither: the next skill does not read it, another PM never sees it, and a fresh session
> starts without it. A run that says "noted in memory" has filed the lesson somewhere the
> toolkit cannot find.

> **Read the ledger before you report a gap as a discovery.** `blocked_analyses` in the
> manifest is the accumulated list, and a gap already on it is not news — it is the fifth
> occurrence of a known problem, which is a different and much stronger thing to say. Quote
> the `hit_count` and the skills that hit it. *A feature health check rediscovered "the core
> feature has no completion event" from scratch and reported it as a finding; the ledger
> already had it at four hits with that same skill named among them.*
>
> **A manifest loaded earlier in the session may be stale.** If anything could have written
> to it since — `/astra-mobile-project-init`, any skill calling `update_project_context`, another session —
> call `get_project_context` again rather than reusing the copy in context. Skipping "Step 0,
> already loaded" is a real saving on a read-only session and a silent correctness bug on any
> other, and the ledger is exactly the section that changes.
>
> **And record it, don't just report it.** A gap named in prose dies with the report, and the
> next skill rediscovers it from scratch — so the same missing event blocks analysis after
> analysis and nobody can say what it costs. **A gap in the tracker counts as much as one in
> analytics** — an unpopulated `fixVersion` makes release scope unqueryable, an empty
> story-point field makes velocity unmeasurable, and both blocked a skill on one project in
> consecutive runs. Read `blocked_analyses` in the manifest, then
> write with `update_project_context`: `{"blocked_analyses[+]": {...}}` to append a new gap
> with `hit_count: 1` and today's date, or `{"blocked_analyses[N].hit_count": n+1}` to
> increment one already there, adding your skill name. **Never write the whole list** —
> another run may have appended to it while you held your copy, and a full-list write
> discards precisely the entries the field exists to accumulate. That turns a recurring annoyance into a ranked backlog where the ranking is
> measured rather than argued. *One app had a missing print-success event block three separate
> analyses before there was anywhere to write it down.*

**A figure taken from the manifest** cites the manifest and the period it claims, not a chart. Those go stale, and the stamp is what lets a reader notice.

## The query's parameters are part of the number

A link makes a figure checkable. It does not make it right — a chart with a default nobody chose renders perfectly and answers a different question from the one asked. **State the parameters that could change the answer, next to the answer.**

These are the defaults in this stack that have produced wrong findings, each verified by measuring it:

**Funnel conversion window defaults to one day.** `conversionSeconds` is 86,400 unless set, and one day is shorter than most behaviour worth measuring — a multi-day trial, a renewal billed while the app is closed, a campaign with a 7-day KPI. The funnel returns near zero and near zero invites a dramatic explanation.

> Four wrong findings on one app came from this single unset parameter, across three separate analyses: a renewal-to-active funnel read 7.6% (89.6% at thirty days) and was reported as broken identity stitching; a trial-to-paid funnel read 4 of 32,593 (27.0% at thirty days) and was reported as the same defect; a billing-recovery rate read 12.9% (33.1% at seven days) and carried a $97k/month business case that is really about $29k. The third was independently "verified" by a second run that reproduced the default rather than questioning it.

**An interval larger than a day anchors buckets to the calendar, not to your window.**
`interval: 7` snaps to Monday, `interval: 30` snaps to the first of the month — and a bucket
that overlaps the edge of your range is returned **in full**. So a custom `start`/`end` that
is not already aligned to that boundary silently measures more days than you asked for, in a
result that looks completely normal.

> Verified on one app: `Printer Setup Result` filtered to one property value, `start`
> 2026-08-03 and `end` 2026-08-23. At `interval: 30` it returned **2,514**. At `interval: 1`
> the same window sums to **1,083**. A 132% overstatement, and the single bucket came back
> labelled `2026-08-01` — a date outside the requested range. The same trap, at `interval: 7`,
> inflated a refund share to ~6% when it was 4.5%. Two different analyses on one day.

**The tell is in the response**: the bucket's own start date is not the start date you asked
for. Check it. Then pick one of two fixes, and note they are not interchangeable:

- **Align the window** to the boundary the interval uses — Monday-to-Sunday weeks, whole
  calendar months. This is the only option for **uniques**, which cannot be summed across
  buckets.
- **Use `interval: 1` and sum the days.** Correct for **totals and sums**, which are additive.
- **For uniques over a window that will not align — a 3-day read, a 22–28 window — do not
  use a segmentation bucket at all.** A funnel's first-step count is unique users in exactly
  the range you asked for, with no calendar anchoring; a data table over the range does the
  same. This is the fix that works every time, and both runs that fell into the trap on this
  project climbed out with it.

Aligning also makes weekly reports comparable, which is a second reason to default to
Monday-aligned weeks and say so.

> The trap has now caught three separate runs on one app after the rule above was written,
> including a verification pass whose only job was to check someone else's numbers. The
> tell — a bucket dated outside the requested range — was in every response. Read the bucket
> date before the number.

**The cap of 12 is on SERIES, not on group-by values** — and series come from the event
list as well as from the breakdown. Verified twice: a group-by asking for 60 values returned
12, and a **fifteen-event query returned twelve, silently dropping the last three**. No
warning, no error, no truncation flag; the three that vanished were simply the ones at the
end of the list, regardless of their volume. So an entity list is never complete from one
query, and **a short result is not evidence the rest are empty**. Stack filtered queries and
state the coverage.

**Count the series you got back against the number you asked for.** That is the only
detection available, it takes one line, and without it a sweep across a project's events
reports on a subset while looking exhaustive. Keep any single query under twelve series and
batch beyond that.

**Never derive a missing-data rate by subtraction.** The cap makes the truncated tail
arithmetically indistinguishable from nulls, so `1 − (grouped sum ÷ ungrouped total)` reads
as "this property is unpopulated" when it means "this property has more than 12 values".
Measure it directly instead: filter the property to `(none)` and count. That is one query,
it is exact, and `(none)` is a real filter value rather than a row you have to find in a
breakdown.

> A data audit reported a device property missing on ~36% of events and, seeing no `(none)`
> row in the breakdown, concluded the platform was hiding nulls. Both halves were wrong. A
> group-by asking for 100 values returned 12, summing to 6,302 of 9,697 events — the missing
> 35% was the tail. The direct filter returned **207 events, 2.1%**, and `(none)` had simply
> ranked thirteenth. The finding then propagated: a later run inherited "coverage is 64%"
> and scoped its model table around a data-quality problem that did not exist.

The tell is that the two numbers come from **two different queries with different shapes**.
Any figure built by differencing one query against another needs both queries to cover the
same universe, and a capped group-by never does.

**A grouped query returns only groups that have the metric.** An entity with attempts and no successes is absent from the success breakdown rather than present at zero — which makes the most important row invisible. Reconstruct it by diffing the two lists.

**Say what the denominator counts — events or people.** A rate over events and a rate over
users are different metrics with the same name, and where an action can be retried they
diverge in a fixed direction: a failing user fires many events, a succeeding user fires one,
so the event-weighted rate is pulled down by the very population it describes. *One app's
setup success was 18.3% per attempt and 65.1% per person in the same week. The 18–19% figure
had reached three reports and was being read as the share of people who succeed.* Put the
unit in the sentence, every time.

**`_active` is not "people who used the app" once a server-side pipe writes events.**
Amplitude counts a user as active for any event on their timeline, and store-notification
events — renewals, billing issues, expiries — arrive for users who never opened anything.
Those users carry no app version, because nothing client-side ran to set one.

> On one app, somewhere between **43% and 62%** of weekly `_active` users were not generating
> in-app activity — 104,340 or 150,596 of 243,557, depending on which property you ask.
> Reporting `_active` as engagement overstated the population by 1.7–2.6×, and an activation
> rate computed the way that report computed it — Key Event users over `_active`, a formula
> since discredited on its own terms — read 3.9%, where the same week against people who
> actually opened the app was 8.6%.

**Two properties record a version and they answer different questions.** The **user** property
is set by the SDK and persists, so filtering it to `(none)` counts people whose profile has
*never* held a version — never opened the app at all. The **event** property records what
generated *this* event, so filtering it to `(none)` counts activity that did not come from the
client. The second is usually what you want when the question is "how much of `_active` is not
engagement", and it is the smaller number. Say which one you used: two runs on the same app
produced 150,596 and 104,340 for what sounded like the same figure, and read the gap as one of
them being wrong.

**Test it before using `_active` as any denominator**: count `_active` filtered to
`version = (none)` and take the share. If it is material, `_active` is not the population you
mean.

**And the replacement is the Key Event, not app opens.** The Data taxonomy & data governance
playbook sets this as the standard across the portfolio, in as many words:

> We also **use Key Events as the basis to measure user retention or daily/weekly/monthly
> active users**. For example, only users who have performed the Key Event in a week are
> considered as weekly active user and we only care about retention of performing the Key
> Events. **We do not calculate active users or retention purely based on opening the app.**

So there are three candidate denominators and only one of them is "active users": `_active`
(padded with people who never opened the app), the entry event (opened the app, which the
playbook explicitly rejects), and the **Key Event** (the standard). Pick deliberately and name
which one you used — an entry-event figure is a legitimate measure of reach, it is simply not
what "active users" means here.

The Key Event is often a union of several events, and the playbook says so — "Lesson
Completed" OR "Test Completed". A manifest field holding only one event cannot express it.

 Not across time buckets, and not across events: per-event unique counts are not a union, so they cannot be summed to a denominator, and dividing one by another is not a conversion rate.

**`get_amp_taxonomy(action="events")` reports each event's `status`** — `live`, `unexpected` or `blocked` — plus `volume` and `lastSeen` when asked for in `fields`. A listed event is not a firing one: a `blocked` event stays in the list with `volume` 0 and an old `lastSeen`. Read the status, not just the presence of a row.

When a result is surprising, suspect the parameters before the product. That ordering would have caught all four.

## Presence is not proof of current use

A property, a dataset or an event that exists tells you something was true once. It does not tell you it is true now, and the two are easy to conflate because the evidence looks identical.

**User properties are the worst offender.** Once set on a user they persist indefinitely, they are not re-set, and they carry no `lastSeen`. A property named after a vendor survives the vendor's removal in full, on every user who ever had it. A BigQuery dataset behaves the same way after its pipe is switched off.

> A messaging vendor was recorded as **CONFIRMED** in a manifest on the strength of two independent artefacts — a user property bearing its name, and a dataset bearing its name. The team had removed that vendor. Both artefacts were real; neither was current. The label was upgraded from "unidentified" to "confirmed" by evidence that could not have distinguished the two states.

**Ask what would look different if the thing had been removed.** If the answer is "nothing", the evidence cannot support a claim about the present, however solid it looks.

What does decay, and can be trusted: an event's `lastSeen`, and volume over time. Those distinguish live from dormant. Use them, and where the question is "is this tool currently deployed", accept that the team is the source of truth and the data is corroboration at best.

## Absence from one event is not absence from the product

The mirror of the rule above, and the more expensive of the two. An entity missing from a
breakdown tells you it is missing **from that event**. Two very different worlds produce
that same empty cell: nobody has one, or everybody who has one drops out before the event
fires.

**An outcome event can only carry entities that reached the outcome.** Group a result event
by the thing being acted on and you get the survivors — by construction. The entities that
fail earliest are the ones you most want to see, and they are precisely the ones that
cannot appear. So measure demand on the **earliest event that records the choice**, and
keep the outcome event for measuring success among those who got that far.

> A manifest recorded five printer brands as "absent from our data entirely". The list had
> been read off the setup-result event, which carries only HP and Canon. On the
> brand-selection event — the intent event — Brother and Epson together were **16.7% of all
> brand selections**. They were never absent; they were invisible in the wrong event. The
> claim then travelled: an activation audit built a European-market hypothesis on it, and a
> business case came within one query of pricing a release around a demand gap that did not
> exist.

**And no single grouped query can establish that anything is absent**, because the group-by
returns at most 12 values whatever limit you ask for. A brand ranked thirteenth looks
identical to a brand with no users. To claim a specific entity is absent, query for **that
value explicitly** — a filtered count over a stated window — and report the window with the
claim. Anything weaker is a claim about the query, not about the product.

## The event's definition is part of the number

A window can be homogeneous in instrumentation coverage and still be inhomogeneous in
meaning, because the event itself was redefined inside it. Renames, replacements, splits and
merges all do this, and none of them show up as the step change in volume that a migration
boundary produces — the new event simply starts where the old one stopped.

**Before building a finding on a step in a funnel, check the tracker for work that touched
those events.** A shipped ticket named for the event is the cheapest possible check and it
is decisive: a drop-off between two steps where the second step's event was replaced last
sprint is measuring the replacement.

> A business case sized an 11% activation uplift on the fall-off between two setup steps.
> A tracker search then found a completed ticket replacing the very event that formed the
> second step. The finding may still be real, but it could not be told apart from an
> instrumentation change, and that went into the memo as a blocking condition rather than a
> caveat.

Where an event's meaning did change, say so next to any number spanning the change, and
prefer a window that sits entirely on one side of it.

## Retracting a claim means finding every copy of it

A figure that turns out to be wrong is rarely stored once. It gets written where it was
measured, quoted in a note somewhere else, and folded into a hypothesis in a third place —
and correcting only the first leaves the manifest asserting both the correction and the
original, with nothing to tell a later reader which is current.

**A correction that leaves the wrong entry in place is not a correction** — the record then
asserts both, and the next reader has no way to tell which is current. In `blocked_analyses`,
remove the superseded entry with `blocked_analyses[-]` rather than appending a note saying it is
wrong. Select it by a phrase unique to it: a retraction usually quotes the claim it is
retracting, so the obvious selector matches both entries and the tool will refuse — which is the
guard working, not an obstacle. Narrow it and try again.

**When you retract something, search the manifest and the knowledge base for the claim's
words, not just its field.** Fix or delete every instance, including ones inside prose notes
and inside hypotheses that were built on it. A hypothesis whose premise has been retracted
is not merely untested — it is disproven, and it should say so rather than sit there waiting
to be picked up.

> The absence claim above was corrected in the outcome config and cleared from its field, in
> the same run that disproved it. The same claim, in the same manifest, remained asserted
> verbatim in a PM note twelve hundred lines further down.

**A dated report you cannot edit is the hardest copy to retract, and the easiest to forget.**
Reports are deliberately kept one-per-date so last week's page still exists when a number looks
wrong — which means a retracted figure keeps its own page, indefinitely, with nothing on it to
say so. Deleting the page is the wrong fix; it destroys the history the rule exists to protect.

So when a re-run corrects a figure that an earlier page of the *same period* already stated:

- **Say it in the new page**, in the header, naming the old value and the new one. The chat
  message where you explain the correction does not travel with the file; the header does.
- **Never describe the re-run as reproducing the earlier one** unless it did. A correction is
  not drift and does not belong in a rounding-difference footnote.
- **Mark the superseded page** with a one-line banner at the top pointing at the page that
  replaces it. One line, at the top, where someone who opens the old file will see it.

> A weekly re-run corrected an activation caption from an unmeasured **42%** to a measured
> **44.0%** — the right fix. Its header then read *"Every figure reproduced the previous run
> exactly."* Both statements were in the same file. The superseded page still asserts 42% today
> with nothing marking it stale, and it is the one a reader who bookmarked it will open.

## A tracker's "Done" category is not the same as done

This rule now lives in **[CONNECTORS.md](CONNECTORS.md)**, next to the tracker category it
applies to, because it reaches every skill that queries a `~~project tracker` — including the
ones that do not link this file. Read it there; do not restate it here. Two copies of a rule
drift, and the copy a skill happens to read is then the wrong one.

## A percentage you state must be traceable to numbers you showed

A report earns trust one number at a time, and a figure with no visible origin spends that
trust without replacing it. The failure is quiet: every headline number carries its link, and
then a supporting percentage appears in a caption with nothing behind it.

> Found in a published weekly report: an activation card showed `8,257 / 95,874` with a chart
> link, correctly warned **"never divide by raw `_active`"**, and justified the warning with
> **"42% of `_active` never opened the app."** Neither 42% nor its two inputs appeared anywhere
> on the card. Measured directly, `_active` was **212,577** against **119,105** unique app
> openers — **44.0%**. The warning was right and the number attached to it was not.

**Every percentage in the output must be either derivable from two numbers printed beside it,
or carry its own link.** If it is neither, print the two inputs, or delete the figure and keep
the sentence — the warning above works as *"a large share of `_active` never opens the app"*
and needs no number to land.

The tell: a percentage that appears only in prose, with no numerator and denominator nearby.
Rounded figures like "about 40%" are fine when the reader can see what they came from; the
problem is precision without provenance, because two decimal places invite quotation.

## A ratio of two independent counts is not a conversion rate

Dividing "users who did B" by "users who did A" measures conversion only if every user in the
numerator is also in the denominator. Two segmentation queries do not guarantee that. The
numerator quietly collects people who did B in this window after doing A in an earlier one —
they were never in the denominator, so the rate comes out above the truth, and it comes out
furthest above wherever a large earlier cohort exists: a launch, a campaign, a tracking ramp.

**Run it as a funnel, and say the conversion window.** A funnel ties the numerator to the same
users as the denominator; a ratio cannot, no matter how carefully the two queries are written.

> Measured the same week both ways. As a ratio of uniques, install→trial read **16.69%** on iOS
> and **6.60%** on Android. As a funnel over the identical dates it read **15.48%** and
> **6.06%** — every level about a point high. The direction survived exactly: iOS fell 2.38pp
> either way. But Android went from *"+0.18pp, drifting up"* to **flat to four decimals**
> (6.0629% → 6.0631%), and a decomposition had been built on the inflated levels.

The tell is that the numerator's event can happen to someone who never did the denominator's
event in that window at all. If you cannot state which population the numerator is drawn from,
it is a ratio and not a rate. Say which you ran, because the two are a point apart and only one
of them answers the question.

**Before deciding another number is wrong, reproduce its denominator's filters.** Two rates over
the same event, the same population and the same weeks can still be measuring different things,
and the disagreement looks like an error in the other party's work rather than a difference in
scope. Ask what the denominator was narrowed to before concluding anything.

> A verification pass measured paywall→paid for a flagged set of markets and got a much larger
> loss than the report it was checking — ~125 a week against ~81 — and wrote the correction into
> two documents that were about to be sent. The report had counted **onboarding** paywall views;
> the check had counted every placement, adding `reopen`, `limit`, `feature_gate` and `settings`
> — paywalls that flag does not control. Filtering to onboarding reproduced the report's
> denominator to the unit. The report was right. The correction was the error, and it had already
> been written into the documents.

The tell is a denominator that is bigger than the thing you are attributing the change to. If a
flag governs one surface, the loss it causes is measured on that surface; a wider denominator
charges it for movement elsewhere. Reproducing the other number exactly — not approximately — is
what tells you whether you are disagreeing or measuring something else.

## An analysis cannot reach further back than the data

Every comparison has a horizon, and it is the day the measurement started — not the day the
product started. A stack that went live this quarter cannot answer a year-over-year question,
cannot show a six-month cohort, and cannot tell you whether this month is normal for this month.
The queries will still return something: an empty overlay reads as a flat line, and a cohort
with no history reads as a cohort that churned.

**Read the coverage start from the manifest before designing a comparison, and confirm it
against the data.** Then say the horizon out loud in the output — "measurement began 13/07, so
this is week 3 of 3 comparable weeks" tells a reader more than any confidence label. When a
question needs more history than exists, answer the part that fits and name the part that does
not, rather than substituting a shorter window and hoping the shape is the same.

> Measured on a real project: the analytics implementation was six weeks old, three of those
> weeks post-ramp. Reports had been comparing week-over-week for a month without stating that
> only two such comparisons had ever been possible, and a seasonality question in the
> investigation playbook was asking for a year-over-year overlay that had nothing behind it.

The ramp is not the trend, either. While coverage is still growing, every metric rises on the
new stack and falls on the old one for reasons that have nothing to do with the product — so
the first comparable week is the first week *after* the plateau, not the first week with data.

## What you say you did must match what you did

A run that opens by announcing a broken tool, or a lost connection, or a permission it does not
have, has made a claim about its own state — and that claim gets read as fact and acted on. It
has to be true when written and reconciled before the end, because the reader cannot see which
calls actually succeeded and which did not.

> A skill opened with: *"the connection dropped, so I've lost the manifest tools and write
> access to your folder — I'll deliver the report here instead."* It then completed the run,
> wrote the report to that folder, appended to the manifest, and said so at the end without
> ever withdrawing the opening. Both statements sat in one message. A reader who stopped at the
> first would have gone looking for a file they were told did not exist.

**Do not announce a capability as lost until a call has actually failed** — a dropped connection
often recovers, and the tool you are about to need may work. If you do announce it and it then
works, say so plainly in the same message that reports the result: *"the connection came back —
the report did save, here."* One sentence.

The same applies to any degradation you flag mid-run: a query that was capped, a step you
skipped, a fallback you used. State it where the result is reported, not only where it happened,
because the summary is the part that gets forwarded.

## The check before publishing

Read back every number in the output and ask which of the three it is. If a number cannot be placed, it is the third kind — remove it, or measure it.

Do this on the **captions and caveats too**, not only the headline figures. A percentage inside
a sentence gets read back as prose rather than as a number, which is exactly how an unmeasured
one survives the check — see *"A percentage you state must be traceable to numbers you showed"*
above.

Anything a stakeholder might repeat in a meeting deserves this treatment specifically, because that is the number that will outlive the document.
