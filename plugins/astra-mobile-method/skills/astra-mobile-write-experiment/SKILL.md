---
name: astra-mobile-write-experiment
description: Write an experiment page in the team's Experiments Template — Background, Hypothesis, Estimate, Targeting, Allocation, Expected start & end date, Variants, Expected impact, Results, Learnings — then, if the PM wants, save the experiment in Amplitude Experiment from that page, one per platform — for onboarding and paywall reusing the surface's existing experiment and feature flag, and keeping both — never started. Asks what it needs before drafting and reviews the draft in a separate pass. Use when planning an onboarding, paywall or feature A/B test, or when an experiment page already exists and needs creating in Amplitude.
argument-hint: "<experiment idea>  |  setup <experiment page or spec>  |  review <experiment page>"
---

# Write Experiment

> Based on team document: **Experiments Template** (Confluence, space PM, owned by the CPO). The
> Amplitude setup in Step 7 follows the team's Amplitude Experiment setup skill (v2) —
> the team's conventions, not the template's.

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).
>
> **This skill asks before it drafts, and reviews the draft after it writes it.** Both are
> non-negotiable — see [CHALLENGE.md](../../CHALLENGE.md).
>
> **Every number in this skill's output carries a link to the query that produced it, or a label saying it was assumed.** See [EVIDENCE.md](../../EVIDENCE.md).

**The source for the page is the CPO's *Experiments Template*** — its ten sections, in its order,
with its headings. Anything this skill asks for beyond the template is labelled as the toolkit's
where it appears. Experiment pages already in Confluence were written before or around the
template, each to its author's taste, and are not a second source: don't copy their shape or
phrasing.

**This skill names Amplitude directly** instead of `~~product analytics`. Creating an experiment
needs Amplitude Experiment's own API (deployments, flags, variants, payloads); no other analytics
connector has an equivalent. Drafting the page (Steps 0–6) works without it.

## Usage

```
/astra-mobile-write-experiment $ARGUMENTS                 # draft the page, then offer the Amplitude setup
/astra-mobile-write-experiment setup <page or spec>       # the page exists — set it up in Amplitude only
/astra-mobile-write-experiment review <page>              # review someone's page against the template
```

**When not to use:** a quarterly product effort — a new feature, a growth mechanism, a new app —
is a bet: `/astra-mobile-write-bet`. Something to build to a spec is `/astra-mobile-write-prd`. Once the experiment has run,
`/astra-mobile-experiment-analysis` reads the result and fills **Results** and **Learnings**.

## Where an experiment sits

From *Bets and Roadmapping v2*: continuous improvements to onboarding and paywall performance run
as a parallel **experimentation backlog** — cheap to run, easy to kill, prioritized weekly — next
to the 1–3 quarterly bets. This skill writes the units of that backlog. A bet may also include
experiments; link the bet from **Background** when it does.

## Workflow

### 0. Load context

Call `get_project_context` for the app (`active_app: <slug>` from the session context):

- `analytics.amplitude.project_id` — where the baseline, the metrics and the experiment live.
  Never guess a project ID; if the manifest has none, `get_amplitude_context` lists the
  accessible projects — ask the PM which one, and offer to save it with `save_project_context`.
- `analytics.amplitude.revenue`, `monetization` — the inputs to revenue metrics such as ARPU and
  ARPPU, measured as [MEASURING-REVENUE.md](../../MEASURING-REVENUE.md) defines them
- `flows[]`, `figma` — the surface under test and where its designs are
- `metrics_targets`, `okrs` — what the experiment's key metric ladders up to
- `team.pm`, `team.confluence_space`, `team.jira_project` — owner, where the page lives, the ticket

If no manifest exists, say once that the baseline will have to come from the PM, then proceed.

### 1. Gather before you ask

If **Amplitude** is connected:

- the **baseline** of the key metric on the surface under test, split iOS / Android — the
  template's *Background* asks for baseline KPIs, and its *Expected impact* table is per platform
- daily traffic reaching that surface — the input to *Size* and to *Expected start & end date*
- past experiments on the same surface: `search_amp_entities` with entity type `EXPERIMENT`, then
  `use_amp_experiments` action "get". A test someone already ran is the first thing a reviewer asks
  about.

If **~~knowledge base** is connected: research and earlier learnings on the surface.
If **~~design** is connected: the Figma frames for each variant — the template asks for
screenshots and Figma links.

If a category you need is not connected, name the gap once and proceed from what the PM provides.

### 2. Ask the PM — the questions that change the page

**Do not draft yet.** Ask by [CHALLENGE.md § 1](../../CHALLENGE.md#1-ask-before-drafting): one batch, a recommended answer for each question, at most two rounds, an **Assumptions** block if the PM says "just draft it". Skip anything Steps 0 and 1 already answered. The questions that change the page:

1. **What insight is this built on, and how confident are you?** The template's hypothesis starts
   from *"Because <some insight/learnings/data/evidence we have>"* and ends by asking for
   confidence.
2. **What changes in each variant, and where are the designs?** *Variants* asks for a description
   of baseline and each new variant, with screenshots and Figma links.
3. **Which platforms, which users, from when?** *Targeting* asks Where, Who, When and Size.
4. **Which metric moves, by how much — and who checks it, in which tool, how often?** *Expected
   impact* asks all of it, including the owner.
5. **What does it take to build?** *Estimate* asks for the effort to implement.
6. **Even split from day one, or phased?** *Allocation* asks whether the allocation expands
   gradually.


### 3. Size it

The template asks *"how long do we believe it will have to run to reach statistical
significance"*. Answer it with a number:

- Daily users reaching the surface per platform × allocation to each variant → users per variant
  per day.
- The sample each variant needs to detect the expected impact at the baseline rate — the standard
  two-proportion approximation, with its inputs shown (`analyze_ab_test` reads results, it does
  not plan). Once Step 7 has created the experiment, Amplitude's own duration estimate is the
  check on this number.
- Days = required sample ÷ daily users per variant, rounded up to whole weeks so each variant sees
  every weekday (the toolkit's rule, not the template's).

If the duration is longer than the team would wait, say so now — the levers are a larger expected
impact, a higher-traffic surface, or fewer variants — rather than writing an end date that won't
reach significance.

### 4. Draft the page

Read the `experiment` entry in [standards/registry.yaml](../../standards/registry.yaml), then draft
in [standards/experiment/template.md](../../standards/experiment/template.md) — the template's
sections in its order with its headings, then the toolkit additions below a separator. The italic
prompts are the template's; answer each, don't reproduce it.

### 5. Review pass

A **distinct pass** on the finished draft. There is no CPO rubric for experiments, so the checks
are the template's own prompts, read as requirements — each **Pass**, **Blocking gap** or
**Advisory gap**, citing the line that earned it:

| # | Check (from the template's prompt) | Gap if missing |
|---|---|---|
| 1 | *Background* includes baseline KPIs | Blocking |
| 2 | *Hypothesis* has all three parts — the insight, the change, the metric that moves — and a confidence | Blocking |
| 3 | *Targeting* fills Where, Who, When and Size | Blocking |
| 4 | *Allocation* sums to 100% per phase, and says whether it expands | Blocking |
| 5 | *Expected start & end date* says how long it needs to reach significance | Blocking |
| 6 | *Variants* describes baseline and each new variant, with screenshots or Figma links | Advisory |
| 7 | *Expected impact* names the owner, the tool and the frequency of checking | Advisory |
| 8 | *Estimate* says what effort implementing it takes | Advisory |

Before the checks, read the draft once for claims that argue against their own numbers — a
duration that can't reach significance at the traffic in *Size*, an expected impact larger than
anything the surface has moved before, a "new users" audience with an existing-user metric.

The table is the toolkit's reading of the template, not the CPO's rubric; say so if asked.

In `review` mode the run starts here, on a page the PM points at. Do Steps 0 and 1 for context,
run this pass, and stop. Don't rewrite another PM's page unless they ask.

### 6. Resolve, then place it

Every Blocking gap ends as **Fixed**, **Overridden** (the PM's one-line reason written into the
page), or **Open**. A page with an open Blocking gap doesn't go to Step 7.

File it by the steps in
[standards/README.md § Filing a document](../../standards/README.md#filing-a-document) with type
`experiment`. *Targeting* picks the subfolder: `ios` or `android`. The template keeps both
platforms on one page, so for a test on both, ask the PM which folder it goes in. Don't split the page.
The surface under test picks the area folder from the entry's `areas` (onboarding, paywall, feature,
product page, ads), e.g. an Android paywall test goes in `4.2 Android Experiments › [Android] Paywall`.
If the test fits none of them, ask the PM.

### 7. Setup in Amplitude

Only when the PM says yes, and from the reviewed page — not from a fresh set of answers.
`/astra-mobile-write-experiment setup <page>` runs Step 5 on the given page first; an open Blocking gap
stops it there, as in Step 6.

**Save, never run** (the toolkit's rule). This step only creates an experiment or adds variants
to an existing one — and, for onboarding and paywall, the same on the surface's feature flag.
It never enables a flag or an experiment, never restarts one that has ended, and never changes
what users are served by one that is already enabled. Starting, restarting and rolling out are
the PM's, in Amplitude, once dev confirms the build reads the payload. If the PM asks to launch
from here, say so and give the link.

**Conventions** — from the team's Amplitude Experiment setup skill, not the template:

- **One experiment per platform.** Never mix iOS and Android. Each platform has its own
  deployment: `use_amp_flags` action "list_deployments", which lists every project's
  deployments: keep the rows whose `projectId` is this app's and whose label is exactly `ios` or
  `android` — a project can also carry test deployments such as `ios-test`. Never use a
  deployment from another project.
- **Key:** `{product}-{surface}-{test-name}-v{N}-{platform}`, lowercase with hyphens, matching
  `^[a-z0-9-_]+$` — e.g. `dmv-onboarding-long-survey-v3-ios`. Take the product prefix from the
  app's existing experiment keys (`search_amp_entities`, entity type `EXPERIMENT`; the key is the
  result's `definition`). Older keys predate the convention — `paywall_test_motor_aos`,
  `onboarding-test-v1` — so use only keys already in this shape; ask the PM if there are none.
- **Name:** `[iOS] {test-name}` / `[Android] {test-name}`.
- **Variants:** the variant key and JSON payload exactly as the PM gives them for each variant,
  baseline first — e.g. key `dmv_long_survey_v3`, payload `{"onboarding-id": "dmv_long_survey_v3"}`.
  Keys use letters, numbers, hyphens and underscores, and can't be `off`. Never invent a key or a
  payload: dev builds the app to read exactly these. Pass each as `{key, name: key, payload}`.
- **Evaluation:** remote. **Bucketing:** `amplitude_id` (omit `bucketingKey` to get it).
- **Targeting:** a segment on the user property `first_seen >= <unix seconds at launch>`, so only
  users who arrive after launch are enrolled; **All Other Users** at 0%. The condition is
  `{type: "property", prop: "first_seen", prop_type: "user", op: "greater or equal", values:
  ["<seconds>"]}`. `first_seen` is a targeting property Amplitude Experiment provides; it is not in
  the project's taxonomy, so a taxonomy lookup finding nothing is expected, not a reason to stop.
  Compute the timestamp for the launch
  date, not for today, and tell the PM it must be refreshed if launch slips.
- **Allocation:** the segment's percentage and rollout weights come from the page's *Allocation*
  Phase 1 row — even weights only when the page says so. Later phases are a flag update when the
  PM moves to them.
- **Old builds:** if builds already in users' hands don't read the payload, add an app-version
  condition (`version greater than or equal to`) to the segment.

**Onboarding and paywall: reuse first, and always both** (the toolkit's rule). Per platform,
these surfaces have two things in Amplitude: a **feature flag** — type `release`, e.g.
`dmv-onboarding-ios` — that carries every variant the app can render and serves the current
winner, and an **experiment** that tests some of them. Every
variant on the page ends up in both: in the experiment to be tested, in the flag to be rolled
out when it wins. Other surfaces skip this and get a new experiment, as under **Create**.

1. **Find what exists.** `search_amp_entities`, entity types `FLAG` and `EXPERIMENT`, the surface
   as the query, `appIds` this project; then `use_amp_flags` action "get" on each candidate —
   its `type`, `enabled`, `deployments`, `variants` and rollout decide the rest. Keep only those
   on this platform's deployment alone; one carrying both platforms predates the conventions and
   isn't reused.
2. **Feature flag.** The flag the app reads for this surface is the `release` flag on this
   platform's deployment whose variants carry the same payload field as the page's (e.g.
   `onboarding-id`, `paywall-id`) — whatever its key: some apps' flags predate the naming, such
   as `paywall-id-by-placement-ios`. Exactly one → add the variants it lacks (item 4). Several,
   or the surface's payload served only by an experiment → ask the PM which one the app reads.
   None → create it with `use_amp_flags` action "create": key `{product}-{surface}-{platform}`,
   name `[iOS] {key}` / `[Android] {key}`, the page's variants baseline first, that platform's
   deployment, `evaluationMode: remote`, `enabled: false` — and list its key as an open item,
   since dev has to build the app to read it.
3. **Experiment.** Reuse one on this surface and platform that is **not enabled** and whose
   variants include the page's baseline with the same key and payload. Several → list them and
   ask the PM which. Only an enabled one → leave it alone, since adding a variant changes the
   split for users already enrolled, and create a new one (`v{N+1}`) — an open item: it can't
   start until the running one ends, or users get two answers for the same payload field. None →
   create one.
4. **Adding a variant**, to the flag or the experiment: `use_amp_flags` action "update",
   `variants.create` with `{key, name: key, payload}` exactly as on the page. On the flag, pass
   `rolloutWeights` in the same call — the current weights unchanged plus each new key at 0 — so
   nobody is served it, now or when the flag is next enabled, until the PM rolls it out; leave
   `percentage`, `targetSegments` and `flagConfig` out. A key that already exists with a different payload: stop and ask — never
   overwrite a payload users may be served. Then "get" and diff against the state before: only
   the new variants may differ. If anything else moved, put the earlier values back and say so.
5. **A reused experiment** is disabled, so it is then saved to the page: Phase 1 weights over
   the page's variants, the others at 0 (not deleted — they carry its history); the `first_seen`
   segment for this launch date (`targetSegments` replaces what's there — note the old segments
   in the hand-off); `flagConfig.description` set to this page's hypothesis and link; the page
   and ticket in `links`. `use_amp_experiments` action "update" replaces the whole metric set, so
   pass the existing metrics plus any of the page's primary and guardrail that are missing. Then
   check it as in **Create** item 3.

**Metrics.** Resolve IDs with `search_amp_entities` (entity type `METRIC`) and confirm each with
`use_amplitude_metrics` action "get_metrics" before attaching; metric IDs are per project. If a
metric the page needs doesn't exist, create it with `use_amplitude_metrics` action "create_metric"
(`isExperimentMetric: true`) after the PM confirms its definition.

- **Primary** (index 0, `recommendation: true`): the page's key metric — for onboarding usually
  onboarding completion or purchase, for paywalls purchase or ARPU.
- **Secondary:** the other metrics in *Expected impact*.
- **Guardrail:** crash-free rate, with `metricGoalType: guardrail`. Set as a success metric, a
  crash-rate change can read as a win.
- Set `minDetectableEffect` on the primary to the expected impact from the page. The default 0.02
  is usually too small to plan from.

**Create**, per platform, when there is no experiment to reuse:

1. `use_amp_experiments` action "create": `projectIds`, `key`, `name`, `description` (the
   hypothesis, plus the page link), `variants`, `deploymentIds` (that platform's only),
   `evaluationMode: remote`, `projectMetrics`, and `proxyExposureEvent` — the event where users
   first hit the tested surface, found with `search_amp_data_taxonomy`. Don't guess an event name
   and don't ask the PM; if no clear event exists, leave it out and list it as an open item, since
   the duration estimate then falls back to Any Active Event and overstates the time needed.
2. `use_amp_flags` action "update" on the new experiment's flag — `flagId` is the experiment ID
   the create call returned: `targetSegments` (the
   `first_seen` segment with its percentage and `rolloutWeights`), `percentage: 0`, and `links`
   (the page, the Jira ticket).
3. `use_amp_experiments` action "get", and diff what came back against the conventions: one
   deployment, remote, variant keys and payloads exactly as given, weights as the page's Phase 1,
   segment present, metric order, guardrail set.

**Leave it disabled**, and leave an enabled flag serving what it served. Starting the
experiment enrolls real users; the PM starts it in Amplitude.

### 8. Hand off

Give, without narrating the steps:

- the page link, and per platform the Amplitude experiment link and — for onboarding and
  paywall — the feature flag link, each marked **created** or **reused**, with the variants added
- a short spec block per platform: key, variants (key + payload), deployment, targeting, split,
  primary and guardrail metrics, exposure event used
- the state: experiment disabled, flag's enabled state and rollout as before
- open items — the `first_seen` timestamp to refresh if launch slips, a missing exposure event,
  Amplitude's duration estimate against the page's end date, a new flag key dev has to wire, the
  segments a reused experiment had before, and for a reused experiment that has run before: its
  analysis window starts at this launch date

Close with the reminder block from [CHALLENGE.md](../../CHALLENGE.md), filled in for this
experiment: the claim that would do the most damage if wrong, the number that was modelled
rather than measured, and which parts came from the PM, which from a tool, and which the model
inferred.

Next: when the experiment has run, `/astra-mobile-experiment-analysis` on it, and paste its result into
**Results** and **Learnings**.

## Tips

- **The hypothesis is a sentence with three slots.** If one slot is vague, the result can't
  confirm or refute it.
- **Payloads are a contract with dev.** A key or payload the skill invented is a variant the app
  can't render.
- **The timestamp is set for the launch date.** An experiment created on Monday and launched on
  Thursday with a Monday timestamp enrolls three days of users the test wasn't meant to include.
