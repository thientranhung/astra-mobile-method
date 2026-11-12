---
name: astra-mobile-growth-strategy-canvas
description: Build a Product Strategy Map following the Revised PSM template (audience, customer jobs, value prop, differentiation, channel, monetization), identify growth loops, and apply the Kano Model. Covers PM Workflow stages 3 and 5 — strategy definition, then go-to-market. Stage 4 is the investment gate between them and belongs to /astra-mobile-lean-business-case. Use when defining product strategy, planning a new product/feature, reviewing go-to-market, or diagnosing why growth has stalled.
argument-hint: "<product name or growth question>"
---

# Growth Strategy Canvas

> Based on team knowledge: Product Growth Strategy + Revised PSM Template. Uses `search_knowledge` for framework details.

Build a complete product and growth strategy following the company PSM template.

> **Every number in this skill's output carries a link to the query that produced it, or a label saying it was assumed.** See [EVIDENCE.md](../../EVIDENCE.md).

## Usage

```
/astra-mobile-growth-strategy-canvas $ARGUMENTS
```


**When not to use:** Stage 4 — the investment gate between the two stages this covers — belongs to `/astra-mobile-lean-business-case`. For competitor detail, use `/astra-mobile-competitive-brief`. To turn the strategy into ranked, scheduled work, use `/astra-mobile-roadmap-update`.

## Workflow

### Step 1: Product Strategy Map (PSM)

Build the 6-part strategy map following the **Revised PSM Template**:

---

**1. Target Audience** — the **Bullseye Approach**

Define three audience layers, working inward:

| Layer | Description | Rationale |
|-------|-------------|-----------|
| Total Addressable Audience | | *Anyone we "could" serve or who "could" get value from our product* |
| Narrowed Audience | | *Narrow by: use case, role, demographics, firmographics, psychographics* |
| Target Audience | | *Most attractive users based on value prop, segment size, willingness to pay* |

**Target Audience Validation:** Don't stop at hypothesis — confirm with data. The deck checks six things:

1. **Segment size** — is it significant, and can it grow over time?
2. **Resonance** with the value proposition
3. **Willingness to pay**
4. **Strongest delivered value** — which segment actually gets the most out of the product today?
5. **Channel reach** — can our current channels actually reach them? (cross-check against Channel Strategy below)
6. **Strategic fit** with the company direction

Evidence: user interviews, keyword search volume on app store / Google / LLMs.

**App Store Keyword Research:** Do not only think about broad terms — consider the most concrete keywords incl. long-tail keywords that customers might be searching for. Use this to understand competition for the keywords and inform organic ASO strategy.

| Country / Region | Keyword | Volume | Competition | Estimated Downloads |
|------------------|---------|--------|-------------|---------------------|
| | | | | |
| | | | | |

> If ASO data is available, use `analyze_aso_keywords` to populate this table automatically.

---

**2. Customer Jobs**

Describe the most important jobs that customers are trying to get done, ideally expressed in their own words. Prioritize the most important jobs.

| Job to be done | Motivation | Gaps |
|----------------|------------|------|
| | | |
| | | |

**Customer Pains & Gains:**

| Pains | Gains |
|-------|-------|
| *Bad outcomes, risks, and obstacles related to customer jobs* | *Outcomes customers want to achieve or concrete benefits they seek* |
| | |
| | |

**Other Customer Insights:** What are the most important insights from user research? Any particularly counterintuitive and material ones that affect feature implementation? Any supporting user quotes?

---

**3. Value Proposition**

**Pain relievers & Gain creators:**

| Pain relievers | Gain creators |
|----------------|---------------|
| *How our solution relieves the pains described above* | *How our solution creates gains described above* |
| | |
| | |

**Main Value Proposition:** Define the main value proposition considering customer jobs, pains, and gains. Think of your product as a promise. Structure: *Our [product] help(s) [target audience] who want to [job to be done] by ______ and ______.*

**Supporting Benefits:** Describe at least 3 additional benefits and which feature enables each.

| Benefit | Enabled by feature |
|---------|-------------------|
| | |
| | |
| | |

---

**4. Strategic Differentiation**

**Competitor Overview:** Identify direct competitors, indirect competitors, and adjacent markets.

| Competitor type | Competitor name | How does our solution differentiate? |
|----------------|-----------------|--------------------------------------|
| Direct | | |
| Direct | | |
| Indirect | | |
| Adjacent market | | |

**Detailed Competitor Analysis:** For the most important competitors (top 3), analyze:
- Target audience
- Value proposition
- Number of downloads & revenue estimates
- Monetization strategy
- Acquisition channels
- Downloads per rating
- How we are differentiating

> Use `/astra-mobile-competitive-brief` or `analyze_aso_keywords` for competitor data.

> **If `apple-docs` MCP is available AND target platform includes iOS**: explore platform-level differentiation. Use `list_technologies` to find Apple-native capabilities (Vision Pro, ARKit, App Intents, Live Activities, on-device ML, Sign in with Apple, HealthKit, etc.) that can become a moat competitors on Android can't match. Use `get_documentation_updates` to spot new platform capabilities you can be early on.

> **If `android-docs` MCP is available AND target platform includes Android**: explore Android-side platform differentiation. Use `list_android_packages` to surface AndroidX/Jetpack capabilities (CameraX, Health Connect, Wear OS APIs, Android Auto integrations, Foreground Services, App Widgets, Live Wallpapers, etc.) that can be moats vs iOS. Use `get_release_notes` to spot newly-stable Jetpack libraries you can be early on.

---

**5. Channel Strategy**

| Acquisition channel | How will we utilize this channel | Priority |
|--------------------|----------------------------------|----------|
| Viral (ASO, word-of-mouth, referrals) | | |
| Content (UGC or company generated) | | |
| Paid (Google, Meta, TikTok) | | |
| Sales (B2B partnerships) | | |

*"The kitchen sink approach doesn't work. Most companies get zero distribution channels to work. If you get just one channel to work you have a great business. If you try for several but don't nail one, you're finished. Distribution follows the power law."*

**Main Acquisition Channel(s):** For the highest prioritized channel(s), define a more detailed acquisition strategy.

**Product-Channel Fit:** How can we modify/design the product to better fit the main acquisition channel?

**Creative Strategy:** Describe creative and marketing message strategy for the particular channel.

---

**6. Monetization Strategy**

Describe monetization strategy and initial paywall:
- Model: subscriptions only / lifetime plans / in-app purchases / freemium with ads / combination?
- Initial plans and price points
- Free trial: yes/no? Duration?
- Paywall type: soft or hard?

For mobile apps, match model to audience type:

| Audience type | Typical ARPPU | Model |
|--------------|---------------|-------|
| Mass market | ~$10 | Ads + freemium, soft paywall |
| Prosumer | ~$100 | Subscription, free trial, soft paywall |
| Niche/utility | ~$50-200 | Subscription or lifetime, hard paywall |

> **These ARPPU figures have no source in this knowledge base.** The PSM template carries no
> numbers, and no playbook here states them — they are rules of thumb, not benchmarks. Use
> them to pick a *model*, never to size revenue or justify a price. The app's own ARPPU is
> measurable: see [MEASURING-REVENUE.md](../../MEASURING-REVENUE.md), and quote that with its
> period instead.

---

### Step 2: Kano Model Analysis

Classify features/value by type:

| Type | Definition | Example | Impact |
|------|-----------|---------|--------|
| **Must-have** | Expected, causes dissatisfaction if missing | App doesn't crash | No delight, but anger if absent |
| **Performance** | More is better, linear satisfaction | Faster load time | Satisfaction scales with quality |
| **Delighter** | Unexpected, creates wow | Personalized recommendations | Disproportionate delight |

Ask PM to classify their top features. Strategy insight:
- Must-haves: just meet the bar, don't over-invest
- Performance: invest to beat competitors
- Delighters: invest to differentiate and create word-of-mouth

**Value Grid** — turn the Kano classification into a decision about where to compete:

1. **List all customer benefits** — take the must-haves, performance benefits, and delighters classified above
2. **Add competitors** — direct competitors, plus your own product as a column
3. **Score each competitor on each benefit** — a simple scale is enough: high / medium / low, or yes / no
4. **Decide where you will play** — which benefits will we provide at all, and which will we be *better* at than everyone else?

| Benefit | Kano type | Us | Competitor A | Competitor B | Where we play |
|---------|-----------|----|--------------|--------------|---------------|
| | must-have / performance / delighter | | | | |

This is what makes the value proposition concrete and competitive, and it feeds **Strategic Differentiation** in the PSM output — don't fill that section from intuition when the grid already answers it.

### Step 3: Growth Loops

Identify which growth loops apply:

**Viral Loop**
```
User → Invites friend → Friend joins → Friend invites → ...
```
- Works when: product is better with others, sharing is natural
- Key metric: viral coefficient (K) > 1 means self-sustaining

**Content Loop**
```
User creates content → Content indexed/shared → New users discover → They create → ...
```
- Works when: users generate content, content is discoverable (SEO/social)

**Paid Loop**
```
Revenue → Invest in ads → New users → Revenue → Re-invest → ...
```
- Works when: LTV > CPI with margin
- Key metric: payback period

**Sales Loop**
```
Customer → Revenue → Hire sales → More customers → More revenue → ...
```
- Works when: high ACV, long-term contracts

Ask PM: Which loops are active? Which should be? What's the primary loop?

### Step 4: Growth Model

Help PM sketch a quantitative model:

```
Inputs:
  Traffic/installs → [number]
  Signup rate → [%]
  Activation rate → [%]
  Retention (monthly) → [%]
  Monetization rate → [%]        (share of MAU who pay)
  ARPPU → [$]                    (revenue per PAYING user — not ARPU)
  Viral coefficient → [K]

Outputs:
  Monthly Active Users = f(inputs)
  Monthly Revenue = MAU × monetization rate × ARPPU
  Growth rate = new users + viral + retained - churned
```

> **Use ARPPU here, not ARPU.** `MAU × monetization rate` is already the paying-user count, and
> ARPU divides revenue by *all* users — so multiplying the two applies the monetization rate
> twice and understates revenue by roughly that factor. `MAU × ARPU` on its own is the other
> valid form. Say which one you used, and where the figure came from: see
> [MEASURING-REVENUE.md](../../MEASURING-REVENUE.md), and never read either number out of the
> manifest without a date on it.

> **The PSM template does not size a market.** It is a blank structure — audience, jobs, value
> proposition, differentiation, channels, monetization — with column headers and prompts, no
> formulas. This model is the skill's own, so do not attribute it to the template.

### Step 5: Output

Save the result as a stage document, type `product-strategy-map`, by [standards/README.md § Saving a stage document](../../standards/README.md#saving-a-stage-document), `status: draft` until the PM approves it. That is how `/astra-mobile-help` knows this step is done.

The full PSM output should follow this structure:

```markdown
# Product Strategy Map — [Product Name]

## 1. Target Audience
| Layer | Description | Rationale |
|-------|-------------|-----------|
| Total Addressable Audience | | |
| Narrowed Audience | | |
| Target Audience | | |

### Keyword Research
| Country / Region | Keyword | Volume | Competition | Est. Downloads |
|------------------|---------|--------|-------------|----------------|

## 2. Customer Jobs
| Job to be done | Motivation | Gaps |
|----------------|------------|------|

### Pains & Gains
| Pains | Gains |
|-------|-------|

### Key Insights
[Counterintuitive findings, user quotes]

## 3. Value Proposition
### Pain Relievers & Gain Creators
| Pain relievers | Gain creators |
|----------------|---------------|

### Main Value Proposition
> Our [product] help(s) [target audience] who want to [JTBD] by ______ and ______.

### Supporting Benefits
| Benefit | Enabled by feature |
|---------|-------------------|

## 4. Strategic Differentiation
### Competitor Overview
| Type | Name | How we differentiate |
|------|------|---------------------|

### Detailed Analysis
[Top 3 competitors: audience, VP, downloads, revenue, monetization, channels]

## 5. Channel Strategy
| Channel | How we use it | Priority |
|---------|--------------|----------|
| Viral / ASO | | |
| Content | | |
| Paid | | |
| Sales / Partnerships | | |

### Main Channel Strategy
[Detailed plan for #1 channel]

### Product-Channel Fit
[How product design supports the main channel]

### Creative Strategy
[Messaging approach]

## 6. Monetization Strategy
- Model: [subscription / lifetime / IAP / freemium+ads]
- Plans: [pricing tiers]
- Free trial: [yes/no, duration]
- Paywall: [soft / hard]

---

## Kano Classification
| Feature | Type | Investment Level |
|---------|------|-----------------|

## Active Growth Loops
| Loop | Status | Key Metric | Current Value |
|------|--------|-----------|---------------|

## Growth Model
[Quantitative model with inputs and projected outputs]

## Strategic Priorities
1. [Highest impact action]
2. [Second priority]
3. [Third priority]
```

### Step 6: Follow Up

- Use `search_knowledge("growth strategy")` for deeper framework details
- Run `/astra-mobile-competitive-brief` for detailed competitor analysis
- Run `analyze_aso_keywords` for keyword research table
- Run `/astra-mobile-retention-deep-dive` for retention loop health
- Run `/astra-mobile-lean-business-case` to create the investment memo (Stage 4 gate)
- Use `/build-dashboard` (Anthropic data plugin) for a growth model tracking dashboard
- Track it recurringly with `/astra-mobile-metrics-review` (scorecard) or `/astra-mobile-weekly-report` (weekly funnel + alerts)
- Review quarterly with `/astra-mobile-roadmap-update`

## Tips

- Product Strategy Map should fit on one page — if it doesn't, it's not clear enough
- Most products have 1 primary growth loop — identify and optimize it before adding others
- **The Product Death Cycle** (from the deck, and it is not the feature-request loop of the same
  name): weak product → low user value → poor retention → weakened distribution and growth →
  less investment and momentum → a weaker product still. It reinforces in the wrong direction,
  and when retention is poor everything else gets harder — acquisition is less efficient, word
  of mouth weakens, revenue turns fragile, and the team loses room to improve. **The break-in
  point is retention**, not "more distribution".
- Kano categories shift over time — delighters become must-haves as competitors copy
- Strategy is about trade-offs — if you're not saying no to something, you don't have a strategy
- Use the keyword research table to validate audience size AND inform ASO strategy simultaneously
- For competitor analysis, always include revenue/download estimates — don't just compare features
