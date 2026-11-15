---
name: astra-mobile-user-persona
description: "PM Workflow Stage 6 support: Create structured user personas from research data to feed into UX flows and wireframes. Includes demographics, behaviors, goals, frustrations, and app usage context. Use before designing user flows, during onboarding design, or when aligning the team on who we're building for."
argument-hint: "<product name or user segment>"
---

# User Persona

> PM Workflow Stage 6 support. Creates personas that directly inform UX flows and wireframe decisions.

## Usage

```
/astra-mobile-user-persona $ARGUMENTS
```


**When not to use:** run `/astra-mobile-synthesize-research` first if the research is still raw — this skill needs themes, not transcripts. For behavioural segments measured from analytics rather than qualitative archetypes, use `/astra-mobile-retention-deep-dive`.

## Workflow

### Step 1: Gather Inputs

Ask by [CHALLENGE.md § 1](../../CHALLENGE.md#1-ask-before-drafting): first take what the manifest, the tools and earlier documents already say, then ask in one batch only the two to four things that would change this document, each with your recommended answer.

Call `get_project_context` first — the manifest is the richest seed for personas. Reuse its `flows[].screens[]` (screen summaries + `user_actions` show how real users move through the app), `app.target_markets`, `competitors`, and `monetization.primary_model` so personas are grounded in the actual product, not invented. Don't re-ask the PM for anything the manifest already captures.

Then layer on any other data the PM has (the more sources, the better):
- User research interviews or notes
- App analytics (demographics, behavior segments)
- App Store reviews (use `analyze_app_reviews` for themes)
- Support tickets / common complaints, survey data
- Existing PSM Target Audience section (from `/astra-mobile-growth-strategy-canvas`)

Use `search_knowledge` to check for existing research or persona docs.

Write for the designer who'll build the flows: every persona detail must change a UX decision. Cut demographic trivia that doesn't — the **App Journey** and **Design Implications** are the parts that earn their place.

### Step 2: Identify Persona Segments

Based on data, identify 2-4 distinct persona segments. For mobile apps, segment by:

| Segmentation axis | Examples |
|-------------------|---------|
| **Usage frequency** | Daily power user vs. weekly casual vs. occasional |
| **Primary use case** | Core JTBD that differs between segments |
| **Monetization behavior** | Free user vs. trialer vs. subscriber vs. churned |
| **Platform** | iOS vs. Android (if behavioral differences exist) |
| **Context** | When/where they use the app (commute, work, home, on-the-go) |

Prioritize: create the **primary persona** first (the user you're optimizing for), then 1-2 secondary personas.

### Step 3: Build Each Persona

For each persona, fill in:

---

**[Persona Name] — [1-line descriptor]**
*e.g., "Sarah — The Busy Professional"*

**Demographics**
| Attribute | Detail |
|-----------|--------|
| Age range | |
| Gender split | |
| Location | |
| Occupation | |
| Income range | |
| Tech savviness | Low / Medium / High |

**Behavior Profile**
| Attribute | Detail |
|-----------|--------|
| App usage frequency | Daily / Weekly / Monthly |
| Session duration | |
| Peak usage time | |
| Usage context | Where & when they use the app |
| Device type | iPhone / Android / Tablet |
| Other apps they use | |

**Goals & Motivations**
1. [Primary goal — the main JTBD]
2. [Secondary goal]
3. [Emotional goal — how they want to feel]

**Frustrations & Pain Points**
1. [Top frustration with current solutions]
2. [Second frustration]
3. [What would make them churn]

**App Journey**
| Stage | Behavior | Key Need |
|-------|----------|----------|
| Discovery | How they find the app | |
| First session | What they do first | |
| Aha moment | When they see value | |
| Habit formation | What brings them back | |
| Monetization trigger | What makes them pay | |

**Quotes** (from research or representative)
> "[Direct quote or representative statement that captures this persona's mindset]"

**Design Implications**
- [What this persona needs from the UI/UX]
- [What features they use most]
- [What would frustrate them in the design]

---

### Step 4: Persona Comparison Matrix

| Attribute | Persona 1 | Persona 2 | Persona 3 |
|-----------|-----------|-----------|-----------|
| Primary JTBD | | | |
| Usage frequency | | | |
| Willingness to pay | | | |
| Top frustration | | | |
| Aha moment | | | |
| Churn risk | | | |
| Revenue potential | | | |
| **Priority** | Primary | Secondary | Tertiary |

### Step 5: Output

Save the result as a stage document, type `user-persona`, by [standards/README.md § Saving a stage document](../../standards/README.md#saving-a-stage-document), `status: draft` until the PM approves it. That is how `/astra-mobile-help` knows this step is done.

```markdown
# User Personas — [Product Name]

**Date:** [date]
**Based on:** [data sources used]
**Primary persona:** [name]

---

## Persona 1: [Name] — [Descriptor] ⭐ PRIMARY
### Demographics
| Age | Gender | Location | Occupation | Tech savviness |
|-----|--------|----------|-----------|----------------|

### Behavior
| Frequency | Session | Peak time | Context | Device |
|-----------|---------|-----------|---------|--------|

### Goals
1. [Primary JTBD]
2. [Secondary goal]
3. [Emotional goal]

### Frustrations
1. [Top pain]
2. [Second pain]

### App Journey
| Discovery → First session → Aha moment → Habit → Monetization |
|--------------------------------------------------------------|
| [brief flow for this persona] |

### Design Implications
- [Key UX need 1]
- [Key UX need 2]

> "[Representative quote]"

---

## Persona 2: [Name] — [Descriptor]
[Same structure]

---

## Persona Comparison
| | [Persona 1] | [Persona 2] | [Persona 3] |
|---|---|---|---|
| JTBD | | | |
| Frequency | | | |
| WTP | | | |
| Priority | Primary | Secondary | Tertiary |

## Design Priorities (from personas)
1. [Most important UX decision informed by primary persona]
2. [Second priority]
3. [Third priority]

---
*Next step: Use these personas to create user flows and wireframes in Figma/Miro*
```

### Step 6: Next step

Feed the personas into the UX flows in `~~design`, and reference them in the PRD's user stories. One next step:

- A feature is being specified → `/astra-mobile-write-prd`, citing the persona.
- Onboarding should differ by persona → `/astra-mobile-activation-audit`.
- Retention differs by segment → `/astra-mobile-retention-deep-dive`, segmented by persona.

Otherwise: ask `/astra-mobile-help`.

## Tips

- 2-3 personas is ideal. More than 4 means you haven't prioritized
- The primary persona is who you optimize for when there's a design conflict between segments
- "App Journey" section is the most actionable part for UX design — don't skip it
- Always include "what would make them churn" — this prevents designing only for happy paths
- Update personas quarterly as user base and product evolve
- If you don't have research data, use competitor app reviews as proxy — `analyze_app_reviews` extracts real user language
