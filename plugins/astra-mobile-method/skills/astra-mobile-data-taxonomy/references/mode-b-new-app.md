# Mode B: New App Taxonomy

> Read from `/astra-mobile-data-taxonomy` (SKILL.md § Workflow). The Template Structure, Naming Rules,
> Event Categories, the Amplitude QA and Next step in SKILL.md apply here too.

**Trigger:** `new app` mode

When PM says "set up tracking for new app":

**Step 1: Load project context, or bootstrap if missing**

Call `get_project_context(slug=<active_app>)` first.

- **If manifest exists with flows:** use `flows[]` directly as the checklist — each entry already has page name, node_id, category, and the Key Event flag. Present to PM and skip to Step 2. No Figma connector calls needed.
  - **Manifests written before 2026-08-27 hold ALL-CAPS categories.** Map them before use, or the
    export puts two spellings in one column: `ONBOARDING`→`Onboarding`, `IN APP EXPERIENCE`→`In-App`,
    `SIGNUP / SIGN IN`→`Auth`, `NOTIFICATIONS & PERMISSIONS`→`Notification`, `EXPERIMENTATION`→`Experiment`.
    **`MONETIZATION` is one-to-many** — a paywall screen is `Paywall`, a manage-subscription or billing
    screen is `Subscription`. Only the flow's content decides, so ask rather than guess.
- **If manifest exists but has no flows** (empty table): the PM ran `/astra-mobile-setup` without completing discovery. Tell them to run `/astra-mobile-setup <slug> refresh` first, or fall back to manual `get_metadata` + checklist (read Step 1c and 1c-list in [mode-a-new-feature.md](mode-a-new-feature.md) for that discovery).
- **If no manifest exists:** for a "new app taxonomy" workflow, **the right action is to run `/astra-mobile-setup <slug>` first** — it does exactly the "ask Figma URL + discover flows + classify categories" dance and persists it. Tell the PM to run it, then come back to `/astra-mobile-data-taxonomy`. Only fall back to inline `get_metadata` discovery if the PM insists on skipping `/astra-mobile-setup`.

Rationale: Mode B is the widest-scope use of this skill; caching the discovery in the manifest means subsequent skills (user-persona, feature-health-check, etc.) all get the same flows for free.

**Step 2:** Pull the full template events from KB: `search_knowledge("events template")`

**Step 3:** List mandatory events from template:
- AMPLITUDE DEFAULT EVENTS (auto-tracked)
- ONBOARDING events (Onboarding Started/Finished, Onboarding Step Viewed — see guidance below before emitting)
- **Home Screen Viewed** (fires when the main/home screen first appears post-onboarding — baseline for engagement funnel; do NOT omit)
- MONETIZATION events — **use template verbatim, do NOT redefine** (see "Template-only categories")
- SUBSCRIPTION LIFECYCLE events — **use template verbatim, do NOT redefine**
- IN-APP EXPERIENCE (Key Event — app-specific)
- EXPERIMENTATION (Experiment Enrolled)

#### Guidance: Onboarding Step Viewed

Do NOT fire `Onboarding Step Viewed` for steps that already have a dedicated event (e.g., `Paywall Viewed`, `Permission Requested`, `Goal Selected`, `Skin Scan Initiated`, `Home Screen Viewed`). Doubling up breaks funnel math.

Keep `Onboarding Step Viewed` only for **informational / non-interactive screens that don't need their own event** — e.g., "Your personalized tan schedule is ready", "Get a safe glow 2x faster". Pass `step_name` so each info screen is distinguishable.

If every onboarding screen already has a dedicated event, **drop `Onboarding Step Viewed` from the taxonomy entirely** and replace with the standalone events.

**Step 4:** Define app-specific Key Event
- What is this app's Aha moment action? The Key Event is the event (or events) that constitute the Aha moment
- A Key Event **can be a combination** — e.g. "Lesson Completed" OR "Test Completed" both count. Don't force a single event if the app's value arrives through more than one action
- Define as "Key Event Performed" with relevant properties

> **Governance rule — Key Events define active users.** Per the playbook, a weekly active user is someone who performed the **Key Event** that week, and retention is measured on Key Event repetition. Active users and retention are **never** computed from app opens alone. Flag this to the PM when setting the Key Event: it is the number every downstream metric inherits.

**Step 5:** Output full taxonomy using template format, then call `export_taxonomy_to_xlsx` and copy the file into `./pm-docs/data-taxonomy/` as in Step 8 of [mode-a-new-feature.md](mode-a-new-feature.md) (the temp path does not survive)
