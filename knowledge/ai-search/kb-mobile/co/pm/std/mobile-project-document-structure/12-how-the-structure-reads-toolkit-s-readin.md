# Mobile project document structure (the SPARK space) — How the structure reads (toolkit's reading)

> **Chuẩn · Công ty · v1.2 · review · 2026-11-13 · phần 12/14**
> Nguồn: Confluence SPARK (cây thư mục, đọc 2026-11-13) + standards/registry.yaml · Owner: anh Thiện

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
