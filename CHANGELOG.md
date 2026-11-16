# Changelog

Changes PMs can see. Maintainer-only changes are in the git log.

## 3.0.1 · 2026-11-16

- **`/astra-mobile-setup` is now `/astra-mobile-init`**, to match `/astra-knowledge-init`. The modes
  are the same: `<app-slug>`, `refresh`, `fill`. Manifests and folder pointers are unchanged.

## 3.0.0 · 2026-11-15

The plugin `astraler-mobile-pm` (2.x) is now **astra-mobile-method**. It installs from Astraler's
shared marketplace, and Astraler knowledge comes from its own plugin.

### Breaking

- **New name, new marketplace.** Plugin `astraler-mobile-pm@astraler-pm` became
  `astra-mobile-method@astraler-plugins`. To move from 2.x:
  ```
  /plugin uninstall astraler-mobile-pm@astraler-pm
  /plugin marketplace remove astraler-pm
  /plugin marketplace add thientranhung/astraler-plugins
  /plugin install astra-mobile-method@astraler-plugins --scope local
  ```
  If you tested a 3.0.0 alpha from `astra-mobile-method@astra-mobile`, run
  `/plugin uninstall astra-mobile-method@astra-mobile` and `/plugin marketplace remove astra-mobile`
  first: that marketplace is for maintainers' local testing now.
  Your app manifests in `~/.claude-astraler-pm/` and the `.claude/astraler-pm.json` pointer in each
  folder are kept. You don't need to set the app up again.
- **`/astra-mobile-project-init` is now `/astra-mobile-setup`.** The modes are the same:
  `<app-slug>`, `refresh`, `fill`.
- **Knowledge comes from the astraler-knowledge plugin.** It installs with this plugin as a
  dependency (0.4.0 or later). Ask questions with `/astra-knowledge-search`. Build or update an
  app's knowledge with `/astra-knowledge-project`. The knowledge base is now
  `knowledge.astraler.com`. Run `/astra-knowledge-init` once, and sign in through `/mcp` if it asks.
- **The team plugin `astraler-mobile-team` was retired.** Developers, designers and QA install
  `astraler-knowledge` instead.

### New

- **`/astra-mobile-help`**: the guide. It reads the app's stage and the documents that exist,
  then gives one next step. Setup ends by handing over to it.
- **Stages.** Each app has a stage, from discovery through growth. The session start says what the
  stage is for and which skills fit it. Before launch, missing Figma, analytics or tracker is
  expected: no skill flags it as a gap or asks for analytics, and setup asks for Figma
  only as optional.
- **`/astra-mobile-retro`** for a retrospective after a big piece of work.
- Stage documents (triage brief, opportunity map, strategy canvas, business case, personas,
  pre-mortem, research synthesis) are saved with a `status`. The guide reads it.
- Experiment pages are filed under the iOS and Android area folders in Confluence.

### Changed

- Skills are shorter: about 600 lines of generic text inherited from the Anthropic plugin are
  gone. Each PM skill ends with one next step instead of a menu.
- `/astra-mobile-setup` and `/astra-mobile-data-taxonomy` load only the part a run needs (Figma,
  analytics, App Store Connect, refresh/fill; one taxonomy mode at a time).
- Ten analytics skills share one rule for a missing analytics setup (`ANALYTICS-SETUP.md`), and
  that rule respects the stage.
- Skills that draft a document share one way of asking questions first (`CHALLENGE.md`).
- `/astra-mobile-sync-standards` and `/astra-mobile-audit-skills` run only when you type them.
