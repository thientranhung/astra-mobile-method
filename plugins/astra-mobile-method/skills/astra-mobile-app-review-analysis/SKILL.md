---
name: astra-mobile-app-review-analysis
description: Analyze app store reviews from App Store Connect or Google Play Console to find bugs, feature requests, UX issues, and sentiment trends. Use when preparing for a release, investigating rating drops, understanding user pain points, or building a voice-of-customer report.
argument-hint: "<paste reviews or describe what to analyze>"
---

# App Review Analysis

> Uses the `analyze_app_reviews` MCP tool from PM Assistant.

Analyze app store reviews to understand user sentiment and find actionable insights.

> If you see unfamiliar placeholders, or need the rules for reading a connected tool correctly, see [CONNECTORS.md](../../CONNECTORS.md).

> **Every number in this skill's output carries a link to the query that produced it, or a label saying it was assumed.** See [EVIDENCE.md](../../EVIDENCE.md).

## Usage

```
/astra-mobile-app-review-analysis $ARGUMENTS
```


**When not to use:** for quantitative feature health, use `/astra-mobile-feature-health-check`. For structured interviews and surveys, use `/astra-mobile-synthesize-research`. This skill reads what users wrote in the stores, which is a biased sample by construction — treat it as signal about severity, not about frequency.

## Workflow

### 1. Gather Reviews

**Start with Apple's own view, iOS only.** Two calls give context before any single review is read:

- `fetch_app_store_ratings` — average rating and number of ratings **per storefront**, from Apple's
  public lookup. No key needed, so it works even when nothing is configured. Ask for the markets the
  app actually sells in (the manifest's `app.target_markets`); a US figure says nothing about Germany,
  and there is no global number. It has no star-by-star breakdown.
- `fetch_app_store_review_summaries` — Apple's written summary of the reviews, per territory. Needs
  the same key as the reviews. Quote it **as Apple's summary**, never as a finding of this analysis:
  Apple wrote it from reviews this session has not read. Where it disagrees with what the reviews
  below show, say so — that disagreement is itself worth reporting.

**Then the reviews themselves, from the API.** Call `fetch_app_store_reviews` with the numeric App Store id from the manifest (`app.app_store_url`, e.g. `id1597439129`), not the bundle id. It returns the reviews plus `total`, `by_rating` and any developer responses. If it answers with an `error`, read it and act on it rather than guessing past it:

- **"not configured"** — Apple does not expose reviews without a team API key. Set it up with the PM now, as the system prompt describes: ask for the team's key message (Key ID, Issuer ID, vendor number, attached `AuthKey_<KeyID>.p8`), have them save the file and paste the text, then call `configure_app_store_connect(key_id, issuer_id, vendor_number=...)` — it finds the file, verifies the key with Apple and returns the apps it can see, so a wrong team or role is caught before any review is fetched. If the team has no key yet, whoever manages the Apple account creates one: App Store Connect → Users and Access → Integrations → Team Keys → Generate API Key, with Customer Support (or App Manager / Admin) for reviews. If the PM has no key today, fall through to the formats below.
- **403** — the tool already says which: the key's role cannot read reviews, or the app is not in the key's team. Both mean a different key, via the same `configure_app_store_connect`.
- **To change or check the key later** — `configure_app_store_connect()` with no arguments shows the current key id, its team's apps, and where it was loaded from. Never ask the PM to paste the key contents into chat; the tool takes a file path. Google Play has no equivalent tool — say so and ask for a Play Console export.

Otherwise accept review data in any format:
- **CSV export** from App Store Connect or Google Play Console
- **Pasted text** — raw reviews copied from the store
- **AppTweak export** — JSON data from AppTweak reviews section
- **Manual description** — "analyze our 1-star reviews from last month"
- **Public App Store RSS** when the API tool is not configured and nothing is exported — `https://itunes.apple.com/<country>/rss/customerreviews/page=<1-10>/id=<app.app_store_id>/sortBy=mostRecent/json`, no auth, roughly 50 reviews per page and 10 pages per storefront. iOS only: Google Play has no public feed, so an Android read needs a Play Console export or a Play Developer API credential. Say which of the two you used and how many reviews it gave, because a 50-review RSS page is severity signal, not frequency.

Ask the user:
- **App name**: Which app?
- **Platform**: iOS, Android, or both?
- **Time period**: Last week, month, quarter?
- **Focus**: All, bugs, feature requests, UX, or sentiment?

### 2. Analyze with MCP Tool

Call `analyze_app_reviews` with the data. The tool structures the analysis framework.

### 3. Generate Analysis

#### Sentiment Overview
- Overall sentiment distribution (positive / neutral / negative %)
- Rating distribution (1-5 stars)
- Sentiment trend compared to previous period

#### Top Themes
Group reviews by recurring topics, sorted by frequency:
1. **Theme name** — Number of mentions, overall sentiment, example quotes
2. Repeat for each significant theme

#### Bugs & Crashes
- List bugs mentioned by users, sorted by frequency
- Include: platform affected, severity estimate, example quotes
- Cross-reference with Firebase Crashlytics data if available

#### Feature Requests
- Features users are asking for, sorted by demand
- Priority estimate based on: frequency of request, user segment, alignment with roadmap

#### UX Issues
- Usability problems users describe
- Navigation confusion, performance complaints, accessibility issues

#### Positive Highlights
- What users love — protect these in future updates
- Competitive advantages mentioned by users

### 4. Actionable Recommendations

Prioritize recommendations by impact:
1. **Critical bugs** — Fix immediately (rating impact)
2. **Top feature requests** — Evaluate for roadmap
3. **UX improvements** — Quick wins that improve satisfaction
4. **Respond to reviews** — only when the PM asks; see 4a

### 4a. Replying on the App Store (iOS)

Replies are public, and Apple keeps **one** reply per review — posting again replaces it. So:

- **Leave answered reviews alone.** `fetch_app_store_reviews` returns `developer_response` for each review. A review that already has one — including one still `PENDING_PUBLISH` — was answered by someone on the team. Don't draft over it unless the PM asks to replace that specific reply, and then show them the reply being replaced.
- **Write in the review's language**, following `LANGUAGE.md`. Answer the specific problem the person described. Don't promise a fix or a date the team hasn't committed to, and don't upsell someone who is angry.
- **One review, one approval.** Call `respond_to_app_store_review` without `confirm` — it returns a preview: the review, the new text, and any reply it would replace. Show that to the PM. Only after they approve *that* text for *that* review, call again with `confirm=True`. Never approve a batch in one go.
- After posting, the reply shows `PENDING_PUBLISH`; Apple publishes it after its own check. Every post is logged in `app-store-connect-writes.jsonl` in the data directory.
- To take one down: `delete_app_store_review_response`, same preview-then-confirm.

If the tool answers 403, the key's role cannot reply — say so; the PM replies in App Store Connect instead.

### 5. Next step

**First, write down what you measured, where the next skill will read it.** `get_project_context` shows `metrics_targets.app_store_rating`; if it is `NOT SET`, or older than the lookup you just did, write it with `update_project_context` in the manifest's own convention — a baseline, dated, with its source, never a target:

```
{"metrics_targets.app_store_rating": "BASELINE, NOT A TARGET — 4.21★ US aggregate on 76,473 ratings (iTunes lookup, 03/09/2026). Written reviews last 30d: 1.57★, 86 of 105 are 1★ — severity signal, not frequency."}
```

Anything else the reviews established about the app — a release that shipped, a reply template that upsells angry users, an ad experience the manifest does not record — goes into the manifest as a note or a `blocked_analyses[+]` entry, not into the assistant's private memory. *A real run measured the rating the manifest had been waiting for, recommended "tracking both, monthly", corrected a release note "in project memory", and left the manifest untouched. The next skill to open it still saw NOT SET.*


Then one next step, by what the reviews showed:

- Top bugs or feature requests → `~~project tracker` tickets for them.
- Angry reviews that deserve an answer → draft App Store review responses (4a: one approval per reply).
- Competitors are named in the reviews → `/astra-mobile-competitive-brief`, comparing their reviews.

Re-run this weekly or per release. Otherwise: ask `/astra-mobile-help`.

## Tips

- 1-star and 2-star reviews contain the most actionable feedback
- Look for reviews that mention switching to a competitor — these reveal critical gaps
- Recent reviews after an update reveal immediate reactions to changes
- Compare iOS vs Android reviews — platform-specific issues are common
- Reviews mentioning "used to be good" indicate a regression — investigate recent changes
