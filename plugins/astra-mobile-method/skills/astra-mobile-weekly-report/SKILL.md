---
name: astra-mobile-weekly-report
description: >
  Generate a weekly analytics HTML report for a mobile app from Amplitude.
  Use this skill when the user says: "weekly report", "generate report", "report for <app>",
  "weekly analytics", or names an app and asks for a report. It reads the app's manifest,
  derives free/trial/premium segments from subscription events, measures feature usage,
  revenue and week-over-week movement, flags tracking breakage, and writes a self-contained
  HTML dashboard file.
argument-hint: "<app slug (optional — uses the active app's manifest)>"
---

# Weekly Analytics Report

> Reads `~~product analytics` (Amplitude). Revenue definitions follow [MEASURING-REVENUE.md](../../MEASURING-REVENUE.md).
>
> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

A weekly rhythm report: who is using the app, what is breaking, and where the money came from — in one self-contained HTML file the team can open without any tooling.


> **Every number in this skill's output carries a link to the query that produced it, or a label saying it was assumed.** See [EVIDENCE.md](../../EVIDENCE.md).

## Usage

```
/astra-mobile-weekly-report $ARGUMENTS
```

**When not to use:** for success rates broken down by device, model or any other entity the user acts on, use `/astra-mobile-outcome-breakdown` — it runs on the same weekly rhythm and answers a question this report does not ask. for a one-off deep baseline of an app you have not analysed before, use `/astra-mobile-first-product-analysis`. To investigate a specific decline this report surfaces, use `/astra-mobile-metric-investigation` — this skill spots the movement, that one explains it. For a recurring review against targets and OKRs rather than a shareable dashboard, use `/astra-mobile-metrics-review`.

## Workflow

### Step 0 — Load context, and fix the comparison window

Call `get_project_context`. You need:

- `analytics.amplitude.project_id` — which project to query
- `analytics.amplitude.revenue` — the revenue events and their gross/net properties
- **`analytics.migration`** — see the guard below
- `flows[]` — for flow labels and the Key Event card
- `figma.files[]` — first flow-bearing file's `file_key` builds "inspect screen" links: `https://figma.com/design/<file_key>/?node-id=<node_id>`. Flow-bearing means the label *contains* `all-in-one`, `onboarding`, `paywall` or `feature`; match on containment, since `/astra-mobile-project-init` merges duplicate-URL entries into labels like `onboarding+paywall`

**The migration guard — this report is where a migration does the most damage.** Step 5 flags any event dropping more than 30% week over week. During a tracking migration, every event still gaining coverage moves by more than that for reasons that have nothing to do with users, and the alert list fills with false positives until people stop reading it.

So: if `analytics.migration.status` is `in_progress`, **do not produce a week-over-week comparison whose earlier week starts before `client_plateau`.** Say so in the report header, name the earliest comparable week, and produce the current-week figures without deltas rather than deltas that are artefacts. If neither week is clear of the boundary, stop and say the report cannot be produced yet — a dashboard full of migration artefacts is worse than no dashboard, because it will be believed.

If the manifest has no analytics section, ask only for the Amplitude project id, offer to persist it with `save_project_context`, and tell the PM that `/astra-mobile-project-init <slug> fill` fixes it permanently.

### Step 1 — Set the date range

Default: the last 7 complete days, ending yesterday. Compare against the 7 days before that.

Never include today — a partial day reads as a collapse in every metric at once, which is the single most common false alarm in weekly reporting.

### Step 2 — Discover the taxonomy, don't assume it

Call `get_amp_taxonomy(action="events", projectId)` and `get_amp_taxonomy(action="properties")`. Two things come out of this:

**Event groups for the feature funnels.** Amplitude event names in a well-kept project share a leading noun — `Printer Setup Result`, `Printer Wifi Entered`, `Fax Sent`, `Subscription Renewed`. Group by that first word. This is derived from the project's actual taxonomy rather than guessed from Figma page names, which name screens and not events. Show the PM the groups you derived and let them correct the grouping; do not persist a guess.

**Which events are queryable at all.** `isQueryable` distinguishes events that exist in the tracking plan from events that have actually been seen. An event that is planned but never fired is a taxonomy finding, not a zero.

### Step 3 — Build the segments from behaviour

There is no `user_type` property to read. Define the three segments from subscription events, using behavioural segments, and state the definitions in the report so two weeks are comparable:

| Segment | Definition |
|---------|-----------|
| **Premium** | any of the revenue events in `analytics.amplitude.revenue` in the period |
| **Trial** | `Trial Started` in the period, and no revenue event |
| **Free** | active, and neither of the above |

Report each segment's size, its share of active users, and the week-over-week change in both.

### Step 4 — Query

Run these together where the tool allows:

**4a. Active users** — `_active` uniques, this week and last, plus the segment split from Step 3.

**First measure what `_active` contains.** Filter it to `version = (none)` and take the
share: those are users made active by server-side events who never opened the app. If the
share is material, `_active` is not the population you mean.

**Report the Key Event population as "active users".** That is the portfolio standard — the
data-governance playbook defines DAU/WAU/MAU as users who performed the Key Event in the
period and says explicitly that active users are *not* calculated from app opens. Report
`_active` and the entry event alongside it as reach, clearly labelled as such, so the drop
between the three is visible rather than hidden by whichever one got picked. *Seen on a real app: 61.8% of `_active` carried no app version, and a −12.8% weekly
"decline" was −4.6% among people who actually opened the app.* A headline drop that lives
in the no-version bucket is a subscription-base movement, not an engagement one, and it
must not travel into a deck as engagement.

**4b. Event volume** — top 30 events by unique users, this week and last. This feeds both the WoW table and the alerts in Step 5.

**4c. Feature groups** — for each group from Step 2, unique users and events per user, split by segment. Premium-versus-free usage of the same feature is the most decision-relevant cut in this report: a feature only free users touch is an acquisition surface, one only premium users touch is a retention surface, and they are funded differently.

**4d. Key Event** — if a flow carries `is_key_event: true`, its event's unique users and the activation rate (Key Event users ÷ active users). **Do not divide the Key Event by "active users"** — under the portfolio definition those are the same people, so the ratio is 1 by construction. The playbook's own metric is **install → first Key Event**, the install-to-Aha conversion rate; use that, or Key Event users over app openers if you want a within-app figure, and say which. Never divide by raw `_active`: the Key Event is client-side, so a denominator padded with users who never opened the app understates it by whatever the padding is. *On a real app the same week read 3.9% against `_active` and 8.6% against home-screen viewers, and neither was the playbook's metric.* If no flow is marked, emit one line — "No Key Event configured — run `/astra-mobile-project-init <slug> refresh`" — and skip the card rather than substituting a proxy.

**4e. Revenue** — gross and net for the week, from the revenue events, plus paying users and ARPPU for the week. Follow MEASURING-REVENUE.md: same window on both sides of the division, and check the currency question before summing. For an iOS app, add one line from `fetch_app_store_sales_report` (report_type `SALES`, frequency `WEEKLY`, `app_id` set — without it the figure is the whole team's) as a cross-check, labelled "proceeds per Apple Sales Reports"; if it and the analytics figure disagree by more than store commission and sales tax explain, say so (MEASURING-REVENUE.md, *Cross-check*).

**4f. Paywall placement** — group the paywall or purchase events by their `placement` property. This answers which surface actually produces trials, which is usually the most actionable single table in the report.

**4g. Funnel** — paywall viewed → trial started → converted, for the week and the week before.

### Step 5 — Tracking alerts

Compare 4b this week against last week, per event:

- dropped > 30% → 🔴 alert *(matches the alerting threshold in Lifecycle Marketing §8.2, which sets the same 30% week-over-week bar for campaign conversion — applied here to event volume)*
- dropped 15–30% → 🟡 warning
- was > 0 last week and is 0 this week → 🔴 critical, the event stopped firing
- appeared this week and not last → 🔵 info

**Three guards before anything reaches this list**, because a noisy alert list is an ignored alert list:

1. **The migration guard from Step 0.** If the comparison crosses `client_plateau`, there are no alerts to report — only artefacts.
2. **Small numbers.** An event that went from 12 users to 7 is not a 42% drop worth anyone's attention. Set a floor and state it.
3. **Release timing.** A drop that starts exactly at an app release is a release finding, not a tracking finding. Say which one you think it is.

### Step 6 — Feature funnels

For each group from Step 2, compute the group's entry → completion rate per segment, and sort by volume. Label each group with its flow page name from `flows[]` where a sensible match exists, and mark the Key Event flow. Where no match exists, use the group name — do not invent a mapping.

### Step 6b — Worst-performing entities

Only if the manifest has `analytics.amplitude.outcomes`. If it does not, omit the section
entirely — do not substitute a guess at what the app's outcome event might be.

**Follow `/astra-mobile-outcome-breakdown` Steps 0 → 3 and do not reimplement them here.** That procedure
carries four things a shorter version gets wrong, each of which has produced a wrong finding
on a real app:

- **Alias merging, with the check that the two labels behave alike.** Unmerged, one device
  splits across two rows at half its volume and drops below the floor. Merged carelessly, a
  label with zero successes is averaged into an unremarkable row.
- **Coverage stacking.** The group-by returns 12 values whatever limit you ask for, so one
  query is never the whole list — and a short result is not an empty tail.
- **Zero-success reconstruction.** An entity with attempts and no successes is absent from the
  success breakdown rather than present at zero. It is the most important row in the table and
  it only exists if you diff the two lists.
- **Ranking by failed attempts**, against the app's own average.

Then summarise: the broken group (no successes at all) first, then the top five by failed
attempts, each with its week-over-week move. State the coverage share you reached. Everything
below that — the full entity list, new value variants, the `known_entities` distinction between
a genuinely new device and one that only now crossed the floor — belongs to the full
`/astra-mobile-outcome-breakdown` run, and the section says so.

This is the one section that answers "what is failing" rather than "who is using it and where
the money came from", and it is here because a weekly meeting needs one document rather than
two. It is a summary with a link, not a second analysis.

### Step 7 — Generate HTML Report

**Build the report from `references/html-template.md`. Do not author a replacement.** Fill its
placeholders; add sections to it if the app needs them; do not compose a fresh page because a
different layout would suit the week better. A weekly report is read by the same people every
week, and its value comes partly from their knowing where to look — a page that is redesigned
each Monday costs them that, and costs you the ability to compare two weeks side by side.

The template is theme-aware, self-contained, and carries no external dependency, so the same
file serves the local copy and the published page. *The first published run authored its own
page instead and shipped with zero chart links; the template had been hardcoded dark, which
looks foreign inside a light-themed reader and gave a fair reason to abandon it. That reason
is gone.*

Before writing the file, check the output actually came from the template: it should contain
`bar-row`, `kpi-sub`, `section-title` and the `:root` token block. If it does not, you rebuilt
the page instead of filling it.

Then read back **every percentage in the page, captions included**, and check each one is
either derivable from two numbers printed beside it or carries its own chart link. The card
subtitles are where this fails — the headline number gets a link and the percentage justifying
it does not. *A published run stated "42% of `_active` never opened the app" on a card showing
neither figure; measured, it was 44.0%.* Print the two inputs, or drop the figure and keep the
sentence. See [EVIDENCE.md](../../EVIDENCE.md).

Populate all sections with real data:

**Core sections (always included):**
- Header: app name, Amplitude project id, date range, generation timestamp, manifest slug, and — when a migration is in progress — the boundary date and what it means for the deltas below
- **Key Event Health card** — from flow with `is_key_event=true` in manifest. Shows Key Event count this week, WoW delta, and an activation rate **whose denominator is stated on the card** — never Key Event users over active users, which under the portfolio definition is the same population divided by itself. See Step 4d. If no Key Event is set, show a one-line "🟡 No Key Event configured — run `/astra-mobile-project-init <slug> refresh`" and skip the card.
- Segment overview cards (free/trial/premium + WoW)
- Segment comparison chart + Events-per-user chart
- Feature funnel table — now labels each feature with its **flow page name** from manifest (e.g., `Paywall Viewed` → "Paywall" flow) and adds a ⭐ marker on features belonging to the Key Event flow
- **Worst-performing entities** (Step 6b) — only when `analytics.amplitude.outcomes` exists. Broken group first, then five rows ranked by failed attempts, with the coverage share stated and a pointer to the full `/astra-mobile-outcome-breakdown`
- WoW comparison table (top events)
- Tracking alerts — now **group alerts by flow** ("Onboarding flow: 2 events dropping") instead of flat list; Key Event flow alerts appear first with 🔴 priority badge

**Granular sections (more granular data — always state the data source and any instrumentation gap explicitly):**

1. **Paywall placement → Trial Started** (from 4g)
   - Table: `Placement | Trials | Users | Share %`
   - Sort by Trials desc
   - If data is empty because `placement` param is missing, render a placeholder card: "⚠️ App has not tagged `placement` param on `trial_started` — see query instructions in report footer"

2. **Feature → Trial Started** (from 4h)
   - Table: `Feature (Flow) | Trial-Triggering Sessions | Share %`
   - Small footnote: "Co-occurrence in same session as `trial_started`, not causal attribution"

3. **Top 3 Features — Trial Users** (from 4i)
   - Card with 3 feature rows: `Feature | Flow | Users | Events`

4. **Post-Purchase Retention — Top 3 Features** (from 4j)
   - 3 sub-cards side-by-side: "D7 after trial_converted", "D14", "D30"
   - Each sub-card lists top 3 features used by premium users in that cohort window
   - If cohort data is unavailable, note the instrumentation gap (missing `days_since_trial_converted` dimension) inside the sub-card with a gray placeholder

5. **Feature Drop Rate — Premium Users** (from 4k)
   - Table: `Feature (Flow) | Trial Users | Premium Users | Drop Rate | Flag`
   - Drop rate colored: 🔴 > 50% drop, 🟢 premium leans in, neutral otherwise
   - Sort by drop rate desc so heaviest drops appear first

**Report framing — use "more granular data" language throughout:**
- Section titles: "More granular: Paywall placement → trial" (not just "Paywall placement")
- Callout at top of report body: "This report includes more granular data: paywall placement attribution, feature-to-trial co-occurrence, trial feature engagement, post-purchase retention cohorts (D7/D14/D30), and premium drop rates per feature."

Save the file to the user's workspace folder as:
`[app-name]-weekly-[YYYY-MM-DD].html`

Where `[app-name]` is the kebab-case app display name and `[YYYY-MM-DD]` is this_week_end date.

**Then offer to publish it as a shareable page, and say what that changes.** This report has an
audience — it is written to be read by people who are not the PM — and a file on one machine
has to be attached to something before anyone sees it. A published page is a link.

**Publish the same file.** Not a page composed for the medium — the same HTML, which already
adapts to the reader's theme. Two renderings of one week's numbers drift apart, and the one
people forward is the one you controlled least.

Before publishing, count the chart links against the measured figures. *The first run of this
step shipped a published page with zero of them — in the one artefact built to be read by
people who cannot check the numbers any other way.* See [EVIDENCE.md](../../EVIDENCE.md).

- **Ask before publishing.** The report is a work product about the team's numbers; whether it
  leaves the PM's machine is their call, not the skill's.
- **One page per week, not one page updated weekly.** The filename already carries the date.
  A link that is overwritten every Monday destroys last week's report, which is the thing
  people go back to when a number looks wrong.
- **A re-run of a week already reported must state what changed, in the page.** Name the old
  value and the new one in the header, mark the superseded file with a one-line banner
  pointing here, and do not call the re-run a reproduction if you corrected something.
  *A v4 re-run fixed an unmeasured 42% to a measured 44.0% and headed the page "every figure
  reproduced v3 exactly" — the correction was announced in chat, which does not travel with
  the file.* See [EVIDENCE.md](../../EVIDENCE.md).
- **Say when a number is disputed or provisional, in the page.** A link travels further and
  lives longer than a file — it gets forwarded, bookmarked, and quoted months later. Anything
  the report itself flags as unverified must be visible in the page, not only in the chat.

The template is already self-contained and carries no external dependency, so it renders the
same as a local file and as a published page. Chart links open normally from either — see
`references/html-template.md`.

**Instrumentation Gap Footer (append if any granular section was skipped):**

Add a collapsed `<details>` block at the end of the report listing what the app needs to tag for next week's report to be complete. Example:

```
<details><summary>📋 Instrumentation gaps — improve next report</summary>
<ul>
  <li><code>trial_started</code> needs <code>placement</code> event param (for "paywall placement → trial" section)</li>
  <li>Every event needs <code>days_since_trial_converted</code> user property (for post-purchase cohort sections)</li>
</ul>
</details>
```

### Step 8 — Present Results

Show the report file to the user.

Then provide a 3-bullet text summary:
1. Most important metric change (biggest WoW movement)
2. Best performing segment insight
3. Top tracking alert (if any)

---

### Step 9 — Running this every week

A weekly report is a standing meeting input, so PMs ask to automate it. Whatever schedules the
run — a scheduled Claude Code routine, a calendar reminder, a person — **the run must name the
week explicitly, and the week must be Monday-to-Sunday.**

This is not a preference. An unattended run that asks for "the last 7 days" on a Monday morning
gets a Sunday-to-Saturday window, and a run that passes `interval: 7` against a non-Monday
boundary gets buckets anchored to the calendar rather than to the window — both produce a page
of numbers that look ordinary and are wrong. See the interval rule in
[EVIDENCE.md](../../EVIDENCE.md). An attended run has a PM who might notice; a scheduled one
does not, and the wrongness compounds because next week's comparison is against a bad baseline.

So a recurring run must:

- **Pass absolute dates**, not a relative range — the previous complete Monday–Sunday week,
  computed at run time in the project's timezone.
- **Skip and say so if the week is not closed.** Monday's run reports last week, never the
  week in progress.
- **Re-read the manifest each run.** Aliases, outcomes and Key Event definitions change; a
  schedule that caches them silently reports last month's taxonomy.
- **Not publish on its own.** Publishing is the PM's call every week, not once at setup — see
  the ask-before-publishing rule in Step 7. Generate the file, then let a person send it.
- **Say when a number is provisional.** Trial-to-paid does not mature inside the reporting
  week (median 2.67 days on Smart Printer). A scheduled Monday run will always read that step
  low; the page must flag it rather than let a meeting quote it.

If the environment cannot schedule a run, say so plainly instead of offering it. Do not offer
automation you cannot set up.

## Error Handling

- **Amplitude not reachable**: check the `~~product analytics` connector is configured (see CONNECTORS.md) and that `analytics.amplitude.project_id` in the manifest is the project you mean.
- **No manifest**: ask only for the Amplitude project id, generate the report, then offer `save_project_context` so the next run does not ask again.
- **No data returned for the period**: report "No data for this period" explicitly — never let an empty result render as a zero, which reads as a collapse.
- **Comparison window crosses `client_plateau`**: do not emit deltas or alerts. Report current-week figures only, name the earliest comparable week, and say why.
- **No revenue config**: skip the revenue and ARPPU sections and note that `/astra-mobile-project-init <slug> fill` discovers them; do not substitute list prices.
- **No Key Event set**: emit the one-line notice and skip the card. Do not substitute a proxy event — a made-up Key Event silently redefines the activation rate the whole report is read against.

---

## Language

Follow the plugin's language rule (`LANGUAGE.md`, and the `PM language` the session hook prints). Keep technical terms (event names, property IDs, dimension names) in English.
