# Mobile project document structure (the SPARK space) — How the structure reads (toolkit's reading) › A feature's path through the folders (toolkit's reading); Gaps on 2026-11-14

> **Chuẩn · Công ty · v1.3 · review · 2026-11-14 · phần 15/16**
> Nguồn: Confluence SPARK (cây thư mục, đọc 2026-11-13) + standards/registry.yaml · Owner: anh Thiện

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
