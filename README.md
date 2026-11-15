# astra-mobile-method

A toolkit for Astraler's mobile Product Managers, packaged as a **Claude Code plugin**. It has
42 skills and 1 command covering the PM workflow from market discovery to PRD, plus experiments,
ASO, reviews, release notes and weekly reporting. Documents follow the team's standards and are
filed into the app's Confluence space.

It is a port of the Claude Desktop plugin `mobile-pm` (v1.x). The skills are the same; what changed
is how they are installed, how the app is selected, and where documents go. See
[docs/DESIGN.md](docs/DESIGN.md).

## How it fits together

```
Claude Code
└── astra-mobile-method plugin (this repo)
    ├── skills/ + commands/        prompts the model runs
    ├── standards/                 team templates and rubrics, plus registry.yaml
    ├── hooks/session_start.py     loads the PM rules and the active app
    ├── astraler-pm-server/        bundled Python MCP server (27 tools): project context,
    │                              A/B test, sprint, ASO, release notes, taxonomy xlsx, GA4, App Store
    └── .mcp.json                  astraler-pm (above), apple-docs, android-docs, figma-astraler-mcp
astraler-knowledge plugin (separate)       Astraler knowledge: search, project knowledge, ingest; MCP
                                          astraler-knowledge → knowledge.astraler.com, sign in once
astraler-pm-knowledge-base (repo)          PM knowledge sources and batches (knowledge admin)
```

- **Data** lives in `~/.claude-astraler-pm/`, one folder per project (`<slug>/project.json`), never in
  the plugin folder. Data from the old `~/.claude-pm-data/` is copied over automatically on first start.
- `astraler-pm-server` is a fork of [pm-assistant-mcp](https://gitlab.com/hunghoang/pm-assistant-mcp) 1.38.2,
  without its local Chroma knowledge base. Nothing to install separately.

## Install

### 1. Prerequisites

- [Claude Code](https://docs.claude.com/en/docs/claude-code)
- [uv](https://docs.astral.sh/uv/): `curl -LsSf https://astral.sh/uv/install.sh | sh`
- Python 3 on `PATH` (the session hook runs with `python3`)
- Node.js 18+, optional: used by `apple-docs` and `android-docs`. Without it, platform-doc lookups
  are skipped.
- Go, optional: used by `figma-astraler-mcp`. Without it, `/astra-mobile-setup` and `/astra-mobile-data-taxonomy` lose
  live Figma discovery.

### 2. GA4 (optional)

GA4 (only for `/astra-mobile-weekly-report`, `/astra-mobile-first-product-analysis` and other GA4 skills) uses Google ADC.
On the `astraler.com` Workspace, individual login is blocked, so use the shared service account. See
[docs/GA4-SETUP.md](docs/GA4-SETUP.md).

### 3. Optional: `figma-astraler-mcp`

```bash
go install gitlab.com/hunghoang/figma-astraler-mcp/cmd/figma-astraler-mcp@latest
```

In Figma Desktop, go to **Plugins → Development → Import plugin from manifest** and pick
`manifest.json` from the [release zip](https://gitlab.com/hunghoang/figma-astraler-mcp/-/releases).
Keep the plugin running while using the Figma skills, because the server talks to it over
`ws://127.0.0.1:1994`.

### 4. The plugin

Add the marketplace once per machine, then **install the plugin only in your mobile project
folders**, so it never loads in unrelated projects:

```bash
claude plugin marketplace add thientranhung/astraler-plugins                # once per machine
cd ~/work/<app>                                                             # each mobile project folder
claude plugin install astra-mobile-method@astraler-plugins --scope local    # only this folder, only you
```

`astraler-plugins` is Astraler's one marketplace; the repos are private, so you need a GitHub
account with access (`gh auth login`). Installing astra-mobile-method also installs its dependency,
the **astraler-knowledge** plugin (step 5).

`--scope local` writes `.claude/settings.local.json` (personal, not committed). Use `--scope project`
instead to share the setting with everyone who opens that folder (`.claude/settings.json`).
If the plugin is ever installed for the whole machine (`--scope user`), it still stays quiet in
folders that are not mobile PM projects: the session hook loads the PM rules only where
`.claude/astraler-pm.json` exists (written by `/astra-mobile-setup`).

Every command starts with `/astra-mobile-`: type that and press Tab to see them all.

Restart Claude Code. The first start of the bundled server takes a few seconds while `uv` builds
its environment in `~/.claude-astraler-pm/_runtime/venv`.

### 5. Astraler knowledge (the astraler-knowledge plugin)

The PM knowledge base and each app's knowledge come with a separate plugin, which step 4 installed
as a dependency. If it is missing (for example after `claude plugin prune`), install it for the same folder:

```
/plugin install astraler-knowledge@astraler-plugins --scope local
```

Then run `/astraler-knowledge-init`: it checks the sign-in and says how (you click `/mcp` → `astraler-knowledge` →
Authenticate yourself and paste the team key) and,
for the app's owner, sets up the project's knowledge. Once is enough.

### 6. Connectors

Atlassian (Jira and Confluence), Amplitude, Slack, Linear and the rest are **not** declared by this
plugin. Add them as Claude Code plugins or with `claude mcp add`. See
[CONNECTORS.md](plugins/astra-mobile-method/CONNECTORS.md) for what each `~~category` needs.
Confluence matters most: without it, documents are saved locally under `./pm-docs/`.

## First use, per app

1. Open Claude Code in the folder you work on that app from.
2. Run `/astra-mobile-setup <slug>`. The wizard collects Figma files, analytics IDs, team, OKRs and
   metric targets, and saves the manifest to `~/.claude-astraler-pm/<slug>/project.json`.
   It also writes `.claude/astraler-pm.json` in the current folder, which names the active app.
3. From then on the session hook loads the PM rules and the active app at the start of every
   session, and skills read the manifest with `get_project_context` instead of asking again.

Re-run `/astra-mobile-setup <slug> refresh` when Figma or the analytics setup changes.

## Team document standards

Templates and rubrics live in
[`plugins/astra-mobile-method/standards/`](plugins/astra-mobile-method/standards/), not in the
skills. `registry.yaml` lists every document type with its status, its Confluence source, and the
folder it is filed in (the Spark folder tree). When a team document is published, run:

```
/astra-mobile-sync-standards <type> <Confluence page URL>
```

The skill shows a diff and writes only after you approve. Run it from a git checkout of this repo,
not the installed copy, which is overwritten on every update.

## Update and uninstall

| | Command |
|---|---|
| Update | `/plugin marketplace update astraler-plugins`, then `/plugin update astra-mobile-method@astraler-plugins` and `/reload-plugins` (or a new session). Auto-update is off by default for this marketplace; you can turn it on in `/plugin` → Marketplaces |
| Remove | `/plugin uninstall astra-mobile-method@astraler-plugins` (your data in `~/.claude-astraler-pm/` stays) |
| From 2.x | Uninstall the old plugin first: `/plugin uninstall astraler-mobile-pm@astraler-pm`, then `/plugin marketplace remove astraler-pm`, then install as above. Your manifests in `~/.claude-astraler-pm/` are kept. See [CHANGELOG.md](CHANGELOG.md) |

### Releasing (maintainers)

The steps Astraler's plugins share (2026-11-15):

1. Bump `version` in `plugins/astra-mobile-method/.claude-plugin/plugin.json`, in this repo's
   `.claude-plugin/marketplace.json` (local testing), and in the `astra-mobile-method` entry of
   `thientranhung/astraler-plugins` (edit only that entry and its README row).
2. Add a `## X.Y.Z · YYYY-MM-DD` section to `CHANGELOG.md`.
3. Run the checks below, `claude plugin validate .` and `claude plugin validate plugins/astra-mobile-method`.
4. Merge to `main` and push. The marketplace entry tracks the default branch.
5. Tag from the plugin folder: `cd plugins/astra-mobile-method && claude plugin tag --push`
   (it creates `astra-mobile-method--vX.Y.Z`, the name dependency ranges resolve against).
6. `gh release create astra-mobile-method--vX.Y.Z --notes-file <that CHANGELOG section>`.
7. Push the astraler-plugins entry last, then test a fresh install in a scratch folder.

## For maintainers

```bash
python3 scripts/validate-skills.py   # tool names, /slash refs, frontmatter, manifest paths
```

The validator checks wiring only. To check that a skill still matches the playbook it cites, run
`/astra-mobile-audit-skills <name>`, or `/astra-mobile-audit-skills all` before a release. Progress on the port is tracked
in [docs/PROGRESS.md](docs/PROGRESS.md).

Do not install Anthropic's `product-management` plugin alongside this one. This toolkit is a fork
of it, and the duplicate skills collide.

## Troubleshooting

| Problem | Fix |
|---|---|
| `astraler-pm` tools missing | `which uv` (step 1); `/mcp` shows server status. Delete `~/.claude-astraler-pm/_runtime/venv` to force a rebuild |
| Knowledge search fails | astraler-knowledge plugin installed? Then `/astraler-knowledge-init` (checks the sign-in and says how; you authenticate in `/mcp` with the team key) |
| Skills ask for the app every time | No `.claude/astraler-pm.json` in this folder: run `/astra-mobile-setup <slug>` here |
| A document was saved to `pm-docs/` instead of Confluence | The Atlassian connector isn't connected, or the target folder wasn't found. The skill names which |

## License

Internal use: Astraler Technology.
