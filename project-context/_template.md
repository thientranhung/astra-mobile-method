---
schema_version: 5
app:
  slug: my-app
  name: My App
  bundle_id_ios: com.example.myapp
  bundle_id_android: com.example.myapp
  platforms:
    - iOS
    - Android
  category: Health & Fitness
  target_markets:
    - Vietnam
    - Southeast Asia
  app_store_url: https://apps.apple.com/app/id0000000000
  play_store_url: https://play.google.com/store/apps/details?id=com.example.myapp
figma:
  # Label conventions (pick the mode that matches team's Figma layout):
  #   Mode A — one file for everything:  label: all-in-one
  #   Mode B — separated by functional area (can mix all 3):
  #     - label: onboarding
  #     - label: paywall
  #     - label: feature  (multiple allowed for home/session/profile/settings...)
  #   Optional supplementary (either mode):
  #     - label: design-system
  #     - label: wireframes
  files:
    - label: onboarding
      file_url: https://figma.com/design/ONB_KEY/MyApp-Onboarding
      file_key: ONB_KEY
      is_branch: false
    - label: paywall
      file_url: https://figma.com/design/PW_KEY/MyApp-Paywall
      file_key: PW_KEY
      is_branch: false
    - label: feature
      file_url: https://figma.com/design/HOME_KEY/MyApp-Home
      file_key: HOME_KEY
      is_branch: false
    - label: feature
      file_url: https://figma.com/design/SESS_KEY/MyApp-Session
      file_key: SESS_KEY
      is_branch: false
    - label: design-system
      file_url: https://figma.com/design/DS_KEY/MyApp-DS
      file_key: DS_KEY
      is_branch: false
  last_refreshed_at: "2026-04-17"
analytics:
  amplitude:
    project_id: "12345"
    # How to MEASURE revenue, not what it was. ARPPU/churn/trial-to-paid are
    # computed from these at read time — see plugins/mobile-pm/MEASURING-REVENUE.md
    revenue:
      events: ["Subscription Renewed", "Trial Converted"]
      # Money also goes OUT. Kept separate because the revenue property's sign
      # differs between the two lists. An empty refund_events means CHECKED AND
      # NONE EXIST — if you have not checked get_events for refunds, chargebacks
      # and revocations, every figure below is gross of refunds and must say so.
      refund_events: ["Refund Issued"]
      refund_sign: positive                 # positive = subtract; negative = sum straight
      revenue_property: "$revenue"          # gross, before STORE COMMISSION only
      net_revenue_property: "net revenue est"   # net of commission, NOT net of refunds
      currency_property: currency
      currency_filter: USD                  # only while Amplitude has no target currency
      period_property: "subscription period"
      source: "AppsFlyer ROI360 -> Amplitude"
  bigquery:
    project: my-gcp-project
    dataset: analytics_123456789
    events_table: events_*
  ga4:
    property_id: "987654321"
team:
  jira_project: MOB
  jira_project_url: https://myteam.atlassian.net/jira/software/projects/MOB/board
  confluence_space: Mobile Product
  confluence_space_url: https://myteam.atlassian.net/wiki/spaces/MOB
  pm: PM Name
  north_star: Weekly active users who complete a core session
  size: 8
  sprint_duration_weeks: 2
  sprint_cadence: Monday to Friday
  velocity_points: 40
  estimation_scale: Fibonacci 1-13
okrs:
  quarter: Q2 2026
  okrs:
    - objective: Improve retention
      key_results:
        - D7 retention from 15% → 22%
        - D30 retention from 5% → 10%
metrics_targets:
  d1_retention: ">40%"
  d7_retention: ">20%"
  d30_retention: ">10%"
  crash_free_rate: ">99.5%"
  app_store_rating: ">= 4.5"
  activation_rate: ">60%"
competitors:
  competitors:
    - name: Competitor A
      differentiator: Large user base, weak onboarding
    - name: Competitor B
      differentiator: Premium pricing, limited features
  main_differentiator: Better personalization + faster time-to-value
monetization:
  primary_model: Subscription
  price_points: ["$4.99/week", "$29.99/year"]
  currency: USD
  store_commission: "26%"                   # measured from net/gross, not assumed
  # Fallback only — used when revenue cannot be measured (pre-launch app, or
  # events not piped into analytics). Stamp every figure with its period.
  arppu_monthly: "$19.81 (Jul 2026, gross)"
  arpu_monthly: "$0.41 (Jul 2026)"
  subscriber_churn_monthly: "7% (Jul 2026)"
  trial_to_paid_rate: "38% (Jul 2026)"
tech_stack:
  frontend: Flutter
  backend: Firebase
  analytics: Amplitude + BigQuery
  crash_reporting: Firebase Crashlytics
  aso_tool: AppTweak
  ci_cd: GitHub Actions
comm_preferences:
  primary_language: Vietnamese
  standup_format: Daily sync
  slack_channels:
    - "#product"
    - "#sprint"
    - "#alerts"
# Questions the current instrumentation cannot answer. Skills append here when
# an analysis is blocked, instead of reporting the gap in prose where it dies
# with the report. `hit_count` is the priority — a gap that stops one report is
# a nuisance, one that stops six is a roadmap item. Read by /astra-mobile-data-taxonomy.
blocked_analyses:
  - missing: "an event recording that a print job succeeded — Print Started is intent-only"
    question: "what share of print attempts work, and whether failures drive churn"
    blocked_skills: ["retention-deep-dive", "build-metric-tree", "feature-health-check"]
    hit_count: 3
    first_seen: "2026-08-24"
    last_seen: "2026-08-24"
    notes: "Needs a Print Completed / Print Failed pair with an error code."

flows:
  # Flows with nested `screens` cache — populated by /astra-mobile-project-init Step 5b.
  # Skills (/astra-mobile-data-taxonomy, /astra-mobile-user-persona, /astra-mobile-feature-health-check) read this
  # cache to skip get_design_context calls. Re-fetch via /astra-mobile-project-init refresh.
  - page: Onboarding
    node_id: "42:156"
    category: ONBOARDING
    status: fresh
    is_key_event: false
    notes: "5 frames, pre-paywall"
    screens_cached_at: "2026-04-17"
    screens:
      - name: Welcome
        node_id: "42:157"
        summary: "Hero image + 'Get Started' CTA. Skippable."
        user_actions:
          - tap Get Started
          - tap Skip
      - name: Permissions
        node_id: "42:158"
        summary: "Request notification permission"
        user_actions:
          - tap Allow
          - tap Deny
  - page: Paywall
    node_id: "42:200"
    category: MONETIZATION
    status: fresh
    notes: "4 variants"
    screens: []
  - page: Core Session
    node_id: "42:400"
    category: IN APP EXPERIENCE
    is_key_event: true
    notes: "Aha moment flow"
    screens: []
---

# My App — Project Context

## Flows (read-only view — edit `flows:` in YAML frontmatter above)

| Page | Node ID | Category | Status | Key Event | Screens | Notes |
|------|---------|----------|--------|-----------|---------|-------|
| Onboarding | 42:156 | ONBOARDING | fresh |  | 2 cached | 5 frames, pre-paywall |
| Paywall | 42:200 | MONETIZATION | fresh |  | — | 4 variants |
| Core Session | 42:400 | IN APP EXPERIENCE | fresh | yes | — | Aha moment flow |

## Notes

Free-form PM notes go here. Preserved across `/astra-mobile-project-init refresh` runs.

Examples of what belongs in Notes (not in frontmatter):
- Aha moment definition and rationale
- Known tracking gaps / debt
- Recent experiments affecting this app
- Team conventions specific to this app (e.g., "Use RICE not MoSCoW")
- Links to related Confluence pages
