---
name: astra-mobile-release-notes
description: Generate release notes for a mobile app update in multiple formats — App Store/Play Store "What's New", internal changelog, and public blog post. Use when preparing an app submission, communicating changes to QA/stakeholders, or announcing an update publicly.
argument-hint: "<version number or list of changes>"
---

# Release Notes

> Uses the `generate_release_notes` MCP tool from PM Assistant.

Create polished release notes for mobile app updates.

> If you see unfamiliar placeholders, or need the rules for reading a connected tool correctly, see [CONNECTORS.md](../../CONNECTORS.md).

## Usage

```
/astra-mobile-release-notes $ARGUMENTS
```


**When not to use:** to tell stakeholders what changed and why it matters to them, use `/astra-mobile-stakeholder-update`. To find out how the release landed, use `/astra-mobile-app-review-analysis` or `/astra-mobile-weekly-report`. This skill writes the copy that ships with the build.

## Workflow

### 1. Gather Changes

Ask the user for:
- **Version number**: e.g., v2.5.0
- **Platform**: iOS, Android, or both?
- **Changes**: List of what changed — accept any format:
  - Bullet list of changes
  - Ticket numbers (pull details from `~~project tracker` if connected)
  - "What we shipped this sprint"
- **Audience**: Who is this for?
  - `app_store`: End users (App Store / Play Store "What's New")
  - `internal`: Engineering, QA, stakeholders
  - `public`: Blog post / social media announcement

**Apple terminology check** (if `apple-docs` MCP is available AND the release touches new iOS/platform features): use `get_documentation_updates` and `search_apple_docs` to verify capability names, support versions, and wording Apple uses publicly — keep your `app_store` and `public` copy consistent with how users will search.

**Android terminology check** (if `android-docs` MCP is available AND the release touches new Android features): use `search_android_docs` and `get_release_notes` to verify capability names, minimum SDK levels, and how Google publicly names the feature — keep your `app_store` and `public` copy consistent with what Play Store users will search.

### 2. Categorize Changes

Group each change into:
- **Features**: New functionality → pass as `type: "feature"`
- **Improvements**: Enhanced existing functionality → pass as `type: "improvement"`
- **Bug fixes**: Fixed issues → pass as `type: "fix"`

Use those exact lowercase values — they are what `ChangeItem.type` expects. The display headings above are for the report, not the tool call.

### 3. Generate with MCP Tool

Call `generate_release_notes` with categorized changes.

### 4. Output by Audience

#### App Store / Play Store
- Lead with the most exciting user-facing change
- Write in user-benefit language ("You can now..." not "Added API endpoint for...")
- Keep it under 500-800 characters for readability
- Group minor fixes under "Bug fixes and improvements"
- No jargon, no ticket numbers

**Pushing it to App Store Connect (iOS).** Once the PM has approved the text, `update_app_store_metadata` with `whats_new`, the app id, one `locale`, and the **version being prepared** — the tool never guesses the version, and `fetch_app_store_metadata` lists them with their states. Call it without `confirm` first: it shows the current what's new next to the new one. Only after the PM approves that exact text, call again with `confirm=True`. One locale per call, one approval per locale.

Apple only accepts a new what's new while that version is still editable — once it is submitted or live, Apple refuses and the tool says so. The tool checks Apple's 4,000-character limit before sending; the 500–800 above is for readability, not a limit.

#### Internal Changelog
- Full technical detail
- Include ticket numbers / PR references
- Platform-specific notes (iOS/Android differences)
- QA checklist for verification
- Rollout plan (phased %, feature flags)
- Known issues / not fixed yet

#### Public Blog / Social
- Blog intro paragraph (150-200 words)
- Social media caption (80-120 words)
- Focus on 1-2 headline features
- Include CTA: update now, leave a review

### 5. Next step

Offer to file the internal changelog in `~~knowledge base`. One next step:

- Known issues ship with the release → `~~project tracker` tickets for them.
- The update answers common complaints → draft App Store review responses for them (one approval per reply), using the analysis from `/astra-mobile-app-review-analysis`.
- The app ships in several markets → localized versions of the notes.

Otherwise: ask `/astra-mobile-help`.

## Tips

- The best App Store "What's New" leads with user benefit, not feature name
- Don't mention backend changes users can't see (database migration, refactoring)
- Translate technical language: "reduced API latency 200ms" → "search results now appear instantly"
- If a fix addresses a widely-reported issue, acknowledge users: "We heard you — [X] is fixed"
- Google Play shows "What's New" in search results — treat it as marketing copy
