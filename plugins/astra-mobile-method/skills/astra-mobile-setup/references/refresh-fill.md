# Setup: fill and refresh

> Part of `/astra-mobile-setup`. Read it in `fill` mode (Step 3f, then Step 8f) and in `refresh` mode (§ Refresh semantics before discovery, then Step 8 after saving). Create mode never needs it.

### Step 3f: Fill mode — enumerate the gaps, then ask only for those

**Fill mode only. Skip this in create and refresh mode.**

Fill mode exists because analytics IDs and revenue figures arrive after the Figma work is done, and re-running discovery to add one number wastes both time and tokens. It is also the repair path every other skill points the PM at when it finds a manifest gap, so it has to actually persist — a fill run that ends without calling `save_project_context` is a silent failure that looks like success.

**Step 3f.1 — List what's empty.** Walk the loaded manifest and collect every unset field a downstream skill depends on. Show the PM the list *before* asking anything, with what each gap costs, so they can decide where to spend the effort:

| Gap | What stays broken |
|-----|-------------------|
| `stage` | skills assume a live app and treat missing Figma or analytics as gaps |
| `analytics.amplitude.project_id` | every analytics skill asks which project to query |
| `analytics.amplitude.revenue` | ARPPU, churn and trial-to-paid can't be measured — every money conclusion stays a range |
| `analytics.bigquery.dataset` | no reconciliation source for revenue and no cost data, so no CAC |
| `analytics.ga4.property_id` | **legacy, usually skip.** Acquisition now comes from `~~attribution`; GA4 is the third-choice source in `/astra-mobile-first-product-analysis` and nothing else reads it. On a multi-platform app also check the property covers every platform — a single-platform one silently halves the base |
| `team.north_star` | `/astra-mobile-build-metric-tree` has no root; `/astra-mobile-pre-mortem` can't say which failure matters |
| `metrics_targets.*` | gates with no threshold — they can't fail, so they're decorative |
| no flow with `is_key_event: true` | "active user" is undefined, and every retention and activation number rests on it |
| `monetization.primary_model` | monetization diagnostics can't pick a playbook |

Only list the ones actually empty. **Skip the rows the stage says are not due yet**: before `launch`,
leave out the analytics, revenue, targets and Key Event rows, and mention them in one line
("analytics comes after build; run fill again then"). Also offer to update `stage` and
`waiting_on` if they have changed. If nothing is empty, say so and stop — don't invent work.

**Step 3f.2 — Discover before asking.** Several gaps can be closed by querying rather than interviewing, and a discovered value is more reliable than a remembered one:

- **Revenue config** — with the Amplitude project id in hand, run the discovery in the *Revenue instrumentation* part of [analytics.md](analytics.md): `get_amp_taxonomy(action="events")`, then `get_amp_taxonomy(action="properties")` on the renewal event. Show what you found and let the PM correct it.
- **Currency** — `get_amplitude_context(projectId)`; if `currencySettings.targetCurrency` is null and the app sells in several currencies, raise it, and set `currency_filter` as the interim measure.
- **Key Event** — the flow notes often already name a candidate. Propose it rather than asking cold.

**Step 3f.3 — Ask for the rest**, one gap at a time, in the order of the table above. Accept "skip" for any of them and move on; note what was skipped so Step 8f can report it.

**Step 3f.4 — Save.** Go directly to **Step 7** with `overwrite=True`, rebuilding the full `ProjectContext` from the loaded manifest plus the new values. **Do not run Steps 4, 5, 5b or 6** — no `get_metadata`, no `get_design_context`, no flow re-selection. Flows, notes and Figma files carry over untouched.

Then do **Step 8f**, and skip Step 9 unless `.claude/astraler-pm.json` is missing, points at another app, or has no `language`.

### Step 8: Refresh-mode diff report

In refresh mode only, after saving, show a diff summary to the PM:

```
📝 Refresh summary for `<slug>`:

Flows:
  ✓ Onboarding (42:156) — unchanged
  ✓ Paywall (42:200) — unchanged
  ⚠️  Home (42:300 → 42:301) — node id changed, marked status=stale
  🆕 Referral (99:1) — new page, suggest category In-App
  ❌ Old Onboarding (42:100) — no longer in Figma, marked status=missing

Analytics / team / notes: preserved unchanged
```

Stale/missing flows remain in the manifest so history isn't lost — they just get a status flag. PM can edit the manifest by hand to remove them.

### Step 8f: Fill-mode report

In fill mode, after saving, report what actually landed — and confirm it landed, by naming the path `save_project_context` returned:

```
📝 Filled `<slug>` → `<path returned by the tool>`

  ✅ analytics.amplitude.revenue — 2 events, gross `$revenue`, net `net revenue est`
  ✅ team.north_star — "..."
  ⏭️  metrics_targets — skipped, still unset
  ⏭️  Key Event — skipped, still unset

Flows, Figma files and notes: preserved unchanged (<n> flows).
Still open: <the skipped gaps, and what each one costs>
```

**If you did not call `save_project_context`, do not print this block.** A fill run that asks questions and never writes leaves the PM believing the manifest changed when it did not — the next skill then asks for the same thing again and the PM has no reason to suspect the save was the problem. Verify by reading back with `get_project_context` when anything about the write was ambiguous.

## Refresh semantics

- Figma discovery re-runs — new pages added, renamed pages flagged `stale`, deleted pages flagged `missing`.
- PM Notes section preserved verbatim.
- Analytics / team fields preserved unless PM overrides this session.
- `last_refreshed_at` updated to today.
- `stage` and `waiting_on` preserved. If the refresh brought in something the project was waiting on
  (the designer's Figma), remove that `waiting_on` entry and offer to move `stage` on (design → build).
- `save_project_context` is called with `overwrite=True`.

## Fill semantics

- No Figma calls at all — flows, files and `last_refreshed_at` carry over byte for byte.
- Only fields that were empty get written; an existing value is never overwritten without the PM saying so.
- Discovery beats interviewing: revenue events, currency settings and Key Event candidates are looked up before being asked about.
- `save_project_context` is called with `overwrite=True`, and the run reports the path it returned.
- A fill run that changes nothing says so plainly. It does not print a success summary it didn't earn.
