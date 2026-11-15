# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repo is

**astra-mobile-method**: Astraler's method for mobile Product Managers, in one repo (2026-11-13,
modelled on BMAD Method and Matt Pocock's skills; plan: `docs/proposals/astra-mobile-method.md`).
It is **not** a typical application. Who works where is split by folder, not by repo:

| Folder | What | Who |
|---|---|---|
| `plugins/astra-mobile-method/` | the PM plugin: 42 skills, 1 command, hook, standards, lenses, the bundled `astraler-pm-server` | plugin maintainer; PMs install it |
| `docs/` | research, proposals, design notes | |

This repo started as a clone of `astraler-mobile-pm`. On 2026-11-13 `astraler-pm-knowledge-base` and
`astraler-mobile-team` were merged in; on 2026-11-14 the knowledge content went back out to
**`~/Documents/5.GITHUB/astraler-pm-knowledge-base`** (with its history) and the team plugin was retired.

- **`astraler-pm-server/`** (inside the PM plugin): the Python FastMCP server, 27 tools (project
  context, A/B test, sprint, ASO, reviews, release notes, taxonomy xlsx, GA4, App Store Connect). Fork
  of `pm-assistant-mcp` 1.38.2 (Hùng Hoàng) without its Chroma/Docling knowledge base. The server name
  `astraler-pm`, package `pm_assistant`, data folder `~/.claude-astraler-pm/`, pointer
  `.claude/astraler-pm.json` and `ASTRALER_PM_*` variables keep their names (technical, not typed by PMs).
- **One Astraler knowledge (2026-11-13; design in the astraler-knowledge plugin repo, `docs/history/mot-kho-kien-thuc.md`).** Cloudflare AI Search,
  namespace `astraler`, instance `kb-mobile`, `https://knowledge.astraler.com`: company knowledge under `co/`,
  each app under `prj/<slug>/`. Every document carries a version. The knowledge admin gathers PM knowledge and
  prepares batches in the **astraler-pm-knowledge-base** repo (`/pm-knowledge-update` there: upstream, CPO
  standards, Confluence/Jira/PDF), and uploads them with the astraler-knowledge plugin; nothing uploads by itself.
- **The knowledge skills are not in this repo any more (2026-11-14).** Asking, building a project's knowledge
  and ingesting are the separate **astraler-knowledge** plugin (`~/Documents/2.DEV/2.PRIVATE/astraler-knowledge-plugin`):
  `/astraler-knowledge-init` (first run), `/astraler-knowledge-search`, `/astraler-knowledge-project` (update, status, ask, push; `knowledge.py`
  and the keeper agent live there), `/astraler-knowledge-ingest`, and the MCP `astraler-knowledge` →
  `knowledge.astraler.com/mcp`. PMs install it next to this plugin. The gateway Worker (`workers/knowledge-gateway`)
  and the old per-project Worker live in that repo too. Change those there, not here: this repo builds the
  mobile method only. Never touch Spark's `kb/` (production).
- `scripts/knowledge-tools.json` lists the knowledge tool names (`search_knowledge`, `get_section`, `get_document`,
  `list_documents`) the validator checks skills against. The gateway kept the old PM KB's names; the plugin's session tells this repo when they change.

Tests:
```bash
python3 scripts/validate-skills.py --quiet
(cd plugins/astra-mobile-method/astraler-pm-server && uv run --with pytest pytest -q)
```

## Upstream (Hùng Hoàng's repos): port updates by hand

This repo forked two GitLab repos. They are not dependencies; changes are ported deliberately.

| Upstream | Feeds | Baseline we forked from |
|---|---|---|
| `gitlab.com/hunghoang/pm-assistant-mcp` | `astraler-pm-server/` (tools). Its knowledge docs are watched by astraler-pm-knowledge-base, not here | `76c074e` (v1.38.2) |
| `gitlab.com/hunghoang/mobile-pm-toolkit` | skills, `standards/`, `setup/pm-assistant.md`, `CONNECTORS.md` | `b447deb` (plugin v1.6.8) |

To check for updates: pull the clone, `git log --oneline <baseline>..HEAD`, `git diff <baseline>..HEAD --stat`.
- **Knowledge doc changed:** run `/pm-knowledge-update` in a session opened in `~/Documents/5.GITHUB/astraler-pm-knowledge-base`.
- **Server tool changed:** port the change into `astraler-pm-server` by hand, keeping the package name
  `pm_assistant`. Storage stays in `pm_assistant/storage.py`. Run the tests.
- **Skill text changed:** port it by hand, keeping the `astra-mobile-` prefix, the per-project JSON
  storage and the Astraler knowledge search (`astraler-knowledge`). Run the validator.

Then move the baseline in this table. Never push to the upstream repos.

## Commands

```bash
# Validate every skill and standard: tool names against the real MCP registries, /slash refs,
# frontmatter, and manifest field paths against the ProjectContext schema.
python3 scripts/validate-skills.py      # tool names from astraler-pm-server source and scripts/knowledge-tools.json

# Test the plugin locally, with its dependency (astraler-knowledge) loaded from its checkout:
claude --plugin-dir ~/Documents/2.DEV/2.PRIVATE/astraler-knowledge-plugin/plugins/astraler-knowledge \
       --plugin-dir plugins/astra-mobile-method
```

PMs install from Astraler's shared marketplace `thientranhung/astraler-plugins`
(`astra-mobile-method@astraler-plugins`). This repo's own marketplace `astra-mobile` is for local
testing only: its bare `astraler-knowledge` dependency does not resolve there, so use `--plugin-dir`.

The validator checks wiring. It cannot tell whether a skill still describes the playbook it cites.
For that, run `/astra-mobile-audit-skills <name>` after editing a skill, or `/astra-mobile-audit-skills all` before a
release.

## Architecture & conventions

**Skills are prompts, not code.** Each skill lives at
`plugins/astra-mobile-method/skills/<name>/SKILL.md` with YAML frontmatter (`name`, `description`,
`argument-hint`) followed by a markdown workflow the model executes.

**Team document standards are a separate layer.** Templates and rubrics live in
`plugins/astra-mobile-method/standards/<type>/`, not inside skills. `standards/registry.yaml` maps each
document type to its status (`synced` / `unverified` / `empty`), its Confluence source, its local
snapshot, and the Confluence folder it is filed in (the Spark folder tree). Skills read their
entry before drafting and file by the shared steps in `standards/README.md` § *Filing a document*.
When a folder is renamed or a skill should file elsewhere, edit the registry, not the skill. Only
`/astra-mobile-sync-standards` changes `status`, `source` and `synced_at`, and it must run from a git checkout:
the installed plugin copy is overwritten on update.

**Tool references are tool-agnostic via `~~category` placeholders.** Skills write `~~project
tracker`, `~~product analytics`, `~~design`, etc., and whatever server the user connected in that
category fulfills it. The mapping lives in `plugins/astra-mobile-method/CONNECTORS.md`. The one shared
analytical procedure (ARPPU, ARPU, churn, trial-to-paid) lives in `MEASURING-REVENUE.md`. Skills
link to it rather than restate the formulas. **Exceptions:** `apple-docs` and `android-docs` are
named in the 9 platform-relevant skills, gated on the topic being iOS- or Android-specific, and
`/astra-mobile-write-experiment` names Amplitude for its setup step, because only Amplitude Experiment's API can
create the experiment.

**App context flows through the MCP, not the skills.** Per-app config (Figma file keys and
flows, Amplitude/BigQuery/GA4 IDs, team, OKRs, metrics) is one manifest per project at
`~/.claude-astraler-pm/<slug>/project.json`. It is plain JSON, with `"$schema"` pointing at
`_shared/project.schema.json`. `/astra-mobile-setup` writes it via `save_project_context`, and other skills
read it via `get_project_context`. The project folder has room for more files later (exports,
snapshots, sqlite). `_shared/` holds account-wide config (the App Store Connect key pointer and its
write audit log); slugs cannot start with `_`. On first start the server **copies** manifests and the
App Store config from the old `~/.claude-pm-data/` and never modifies that folder. The schema is
**`schema_version: 6`** (`astraler-pm-server/src/pm_assistant/models/schemas.py`). v6 added `stage`
(discovery → growth; unset means a live app) and `waiting_on`. The session hook prints both, and
`setup/stages.json` lists each stage's goal, suggested skills and what is not due yet. Before
`launch`, a missing Figma, analytics project or tracker is expected, not a gap. Don't add prompts
asking the PM for Figma URLs or analytics IDs.

**The active app is per working folder.** `/astra-mobile-setup` writes `.claude/astraler-pm.json`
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

A release bumps the version in **three** places in lockstep:
- `plugins/astra-mobile-method/.claude-plugin/plugin.json` (`version`)
- `.claude-plugin/marketplace.json` (the `astra-mobile-method` entry's `version`)
- the `astra-mobile-method` entry in `~/Documents/2.DEV/2.PRIVATE/astraler-plugins` (edit only our
  entry and README row; push only with the user's yes, and after this repo's tag is pushed)

Then a `CHANGELOG.md` section, and the tag `astra-mobile-method--vX.Y.Z` made with
`claude plugin tag --push` from `plugins/astra-mobile-method` (dependency ranges resolve against
`<name>--v<version>` tags, not `vX.Y.Z`), then `gh release create`. Full steps: root `README.md`
§ Releasing. The dependency on `astraler-knowledge` is `>=0.3.0` in `plugin.json` (not `^0.3.0`: on 0.x a
caret locks the minor). Narrow it only if a newer astraler-knowledge breaks a skill.

Use conventional-commit style with a version note, e.g. `feat(standards): … (v2.0.1)`.

## When editing the system prompt

The PM Assistant rules are in `plugins/astra-mobile-method/setup/pm-assistant.md`. The hook loads only
the MANDATORY RULES, SKILL vs TOOL and KNOWLEDGE BASE sections (about 8 KB) and links the rest.
If you rename those headings, update `hooks/session_start.py` too. Changes take effect at the next
session, with no re-run of `/astra-mobile-setup`.

## Gotchas

- **Every skill and command is named `astra-mobile-<name>`** (folder, frontmatter `name`, and every
  `/astra-mobile-…` reference), so nothing collides with other plugins. A new skill follows the same rule;
  the validator fails on a `/slash` reference to a name that does not exist.
- **Review lenses are named by role, never by person** (`astra-mobile-ceo`, `-cpo`, `-da`). Skills cite
  sources by role and document title, not by name. A new lens is a skill plus an entry in
  `plugins/astra-mobile-method/lenses/registry.yaml`; `/astra-mobile-review-board` reads that list.
- The validator also scans `agents/` when the plugin has one. The old knowledge names (`astra-mobile-knowledge`,
  `/astra-mobile-project-knowledge`, …) are retired in the PM plugin.
  An unknown `/astra-mobile-…` reference is an error; other unknown `/slash` names are warnings,
  since they may come from a co-installed plugin. `--quiet` hides warnings.
- The plugin is meant to be installed per mobile project folder (`--scope local` or `project`). The
  session hook loads the PM rules only where `.claude/astraler-pm.json` exists.

- Astraler knowledge (MCP `astraler-knowledge`) is declared by the astraler-knowledge plugin, **not** in this
  plugin's `.mcp.json`. Don't add it here or tell PMs to `claude mcp add` it: a second declaration gives
  duplicate tools. The team plugin `astra-mobile-team` was retired on 2026-11-14:
  developers, designers and QA install astraler-knowledge and use `/astraler-knowledge-search`.
- `.mcp.json` declares only the plugin's own server (`astraler-pm`), `apple-docs`,
  `android-docs`, `figma-astraler-mcp`. Do not add Atlassian, Amplitude, Slack or other general connectors. Users add those themselves, and
  a second declaration gives a duplicate, frozen set of tools.
- Do not re-add a local knowledge base (Chroma, Docling, `bundled_data/`) to `astraler-pm-server`. The KB is
  Astraler knowledge; documents go in with `/astraler-knowledge-ingest`.
- Test the server: `cd plugins/astra-mobile-method/astraler-pm-server && uv run --with pytest pytest -q`.
- Do not install the Anthropic `product-management` plugin alongside this. This plugin is a fork
  of it, and both together cause duplicate-skill warnings.
- Skills call each other as `/astra-mobile-write-prd` etc. That works: verified 2026-11-10 with Claude Code
  2.1.322. The skill list shows `astra-mobile-method:astra-mobile-write-prd`, and the bare `/astra-mobile-write-prd` still
  resolves when no other plugin has the same name.
- Test a change without installing: `claude --plugin-dir <astraler-knowledge checkout>/plugins/astraler-knowledge --plugin-dir plugins/astra-mobile-method` (see Commands; without the first flag the plugin fails its dependency check).
  `claude plugin validate .` and `claude plugin validate plugins/astra-mobile-method` check the
  manifests.
- `docs/PM-Assistant-*.md` and `docs/GA4-*.md` are carried over from the Desktop version and
  still describe Desktop setup in places.
