# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repo is

This is **not** a typical application codebase. It is the distribution repo for the
**`astraler-mobile-pm` Claude Code plugin**, an AI toolkit for mobile Product Managers: 42 skills
and 1 command, one agent, a plugin/marketplace manifest, the team document standards, and a validator. There
is no application to build or run, and no test suite.

It was ported from the Claude Desktop plugin `mobile-pm` (v1.x). The original lives untouched at
`../mobile-pm-toolkit-main` for comparison. Port design: `docs/DESIGN.md`; progress:
`docs/PROGRESS.md`.

Everything ships from **this one repo** (decided 2026-11-11; there is no second repo to keep in step):
- **Skills and command:** `plugins/astraler-mobile-pm/skills/`, `commands/astra-mobile-brainstorm.md`, plus `standards/`, the
  `SessionStart` hook and `.mcp.json`.
- **`astraler-pm-server/`** (inside the plugin): the Python FastMCP server. It gives 27 tools: project
  context, A/B test, sprint, ASO, reviews, release notes, the taxonomy xlsx, GA4 and App Store Connect.
  It is a fork of `pm-assistant-mcp` 1.38.2 (author Hùng Hoàng, GitLab `hunghoang/pm-assistant-mcp`),
  without its Chroma/Docling knowledge base. `.mcp.json` starts it with `uv run --project
  ${CLAUDE_PLUGIN_ROOT}/astraler-pm-server`; the venv lives in `~/.claude-astraler-pm/_runtime/venv`.
  The inner package keeps the name `pm_assistant` so upstream fixes can still be ported by hand.
- **The company KB is not here.** `astraler-pm-kb` (content, Worker, sync, eval) lives in its own
  repo, `../astraler-pm-knowledge-base`, run by the KB admin. This repo only reads it over MCP, and
  `scripts/kb-tools.json` is the contract the validator checks tool names against.
- **Project KB (authoring half):** `plugins/astraler-mobile-pm/kb-template/` (the master `kb/`
  template, and `scripts/kb.py`, the one place section hashes are computed), the
  `/astra-mobile-project-kb` skill and the `agents/astra-mobile-kb-keeper.md` agent. A project's `kb/`
  lives in that project's git repo. Design: `docs/proposals/kb-api-v3.md`
  (the PM knowledge base vs the project knowledge base) and `kb-master-template.md`. The project knowledge base Worker is in `kb-prj/`. Test the script:
  `uv run --with pytest --with pyyaml pytest -q plugins/astraler-mobile-pm/kb-template/tests`.
- **The team plugin is not here either.** `astraler-mobile-team` (read-only KB access for
  developers, designers, backend and QA) lives in `../astraler-mobile-team`.
- Three-repo split: `docs/proposals/refactor-3-repo.md` (2026-11-12).

## Upstream (Hùng Hoàng's repos): port updates by hand

This repo forked two GitLab repos. They are not dependencies; changes are ported deliberately.

| Upstream | Feeds | Baseline we forked from |
|---|---|---|
| `gitlab.com/hunghoang/pm-assistant-mcp` | `astraler-pm-server/` (tools). Its knowledge docs feed the KB repo, not this one | `76c074e` (v1.38.2) |
| `gitlab.com/hunghoang/mobile-pm-toolkit` | skills, `standards/`, `setup/pm-assistant.md`, `CONNECTORS.md` | `b447deb` (plugin v1.6.8) |

To check for updates: pull the clone, `git log --oneline <baseline>..HEAD`, `git diff <baseline>..HEAD --stat`.
- **Knowledge doc changed:** not this repo. Run `/kb-update` in `../astraler-pm-knowledge-base`.
- **Server tool changed:** port the change into `astraler-pm-server` by hand, keeping the package name
  `pm_assistant`. Storage stays in `pm_assistant/storage.py`. Run the tests.
- **Skill text changed:** port it by hand, keeping the `astra-mobile-` prefix, the per-project JSON
  storage and the `astraler-pm-kb` search. Run the validator.

Then move the baseline in this table. Never push to the upstream repos.

## Commands

```bash
# Validate every skill and standard: tool names against the real MCP registries, /slash refs,
# frontmatter, and manifest field paths against the ProjectContext schema.
python3 scripts/validate-skills.py      # tool names from astraler-pm-server source and scripts/kb-tools.json

# Test the plugin locally, inside Claude Code:
#   /plugin marketplace add /Users/tranthien/Documents/5.GITHUB/astraler-mobile-pm
#   /plugin install astraler-mobile-pm@astraler-pm
# After editing a skill: /plugin marketplace update astraler-pm, then restart the session.
```

The validator checks wiring. It cannot tell whether a skill still describes the playbook it cites.
For that, run `/astra-mobile-audit-skills <name>` after editing a skill, or `/astra-mobile-audit-skills all` before a
release.

## Architecture & conventions

**Skills are prompts, not code.** Each skill lives at
`plugins/astraler-mobile-pm/skills/<name>/SKILL.md` with YAML frontmatter (`name`, `description`,
`argument-hint`) followed by a markdown workflow the model executes.

**Team document standards are a separate layer.** Templates and rubrics live in
`plugins/astraler-mobile-pm/standards/<type>/`, not inside skills. `standards/registry.yaml` maps each
document type to its status (`synced` / `unverified` / `empty`), its Confluence source, its local
snapshot, and the Confluence folder it is filed in (the Spark folder tree). Skills read their
entry before drafting and file by the shared steps in `standards/README.md` § *Filing a document*.
When a folder is renamed or a skill should file elsewhere, edit the registry, not the skill. Only
`/astra-mobile-sync-standards` changes `status`, `source` and `synced_at`, and it must run from a git checkout:
the installed plugin copy is overwritten on update.

**Tool references are tool-agnostic via `~~category` placeholders.** Skills write `~~project
tracker`, `~~product analytics`, `~~design`, etc., and whatever server the user connected in that
category fulfills it. The mapping lives in `plugins/astraler-mobile-pm/CONNECTORS.md`. The one shared
analytical procedure (ARPPU, ARPU, churn, trial-to-paid) lives in `MEASURING-REVENUE.md`. Skills
link to it rather than restate the formulas. **Exceptions:** `apple-docs` and `android-docs` are
named in the 9 platform-relevant skills, gated on the topic being iOS- or Android-specific, and
`/astra-mobile-write-experiment` names Amplitude for its setup step, because only Amplitude Experiment's API can
create the experiment.

**App context flows through the MCP, not the skills.** Per-app config (Figma file keys and
flows, Amplitude/BigQuery/GA4 IDs, team, OKRs, metrics) is one manifest per project at
`~/.claude-astraler-pm/<slug>/project.json`. It is plain JSON, with `"$schema"` pointing at
`_shared/project.schema.json`. `/astra-mobile-project-init` writes it via `save_project_context`, and other skills
read it via `get_project_context`. The project folder has room for more files later (exports,
snapshots, sqlite). `_shared/` holds account-wide config (the App Store Connect key pointer and its
write audit log); slugs cannot start with `_`. On first start the server **copies** manifests and the
App Store config from the old `~/.claude-pm-data/` and never modifies that folder. The schema is
**`schema_version: 6`** (`astraler-pm-server/src/pm_assistant/models/schemas.py`). v6 added `stage`
(discovery → growth; unset means a live app) and `waiting_on`. The session hook prints both, and
`setup/stages.json` lists each stage's goal, suggested skills and what is not due yet. Before
`launch`, a missing Figma, analytics project or tracker is expected, not a gap. Don't add prompts
asking the PM for Figma URLs or analytics IDs.

**The active app is per working folder.** `/astra-mobile-project-init` writes `.claude/astraler-pm.json`
(`active_app: <slug>`) in the folder Claude Code runs from. The `SessionStart` hook
(`hooks/hooks.json` → `hooks/session_start.py`) prints the core rules from `setup/pm-assistant.md`
plus that pointer into every session. This replaces Desktop's Custom Instructions paste.

**Runtime user data is out-of-repo and out of the plugin folder**, in `~/.claude-astraler-pm/` (override with
`ASTRALER_PM_HOME`). A plugin update replaces the plugin folder, so nothing may be written there.
Documents saved without Confluence go to `./pm-docs/<type>/` in the user's working folder.

## Team standards come from the CPO's documents, not from this repo

`/astra-mobile-write-prd` and `/astra-mobile-write-bet` encode two Confluence documents owned by the CPO: **PRD Guideline
& Template** and **Bets and Roadmapping v2** (space PM, folder *Bets, requirements, roadmapping*).
They also encode his **PRD Quality Bar** rubric, which `standards/prd/quality-bar.md` carries
verbatim. `standards/bet/quality-bar.md` is the bets equivalent: v1 was written here and
approved by him, and v1.1 adds one check written here from his review comments. Its revision log
says so, and that check still has to be raised with him.

`/astra-mobile-write-experiment` encodes a third: his **Experiments Template** (space PM). There is no rubric;
the review pass reads the template's own prompts as checks and says so. Its Amplitude setup step
follows a team skill (*Amplitude experiment setup*, v2). Those conventions are the
team's, not the CPO's, and are labelled that way.

All three snapshots are `unverified` until their source pages are reachable and synced with
`/astra-mobile-sync-standards`.

Three rules when editing any of this:

- **Only those documents and his direct answers are sources.** PRDs and bets already in Confluence
  were each written to their author's own taste, before the standards existed. They are what the
  standards replace. Never copy their structure, phrasing or scales.
- **Anything beyond the documents is labelled** as the toolkit's, in the file where it appears.
- **His rubric is reproduced, not merged into.** Changes to it get a line in its `REVISIONS.md`,
  and the repo copy is a snapshot: when he revises his, re-sync rather than editing in place.

## Versioning

**Adding a field to `ProjectContext` means bumping `PROJECT_CONTEXT_SCHEMA_VERSION` in
`astraler-pm-server/src/pm_assistant/models/schemas.py`.** Skipping the bump causes silent data loss. An older server sees a version it still
supports, parses the file, drops every field it doesn't know, and writes that back.

A release bumps the version in **both** of these in lockstep:
- `plugins/astraler-mobile-pm/.claude-plugin/plugin.json` (`version`)
- `.claude-plugin/marketplace.json` (the `astraler-mobile-pm` entry's `version`)

Use conventional-commit style with a version note, e.g. `feat(standards): … (v2.0.1)`.

## When editing the system prompt

The PM Assistant rules are in `plugins/astraler-mobile-pm/setup/pm-assistant.md`. The hook loads only
the MANDATORY RULES, SKILL vs TOOL and KNOWLEDGE BASE sections (about 8 KB) and links the rest.
If you rename those headings, update `hooks/session_start.py` too. Changes take effect at the next
session, with no re-run of `/astra-mobile-project-init`.

## Gotchas

- **Every skill and command is named `astra-mobile-<name>`** (folder, frontmatter `name`, and every
  `/astra-mobile-…` reference), so nothing collides with other plugins. A new skill follows the same rule;
  the validator fails on a `/slash` reference to a name that does not exist.
- **Review lenses are named by role, never by person** (`astra-mobile-ceo`, `-cpo`, `-da`). Skills cite
  sources by role and document title, not by name. A new lens is a skill plus an entry in
  `plugins/astraler-mobile-pm/lenses/registry.yaml`; `/astra-mobile-review-board` reads that list.
- `/astra-mobile-project-kb push` sends only to the project's own KB Worker (`publish.url`, contract:
  `docs/proposals/kb-api-v3.md`), with that project's write token from the Keychain, and only after
  the PM approves. Never send project content to `pm.kb.astraler.com`: that is the PM KB, and its
  next sync would delete it.
- The validator also scans `agents/` and `kb-template/template/README.md`.
  An unknown `/astra-mobile-…` reference is an error; other unknown `/slash` names are warnings,
  since they may come from a co-installed plugin. `--quiet` hides warnings.
- The plugin is meant to be installed per mobile project folder (`--scope local` or `project`). The
  session hook loads the PM rules only where `.claude/astraler-pm.json` exists.

- `astraler-pm-kb` (the PM knowledge base) **is** declared in the plugin's `.mcp.json` (http,
  `https://pm.kb.astraler.com/mcp`): installing the plugin for a project brings it, and the PM signs in
  once through `/mcp`. The user does not install MCPs at user scope (2026-11-13), so the old
  "install once per machine" reason for leaving it out is gone. Don't tell PMs to `claude mcp add` it:
  a second declaration gives duplicate tools.
- `.mcp.json` declares only the plugin's own server (`astraler-pm`), `astraler-pm-kb`, `apple-docs`,
  `android-docs`, `figma-astraler-mcp`. Do not add Atlassian, Amplitude, Slack or other general connectors. Users add those themselves, and
  a second declaration gives a duplicate, frozen set of tools.
- Do not re-add a local knowledge base (Chroma, Docling, `bundled_data/`) to `astraler-pm-server`. The KB is
  `astraler-pm-kb`; documents go in through the `astraler-pm-knowledge-base` repo.
- Test the server: `cd plugins/astraler-mobile-pm/astraler-pm-server && uv run --with pytest pytest -q`.
- Do not install the Anthropic `product-management` plugin alongside this. This plugin is a fork
  of it, and both together cause duplicate-skill warnings.
- Skills call each other as `/astra-mobile-write-prd` etc. That works: verified 2026-11-10 with Claude Code
  2.1.322. The skill list shows `astraler-mobile-pm:astra-mobile-write-prd`, and the bare `/astra-mobile-write-prd` still
  resolves when no other plugin has the same name.
- Test a change without installing: `claude --plugin-dir plugins/astraler-mobile-pm`.
  `claude plugin validate .` and `claude plugin validate plugins/astraler-mobile-pm` check the
  manifests.
- `docs/PM-Assistant-*.md` and `docs/GA4-*.md` are carried over from the Desktop version and
  still describe Desktop setup in places.
