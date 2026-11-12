# PRD Guideline and Template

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

### Metadata block (top of every PRD)

A short structured block, not prose — lets a human or a tool pull status/ownership/links without parsing paragraphs.

- **Status:** Drafting / Ready for dev / Handed off
- **Owner (PM):**
- **Originating bet:** link, or "N/A" if this didn't come from the bets pipeline
- **Target release:**
- **Design:** Figma link(s) — one link for the whole feature by default; per requirement or sub-feature where a large file makes that easier to navigate — see *Design linking* below
- **Related Jira:** epic/release link, once one exists

### 1. Context

- **Problem / Opportunity** — what's the problem, why it matters, who has it. This is the section most likely to be assumed rather than argued; state it explicitly and ground it in something concrete (data, a quote, a support trend), don't just assert it.
- **Target audience** — which users or segment this is for.
- **Customer insights** — synthesize the most relevant insights; a quote or two, not a transcript dump.
- **Competitive insights** — what comparable products do and how we differentiate. Optional — "N/A" if not relevant to this feature.
- **Success metrics** — a primary metric with a specific target, plus who's measuring it, where, and how often — e.g. "Install-to-paid conversion rate reaches 8%. Owner: Priya Nair (PM) — measured in Amplitude, reviewed weekly." A metric with no number is unmeasurable; a metric with no named owner, tool, and cadence won't actually get watched after launch. Add a guardrail metric where relevant (e.g. "NPS should not drop"). Before naming a new metric, check the product's existing Amplitude taxonomy — see *Amplitude data taxonomy* below; a metric that's a near-duplicate of one that already exists just fragments the data.

### 2. Scope

Open with one short paragraph stating the user benefit — the pain relieved or the gain created, using the pain-reliever / gain-creator language from the team's Value Proposition Design material. This is the one and only place benefit lives: not per requirement, not duplicated in Context. A single fixed location means anyone — or any coding agent — scanning a PRD always knows exactly where to look for it.

Then the numbered functional requirements — lightweight, only what's needed for this release, written as direct, declarative statements of system behavior rather than full user-story scaffolding ("As a ⟨user⟩, I want ⟨goal⟩, so that ⟨benefit⟩"). User stories repeat the persona and benefit that Target audience and the paragraph above already cover, and the "so that" clause doesn't fit requirements that aren't user-facing wants (a technical constraint, a boundary condition). When a PRD covers more than one persona, tag the actor briefly instead of writing a full user-story sentence — "REQ-3 (Admin): …".

- REQ-1: …
- REQ-2: …

If there's an idea for something beyond this release, list it under a lightweight **Later** bullet — an idea, not a commitment, so it doesn't need Scope-level detail. (This is separate from the bets pipeline's own Now/Next/Future — that's the portfolio-level view; this is just a PRD noting a follow-on idea it ran into while scoping.)

Requirement IDs exist so Jira tickets — and coding agents — can reference one requirement precisely; they're not an invitation to turn this into a formal clause-by-clause spec. One or two sentences per requirement. If a technical detail affects user experience or how a requirement behaves, note it directly under that requirement rather than in a separate section — keeping it with the requirement it affects is what keeps the two from drifting apart as the PRD gets revised.

### 3. Technical Scope / Non-Functional Requirements

Constraints and non-functional requirements that shape the feature but don't belong to one specific requirement: performance or latency targets, scale/load expectations, data storage and retention, security/privacy/compliance constraints, dependencies on other services and their limits (rate limits, SLAs), backwards-compatibility requirements, and platform-specific constraints. This is different from the technical detail called out under a single REQ above — that's a detail affecting how one requirement behaves; this section is for constraints that apply across the feature as a whole, or that a developer needs to know before scoping the work at all.

This section exists because scope- and UI-focused thinking tends to under-surface these constraints — write it with an engineer if they aren't obvious to the PM alone. "N/A" is a fine answer when there's genuinely nothing beyond what Scope already covers, but treat that as a conclusion to check for, not a default to reach for.

### 4. Non-goals

What's explicitly excluded from this feature, and why — one line each is enough. Two kinds of things land here: deliberate scope cuts (something considered but not built this time) and edge cases you decided not to support (see *Edge-case handling* below — e.g. "multi-day gaps are not covered by Streak Freeze; only a single missed day is repaired"). Skipping this section is a common failure mode, not a neutral omission: a PRD that only says what's included leaves the boundary open to interpretation, which is exactly what causes scope creep and rework once development starts.

### 5. Experience

Owned by design. If design hasn't started yet when the PRD is written, mark this section **TBD — owner: [name], expected: [date]** rather than leaving it blank or writing placeholder prose. Describe design goals and outcomes; let the designer own the how. Figma links go here — one link for the whole feature by default; link at the requirement or sub-feature level instead where the Figma file is large enough that a single link makes the right frame hard to find (see *Design linking* below).

### 6. Launch plan

Rollout approach (feature flags, A/B, beta, staged rollout, backwards compatibility) and a rough timeline.

### 7. Instrumentation

What needs to be tracked so the success metrics — and guardrails — are actually measurable after launch. If Context names a metric with no corresponding event here, the PRD isn't ready. Before naming new events or properties, check the product's existing Amplitude taxonomy and reuse what's already there — see *Amplitude data taxonomy* below.

### 8. FAQ / Decision log

Major decisions made while writing the PRD, and the rationale. This is also where a PM records an override of a flagged readiness-check gap: what was flagged, and why it's fine to ship anyway. Visible to the CPO on review.

## Guardrails

### Depth

No section is required to be long. "N/A" or one line is complete where a section doesn't apply. Bet-derived PRDs typically warrant full treatment of every section; maintenance/urgent and experiment-derived PRDs are usually lighter — same skeleton, thinner content, never a different template.

### Style and concision

- Prose for narrative sections (Problem, Customer insights); bullets for lists (Requirements, Non-goals).
- Hard caps where they've proven necessary — e.g. Problem/Opportunity is one concise paragraph: not a single bullet point, not three paragraphs.
- Don't restate information already covered in another section.
- No unmeasurable language in Success metrics or Requirements ("should improve," "faster," "better") — replace with a number, a threshold, or a specific observable behavior.
- Requirements are direct, declarative statements of system behavior, not full user-story scaffolding ("As a ⟨user⟩, I want ⟨goal⟩, so that ⟨benefit⟩") — that repeats what Target audience and the Scope benefit paragraph already say.

### Edge-case handling

No dedicated "Edge Cases" section — a forced section like this tends to become either boilerplate padding or a false sense of coverage. Instead, while drafting, run the standard checklist: error/empty states, permissions & roles, localization, accessibility, offline/degraded states, platform differences, rollback. Only the items that actually changed a decision get written down — as a Scope inclusion, a Non-goals exclusion, or a Technical Scope / Non-Functional Requirements constraint where the item is a system-level limit rather than a user-facing decision. The checklist is a drafting discipline, not a section to fill in for its own sake.

### Amplitude data taxonomy

Before naming a new event, property, or metric anywhere in the PRD (Success metrics, Instrumentation), check what already exists: the product's current Amplitude taxonomy, and the team's internally defined naming-convention best practices for it. Reuse an existing event, property, or metric wherever one already captures what's needed — a new near-duplicate (a second event for something already tracked, a metric that's a slight rewording of an existing one) fragments the data and breaks downstream analysis and dashboards. Only define something new when nothing existing covers it, and name it consistent with the established conventions (naming pattern, casing, tense).

If the internal naming-convention best-practices doc isn't available in a given session, say so explicitly in the PRD's FAQ / Decision log rather than guessing at conventions or inventing a plausible-looking one.

### AI-readability

- Consistent section names and order across every PRD, so a human or an AI coding agent can reliably find "Scope" or "Non-goals" without guessing.
- Requirement IDs (REQ-#) for unambiguous reference from Jira tickets, tests, a specific Figma frame, or an agent's own task breakdown.
- The metadata block surfaces status/ownership/links without parsing prose.
- Plain, literal language over hedged or clever phrasing — "the export must complete within 5 seconds for files under 10MB," not "exports should feel fast."

## Process integration

- **Confluence** stays the home for the PRD itself, linked to the release. This isn't changing to Jira epics — Jira is a work-tracking unit, not a document, and Confluence is where the review/iteration loop below naturally happens (page history, comments).
- **Design linking:** Figma links live in the Experience section. Default to one link for the whole feature; where the file is large enough that a single link makes the relevant frame hard to find, link at the requirement or sub-feature level instead, referencing the REQ-ID so it's unambiguous. Don't split links out of habit — only when it actually helps someone navigate the file.
- **Jira linking:** tickets reference the specific REQ-ID(s) they implement (e.g. "Implements REQ-3"), not just the PRD page generally. This makes an uncovered requirement visible and gives an AI dev agent — or a human — a precise trace from doc to ticket to code.
- Where practical, the Confluence PRD page embeds Jira's live-status macro, so the doc reflects real build progress without manual syncing.

## Readiness gate

Every PRD moves through **Drafting → Ready for dev → Handed off** (the same stage names as the PRD Rolling Pipeline). "Ready for dev" is earned, not assumed — a **distinct review pass**, separate from drafting, checks the finished draft fresh against the PRD Quality Bar review rubric, the way a second reviewer would rather than the same reasoning that wrote it grading itself.

Beyond the structural checklist, the rubric also runs a deeper *Scope Review* — competitive, technical, and UX gap analysis on Scope specifically, since Scope is the core of the PRD, plus optional coaching notes for the PM that never block anything. Gaps come back tagged **Blocking** or **Advisory**. Blocking gaps must be fixed, or overridden by the PM with a one-line justification recorded in the FAQ / Decision log — visible for CPO review. Advisory gaps are suggestions, not blockers. A PRD only reaches Ready for dev, and only then reaches the CPO, once there are no unresolved blocking gaps. The gate stands in for a first read — not an extra step before one.

## Implementation notes (for building the skill)

Not PM-facing guardrails — prerequisites for the skill itself to work as designed:

- **Confluence write access** (via the Atlassian Rovo connector) to publish PRDs directly, per Process integration above.
- **Amplitude read access**, so Success metrics are grounded in real current performance rather than invented targets, so Scope Review's gap analysis has real data to reason from, and so the skill can look up the product's existing taxonomy (events, properties, metrics) before proposing new ones, per *Amplitude data taxonomy* above.
- **Confluence read access** to prior PRDs and product history, so Scope Review's competitive/technical/UX findings — and the "personalized to the product" requirement in the rubric — are grounded in what this team has actually built and learned, not generic commentary.

---

## Appendix: Sample PRDs (illustrative — dummy data)

Two fictional examples for the same app ("Focusly," a habit-tracking app): a small, single-feature PRD, and a larger PRD bundling several related features into one release. Both show the same skeleton — the second is simply fuller, with Scope and Experience grouped by sub-feature rather than a flat list, and demonstrates linking Figma at the requirement level where the file is large enough to need it.

### Sample 1: Streak Freeze — Prevent accidental streak loss

- **Status:** Ready for dev
- **Owner (PM):** Priya Nair
- **Originating bet:** Q3 Retention bet — "Reduce Day-7 churn from broken streaks" (link)
- **Target release:** 4.12 (Sept 2026)
- **Design:** Figma — Streak Freeze flow (link)
- **Related Jira:** FOCUS-2201 (Epic)

*(Design already complete — the template section above shows how the Experience section reads instead when design isn't ready yet: marked TBD with an owner and date.)*

#### Context

**Problem / Opportunity.** Users who miss a single day currently lose their entire streak. This is the #1 reason cited in cancellation surveys for "the app stopped feeling worth it" — 34% of users who churn between Day 7 and Day 14 mention a broken streak specifically. Streaks are our primary retention loop; one missed day shouldn't erase weeks of progress and push a user to give up entirely.

**Target audience.** Users with an active streak of 7+ days who miss exactly one day — roughly 18% of active streakers in a given month.

**Customer insights.** "I had a 40-day streak and missed one day because I was sick. I just deleted the app after that." — support ticket, June 2026. Five similar tickets in the last quarter.

**Competitive insights.** Duolingo's "Streak Freeze" (earned or purchased) is the direct precedent and is already a well-understood mechanic for users coming from other habit apps.

**Success metrics.** Day-30 retention among affected users (streak 7+, one missed day) increases from 41% to 50%+. Owner: Priya Nair (PM) — measured in Amplitude, reviewed monthly against the bet's retention goal. Guardrail: streak-repair purchase revenue should not drop more than 10% — freezes may cannibalize paid streak-repair purchases; tracked in the same monthly review.

#### Scope

This gives users a safety net that protects the progress they've already built, without requiring any action or thought — one bad day no longer costs them their streak.

- REQ-1: Users earn one Streak Freeze automatically for every 10 consecutive days completed, up to a max of 2 banked at once.
- REQ-2: If a user misses a day and has a banked Freeze, it's applied automatically as part of the existing nightly streak-calculation job (not real-time) — the streak continues, no user action required, consistent with how streak breaks are already detected today.
- REQ-3: Users see a one-time notification the morning after a Freeze was used, explaining what happened.
- REQ-4: Freeze balance is visible on the streak screen at all times.

**Later (idea, not committed):**

- Purchasable additional Freezes, if usage data shows demand beyond the automatic mechanic.

#### Technical Scope / Non-Functional Requirements

- Freeze application runs inside the existing nightly streak-calculation job — no new real-time service; up to a 24h delay between a missed day and the freeze being applied is acceptable and matches how streak breaks are already detected.
- Banked-freeze count is stored on the existing user-profile record — no new data store needed.
- No change to data retention — freeze events follow the same retention policy already applied to other streak events.

#### Non-goals

- No manual "activate my freeze" flow in v1 — automatic only, to keep the interaction invisible and low-friction. May revisit if user feedback wants more control.
- Not extending to multi-day gaps — a Freeze only ever covers exactly one missed day; a 2+ day gap still breaks the streak.
- No Freeze-purchase flow yet — tracked separately under Later, above.

#### Experience

Owned by design. Figma: Streak Freeze flow (link) — covers the banked-freeze indicator, the "freeze used" notification, and the zero-freeze state.

Design goal: the mechanic should feel earned and reassuring, not like a gotcha or a monetization hook — no upsell messaging inside the "freeze used" notification itself.

#### Launch plan

Feature-flagged, 10% rollout for one week monitoring the guardrail metric, then ramp to 100% if there's no negative signal. Purely additive — no backwards-compatibility concerns.

#### Instrumentation

Checked against the existing Amplitude taxonomy first — no existing event covers the Freeze mechanic, so these are new, named to match the product's established snake_case, past-tense event convention:

- `streak_freeze_earned` (user_id, streak_length_at_earn)
- `streak_freeze_applied` (user_id, streak_length_at_use)
- `streak_freeze_notification_viewed`
- Existing `streak_repair_purchased` event already covers the guardrail metric — reused as-is rather than adding a near-duplicate.

#### FAQ / Decision log

- **Why automatic instead of a manual "use my freeze" prompt?** Considered it; decided against it — it adds a decision point exactly when the user is likely to feel bad about missing a day, working against the goal of the feature.
- **Readiness-check override.** Flagged: Non-goals doesn't address what happens if a user has 0 banked freezes and misses a day. PM justification: that's just the existing "streak broken" behavior, completely unchanged — not a new decision, so not worth a Non-goals line. Accepted.

---

### Sample 2: Onboarding Revamp — Personalized Setup, Social Proof & Progress Nudges

*A larger, bet-derived PRD bundling three related sub-features into one release because they share the same first-session screens and the same success metric — Scope and Experience are grouped by sub-feature rather than flat, but the section skeleton itself is unchanged.*

- **Status:** Ready for dev
- **Owner (PM):** Marcus Ito
- **Originating bet:** Q3 Activation bet — "Fix Day-1 drop-off in onboarding" (link)
- **Target release:** 4.13 (Oct 2026)
- **Design:** Figma — Onboarding Revamp (link), linked per sub-feature/requirement below
- **Related Jira:** FOCUS-2260 (Epic)

#### Context

**Problem / Opportunity.** 61% of new users who create an account never complete a single core action ("win") in their first session, and Day-1 retention for that group is 9% versus 47% for users who complete one. Today's onboarding is a single generic checklist: it doesn't adapt to why someone downloaded the app, shows no evidence that other people succeed with it, and gives no nudge to return if someone leaves mid-setup.

**Target audience.** New users, first session through Day 7.

**Customer insights.** "I didn't know what to do first, it just threw five options at me." — usability test, July 2026. Three of five test participants abandoned setup before finishing.

**Competitive insights.** N/A — this closes a gap against category-standard onboarding UX rather than differentiating on it.

**Success metrics.** Day-1 to Day-7 activation rate (users completing 3+ core actions) increases from 22% to 30%. Owner: Marcus Ito (PM) — measured in Amplitude, reviewed weekly in the Weekly PM Meeting. Guardrail: median onboarding completion time should not increase by more than 15% — personalization shouldn't come at the cost of a longer setup; tracked in the same weekly review.

#### Scope

Together, these three changes get new users to a meaningful first win faster, give them early evidence that other people succeed with the product, and give people who get interrupted mid-setup a way back in — the three onboarding drop-off patterns named in Customer insights above.

**Personalized setup**

- REQ-1: First-session question ("What brings you to Focusly?") with 4 options, used to reorder the setup checklist to lead with the most relevant action for that goal.
- REQ-2: Reordering applies only to the first session's checklist — later sessions show the standard, unpersonalized checklist.

**Social proof**

- REQ-3: Setup screens show a stat tied to the user's selected goal (e.g. "Join 40,000+ people building a reading habit"), sourced from a static, manually-updated config rather than computed live.
- REQ-4: Stats update via a config file the growth team can edit without a release.

**Progress nudges**

- REQ-5: If a user starts setup but doesn't complete a core action within 24 hours, send one push notification referencing the specific step they stopped on.
- REQ-6: Users who've disabled push notifications don't receive this — no in-app or email fallback in v1.

**Later (ideas, not committed):**

- Self-serve tooling for the social-proof stats, replacing the static config in REQ-3/4.
- A second nudge for users still inactive at Day 3.

#### Technical Scope / Non-Functional Requirements

- Progress-nudge sends (REQ-5) must stay within existing push-infrastructure rate limits — no dedicated send capacity requested; flag to Platform before launch if daily nudge volume looks like it'll approach ~50k.
- Social-proof stats (REQ-3/4) are read from a static config file at app-config refresh, not a live query — no new backend endpoint, and edits go through the existing config-deploy pipeline.
- No new PII collected — the goal-selection answer (REQ-1) is stored the same way other onboarding responses already are.

#### Non-goals

- No onboarding personalization beyond the single first-session question — not building a multi-step quiz. Considered and cut for scope; revisit if the single question underperforms.
- No nudge channel beyond push in v1 — users without push enabled get no equivalent treatment. Known gap, not solved here.
- Not changing the standard checklist shown from session 2 onward — personalization is first-session only.

#### Experience

Owned by design. Figma — Onboarding Revamp (link). The file is large enough that a single link isn't enough to navigate, so it's linked by sub-feature/requirement instead:

- Personalized setup (REQ-1, REQ-2): [frame link]
- Social proof (REQ-3, REQ-4): [frame link]
- Progress nudges (REQ-5, REQ-6): [frame link]

Design goal: personalization should feel like the app noticed what the user wants, not like a quiz gating access to the product.

#### Launch plan

Feature-flagged, staged by sub-feature: personalized setup and social proof ship together (they share the first-session screens), progress nudges ships a week later once the nightly job that detects 24-hour-inactive setups is confirmed reliable. 20% rollout per stage before ramping to 100%.

#### Instrumentation

- `onboarding_goal_selected` (user_id, goal)
- `onboarding_checklist_reordered` (user_id, order)
- `onboarding_social_proof_viewed` (user_id, stat_shown)
- `onboarding_nudge_sent` (user_id, step_stopped_at)
- `onboarding_nudge_opened`
- Existing `core_action_completed` event needs no change — used as-is for the activation metric.

#### FAQ / Decision log

- **Why bundle three sub-features into one PRD instead of three separate ones?** They share the same first-session surface and the same activation metric — shipping and measuring them together avoids three small rollouts touching the same screens in the same sprint, and lets us read combined impact against one metric.
- **Why a static config for social proof instead of a live query?** Faster to ship, and the numbers only need to be directionally accurate, not real-time. Self-serve tooling is a Later idea, not committed, until we know the stat placement actually moves the metric.
