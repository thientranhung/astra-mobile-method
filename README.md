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
workers/knowledge-gateway/                the Worker in front of AI Search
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
- Go, optional: used by `figma-astraler-mcp`. Without it, `/astra-mobile-project-init` and `/astra-mobile-data-taxonomy` lose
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
claude plugin marketplace add thientranhung/astra-mobile-method   # once per machine
cd ~/work/<app>                                                        # each mobile project folder
claude plugin install astra-mobile-method@astra-mobile --scope local     # only this folder, only you
```

`--scope local` writes `.claude/settings.local.json` (personal, not committed). Use `--scope project`
instead to share the setting with everyone who opens that folder (`.claude/settings.json`).
If the plugin is ever installed for the whole machine (`--scope user`), it still stays quiet in
folders that are not mobile PM projects: the session hook loads the PM rules only where
`.claude/astraler-pm.json` exists (written by `/astra-mobile-project-init`).

Every command starts with `/astra-mobile-`: type that and press Tab to see them all.

Restart Claude Code. The first start of the bundled server takes a few seconds while `uv` builds
its environment in `~/.claude-astraler-pm/_runtime/venv`.

### 5. Astraler knowledge (the astraler-knowledge plugin)

The PM knowledge base and each app's knowledge come with a separate plugin. Install it for the same project:

```
/plugin marketplace add /Users/tranthien/Documents/2.DEV/2.PRIVATE/astraler-knowledge-plugin
/plugin install astraler-knowledge@astraler-knowledge --scope project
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
2. Run `/astra-mobile-project-init <slug>`. The wizard collects Figma files, analytics IDs, team, OKRs and
   metric targets, and saves the manifest to `~/.claude-astraler-pm/<slug>/project.json`.
   It also writes `.claude/astraler-pm.json` in the current folder, which names the active app.
3. From then on the session hook loads the PM rules and the active app at the start of every
   session, and skills read the manifest with `get_project_context` instead of asking again.

Re-run `/astra-mobile-project-init <slug> refresh` when Figma or the analytics setup changes.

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
| Update | `/plugin marketplace update astra-mobile`, then restart Claude Code |
| Remove | `/plugin uninstall astra-mobile-method@astra-mobile` (your data in `~/.claude-astraler-pm/` stays) |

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
| Skills ask for the app every time | No `.claude/astraler-pm.json` in this folder: run `/astra-mobile-project-init <slug>` here |
| A document was saved to `pm-docs/` instead of Confluence | The Atlassian connector isn't connected, or the target folder wasn't found. The skill names which |

## License

Internal use: Astraler Technology.
