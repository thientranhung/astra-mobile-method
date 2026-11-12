# PRD template — the Astraler skeleton

The literal structure every PRD uses, from the team's **PRD Guideline & Template** (Confluence,
space PM, folder *Bets, requirements, roadmapping*). Section names and their order are fixed: a human or an AI coding agent must be able to
find "Scope" or "Non-goals" without guessing.

**The guideline is the only source for this file.** PRDs already sitting in Confluence were
written before it, each in whatever shape its author preferred — they are not examples of this
template and copying their structure is how the inconsistency the guideline exists to fix gets
reintroduced.

**One skeleton, flexible depth.** A section can be one line, or "N/A" — that is a complete
answer, not a shortcut. Padding a thin section to look thorough fails the bar as hard as skipping
it. A maintenance PRD uses the same template with more "N/A" answers and less depth in Scope; it is never structured differently.

---

## Part 1 — Copy this skeleton

```markdown
# <Feature name> — <one-line outcome>

- **Status:** Drafting | Ready for dev | Handed off
- **Owner (PM):**
- **Originating bet:** <link, or N/A if this didn't come from the bets pipeline>
- **Target release:**
- **Design:** <Figma link(s)>
- **Related Jira:** <epic/release link, once one exists>

## 1. Context

**Problem / Opportunity.** <one concise paragraph — not one bullet, not three paragraphs>

**Target audience.** <which users or segment, sized where the number is known>

**Customer insights.** <the most relevant insights; a quote or two, not a transcript dump>

**Competitive insights.** <what comparable products do and how we differentiate — or N/A>

**Success metrics.** <primary metric, baseline → target, owner, tool, cadence>
<guardrail metric where relevant>

## 2. Scope

<One short paragraph: the user benefit — the pain relieved or the gain created. This is the one
and only place benefit lives.>

- REQ-1: <direct, declarative statement of system behaviour — one or two sentences>
- REQ-2: …

**Later (idea, not committed):**

- <follow-on idea this PRD ran into while scoping>

## 3. Technical Scope / Non-Functional Requirements

- <constraint that applies across the feature, or that a developer needs before scoping at all>

## 4. Non-goals

- <deliberate scope cut, and why — one line>
- <edge case decided against, and why>

## 5. Experience

Owned by design. <Figma link(s).>

Design goal: <outcome the design should achieve; the designer owns the how>

## 6. Launch plan

<rollout approach — feature flags, A/B, beta, staged rollout, backwards compatibility — and a
rough timeline>

## 7. Instrumentation

<One line: checked against the existing taxonomy — what is reused, what is new, and the naming
convention the new events follow.>

- `event_name` (property, property) — <new, or reused from the existing taxonomy>

<Optional: Full event spec — link to the /astra-mobile-data-taxonomy export>

## 8. FAQ / Decision log

- **<question or decision>?** <rationale>
- **Readiness-check override.** Flagged: <gap>. PM justification: <reason>. Accepted.
```

---

## Part 2 — What belongs in each section

| Section | Belongs |
|---|---|
| **Metadata** | Structured lines, not prose, so status/ownership/links are readable without parsing paragraphs |
| **Problem / Opportunity** | One paragraph, grounded in something concrete — a number, a support trend, a quote |
| **Target audience** | Which users or segment this is for |
| **Customer insights** | The most relevant insights, synthesized; a quote or two, not a transcript dump |
| **Competitive insights** | What comparable products do and how we differ. "N/A" is a real answer |
| **Success metrics** | First sentence: the metric and how far it moves. Then where it is measured, the owner, the cadence. Guardrails and caveats as bullets below, never clauses inside the sentence — the CPO’s rule, 2026-09-22. Shape: `<Metric> from <x> to <y>. Owner: <name> — measured in <tool>, reviewed <cadence>.` With no baseline: `<Metric> reaches <y>.` Guardrail bullets are this skill’s convention |
| **Scope (benefit ¶)** | One short paragraph, pain relieved / gain created, at the top of Scope |
| **Scope (REQs)** | `REQ-n:` numbered, one or two sentences, declarative system behaviour. Actor tagged when multi-persona: "REQ-3 (Admin): …" |
| **Later** | An idea, not a commitment — one bullet, no Scope-level detail |
| **Technical Scope / NFR** | Cross-feature constraints: performance, scale, storage/retention, security & privacy, dependency limits (rate limits, SLAs), backwards compatibility, platform constraints |
| **Non-goals** | Deliberate cuts and unsupported edge cases, one line each with the why |
| **Experience** | Design goals and outcomes; Figma links. Not started yet → **TBD — owner: [name], expected: [date]** |
| **Launch plan** | Flags, staging, rollout %, backwards compatibility, rough timeline — about five lines. The guideline's samples spend ~30 words here |
| **Instrumentation** | An event for every metric named in Context, reusing the existing taxonomy where it already covers something. Opens with one line saying the taxonomy was checked and which convention new events follow — as the guideline's Sample 1 does. Written from the rest of the draft, following the naming rules `/astra-mobile-data-taxonomy` uses. The full spec `/astra-mobile-data-taxonomy` exports afterwards is **linked, not pasted** — that link is the toolkit's addition, not part of the guideline |
| **FAQ / Decision log** | Decisions made while drafting, with rationale; and any readiness-check override. One or two lines each. The samples carry two entries; five is a normal PRD, eight is the ceiling. An open question is the question and who answers it, not an owner/deadline/consequence block |

Whether a section *passes* is the rubric's call, not this table's — see
[prd-quality-bar.md](prd-quality-bar.md).

## Part 3 — Style

- Prose for narrative sections (Problem, Customer insights); bullets for lists (Requirements,
  Non-goals).
- Problem / Opportunity is one concise paragraph. Not a single bullet; not three paragraphs.
- Never restate what another section already says.
- Sources go at the end of a sentence, short: `67.1% — Amplitude, 10-16/08/2026`. Not a query
  description inside the sentence. The chart link carries the parameters. *(The guideline's own
  samples attribute this way: "— support ticket, June 2026".)*
- Don't narrate the work: no "checked against", "re-queried", "computed on", "(see FAQ)".
- **Length is the toolkit's addition, and it is per unit, not per document:** Context, the benefit
  paragraph and Launch plan don't grow with scope; REQs, events, constraints and decisions do. Ten
  requirements is ten lines and a longer PRD — that is content, not padding. See the budget table in
  the skill.
- No unmeasurable language in Success metrics or Requirements — "should improve", "faster",
  "better", "seamless". Replace with a number, a threshold, or a specific observable behaviour:
  "the export completes within 5 seconds for files under 10 MB", not "exports feel fast".
- Requirement IDs exist so a Jira ticket, a test, a Figma frame, or a coding agent's task
  breakdown can point at one requirement precisely.

## Part 4 — Worked example (dummy data)

From the guideline's appendix — the only worked example that carries any authority, because it is
part of the standard itself. Invented numbers, a fictional habit-tracking app. Use it for the
*shape and density* of each section, not the content.

**Reproduced verbatim.** Nothing below is paraphrased, shortened or reworded; if it reads oddly,
that is the source.

> ### Sample 1: Streak Freeze — Prevent accidental streak loss
>
> - **Status:** Ready for dev
> - **Owner (PM):** Priya Nair
> - **Originating bet:** Q3 Retention bet — "Reduce Day-7 churn from broken streaks" (link)
> - **Target release:** 4.12 (Sept 2026)
> - **Design:** Figma — Streak Freeze flow (link)
> - **Related Jira:** FOCUS-2201 (Epic)
>
> *(Design already complete — the template section above shows how the Experience section reads instead when design isn't ready yet: marked TBD with an owner and date.)*
>
> #### Context
>
> **Problem / Opportunity.** Users who miss a single day currently lose their entire streak. This is the #1 reason cited in cancellation surveys for "the app stopped feeling worth it" — 34% of users who churn between Day 7 and Day 14 mention a broken streak specifically. Streaks are our primary retention loop; one missed day shouldn't erase weeks of progress and push a user to give up entirely.
>
> **Target audience.** Users with an active streak of 7+ days who miss exactly one day — roughly 18% of active streakers in a given month.
>
> **Customer insights.** "I had a 40-day streak and missed one day because I was sick. I just deleted the app after that." — support ticket, June 2026. Five similar tickets in the last quarter.
>
> **Competitive insights.** Duolingo's "Streak Freeze" (earned or purchased) is the direct precedent and is already a well-understood mechanic for users coming from other habit apps.
>
> **Success metrics.** Day-30 retention among affected users (streak 7+, one missed day) increases from 41% to 50%+. Owner: Priya Nair (PM) — measured in Amplitude, reviewed monthly against the bet's retention goal. Guardrail: streak-repair purchase revenue should not drop more than 10% — freezes may cannibalize paid streak-repair purchases; tracked in the same monthly review.
>
> #### Scope
>
> This gives users a safety net that protects the progress they've already built, without requiring any action or thought — one bad day no longer costs them their streak.
>
> - REQ-1: Users earn one Streak Freeze automatically for every 10 consecutive days completed, up to a max of 2 banked at once.
> - REQ-2: If a user misses a day and has a banked Freeze, it's applied automatically as part of the existing nightly streak-calculation job (not real-time) — the streak continues, no user action required, consistent with how streak breaks are already detected today.
> - REQ-3: Users see a one-time notification the morning after a Freeze was used, explaining what happened.
> - REQ-4: Freeze balance is visible on the streak screen at all times.
>
> **Later (idea, not committed):**
>
> - Purchasable additional Freezes, if usage data shows demand beyond the automatic mechanic.
>
> #### Technical Scope / Non-Functional Requirements
>
> - Freeze application runs inside the existing nightly streak-calculation job — no new real-time service; up to a 24h delay between a missed day and the freeze being applied is acceptable and matches how streak breaks are already detected today.
> - Banked-freeze count is stored on the existing user-profile record — no new data store needed.
> - No change to data retention — freeze events follow the same retention policy already applied to other streak events.
>
> #### Non-goals
>
> - No manual "activate my freeze" flow in v1 — automatic only, to keep the interaction invisible and low-friction. May revisit if user feedback wants more control.
> - Not extending to multi-day gaps — a Freeze only ever covers exactly one missed day; a 2+ day gap still breaks the streak.
> - No Freeze-purchase flow yet — tracked separately under Later, above.
>
> #### Experience
>
> Owned by design. Figma: Streak Freeze flow (link) — covers the banked-freeze indicator, the "freeze used" notification, and the zero-freeze state.
>
> Design goal: the mechanic should feel earned and reassuring, not like a gotcha or a monetization hook — no upsell messaging inside the "freeze used" notification itself.
>
> #### Launch plan
>
> Feature-flagged, 10% rollout for one week monitoring the guardrail metric, then ramp to 100% if there's no negative signal. Purely additive — no backwards-compatibility concerns.
>
> #### Instrumentation
>
> Checked against the existing Amplitude taxonomy first — no existing event covers the Freeze mechanic, so these are new, named to match the product's established snake_case, past-tense event convention:
>
> - `streak_freeze_earned` (user_id, streak_length_at_earn)
> - `streak_freeze_applied` (user_id, streak_length_at_use)
> - `streak_freeze_notification_viewed`
> - Existing `streak_repair_purchased` event already covers the guardrail metric — reused as-is rather than adding a near-duplicate.
>
> #### FAQ / Decision log
>
> - **Why automatic instead of a manual "use my freeze" prompt?** Considered it; decided against it — it adds a decision point exactly when the user is likely to feel bad about missing a day, working against the goal of the feature.
> - **Readiness-check override.** Flagged: Non-goals doesn't address what happens if a user has 0 banked freezes and misses a day. PM justification: that's just the existing "streak broken" behavior, completely unchanged — not a new decision, so not worth a Non-goals line. Accepted.

**A larger PRD bundling several sub-features** keeps this same skeleton and groups **Scope** and
**Experience** by sub-feature instead of using a flat list — "Personalized setup" with REQ-1 and
REQ-2 under it, "Social proof" with REQ-3 and REQ-4, each with its own Figma frame link. The
section names and their order do not change. Bundle sub-features into one PRD when they share a
surface and a success metric; split them when they don't.
