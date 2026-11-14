# Connectors

## How tool references work

Plugin files use `~~category` as a placeholder for whatever tool the user connects in that category. For example, `~~project tracker` might mean Linear, Asana, Jira, or any other tracker with an MCP server.

Plugins are **tool-agnostic**: they describe workflows in terms of categories (project tracker, design, product analytics, etc.) rather than specific products. Any MCP server in that category works.

## What the plugin declares, and what you add

`.mcp.json` declares only the plugin's own servers: `astraler-pm` (bundled in `astraler-pm-server/`: project context, calculations, App Store Connect, GA4), and the three below with no general-purpose equivalent: `apple-docs`, `android-docs`, `figma-astraler-mcp`. **Every `~~category` server is yours to add** in Claude Code, either by installing its plugin (`/plugin`) or with `claude mcp add`. The plugin doesn't declare them because a second declaration of a server you already have gives a duplicate set of tools, frozen at whatever URL the plugin shipped with.

Astraler knowledge (the PM knowledge base and each app's knowledge, `knowledge.astraler.com`) comes with the separate **astraler-knowledge** plugin, not this one: install it for the same project (`--scope project` or `local`). It declares the `astraler-knowledge` MCP. Sign in once: `/mcp` → `astraler-knowledge` → Authenticate, with the team key. Don't add it again with `claude mcp add`: a second declaration gives duplicate tools.

Check what is connected with `/mcp`. For this team, connect at least:

- **Atlassian** (Jira and Confluence). Confluence is where `/astra-mobile-write-prd`, `/astra-mobile-write-bet` and `/astra-mobile-write-experiment` file documents, by the folder in `standards/registry.yaml`.
- **Amplitude**, for the analytics skills.

## Connectors for this plugin

| Category | Placeholder | Typical servers | Other options |
|----------|-------------|-----------------|---------------|
| Attribution | `~~attribution` | AppsFlyer | Adjust, Branch, Singular |
| Browser automation | `~~browser` | BrowserSkill (Tencent, `bsk` CLI + `browser-skill` skill + Chrome/Edge extension; the team's choice, see below) | agent-browser, Claude in Chrome |
| Calendar | `~~calendar` | Google Calendar | Microsoft 365 |
| Chat | `~~chat` | Slack | Microsoft Teams |
| Competitive intelligence | `~~competitive intelligence` | Similarweb | Crayon, Klue |
| Design | `~~design` | figma-astraler-mcp (bundled — read + write, see below) | official Figma MCP (`mcp.figma.com`), Sketch, Adobe XD |
| Email | `~~email` | Gmail | Microsoft 365 |
| Knowledge base | `~~knowledge base` | Confluence (this team) | Notion, Guru, Coda |
| Meeting transcription | `~~meeting transcription` | Fireflies | Gong, Dovetail, Otter.ai |
| Product analytics | `~~product analytics` | Amplitude, Pendo | Mixpanel, Heap, FullStory |
| Project tracker | `~~project tracker` | Jira (this team), Linear, Asana, monday.com, ClickUp | Shortcut, Basecamp |
| User feedback | `~~user feedback` | Intercom | Productboard, Canny, UserVoice |

## Browser automation: BrowserSkill

The team uses [BrowserSkill](https://github.com/Tencent/BrowserSkill) (MIT) when a skill needs a web
page that has no API or connector: App Store and Google Play listings, competitor apps' web pages,
dashboards the PM is signed in to. It drives the PM's own Chrome or Edge in a separate Agent Window,
with the PM's existing logins, and the PM can take over at any time.

It is not bundled: it has a CLI, a skill and a browser extension, installed once per machine. The
session hook tells the PM when it is missing (`ASTRALER_PM_NO_BROWSER_HINT=1` silences it). Setup:
ask Claude to follow `https://raw.githubusercontent.com/Tencent/BrowserSkill/main/AGENT_INSTALL.md`,
then install the extension from the Chrome Web Store or Edge Add-ons.

Rules when a skill uses it:
- Prefer an API or connector when one exists (App Store Connect, GA4, Amplitude). The browser is for
  what they cannot reach.
- Read, don't write. Never submit a form, post, buy or change a setting in the PM's accounts without
  the PM's explicit go-ahead for that action.
- Numbers read off a page carry the page URL and the time it was read, per EVIDENCE.md.

## When the category you need is not connected, say so

A `~~category` reference assumes the PM has connected a server for it. When none is connected,
the honest move is to name the gap — not to answer the question from whatever *is* connected.
A worse source rarely refuses; it returns something plausible, and the answer arrives with no
mark on it saying which system it came from.

**Say three things: which category is missing, what it would have answered, and what you did
instead.** Then carry on with the weaker source if one exists. The point is not to stop — it is
that the PM can connect the thing and re-run, and that nobody quotes the substitute as though it
came from the system of record.

> An investigation spent a full run establishing when an attribution pipe started carrying iOS
> data, by reading the arrival pattern of the events it delivered into the analytics tool. The
> conclusion was correct. The attribution tool itself holds that fact directly, and was never
> connected — the skill never mentioned the category, so nobody was ever asked.

Each category has a system of record, and it is not always the one with the most data in it:

- **installs, campaigns, media source, spend, ROAS** → `~~attribution`. The analytics tool holds
  a *copy*, which starts when the integration was switched on and can differ from the source.
- **in-app behaviour, funnels, retention** → `~~product analytics`.
- **shipped work, owners, dates** → `~~project tracker`.

A number that exists in two systems is a question about which one is authoritative, not a
discrepancy to be averaged.

## Reading a project tracker: the status trap

A tracker gives every status a **category** — To Do, In Progress, Done — and `statusCategory
!= Done` is the obvious way to ask for open work. It is also wrong wherever a team has put an
approval gate, a QA hold or a waiting state into the Done category, which every tracker allows
and teams routinely do.

> Verified on a real project: `statusCategory != Done` returned **52** open items and a sprint
> plan was built on that number. The same project had **54** tickets in a status named
> **"Waiting for Approval"** — all categorised Done, green in the UI, invisible to the filter.
> True unfinished work was 106, and four of the hidden items belonged to the release being
> planned, one of them stalled since April.

**Enumerate the project's statuses and their categories first, then filter by status name**,
and say which statuses you counted as open. The tell is a status whose *name* describes
waiting — "Waiting for Approval", "Pending Review", "Blocked", "On Hold" — sitting in the Done
category. A count lower than the team's own sense of their backlog is the other tell, and the
team is usually right.

## Specialized bundled servers (referenced by name)

These servers are declared in `.mcp.json` and referenced **by name** in skills (not via `~~category` placeholders) because they have no general-purpose equivalent in their domain.

| Server name | Purpose | Skills that use it |
|-------------|---------|---------------------|
| `apple-docs` | Apple Developer Docs, HIG, WWDC video search & transcripts, platform compatibility, sample code, deprecation tracking. Community package `@kimsungwhee/apple-docs-mcp` pinned to `@latest`. Requires Node.js. | `/astra-mobile-write-prd`, `/astra-mobile-opportunity-map`, `/astra-mobile-triage-brief`, `/astra-mobile-competitive-brief`, `/astra-mobile-release-notes`, `/astra-mobile-brainstorm`, `/astra-mobile-idea-evaluation`, `/astra-mobile-growth-strategy-canvas`, `/astra-mobile-lean-business-case` — only when topic is iOS / iPadOS / macOS / watchOS / tvOS / visionOS |
| `android-docs` | developer.android.com search, API class reference (Java/Kotlin), AndroidX/Jetpack package index, Jetpack library release notes. Community package `android-docs-mcp` pinned to `@latest`. Requires Node.js. **Limitations**: HTML scraping (brittle to layout changes); no Material Design (`m3.material.io`), no Google I/O equivalent, no Play Console coverage. | Same 9 skills as `apple-docs` — only when topic is Android / Wear OS / Android TV / Android Auto |
| `figma-astraler-mcp` | Read + write access to live Figma files via a plugin bridge (no API token, no REST rate limits). Fork of [figma-mcp-go](https://github.com/vkhanhqui/figma-mcp-go) (MIT), rebranded for Astraler. Today used for flow discovery + screen detail (`get_metadata`, `get_design_context`); write tools available for future UX authoring. **Setup**: install the server with `go install gitlab.com/hunghoang/figma-astraler-mcp/cmd/figma-astraler-mcp@latest` (requires Go; mirrors how `pm-assistant` installs — no registry) **and** requires the Figma desktop app open with the figma-astraler-mcp plugin imported (Plugins → Development → Import from manifest) and running — the server bridges to the plugin over `ws://127.0.0.1:1994`. | `/astra-mobile-project-init`, `/astra-mobile-data-taxonomy` |
