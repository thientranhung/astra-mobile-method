---
version: "1.3"
status: review
date: 2026-11-14
---

# Mobile project document structure (the SPARK space)

> **Source.** The folder tree is read from the Confluence space **SPARK** (Spark, the first mobile project on the
> standard), created by Hùng Hoàng on 2026-11-09 and read on 2026-11-13. On that date it held 39 folders and no
> documents yet. Which document type goes into which folder, and which plugin skill files it, comes from the
> plugin's `standards/registry.yaml`. **Sections marked "(toolkit's reading)" are inferred from the structure. The
> CPO has not confirmed them.**

## What this is

Every Astraler mobile app gets one Confluence space with the same folder tree. The tree is the team standard for
**where a project document lives**, so anyone can find an app's bets, PRDs, experiments or store reports without
asking. Numbered prefixes (`1.`, `2.1`, …) keep folder titles unique inside a space and keep the order stable.
Skills that file documents find a folder by its title.

## The tree

```
Spark Home
├── 1. Strategy & Management
│   ├── 1.1 Roadmap
│   ├── 1.2 Bets
│   ├── 1.3 Weekly Check-ins
│   └── 1.4 Plans & Reports
├── 2. Production
│   ├── 2.1 PRD
│   │   ├── Bet PRDs
│   │   ├── Experiment PRDs
│   │   └── Bug fix, Enhance & Tech debt PRDs
│   ├── 2.2 Dev Specs
│   │   ├── iOS Specs
│   │   └── Android Specs
│   ├── 2.3 Releases
│   ├── 2.4 QA & Testing
│   └── 2.5 App Submission Checklist
├── 3. Business & Growth
│   ├── 3.1 UA Campaigns
│   ├── 3.2 Monetization (IAP & IAA)
│   ├── 3.3 Notification
│   ├── 3.4 ASO & Product Page
│   └── 3.5 Store Vitals
├── 4. Data & Insights
│   ├── 4.1 iOS Experiments
│   │   ├── [iOS] Onboarding
│   │   ├── [iOS] Paywall
│   │   ├── [iOS] Feature
│   │   ├── [iOS] Product Page
│   │   └── [iOS] Ads
│   ├── 4.2 Android Experiments
│   │   ├── [Android] Onboarding
│   │   ├── [Android] Paywall
│   │   ├── [Android] Feature
│   │   ├── [Android] Product Page
│   │   └── [Android] Ads
│   ├── 4.3 Research
│   ├── 4.4 Marketing Reports
│   └── 4.5 Analytics Reports
└── 9. Archive
```

## What goes in each folder

The "Standard" column is the state of the team template for that document type: **CPO** means a CPO document exists
(PRD Guideline & Template, Bets and Roadmapping v2, Experiments Template), synced as a snapshot that is still
unverified. **None** means there is no team template yet; the skill drafts with the toolkit's default and labels
the draft that way.

| Folder | Document | Written with (plugin skill) | Standard |
|---|---|---|---|
| 1.1 Roadmap | The app's roadmap: Now / Next / Future view of bets | `/astra-mobile-roadmap-update` | None |
| 1.2 Bets | One page per bet: SMART header, narrative, one owner, ICE score | `/astra-mobile-write-bet` | CPO (Bets and Roadmapping v2, Bet Quality Bar) |
| 1.3 Weekly Check-ins | The weekly business review of the app | `/astra-mobile-weekly-report` | None |
| 1.4 Plans & Reports | Plans, business cases, stakeholder updates, quarter reports | `/astra-mobile-stakeholder-update`, `/astra-mobile-lean-business-case` | None |
| 2.1 PRD › Bet PRDs | PRD for work that comes from a bet | `/astra-mobile-write-prd` | CPO (PRD Guideline & Template, PRD Quality Bar) |
| 2.1 PRD › Experiment PRDs | PRD for an in-app experiment's build | `/astra-mobile-write-prd` | CPO |
| 2.1 PRD › Bug fix, Enhance & Tech debt PRDs | PRD for maintenance and unplanned work | `/astra-mobile-write-prd` | CPO |
| 2.2 Dev Specs › iOS / Android Specs | Engineering specs per platform | no skill (developers) | None |
| 2.3 Releases | Release notes per version | `/astra-mobile-release-notes` | None |
| 2.4 QA & Testing | Test plans, QA results | no skill (QA) | None |
| 2.5 App Submission Checklist | The store submission checklist per release | no skill | None |
| 3.1 UA Campaigns | User acquisition campaign plans and audits | `/astra-mobile-campaign-audit`, `/astra-mobile-diagnose-acquisition` | None |
| 3.2 Monetization (IAP & IAA) | Subscriptions and in-app purchases (IAP), in-app ads (IAA): pricing, paywall, ad placements | `/astra-mobile-diagnose-monetization` | None |
| 3.3 Notification | Push, email and in-app messaging plans (lifecycle) | no skill | None |
| 3.4 ASO & Product Page | Store listing: keywords, screenshots, product page tests | `/astra-mobile-aso-keywords`, `/astra-mobile-competitive-brief` | None |
| 3.5 Store Vitals | Ratings, reviews, crash and store health | `/astra-mobile-app-review-analysis` | None |
| 4.1 / 4.2 Experiments › [platform] <area> | One page per experiment, filed by platform, then by area | `/astra-mobile-write-experiment`, `/astra-mobile-experiment-analysis`, `/astra-mobile-ab-test-analysis` | CPO (Experiments Template) |
| 4.3 Research | User research, personas, opportunity maps | `/astra-mobile-synthesize-research`, `/astra-mobile-user-persona`, `/astra-mobile-opportunity-map` | None |
| 4.4 Marketing Reports | Marketing performance reports | no skill | None |
| 4.5 Analytics Reports | Metrics reviews, retention and activation analyses, metric investigations | `/astra-mobile-metrics-review`, `/astra-mobile-retention-deep-dive`, `/astra-mobile-activation-audit`, `/astra-mobile-metric-investigation` | None |
| 9. Archive | Superseded or finished documents, moved here instead of deleted | — | — |

## Playbooks to read for each folder (Đọc playbook nào trước khi viết)

The company playbooks and standards in this knowledge base that apply to each folder. Read them before writing the
document; `get_document <path>` opens one. Folders with no playbook are gaps.

| Folder | Read first (knowledge base path) |
|---|---|
| 1.1 Roadmap, 1.2 Bets | Bets and Roadmapping v2 (`co/pm/std/bets-roadmapping.md`), Bet Quality Bar (`co/pm/std/bet-quality-bar.md`), Feature Strategy (`co/pm/strategy/feature-strategy.md`) |
| 1.3 Weekly Check-ins | Operational Playbooks for Product Analytics (`co/pm/analytics/operational-playbooks.md`), Metric Investigation (`co/pm/analytics/metric-investigation.md`) |
| 1.4 Plans & Reports | Product & Growth Strategy (`co/pm/strategy/product-growth-strategy.md`), Revised PSM template (`co/pm/strategy/product-strategy-map.md`) |
| 2.1 PRD (all three) | PRD Guideline and Template (`co/pm/std/prd-guideline.md`). For its Instrumentation section: Data Taxonomy & Governance (`co/pm/analytics/data-taxonomy-governance.md`), Events and Properties Template v3.0 (`co/pm/analytics/events-properties-template.md`) |
| 2.1 › Experiment PRDs, 4.1 / 4.2 Experiments | Experiments Template (`co/pm/std/experiment-template.md`), Amplitude Experiment Setup (`co/pm/analytics/amplitude-experiment-setup.md`), Feature Flags vs Experiments (`co/pm/analytics/amplitude-flags-vs-experiments.md`) |
| … [platform] Onboarding | Onboarding Optimization (`co/pm/growth/onboarding-optimization.md`), Product Activation (`co/pm/strategy/product-activation.md`), Onboarding Experiment Analysis (`co/pm/growth/onboarding-experiment-analysis.md`) |
| … [platform] Paywall | Paywall Experiment Analysis (`co/pm/growth/paywall-experiment-analysis.md`) |
| 2.2 Dev Specs | Feature Flags Setup, payload convention (`co/pm/analytics/amplitude-feature-flags-setup.md`), Flags vs Firebase Remote Config (`co/pm/analytics/amplitude-flags-vs-remote-config.md`), Product Index & Naming Convention (`co/pm/analytics/naming-convention.md`) |
| 2.3 Releases, 2.4 QA, 2.5 Submission | none yet |
| 3.1 UA Campaigns | none yet |
| 3.2 Monetization (IAP & IAA) | Paywall Experiment Analysis, Subscription events (`co/pm/analytics/subscription-events.md`), Product ID format in Naming Convention |
| 3.3 Notification | Lifecycle Marketing Campaigns (`co/pm/growth/lifecycle-marketing.md`) |
| 3.4 ASO & Product Page | iOS Product Research, keyword sources (`co/pm/growth/ios-product-research.md`) |
| 3.5 Store Vitals | In-app Rating And Review (`co/pm/growth/in-app-rating-review.md`) |
| 4.3 Research | iOS Product Research, Feature Strategy (TARS) |
| 4.4 Marketing Reports | Lifecycle Marketing Campaigns, KPI thresholds section |
| 4.5 Analytics Reports | First Product Analysis (`co/pm/analytics/first-product-analysis.md`), Metric Investigation, Product Retention (`co/pm/strategy/product-retention.md`), Product Activation |

## How it fits the method (Gắn với phương pháp)

**Stages fill folders.** The plugin moves an app through stages (`setup/stages.json`). Each stage's skills file into
these folders:

| Stage | Goal | Folders it fills |
|---|---|---|
| discovery | Find a problem worth solving | 4.3 Research, 3.4 ASO (keyword research) |
| strategy | Define the strategy, prove the business case | 1.4 Plans & Reports |
| definition, design | Say what to build and how it is measured | 2.1 PRD; tracking plan under the PRD's Instrumentation |
| build | Build v1 with tracking from day one | 2.2 Dev Specs, 2.4 QA & Testing, 4.1 / 4.2 (experiment setup), 2.3 Releases |
| launch | Ship, fix the store listing, read the first numbers | 2.3 Releases, 2.5 App Submission Checklist, 3.4 ASO, 3.5 Store Vitals, 4.5 (first product analysis), 1.3 Weekly Check-ins |
| growth | Quarterly bets, experiments, diagnostics | 1.1 Roadmap, 1.2 Bets, 2.1 › Bet PRDs, 4.1 / 4.2 Experiments, 4.5 Analytics Reports, 1.3 Weekly Check-ins |

**Rules that apply to every document in the tree.** These come from the plugin's PM rules (`setup/pm-assistant.md`):
- **Read the standard first.** Before drafting, read the document type's entry in `standards/registry.yaml` and its
  template. Never copy the structure of older documents already in Confluence.
- **Every number names its source.** Give the chart, query, document or manifest field. A number that was not
  measured is labelled an estimate (`EVIDENCE.md`).
- **Plain English** for anything in Confluence: short sentences, common words, no idioms (`LANGUAGE.md`).
- **The PM approves, then the document is filed** in the folder its registry entry names. A skill asks before it
  writes to Confluence.
- **Versions are kept.** A changed document gets a new version; the old one goes to 9. Archive, not to the bin. The
  knowledge base keeps both and searches the latest.

## Where does it go? (Lưu ở đâu?)

Quick answers, one per document type. Each line gives the folder path in the app's Confluence space.

### 1. Strategy & Management: bets, roadmap, weekly check-ins, plans

- **A bet** (một bet, đề xuất bet) → 1. Strategy & Management › 1.2 Bets.
- **The roadmap** (roadmap của app) → 1. Strategy & Management › 1.1 Roadmap.
- **A weekly check-in or weekly business review** (báo cáo tuần) → 1. Strategy & Management › 1.3 Weekly Check-ins.
- **A plan, business case or stakeholder update** (kế hoạch, báo cáo cho lãnh đạo) → 1. Strategy & Management › 1.4 Plans & Reports.

### 2. Production: PRDs, dev specs, releases, QA, store submission

- **The PRD of a bet** (PRD của một bet) → 2. Production › 2.1 PRD › Bet PRDs.
- **The PRD of an experiment** (PRD cho thí nghiệm) → 2. Production › 2.1 PRD › Experiment PRDs.
- **A bug fix, enhancement or tech debt PRD** (PRD sửa lỗi, cải tiến, nợ kỹ thuật) → 2. Production › 2.1 PRD › Bug fix, Enhance & Tech debt PRDs.
- **An iOS or Android dev spec** (spec kỹ thuật cho dev) → 2. Production › 2.2 Dev Specs › iOS Specs or Android Specs.
- **Release notes** (ghi chú phát hành) → 2. Production › 2.3 Releases.
- **A test plan or QA result** (kế hoạch test, kết quả QA) → 2. Production › 2.4 QA & Testing.
- **The store submission checklist** (checklist nộp App Store / Google Play) → 2. Production › 2.5 App Submission Checklist.

### 3. Business & Growth: UA, monetization (IAP & IAA), notifications, ASO, store vitals

- **A UA campaign plan or audit** (chiến dịch quảng cáo kéo user) → 3. Business & Growth › 3.1 UA Campaigns.
- **Pricing, paywall, subscription or in-app ads** (giá, gói trả phí, quảng cáo trong app) → 3. Business & Growth › 3.2 Monetization (IAP & IAA).
- **A push, email or in-app message plan** (thông báo đẩy, email, lifecycle) → 3. Business & Growth › 3.3 Notification.
- **ASO keywords or the store product page** (từ khoá ASO, trang sản phẩm trên store) → 3. Business & Growth › 3.4 ASO & Product Page.
- **Ratings, reviews, crashes, store health** (đánh giá, review, crash) → 3. Business & Growth › 3.5 Store Vitals.

### 4. Data & Insights: experiments (thí nghiệm iOS, Android), research, reports

- **An iOS experiment** (thí nghiệm trên iOS) → 4. Data & Insights › 4.1 iOS Experiments › [iOS] Onboarding, Paywall, Feature, Product Page or Ads.
- **An Android experiment** (thí nghiệm trên Android), for example an Android paywall test → 4. Data & Insights › 4.2 Android Experiments › [Android] Paywall (or Onboarding, Feature, Product Page, Ads).
- **User research or a persona** (nghiên cứu người dùng, persona) → 4. Data & Insights › 4.3 Research.
- **A marketing report** (báo cáo marketing) → 4. Data & Insights › 4.4 Marketing Reports.
- **A metrics review, retention or activation analysis, metric investigation** (báo cáo số liệu, phân tích retention) → 4. Data & Insights › 4.5 Analytics Reports.

### 9. Archive: old versions

- **An old or superseded document** (tài liệu cũ, bản đã thay) → 9. Archive.

## How the structure reads (toolkit's reading)

- **Four layers, one loop.** Strategy decides what to bet on. Production builds and ships it. Business & Growth sells
  and grows it. Data & Insights measures what happened and feeds the next round of bets. The numbering follows that
  order.
- **Three kinds of work, three PRD folders.** This matches the three PRD tracks in Bets and Roadmapping v2:
  - bets, about 70% of dev capacity, so roughly 70% of PRDs;
  - in-app experiments;
  - maintenance or unplanned work.
- **iOS and Android are separate wherever they ship separately.** Dev specs and experiments are split by platform,
  because each store runs its own experiment, audience and release. PRDs, bets and growth documents are not split,
  because they describe the product once.
- **Experiments are grouped by the area they test.** Onboarding, Paywall, Feature, Product Page (the store listing)
  and Ads are the areas a subscription app optimises most. Product Page experiments sit next to ASO (3.4), and Ads
  experiments next to Monetization IAA (3.2).
- **Shipping has its own gate.** Releases, QA & Testing and the App Submission Checklist come between building and
  the store.
- **Nothing is deleted.** Old documents move to 9. Archive, which matches the knowledge base rule that every version
  is kept.

### A feature's path through the folders (toolkit's reading)

1. A bet is written and scored in **1.2 Bets**, then placed on the **1.1 Roadmap**.
2. Its PRD goes into **2.1 PRD › Bet PRDs**. Developers write **2.2 Dev Specs** per platform.
3. **2.4 QA & Testing**, then **2.3 Releases** and the **2.5 App Submission Checklist** take it to the stores.
4. If the change is tested first, the experiment page goes in **4.1 / 4.2 › [platform] <area>**, with its build PRD
   in **Experiment PRDs**.
5. Its effect shows up in **4.5 Analytics Reports** and the **1.3 Weekly Check-ins**. The end-of-quarter bet review
   (Hit / Partial / Miss) closes the loop back to **1.2 Bets**.

## Gaps on 2026-11-14

- **No team template** for roadmap, weekly check-in, plans and reports, release, UA, monetization, ASO, store vitals,
  research and analytics reports. Only PRD, bet and experiment have CPO documents.
- **No plugin skill and no document type** for 2.2 Dev Specs, 2.4 QA & Testing, 2.5 App Submission Checklist,
  3.3 Notification and 4.4 Marketing Reports.
- **Experiment area folders** (Onboarding, Paywall, Feature, Product Page, Ads) are in `standards/registry.yaml`
  since 2026-11-14 (`areas` under the experiment entry), so the plugin files an experiment by platform, then area.

## In the knowledge base

A project's documents are stored under `prj/<slug>/`, following this tree with short folder codes (`1-str/bet/`,
`2-prd/prd-bet/`, `4-dat/exp-ios/paywall/`, …). The codes keep keys short enough for search filters. The mapping is
`knowledge/ai-search/slugs.yaml`.
