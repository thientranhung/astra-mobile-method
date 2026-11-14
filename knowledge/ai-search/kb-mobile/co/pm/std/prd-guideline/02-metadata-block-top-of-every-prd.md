# PRD Guideline and Template — Template › Metadata block (top of every PRD); Template › 1. Context

> **Chuẩn CPO · Công ty · v1.0 · final · 2026-09-17 · phần 2/13**
> Nguồn: CPO, PRD Guideline & Template (Confluence PM), qua pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

### Metadata block (top of every PRD)

A short structured block, not prose — lets a human or a tool pull status/ownership/links without parsing paragraphs.

- **Status:** Drafting / Ready for dev / Handed off
- **Owner (PM):**
- **Originating bet:** link, or "N/A" if this didn't come from the bets pipeline
- **Target release:**
- **Design:** Figma link(s) — one link for the whole feature by default; per requirement or sub-feature where a large file makes that easier to navigate — see *Design linking* below
- **Related Jira:** epic/release link, once one exists

### 1. Context

- **Problem / Opportunity** — what's the problem, why it matters, who has it. This is the section most likely to be assumed rather than argued; state it explicitly and ground it in something concrete (data, a quote, a support trend), don't just assert it.
- **Target audience** — which users or segment this is for.
- **Customer insights** — synthesize the most relevant insights; a quote or two, not a transcript dump.
- **Competitive insights** — what comparable products do and how we differentiate. Optional — "N/A" if not relevant to this feature.
- **Success metrics** — a primary metric with a specific target, plus who's measuring it, where, and how often — e.g. "Install-to-paid conversion rate reaches 8%. Owner: Priya Nair (PM) — measured in Amplitude, reviewed weekly." A metric with no number is unmeasurable; a metric with no named owner, tool, and cadence won't actually get watched after launch. Add a guardrail metric where relevant (e.g. "NPS should not drop"). Before naming a new metric, check the product's existing Amplitude taxonomy — see *Amplitude data taxonomy* below; a metric that's a near-duplicate of one that already exists just fragments the data.
