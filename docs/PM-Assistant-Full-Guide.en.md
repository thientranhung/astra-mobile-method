# Mobile PM Assistant — Full Guide

> **Version:** mobile-pm 1.6.8 · pm-assistant-mcp 1.38.2 · updated 2026-10-14. This edition replaces the previous guide in full: all 36 skills and 1 command, 32 tools, how the manifest works, the rules for reading numbers, and the failures seen on a live app.

> **Not technical?** Read *PM-Assistant-Use-Cases.md* (same folder): situation → what to type → what you get, with no installation steps.

## Table of contents

1. Introduction — two pieces, how one command runs, the 7 stages
2. Installation — binary, plugin, verification, updates, GA4, App Store Connect
3. Setting up an app — Project, `/astra-mobile-project-init`, the manifest and its conventions
4. Connectors — categories instead of products, the rule for a missing connector
5. Knowledge base — two layers, 23 documents, syncing
6. Skills — a situation → skill table, then 36 skills + 1 command by stage
7. How to read the output — the evidence rules
8. Cadence — Monday, weekly, per experiment, monthly, before build, release day
9. Troubleshooting
10. FAQ
11. One-minute summary

---

# 1. Introduction

## What is Mobile PM Assistant?

A toolkit that runs inside Claude Desktop for Product Managers of mobile apps. You type in English or Vietnamese; Claude picks the right skill, reads the app's context from its manifest, calls analytics, tracker and knowledge base through connectors, and returns structured output with a link to every query that produced a number.

It does not decide for the PM. It measures, looks things up, cross-checks, and says plainly what could not be measured.

## Two pieces

| Piece | Contains | Installed where |
|---|---|---|
| **Plugin `mobile-pm`** | 36 skills + 1 command (prompts, not code), `CONNECTORS.md`, `EVIDENCE.md`, `MEASURING-REVENUE.md`, `.mcp.json` referencing the servers | Claude Desktop → Plugins, from the GitLab marketplace |
| **Binary `pm-assistant`** | Python MCP server: 32 tools (15 PM + 5 GA4 + 12 App Store Connect) and a ChromaDB knowledge base shipped with 24 documents | `uv tool install`, runs locally |
| **Connectors** | Amplitude, BigQuery, Atlassian, Figma, Slack, AppsFlyer… whatever you enable in Settings | Claude Desktop → Settings → Connectors |

Plugin and binary are two repos, released independently, coupled by the manifest schema and the tool list. The guide states both versions up top because some features need both to be current.

## How one command runs

1. You type `/astra-mobile-weekly-report` inside the app's Project.
2. The skill calls `get_project_context` for the app's manifest: Amplitude project id, BigQuery dataset, Figma flows, team, baselines.
3. The skill calls connectors by **category**: `~~product analytics` for in-app behaviour, `~~attribution` for installs and campaigns, `~~project tracker` for shipped work.
4. The output carries a query link for every number, or an *assumed* label where it is an assumption.
5. Whatever the skill learned about the app (a control with no traffic, a table mid-rebuild, a baseline just measured) is **written back to the manifest** with `update_project_context`, so the next skill does not rediscover it.

Step 5 is where most runs go wrong. See section 7.

## The 7-stage PM workflow and its skills

| Stage | Question | Skills |
|---|---|---|
| 1. Discovery | What is in the market, where is the gap | `/astra-mobile-opportunity-map` |
| 2. Triage | Is this idea worth digging into | `/astra-mobile-triage-brief`, `/astra-mobile-idea-evaluation` |
| 3. Strategy | Who to sell to, what is different, which channel | `/astra-mobile-growth-strategy-canvas`, `/astra-mobile-competitive-brief`, `/astra-mobile-synthesize-research`, `/astra-mobile-user-persona` |
| 4. Investment gate | Will it produce ARR, is it worth a quarter's bet | `/astra-mobile-lean-business-case`, `/astra-mobile-build-metric-tree`, `/astra-mobile-write-bet` |
| 5. Go-to-market | Channel, price, loop | `/astra-mobile-growth-strategy-canvas` (second half), `/astra-mobile-diagnose-acquisition` |
| 6. Spec & build | What to build, what to measure, how it fails | `/astra-mobile-write-bet`, `/astra-mobile-write-experiment`, `/astra-mobile-write-prd`, `/astra-mobile-pre-mortem`, `/astra-mobile-data-taxonomy`, `/astra-mobile-sprint-planning`, `/astra-mobile-roadmap-update` |
| 7. Measure & iterate | Now that it runs | `/astra-mobile-weekly-report`, `/astra-mobile-metrics-review`, `/astra-mobile-metric-investigation`, `/astra-mobile-experiment-analysis`, `/astra-mobile-ab-test-analysis`, `/astra-mobile-activation-audit`, `/astra-mobile-retention-deep-dive`, `/astra-mobile-feature-health-check`, `/astra-mobile-diagnose-monetization`, `/astra-mobile-campaign-audit`, `/astra-mobile-app-review-analysis`, `/astra-mobile-aso-keywords`, `/astra-mobile-outcome-breakdown`, `/astra-mobile-release-notes`, `/astra-mobile-stakeholder-update` |

Throughout: `/astra-mobile-project-init`, `/astraler-knowledge-search`, `/astra-mobile-audit-skills`, `/astra-mobile-first-product-analysis`, `/astra-mobile-brainstorm`.

---

# 2. Installation

## Requirements

- Claude Desktop (macOS or Windows) on a plan with Projects and Plugins
- Python 3.12+ and [uv](https://docs.astral.sh/uv/) (`curl -LsSf https://astral.sh/uv/install.sh | sh`)
- Access to the two GitLab repos (public, or with a PAT)

## Step 1 — Install the `pm-assistant` binary

```bash
uv tool install "git+https://gitlab.com/hunghoang/pm-assistant-mcp.git"
```

With SSH: `uv tool install "git+ssh://git@gitlab.com/hunghoang/pm-assistant-mcp.git"`. You get two commands: `pm-assistant` (the server) and `pm-assistant-install` (wires it into main chat, optional).

### (Optional) Wire into main chat

The plugin already references `pm-assistant` in `.mcp.json`, so nothing is needed inside a Cowork Project. To use the tools in ordinary chat too, run `pm-assistant-install`; it writes a `pm-assistant` block into Desktop's MCP config.

### (Optional) GA4 auth

Only for the GA4 tools. Acquisition moved to `~~attribution`; GA4 remains the third-choice source for `/astra-mobile-first-product-analysis`. See `docs/GA4-SETUP.md`; the teammate quick path is `docs/GA4-QUICKSTART.md` (a shared service-account key, no `gcloud login`).

### (Optional) App Store Connect key — for reviews, store analytics, sales and store-text updates

**Why:** Apple does not expose customer reviews through its API without a **team API key** from App Store Connect. A key belongs to a *team*, not an app, so it only sees that team's apps. Without a key `/astra-mobile-app-review-analysis` still works from the public RSS (iOS, ~50 reviews per page) or a CSV export; the analytics, sales and store-write tools require a key.

**Which role for which group of tools** — one key can hold several roles:

- Reading reviews and ratings: **Admin, App Manager or Customer Support**.
- Analytics Reports and Sales Reports: **Admin, Sales and Reports or Finance**.
- Replying to reviews (`respond_to_app_store_review`, `delete_app_store_review_response`): **Admin, App Manager or Customer Support**.
- Editing store text (`update_app_store_metadata`): **App Manager or Admin**.

Do not hand a PM a full-permission Admin key. The team key (Sales and Reports + Customer Support + App Manager) covers every tool.

**If your team already has a shared key (the usual case):**

1. Get a private message (DM, 1Password) from the person who manages the key, with the Key ID, Issuer ID, vendor number and the `AuthKey_<KeyID>.p8` file attached.
2. Save the attached file. Downloads is fine.
3. Run `/astra-mobile-project-init <app>`, or type "set up the App Store Connect key" and paste the message text. Claude calls `configure_app_store_connect`; the tool finds the file in Downloads, Desktop or Documents, checks it with Apple, and copies it into `~/.claude-pm-data/` (readable only by you). Then delete the file from Downloads.

No Terminal commands or file paths needed. Do not paste the contents of the `.p8` into chat.

**Message template for the key manager** (send to each PM privately, with the `.p8` attached):

```
App Store Connect key for mobile-pm:
Key ID: <KeyID>
Issuer ID: <IssuerID>
Vendor number: <vendor number>
Attached: AuthKey_<KeyID>.p8 — save it, then in Claude type "set up the App Store Connect key" and paste this message.
```

**Where to get one** (once, ~2 minutes):

1. Sign in to [App Store Connect](https://appstoreconnect.apple.com) with an account on the team that owns the app.
2. **Users and Access → Integrations → Team Keys → "+"** (Generate API Key).
3. Name it and choose the roles you need (see the list above), for example **Sales and Reports**, **Customer Support** and **App Manager**.
4. **Download** the `AuthKey_XXXXXXXXXX.p8`. Apple allows this download **exactly once** — keep it in `~/.claude-pm-data/`.
5. Note the **Key ID** (10 characters, on the key's row) and the **Issuer ID** (a UUID at the top of the Team Keys page).

**Hand it to the toolkit** — in any chat with the plugin:

```
configure_app_store_connect(key_id="XXXXXXXXXX", issuer_id="<uuid>", private_key_path="~/.claude-pm-data/AuthKey_XXXXXXXXXX.p8", vendor_number="<vendor number>")
```

`private_key_path` can be left out: the tool looks for `AuthKey_<KeyID>.p8` in `~/.claude-pm-data`, Downloads, Desktop and Documents.

The tool signs a test request, asks Apple which apps the key can see, and **only then** saves it (the file holds the path to the `.p8`, not the key). A key that fails never replaces a working one. To change the key, run the same call with new values. To inspect the current key (with the vendor number), call it with no arguments. To add only the vendor number, call it with just `vendor_number`. Switching to another key from the same team keeps the vendor number. Never paste the contents of a `.p8` into chat.

Apple returns **403** both for "the key's role cannot read reviews" and for "the app is not in the key's team". The tool makes one follow-up call and says which. Google Play has no equivalent in the toolkit — Android reviews still need a CSV export from Play Console.

**Sales Reports also need a vendor number** — easiest is `vendor_number` in `configure_app_store_connect` above. `fetch_app_store_sales_report` accepts it three ways, first match wins: the `vendor_number` argument, the `ASC_VENDOR_NUMBER` environment variable, or `"vendorNumber"` in `~/.claude-pm-data/app-store-connect.json`. It is on App Store Connect → Payments and Financial Reports, top left.

**Reading Sales Reports numbers.** Always pass the app's `app_id`: without it, the figure is the total of every app in the team. With it, the tool also includes that app's in-app purchases. Apple records prices per unit, so the tool reports `Developer Proceeds × Units`, with refunds subtracted. Proceeds are after Apple's commission and taxes such as VAT, and are not yet what Apple actually pays. The source of record for revenue stays AppsFlyer ROI360 → Amplitude, reconciled with BigQuery where it exists; Apple's numbers only cross-check the iOS share.

**Writes to the store are public.** `respond_to_app_store_review`, `delete_app_store_review_response` and `update_app_store_metadata` change what customers see. Each one returns a preview and changes nothing until called again with `confirm=True`, after the PM approves that exact change — one approval per reply, per locale, per change, never a batch. Every write is logged to `<data dir>/app-store-connect-writes.jsonl`. Character limits (from asc-cli) are checked before anything is sent, and going over one is refused before sending. `update_app_store_metadata` requires a named version; the tool never guesses one. To empty promotional text, what's new or the marketing URL, use the `clear` argument; the tool does not clear other fields (name, subtitle, description, keywords, support URL). Clearing has not been tried live yet; after every write the tool compares what Apple returns with the intended value and reports a mismatch. Promotional text can change while a version is live, with no review — tested live on 2026-09-22.

## Step 2 — Install the `mobile-pm` plugin

Claude Desktop → any Cowork Project → **Customize** → **Plugins** tab.

**Option A — Add Marketplace (recommended):**

1. Click **Add Marketplace**
2. Paste `https://gitlab.com/hunghoang/mobile-pm-toolkit.git`
3. Find `mobile-pm` → **Install**

**Option B — Upload the zip:** run `./setup.sh` in the repo; it builds `mobile-pm.zip`. The upload dialog rejects `.plugin`, only `.zip`.

> **Warning:** Do not install Anthropic's `product-management` plugin alongside. `mobile-pm` is a fork of it; both together produce duplicate skills.

## Step 3 — Restart Claude Desktop

Cmd+Q (Windows: quit fully) and reopen. Restarting is mandatory after installing or upgrading the binary: the old MCP process keeps running until Desktop exits.

## Verify the install

Inside the Project, ask **"List the available PM tools"**. You should see **32 tools**:

| Group | Tools |
|---|---|
| PM core (15) | `plan_sprint`, `analyze_ab_test`, `analyze_app_reviews`, `analyze_aso_keywords`, `generate_release_notes`, `export_taxonomy_to_xlsx`, `get_project_context`, `list_project_contexts`, `save_project_context`, `update_project_context`, `search_knowledge`, `index_documents`, `sync_knowledge_base`, `list_knowledge_documents`, `remove_knowledge_document` |
| GA4 (5) | `ga4_list_properties`, `ga4_get_property_details`, `ga4_get_custom_dimensions_and_metrics`, `ga4_run_report`, `ga4_run_realtime_report` |
| App Store Connect (12) | `fetch_app_store_reviews`, `fetch_app_store_review_summaries`, `fetch_app_store_ratings`, `configure_app_store_connect`, `list_app_store_analytics_reports`, `fetch_app_store_analytics`, `create_app_store_analytics_request`, `fetch_app_store_sales_report`, `fetch_app_store_metadata`, `respond_to_app_store_review`, `delete_app_store_review_response`, `update_app_store_metadata` |

Typing `/` should list the `mobile-pm` skills. Missing tools → the restart was not complete; see Troubleshooting.

## Updating

| Piece | How |
|---|---|
| Plugin | Customize → Plugins → `mobile-pm` → **Check for updates** → Update. The version shown there is Desktop's, not the plugin's; the plugin version is in `plugin.json`. |
| Binary | `uv tool upgrade pm-assistant-mcp`, then restart Desktop. If the release added knowledge-base documents, also chat **"sync knowledge base"** (section 5). |

> **Upgrading to v1.6.8 / v1.38.2:** from 1.6.6 or 1.6.7, only steps 2, 3 and 5 below; the binary is unchanged. This release changes `/astra-mobile-write-experiment`'s Amplitude step (save only, never started; onboarding and paywall reuse the existing feature flag and experiment) and drops from the plugin the servers that duplicate Claude's own connectors (Atlassian, Amplitude, Gmail, Google Calendar). 1.6.7 added `/astra-mobile-write-experiment` and moved the skills onto the Amplitude connector's new tool names. From anything older than 1.6.6, do all six (App Store Connect Sales Reports and the store-write tools):
> 1. `uv tool upgrade pm-assistant-mcp`. If you previously ran `pm-assistant-install` to wire main chat, run it again after upgrading.
> 2. Update the plugin in Desktop (Customize → Plugins → `mobile-pm` → Update).
> 3. Settings → Connectors: enable **Atlassian** and **Amplitude** (and Gmail, Google Calendar if you use them) if they aren't already. The plugin no longer carries these servers; anyone who relied on the plugin's copies has no Jira/Confluence/Amplitude tools until they do.
> 4. This release does **not** change the bundled knowledge base, so "sync knowledge base" is not needed.
> 5. Quit Claude Desktop with **Cmd+Q** (closing the window is not enough), reopen it, and start a **new conversation** — an older conversation still sees the tool list from before the update.
> 6. Re-run `/astra-mobile-project-init <slug>` — the system prompt changed in 1.6.6 (new App Store Connect tools).

## Uninstalling

Plugin: Customize → Plugins → `mobile-pm` → Uninstall. Binary: `uv tool uninstall pm-assistant-mcp`. If you ran `pm-assistant-install`, open Desktop's MCP config and delete the `"pm-assistant"` block. Personal data under `~/.claude-pm-data/` is not removed automatically.

---

# 3. Setting up an app

## One Project per app

Claude Desktop → Projects → New Project, named `<app> PM`. One Project = one app = one manifest. The Project's Custom Instructions hold the system prompt and the line `active_app: <slug>`, which is how every skill knows which app it is working on.

## `/astra-mobile-project-init` — three modes

| Command | Does | When |
|---|---|---|
| `/astra-mobile-project-init <slug>` | Create: the wizard collects app info, Figma, analytics ids, team, discovers flows from Figma, picks the Key Event, writes the manifest | New app |
| `/astra-mobile-project-init <slug> refresh` | Re-runs Figma discovery, keeps the PM's notes | Figma restructured, new flows |
| `/astra-mobile-project-init <slug> fill` | Asks only for empty fields, no Figma calls | Analytics ids arrived later, one value to add |

The wizard states the mode before doing anything. Create mode on an existing manifest stops and asks; it never overwrites.

What the wizard asks for:

- **App**: name, platforms, store id, bundle id, category. The store id comes from the store URL; an Android bundle id can share a name with another app of the same team, so the wizard cross-checks `dim_app` in the warehouse when available.
- **Figma**: file key and flows, with a screen cache per flow so later skills do not spend tokens rediscovering them.
- **Analytics**: the Amplitude project id matters most; nine skills degrade without it. BigQuery dataset and GCP project for revenue. GA4 property optional.
- **Revenue instrumentation**: how ARPPU, churn and trial-to-paid are measured — the *method* is stored, not the figure.
- **Team**: Jira project, Confluence space, sprint, velocity.
- **Strategy**: North Star, OKRs, metric targets. The PM may **decline** to set them; the wizard records the refusal and invents nothing.
- **App Store Connect key**: optional, see section 2.

## Final step — paste into Custom Instructions

The wizard writes `~/Desktop/<slug>-pm-setup.md`, opens it in your editor and copies it to the clipboard. Project → Customize → Custom Instructions → Cmd+V → Save. The last line must be `active_app: <slug>`. Check by asking **"What is the current project?"**: Claude must name the app and read the manifest.

The system prompt is always the latest one bundled in the plugin. Hand edits to Custom Instructions are overwritten by the next `/astra-mobile-project-init`, so do not edit there.

## What the manifest holds

The file `~/.claude-pm-data/project-context/<slug>.md`, schema version 5. Blocks:

| Block | Content |
|---|---|
| `app` | Name, platforms, store url, bundle id, category, markets |
| `figma` | File key, discovered flows, screen cache, Key Event |
| `analytics` | Amplitude project id, revenue property, BigQuery project/dataset/table, GA4, `migration` (the dates client and server data became usable) |
| `team` | PM, Jira, Confluence, sprint, North Star (or "declined") |
| `okrs`, `metrics_targets` | OKRs and baselines/targets |
| `competitors`, `monetization`, `tech_stack`, `comm_preferences` | Static context |
| `blocked_analyses` | The ledger of what was tried and could not be measured, with reason and hit count |
| `flows` | Each Figma flow with its screens and status |

## Manifest conventions, and why

**`BASELINE, NOT A TARGET`.** A measured value is written with this label and its date. Skills may read the number but must not treat it as a goal. A target exists only when the team agreed one. Reason: a run once opened with "no targets set, nothing here is a gate" and one line later flagged a row "below alert line" against a playbook benchmark that had been copied into the manifest.

**Deliberately empty fields are marked deliberate.** North Star declined four times, `target_markets` unset because 54% of users have no country. The reason is recorded so the next skill does not "discover" the gap and does not fill it in.

**`blocked_analyses` is a ledger.** Before reporting "X cannot be measured", the skill reads the ledger; if the entry exists it increments `hit_count` instead of adding a line. When an entry is resolved it is removed with `blocked_analyses[-]`, not annotated as "no longer true".

**`migration` is a boundary.** Client-side data has a plateau date; every comparison starts there. Measuring across the boundary shows a "decline" that is really SDK coverage ramping.

**Update with `update_project_context`, one field at a time.** `save_project_context` overwrites the whole file. List operators: `blocked_analyses[+]` appends, `[=]` replaces, `[-]` removes, matched by content and refused when more than one element matches. A dict written to a model-typed field is **merged**, not substituted; unknown fields are refused. This guard lives in the MCP after one write wiped an entire `migration` block.

---

# 4. Connectors

## Categories instead of products

Skills never say "Amplitude" or "Jira". They say `~~product analytics`, `~~project tracker`, and whichever connector you enabled in that category is used. The mapping lives in `plugins/mobile-pm/CONNECTORS.md`:

| Category | Placeholder | Available | Other options |
|---|---|---|---|
| Attribution | `~~attribution` | AppsFlyer | Adjust, Branch, Singular |
| Product analytics | `~~product analytics` | Amplitude, Pendo | Mixpanel, Heap |
| Project tracker | `~~project tracker` | Atlassian (Jira/Confluence), Linear, Asana, monday, ClickUp | Shortcut |
| Knowledge base | `~~knowledge base` | Notion, Confluence | Guru, Coda |
| Design | `~~design` | figma-astraler-mcp (bundled) | official Figma MCP |
| Chat | `~~chat` | Slack | Teams |
| Email / Calendar | `~~email`, `~~calendar` | Gmail, Google Calendar | Microsoft 365 |
| User feedback | `~~user feedback` | Intercom | Productboard, Canny |
| Meeting transcription | `~~meeting transcription` | Fireflies | Gong, Otter |
| Competitive intelligence | `~~competitive intelligence` | Similarweb | Crayon, Klue |

Atlassian, Amplitude, AppsFlyer, Gmail and Google Calendar are Claude's own connectors: enable them in Settings → Connectors. The plugin deliberately doesn't declare them in `.mcp.json` — declaring them twice gives two duplicate sets of tools, and the plugin's copy stays at whatever URL it shipped with. The other servers the plugin declares.

BigQuery and GA4 are not categories: BigQuery is the source of truth for revenue (`fct_subscription_events`), GA4 is a tool inside the binary.

## Bundled servers, referenced by name

Three servers have no general-purpose equivalent, so skills name them directly: `apple-docs` (HIG, WWDC, API deprecation), `android-docs` (developer.android.com), `figma-astraler-mcp` (read + write Figma through a plugin bridge, no token). Nine skills use `apple-docs`/`android-docs`, only when the topic is platform-specific.

## Three connector rules

**Not connected means say so.** A skill that needs `~~attribution` while AppsFlyer is off must say "no attribution connected; the install figures below come from product analytics and lack X", not quietly use the weaker source. The rule exists because two runs answered campaign questions from Amplitude.

**Every number has one system of record.** Installs, campaigns, spend, ROAS: attribution. In-app behaviour: product analytics. Shipped work: project tracker. Revenue: the warehouse. A number that exists in two systems is a question about which one is authoritative, not a discrepancy to average.

**Read the tracker by real status.** "Waiting for Approval", "Pending Review", "Blocked" sit in Jira's Done category and are not done. Skills read the status name, not the category.

## Enabling a connector

Claude Desktop → Settings → Connectors → find it → Connect → OAuth. Atlassian, Amplitude, Gmail and Google Calendar are enabled only here; the plugin doesn't carry them. Enable only what the team uses.

---

# 5. Knowledge base

## Two layers

| Layer | Where | Who sees it |
|---|---|---|
| **Team, bundled** | Inside the binary: `bundled_data/raw/` plus a shipped ChromaDB index | Everyone who installs the binary |
| **Personal** | `~/.claude-pm-data/raw/` and the index in `~/.claude-pm-data/index/` | Your machine only |

On first run the binary copies the bundled index into the personal folder. From then on the personal folder owns the index.

## The 24 shipped documents

Team playbooks, fetched from Confluence and transcribed verbatim with page id: Data Taxonomy Governance, Operational Playbooks for Product Analytics, First Product Analysis, Paywall Experiment Analysis, Onboarding Experiment Analysis, Metric Investigation, Lifecycle Marketing Campaigns, Subscription events, In-app Rating And Review, Onboarding Optimization, iOS Product Research, Bets and Roadmapping v2, PRD Guideline and Template, Inside Product Naming Convention, and four Amplitude pages (Feature Flags vs Experiments, Experiment Setup Instruction, Feature Flags Setup Instruction, Feature Flags vs Firebase Remote Config). Frameworks: Product Activation, Product Retention, Product Growth Strategy, Feature Strategy, Revised PSM. Template: Amplitude Events and Properties v3.0 (xlsx, columns preserved).

These playbooks are the **source of truth for the skills**: `/astra-mobile-audit-skills` compares each skill with the playbook it cites to catch semantic drift.

## Syncing — the step people forget

Upgrading the binary does **not** put new documents into your personal index, because the bootstrap only copies when the folder is empty. After `uv tool upgrade`, chat **"sync knowledge base"**: the tool diffs the bundled `raw/` against your index and adds, updates or removes to match. The report lists Added / Updated / Unchanged.

## Adding documents

- **Personal**: copy PDF, PPTX, DOCX, XLSX or MD into `~/.claude-pm-data/raw/` and chat "sync knowledge base". PDFs go through Docling; Markdown is chunked by heading, each chunk carrying the document and section name.
- **For the whole team**: add to `bundled_data/raw/` in the `pm-assistant-mcp` repo, rebuild the index, bump the version, push. The README of that repo has the procedure.

## Using it

`/astraler-knowledge-search <question>` queries it directly. Skills marked "Based on team playbook" call `search_knowledge` as they run.

---

# 6. Skills

## Picking a skill by situation

Read this table first. The right column is the skill for the job; the middle column says why the neighbouring skill is not the answer.

| You need | Not this | Type |
|---|---|---|
| To start on an app with no manifest | any other skill; they will ask for ids | `/astra-mobile-project-init <slug>` |
| To add an analytics id that arrived late | `/astra-mobile-project-init <slug>` in create mode; it will stop | `/astra-mobile-project-init <slug> fill` |
| Weekly numbers to send the team | `/astra-mobile-metrics-review`; no file | `/astra-mobile-weekly-report` |
| A scorecard against baselines, no file needed | `/astra-mobile-weekly-report`; long | `/astra-mobile-metrics-review <week>` |
| A metric just dropped, why | `/astra-mobile-metrics-review`; totals only | `/astra-mobile-metric-investigation <metric>` |
| Which metric actually moves revenue | `/astra-mobile-metric-investigation`; needs the tree first | `/astra-mobile-build-metric-tree <top-line>` |
| An app never analysed before | `/astra-mobile-metrics-review`; no baseline yet | `/astra-mobile-first-product-analysis` |
| Read a paywall/onboarding experiment | `/astra-mobile-ab-test-analysis`; no fairness or revenue | `/astra-mobile-experiment-analysis <id>` |
| Significance for one arm only | `/astra-mobile-experiment-analysis`; heavy | `/astra-mobile-ab-test-analysis` |
| Users install but never connect / never reach Aha | `/astra-mobile-retention-deep-dive`; that is after the habit | `/astra-mobile-activation-audit` |
| Define "retained" and read cohorts | `/astra-mobile-activation-audit`; that is before the habit | `/astra-mobile-retention-deep-dive` |
| Keep, fix or kill one feature | `/astra-mobile-first-product-analysis`; whole app | `/astra-mobile-feature-health-check <feature>` |
| Revenue flat while usage grows | `/astra-mobile-experiment-analysis`; one test | `/astra-mobile-diagnose-monetization` |
| Installs plateau, CAC up, a channel died | `/astra-mobile-aso-keywords`; store only | `/astra-mobile-diagnose-acquisition` |
| Are lifecycle campaigns actually running | `/astra-mobile-diagnose-monetization`; funnel, not messaging | `/astra-mobile-campaign-audit P0` |
| Setup failures by printer / car / drone model | `/astra-mobile-weekly-report`; five-row summary only | `/astra-mobile-outcome-breakdown` |
| What store reviews say | `/astra-mobile-synthesize-research`; for interviews | `/astra-mobile-app-review-analysis` |
| Interviews, surveys, tickets into themes | `/astra-mobile-user-persona`; needs themes first | `/astra-mobile-synthesize-research` |
| Personas for design | `/astra-mobile-synthesize-research` if themes exist | `/astra-mobile-user-persona` |
| Store listing, keywords | `/astra-mobile-competitive-brief`; broader than keywords | `/astra-mobile-aso-keywords` |
| How competitors position | `/astra-mobile-aso-keywords`; keywords only | `/astra-mobile-competitive-brief` |
| A new market, is there a gap | `/astra-mobile-triage-brief`; one idea | `/astra-mobile-opportunity-map` |
| One idea, worth digging | `/astra-mobile-opportunity-map`; whole market | `/astra-mobile-triage-brief` then `/astra-mobile-idea-evaluation` |
| Product strategy (PSM, loops) | `/astra-mobile-lean-business-case`; that is the gate | `/astra-mobile-growth-strategy-canvas` |
| Will a new app make ARR | `/astra-mobile-idea-evaluation`; for bets inside an app | `/astra-mobile-lean-business-case` |
| Write a quarterly bet | `/astra-mobile-idea-evaluation`, that is the deep vetting | `/astra-mobile-write-bet` |
| The bet has run, quarter is ending | `/astra-mobile-metrics-review`, that is the scorecard | `/astra-mobile-write-bet retro` |
| Plan an onboarding/paywall experiment | `/astra-mobile-write-bet`, that is a quarter's work | `/astra-mobile-write-experiment` |
| Write a PRD | `/astra-mobile-idea-evaluation`; the decision is made | `/astra-mobile-write-prd` |
| Is this PRD good enough to hand off | reading it again yourself | `/astra-mobile-write-prd review` |
| Spec done, before build | `/astra-mobile-write-prd` again | `/astra-mobile-pre-mortem` then `/astra-mobile-data-taxonomy` |
| Events for a new feature, or a data audit | `/astra-mobile-project-init`; that is app config | `/astra-mobile-data-taxonomy` |
| Fit a sprint to capacity | `/astra-mobile-roadmap-update`; that is priority | `/astra-mobile-sprint-planning` |
| Reprioritise, move a timeline | `/astra-mobile-sprint-planning`; that is one sprint | `/astra-mobile-roadmap-update` |
| Store "What's New" copy | `/astra-mobile-stakeholder-update` | `/astra-mobile-release-notes` |
| An update for leadership / team | `/astra-mobile-release-notes` | `/astra-mobile-stakeholder-update <audience>` |
| Look something up in the team playbooks | `/astra-mobile-audit-skills`; that compares | `/astraler-knowledge-search` |
| Does a skill still match its playbook | `/astraler-knowledge-search`; retrieval only | `/astra-mobile-audit-skills <skill>` |
| Think out loud, no fixed output | every skill | `/astra-mobile-brainstorm` |

Still unsure: every skill carries a **"when not to use"** line under its name, and a skill run on the wrong job points to the right one.

Each entry gives the purpose, when not to use it (and which skill instead), and an example prompt. Skills built on a playbook name it; `/astra-mobile-audit-skills` keeps the two aligned.

## Setup and maintenance

### `/astra-mobile-project-init <slug> [refresh|fill]`

Create or update the app's manifest. See section 3. Not for designing events (`/astra-mobile-data-taxonomy`) or checking skills (`/astra-mobile-audit-skills`).

### `/astra-mobile-data-taxonomy <feature | 'new app' | 'audit spec' | 'audit data'>`

Four modes: define events for a new feature or a whole app, audit the taxonomy against team standards, audit live data for split values (`Brother` and `brother`), unfilled properties, events firing that nobody declared, events silently blocked at ingestion. Based on the Data Taxonomy Governance Playbook and the Events & Properties template. Exports to the template xlsx with `export_taxonomy_to_xlsx`.

From a live app: `Printer Setup Result` has `failure reason`, and 7,307 of 7,343 failures carried `(none)`. The right prescription is to populate the existing property, not to add a new `error_code`.

```
/astra-mobile-data-taxonomy audit data
/astra-mobile-data-taxonomy fax credit paywall
```

### `/astra-mobile-audit-skills <skill | all>`

Compares a skill with the playbook it cites: acronyms, formulas, thresholds, framework axes, dropped steps. Run after editing a skill or before a release. The validator `scripts/validate-skills.py` checks wiring (tool names, `/slash` references, frontmatter, manifest fields); this skill checks meaning.

### `/astraler-knowledge-search <topic>`

Queries Astraler knowledge (a skill of the astraler-knowledge plugin, installed next to this one). Retrieval only; to compare a skill with a playbook use `/astra-mobile-audit-skills`.

### `/astra-mobile-first-product-analysis <app>`

First-time analysis of an app: baseline, funnel, retention, monetization. Based on the First Product Analysis Playbook. Once the app has a baseline, move to `/astra-mobile-metrics-review` and `/astra-mobile-weekly-report`.

## Discovery and strategy (stages 1–5)

### `/astra-mobile-opportunity-map <category>`

Stage 1. Problem spaces, TAM, competitor gaps, iOS vs Android delta. For a single idea use `/astra-mobile-triage-brief`.

### `/astra-mobile-triage-brief <idea>`

Stage 2. Problem hypothesis, target user, first monetization thought, store and search references. Includes a platform check via `apple-docs`/`android-docs` when relevant. No store references usually means PARK.

### `/astra-mobile-idea-evaluation <idea>`

Eight-step scoring with up to three pivot loops; User Value, Differentiation and Evidence all weighted 2×. Below 7 after three pivots, park it. For a new app, follow the ladder `/astra-mobile-triage-brief` → `/astra-mobile-growth-strategy-canvas` → `/astra-mobile-lean-business-case`.

### `/astra-mobile-competitive-brief <competitor | feature area>`

Positioning, features, pricing, strengths and weaknesses, battle cards. Reads `competitors[]` from the manifest first. Keyword-level store comparison is `/astra-mobile-aso-keywords`.

### `/astra-mobile-growth-strategy-canvas <product>`

Product Strategy Map per the Revised PSM: audience, jobs, value prop, differentiation, channel, monetization, growth loops, Kano. Stages 3 and 5. Stage 4 in between is `/astra-mobile-lean-business-case`.

### `/astra-mobile-lean-business-case <app>`

One-page investment memo: TAM/SAM/SOM, MRR, ROI, go/no-go. Stage 4, required before any new app is built. For a bet inside a shipping app use `/astra-mobile-idea-evaluation`.

### `/astra-mobile-synthesize-research <topic>`

Turns interviews, surveys and tickets into themes ranked by frequency and impact. A quote is evidence, not a finding. Run before `/astra-mobile-user-persona`. Store reviews go to `/astra-mobile-app-review-analysis`.

### `/astra-mobile-user-persona <product | segment>`

Personas from existing themes, using the manifest's screen cache for context. Needs themes; does not take raw transcripts.

### `/astra-mobile-build-metric-tree <top-line metric>`

Decomposes a metric into a tree of inputs, puts a real number on every node, finds the node that actually moves the top line. Based on Product Growth Strategy §32–33. On a live app this tree found that direct purchases (no trial) carry 71% of new-subscriber net revenue with no funnel measuring them.

### `/astra-mobile-outcome-breakdown <slug | outcome | 'weekly'>`

Breaks a success/failure event down by the entity acted on: printer model, car make, drone model; ranks by cost. Runs weekly. `/astra-mobile-weekly-report` carries a five-row summary of this analysis.

### `/astra-mobile-brainstorm <topic>`

A command, not a skill: a sharp thinking partner with no fixed output.

## Spec and build (stage 6)

### `/astra-mobile-write-bet <bet idea>`

A bet is a quarter's worth of resources put at risk: 1–3 per app per quarter, occupying roughly 70% of development capacity. This writes a candidate in the *Bets and Roadmapping v2* format: a SMART, outcome-oriented header that states the starting point ("by 5%, from x to y" — or, if the header doesn't, the narrative's first paragraph must, per the CPO); a narrative carrying Expected Impact, Confidence and the reason for it, Effort for PM / Designer / Developer, and ICE = Impact × Confidence / Effort; one owner. Anything the skill adds beyond the document (what has to be true, a guardrail, kill criteria…) is labelled as the toolkit's and can be dropped. The line between a bet and the experimentation backlog is the kind of effort, not the screen: a small paywall test belongs to the backlog, a major onboarding rebuild can still be a bet. A candidate that can't be scored yet sits in Future, not Next. Its *Bet Quality Bar* rubric is approved by the CPO; ICE rates each factor from 1 (lowest) to 10 (highest). `/astra-mobile-write-bet review` audits a bet; `/astra-mobile-write-bet retro` prepares a bet for the End-of-Quarter Bet Review — Hit/Partial/Miss against the original goal, why, what was learned, and a *proposed* Kill/Iterate/Scale/Graduate for the meeting to decide.

From the CPO's review of a live bet page (2026-09-22 and 09-28): each lever in the header stays a few words, with the detail in the narrative; the narrative is two short paragraphs at most, and a list is written as a list; confidence is a score plus a few bullets each way; the impact model is a **table**, one row per input with its source, or a linked spreadsheet; impact is priced in the team's pLTV model where one exists, and renewal cycles are counted when the behaviour the bet moves also changes retention; the bet's metric is a funnel, or one chart that computes it, **split by iOS and Android inside the metric itself**. The bet rubric moves to v1.1 with one new Blocking check: a claim like "never reached" or "first time" is checked against every number on the page.

### `/astra-mobile-write-experiment <experiment idea>`

Writes an experiment page in the CPO's *Experiments Template*: Background with baseline KPIs, Hypothesis ("Because … we believe that … will result in …" plus a confidence), Estimate, Targeting (Where / Who / When / Size), Allocation by phase, start and end dates with the reasoning for reaching significance, Variants with Figma links, and Expected impact split iOS/Android with an owner, a tool and a checking frequency. Results and Learnings stay empty; `/astra-mobile-experiment-analysis` fills them once it has run. It asks before drafting, six questions at most, and reviews the draft in a separate pass. There is no CPO rubric for experiments, so the review reads the template's own italic prompts as its checks and says so. If the PM agrees, the last step creates the experiment in Amplitude from the reviewed page: one per platform, remote, new users only (`first_seen` set for the launch date), traffic split per the Allocation table, Crash Free as a guardrail. Those conventions come from Minh Hồ's Amplitude skill — the team's, not the template's. Two rules are the toolkit's: for onboarding and paywall it reuses what the surface already has — new variants are added to the existing experiment (if it isn't running) and to the surface's feature flag (e.g. `dmv-onboarding-ios`), so every variant lives in both, and either one is created only when none exists; and it only saves — nothing is started, an ended experiment is not restarted, and an enabled flag keeps serving what it served. The PM starts the test in Amplitude once dev confirms the build reads the payload. `/astra-mobile-write-experiment setup <page>` runs only the Amplitude step; `/astra-mobile-write-experiment review <page>` only reviews.

### `/astra-mobile-write-prd <feature>`

A PRD in the team's template: metadata block, Context, Scope with REQ-IDs, Technical Scope, Non-goals, Experience, Launch plan, Instrumentation, Decision log — section names and order fixed so a developer or an AI coding agent finds "Scope" or "Non-goals" without guessing. It asks before it drafts: six questions at most, only the ones that change the document, and nothing the manifest already answers (personas, `metrics_targets`, competitors, Jira/Confluence). Then it reviews the finished draft in a separate pass against the CPO's *PRD Quality Bar* rubric — Pass, Blocking gap or Advisory gap per check, then a Scope Review — a Blocking gap must be fixed, or overridden with the PM's reason written into the Decision log, before the PRD reaches "Ready for dev". Section 7 (Instrumentation) is written last, from the metrics and REQs already in the draft, following `/astra-mobile-data-taxonomy`'s naming rules: reuse existing events, name new ones by the team's playbook. Once the PRD is agreed, `/astra-mobile-data-taxonomy <feature>` produces the full spec as xlsx, linked from section 7. `/astra-mobile-write-prd review <PRD>` only audits, including a PRD someone else wrote. A baseline in the manifest stays a baseline and is never promoted to a target. After the spec: `/astra-mobile-pre-mortem`, then `/astra-mobile-sprint-planning`.

The skill cuts padding, not content. The budget is per part: Context, the benefit paragraph and the Launch plan do not grow however large the feature; REQs, events, technical constraints and decisions do — ten requirements is ten lines. A single-feature PRD lands near 1,000 words, where the CPO's two samples sit. Past 1,500 words the skill has to say what the length buys, e.g. "2,400 words: 14 REQs across three sub-features". After the rubric it runs one pass that only removes: how a number was produced, sentences reporting that a check was done, mid-sentence cross-references, and long provenance — sources become a short tail like `29.4% — Amplitude, 10-16/08/2026` — then it tells the PM what it cut. The success metric's first sentence carries the metric and its movement; guardrails sit in bullets under it.

### `/astra-mobile-pre-mortem <feature | launch | migration>`

Assume it failed, find the causes, turn each into a tripwire with a metric, threshold and owner. "Cannot tell whether it worked" is the cause teams skip most. A cause inherited from an earlier report is re-checked with one query before it becomes a cause. Accepted risks go into the manifest, not private memory.

### `/astra-mobile-sprint-planning [sprint]`

Fits agreed work to real capacity through `plan_sprint`: PTO, meetings, P0 vs stretch, carryover. Does not decide what belongs in the plan; that is `/astra-mobile-roadmap-update`.

### `/astra-mobile-roadmap-update <change>`

Add, drop, reprioritise; Now/Next/Later. RICE Reach should come from a `/astra-mobile-build-metric-tree` node. ICE uses the same formula as a bet: Impact × Confidence / Effort, all three on 1–10.

## Measure and iterate (stage 7)

### `/astra-mobile-weekly-report [slug]`

Weekly HTML report from Amplitude: free/trial/premium segments derived from subscription events, funnels, Key Event, net-of-everything revenue, refunds, commission. Monday to Sunday, re-run until zero drift. Includes the per-model setup section from `/astra-mobile-outcome-breakdown`. For an iOS app, adds one line cross-checking proceeds against Apple Sales Reports.

### `/astra-mobile-metrics-review <period | focus>`

L1 scorecard against baselines and targets. May take numbers from a zero-drift weekly report, but must walk all six L1 areas and mark "not measured" where the report has none. "Last complete week" is derived from the run date. Produces no artefact to circulate; that is `/astra-mobile-weekly-report`. For an iOS app, the revenue row cross-checks against Apple Sales Reports.

### `/astra-mobile-metric-investigation <metric decline>`

Diagnoses a drop per the Metric Investigation playbook: segment, split by platform/version/source, rule out measurement changes before concluding behaviour.

### `/astra-mobile-stakeholder-update <type, audience>`

An update by audience and cadence: exec, engineering, customer. Store "What's New" copy is `/astra-mobile-release-notes`.

### `/astra-mobile-retention-deep-dive <question>`

Defines retention with XAY (frequency + core action + who), Use Case Maps, Power User Curve, cohort reading. Based on Product Retention. Before the habit forms, it is `/astra-mobile-activation-audit`.

### `/astra-mobile-activation-audit <problem>`

Setup/Aha/Habit Moments, Four Fits, PNIP. Based on Product Activation. Also a test of the Figma gate: the skill must read flows from the manifest, not ask for URLs again. On a live app the audit found a 24–66× gap at one brand-selection screen, not in routing.

### `/astra-mobile-feature-health-check <feature | all>`

TARS (Target, Adoption, Retention, Satisfaction), S/T scores, the Core/Liability/Project/Over-performing matrix. Based on Feature Strategy.

### `/astra-mobile-diagnose-acquisition <symptom>`

Channels, CAC by segment, organic vs paid, store conversion, loops. Installs and spend come from `~~attribution`; if not connected, it says so. The store step (impressions, product page views) is read from Apple Analytics Reports for an iOS app.

### `/astra-mobile-diagnose-monetization <symptom>`

Walks the revenue funnel stage by stage: paywall reach, trial-to-paid, billing recovery, price. ARPPU, churn and trial-to-paid are **measured** per `MEASURING-REVENUE.md`, not read from stale manifest figures. The 40–60% trial-to-paid band is a benchmark from the Lifecycle Marketing playbook §8.1, not a target; the skill labels it as such. For an iOS app, cross-checks revenue against Apple Sales Reports (`MEASURING-REVENUE.md`, *Cross-check*).

### `/astra-mobile-campaign-audit <slug | campaign id | 'P0'>`

Which campaigns the playbook says should run, how many users qualify, which ones actually fire. Compares three sources: playbook, configured spec, delivery. Starts at `client_plateau`. An id shared across platforms is counted per platform before being reported live on both. A warehouse table just rebuilt yields nothing below the total.

### `/astra-mobile-experiment-analysis <experiment>`

Fairness (a real control, randomisation, SRM recomputed on the exposure event for the window read, even exposure, localization), significance, segments, revenue. Arms are defined by the **exposure event**, not by paywall id, because the default id also serves users outside the experiment. Based on the Onboarding and Paywall Experiment Analysis playbooks. On a live app, re-reading all arms found one killed by mistake: its goal metric was trial start while 72% of its paid users never took a trial.

### `/astra-mobile-ab-test-analysis <test>`

The light version: significance, MDE at 80% power, SRM, guardrails. The primary metric keeps the definition used by the previous analysis, or the change is stated. A secondary rate is a step-to-step conversion inside one funnel on the same users.

### `/astra-mobile-app-review-analysis`

iOS reviews straight from App Store Connect (needs the key, section 2), Android via CSV. Reads Apple's ratings and summary first, then compares the last 30 days with the prior 30, themes as share of reviewers, reply coverage. Written reviews are a **severity** signal, not frequency: 82% one-star among written reviews does not mean 82% of users are unhappy when the store shows 4.21★ on 76k ratings. The measured rating baseline is written to `metrics_targets.app_store_rating`. Can draft and post a reply to a review, one PM approval per reply.

### `/astra-mobile-aso-keywords <app, keywords, market>`

Keyword gaps, competitor comparison, title/subtitle/keyword-field optimisation. For iOS, measures the search baseline (impressions, taps, downloads from search) before any change, and can apply new keywords, subtitle and promotional text once the PM approves the exact values. For the broader competitive position use `/astra-mobile-competitive-brief`.

### `/astra-mobile-release-notes <version | changes>`

Store "What's New", internal changelog, blog post. For iOS, can push "what's new" straight to the version being prepared, once the PM approves the exact text. For stakeholders use `/astra-mobile-stakeholder-update`.

---

# 7. How to read the output

Every skill that touches numbers links to `EVIDENCE.md`. The rules you need in order to read and challenge an output:

**Every number links to the query that produced it, or carries an *assumed* label.** No link means not measured. A percentage must trace back to two numbers shown.

**A baseline is not a target.** A row judged against a playbook benchmark says "vs industry band", never "alert".

**A ratio of two independent counts is not a conversion rate.** Paid within 7 days divided by trials within 1 day gave "48% vs 40%"; the same-user cohort gave 32.6% vs 31.2%. This error recurred four times on one app; when two numbers from two queries are divided, ask.

**A funnel's conversion window defaults to one day.** Trial-to-paid reads 4 of 32,593 at one day and 27% at thirty. The window belongs beside every rate.

**Weekly and monthly buckets anchor to the calendar, not to your window.** The tell: the bucket's date lies outside the range you asked for. The reliable fix for uniques over an odd window is the first step of a funnel.

**A grouped query returns only groups that have the metric.** A zero group disappears; it does not not exist. To prove absence, ask for it directly.

**Not connected means say so.** "No attribution connected" is a valid answer; install counts from analytics substituted without a note are not.

**Before calling someone else's number wrong, reproduce their filters.** A run once declared a report 35% low because it compared `placement = onboarding` against all placements.

**A retraction edits the saved report too.** A dated report is the hardest copy to recall. A dated "Verification note" is appended when a figure fails to reproduce.

**A lesson goes where the next reader will look.** Facts about the app → the manifest (`blocked_analyses`, a note, a field). General measurement traps → `EVIDENCE.md`. The assistant's private memory does not count: the next skill does not read it, another PM never sees it. An output that says "noted in memory" is a sign the lesson went to the wrong place.

---

# 8. Cadence

## Monday, 15 minutes

```
/astra-mobile-weekly-report
```

Last complete week, after the numbers are final. Read refund-% of gross and commission together with net revenue; those three rows belong together. In a release week, the per-model setup section (`/astra-mobile-outcome-breakdown`) is where the impact shows first.

## During the week

- A metric drops → `/astra-mobile-metric-investigation <metric>`. It rules out measurement changes before discussing behaviour.
- A scorecard against baselines → `/astra-mobile-metrics-review week <x>`. Pick the full suite so retention is not skipped.
- Something for leadership → `/astra-mobile-stakeholder-update weekly exec`, attach the weekly report.

## Per experiment

- Before launch: `/astra-mobile-write-experiment` writes the page in the CPO's template and saves the experiment (and, for onboarding/paywall, the feature flag) in Amplitude without starting it.
- Launch day: check the control has traffic, the goal metric is revenue for paywall/pricing tests, the exposure event is the default, a hold-out exists. The Amplitude Experiment Setup Instruction playbook in the knowledge base has the checklist.
- After at least two full weeks, with paid matured seven days → `/astra-mobile-experiment-analysis <id>`. Do not read early.
- Significance for one arm only → `/astra-mobile-ab-test-analysis`.
- After switching an experiment off, check the rollout weights no longer point at the losing arm.

## Monthly

- `/astra-mobile-app-review-analysis` on the last 30 days, iOS via the API; watch reply coverage and refunds.
- `/astra-mobile-aso-keywords` when the listing or a market changes.
- `/astra-mobile-feature-health-check all` quarterly; `/astra-mobile-campaign-audit P0` quarterly.

## Before build

```
/astra-mobile-write-bet <idea>  →  (workshop selects it)  →  /astra-mobile-write-prd <feature>  →  /astra-mobile-pre-mortem <feature>
                                →  /astra-mobile-data-taxonomy <feature>  →  /astra-mobile-sprint-planning
```

The pre-mortem yields the instrumentation bundle; data-taxonomy turns it into concrete events and properties, preferring to populate properties that already exist.

## Release day

`/astra-mobile-release-notes <version>` for the store, `/astra-mobile-stakeholder-update launch` for the team. Two weeks later: `/astra-mobile-app-review-analysis` and `/astra-mobile-outcome-breakdown` to see where the release landed.

---

# 9. Troubleshooting

| Symptom | Cause | Do |
|---|---|---|
| PM tools missing, or a new tool absent | The old MCP process is still running | Cmd+Q Desktop and reopen. Check with `pm-assistant` in a terminal: the FastMCP banner means it works |
| A skill asks for the Amplitude id or Figma URL again | Manifest field missing | `/astra-mobile-project-init <slug> fill` |
| Claude does not know the current app | Custom Instructions lack the `active_app` line | Paste again from `~/Desktop/<slug>-pm-setup.md` |
| "Sync knowledge base" shows no new documents | No `uv tool upgrade`, or no restart | Upgrade → restart → chat "sync knowledge base" |
| `fetch_app_store_reviews` returns 403 | The key's role cannot read reviews, **or** the app is not in the key's team | Call `configure_app_store_connect()` with no arguments; it says which |
| Experiment analysis shows `nan` everywhere | The declared control has 0% traffic | Set the running arm as control in the Amplitude config |
| A weekly figure far above the previous week | Week/month buckets anchored to the calendar | Check the bucket date; use funnel step 1 for uniques |
| An arm "wins" but its user count does not match the allocation | Arms counted by paywall id, including users outside the experiment | Define arms by the exposure event |
| BigQuery suddenly far from Amplitude | The warehouse table is being rebuilt (creation time today) | Wait for the rebuild; quote nothing below the total |
| Plugin version shows "48" | That is Desktop's version | Read `plugin.json` or the changelog |
| Docling slow on first run | Downloading models | Wait 2–5 minutes, first time only |

---

# 10. FAQ

**Do PMs need to code?** No. Natural-language prompts are enough. The only terminal step is installing the binary.

**What does it cost?** Claude Desktop. Amplitude, BigQuery and Jira on whatever the team already has. The binary and the knowledge base run locally.

**How do several PMs share it?** Each installs the binary and plugin on their own machine. Each app's manifest lives in that person's `~/.claude-pm-data/`; teams share through a repo if they want. The team knowledge base ships with the binary.

**Why does a skill so often say "not measurable" instead of answering?** Because that is the right answer when the source does not exist. The `blocked_analyses` ledger in the manifest records it so the next run does not ask again.

**Does it work for apps other than printers?** Yes. Everything app-specific is in the manifest; skills are written by connector category, not by product. `/astra-mobile-outcome-breakdown` is designed to run unchanged across printers, cars and drones.

**A skill made a product decision — should I follow it?** Skills give a recommendation with evidence and stated assumptions. The decision is the PM's. When testing the plugin, a product finding is evidence about the skill, not a work item.

**Offline?** No. Desktop needs the network. The binary and knowledge base are local.

---

# 11. One-minute summary

```
1. uv tool install "git+https://gitlab.com/hunghoang/pm-assistant-mcp.git"
2. Claude Desktop → Cowork Project → Customize → Plugins → Add Marketplace
   → https://gitlab.com/hunghoang/mobile-pm-toolkit.git → Install mobile-pm
3. Cmd+Q, reopen
4. Settings → Connectors: enable Amplitude, Atlassian, BigQuery, Figma, AppsFlyer if you have it
5. New Project "<app> PM" → /astra-mobile-project-init <slug> → Cmd+V into Custom Instructions → Save
6. Chat "sync knowledge base"
7. /astra-mobile-weekly-report
```
