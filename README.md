# astraler-mobile-pm

A toolkit for Astraler's mobile Product Managers, packaged as a **Claude Code plugin**. It has
37 skills and 1 command covering the PM workflow from market discovery to PRD, plus experiments,
ASO, reviews, release notes and weekly reporting. Documents follow the team's standards and are
filed into the app's Confluence space.

It is a port of the Claude Desktop plugin `mobile-pm` (v1.x). The skills are the same; what changed
is how they are installed, how the app is selected, and where documents go. See
[docs/DESIGN.md](docs/DESIGN.md).

## How it fits together

```
Claude Code
├── astraler-mobile-pm plugin (this repo)
│   ├── skills/ + commands/          prompts the model runs
│   ├── standards/                   team templates and rubrics, plus registry.yaml
│   ├── hooks/session_start.py       loads the PM rules and the active app
│   └── .mcp.json                    pm-assistant, apple-docs, android-docs, figma-astraler-mcp
├── pm-assistant  (separate repo, uv tool)   32 tools + team knowledge base
└── connectors you add yourself      Atlassian, Amplitude, Slack, Linear…
```

- **pm-assistant** ([pm-assistant-mcp](https://gitlab.com/hunghoang/pm-assistant-mcp)) is a
  Python MCP server: 15 PM tools, 5 GA4 tools and 12 App Store Connect tools, plus a pre-built
  ChromaDB index of team playbooks. It is versioned on its own.
- **Runtime data** (knowledge base, indexed PDFs, per-app manifests) lives in `~/.claude-pm-data/`
  (override with `PM_DATA_DIR`). Nothing user-specific is committed here.

## Install

### 1. Prerequisites

- [Claude Code](https://docs.claude.com/en/docs/claude-code)
- [uv](https://docs.astral.sh/uv/): `curl -LsSf https://astral.sh/uv/install.sh | sh`
- Python 3 on `PATH` (the session hook runs with `python3`)
- Node.js 18+, optional: used by `apple-docs` and `android-docs`. Without it, platform-doc lookups
  are skipped.
- Go, optional: used by `figma-astraler-mcp`. Without it, `/project-init` and `/data-taxonomy` lose
  live Figma discovery.

### 2. The `pm-assistant` server

```bash
uv tool install "git+https://gitlab.com/hunghoang/pm-assistant-mcp.git"
which pm-assistant        # should print a path
```

GA4 (only for `/weekly-report`, `/first-product-analysis` and other GA4 skills) uses Google ADC.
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

Inside Claude Code:

```
/plugin marketplace add <git URL of this repo, or its local path>
/plugin install astraler-mobile-pm@astraler-pm
```

Restart Claude Code. The first `pm-assistant` start can take a few minutes while Docling downloads
its models.

### 5. Connectors

Atlassian (Jira and Confluence), Amplitude, Slack, Linear and the rest are **not** declared by this
plugin. Add them as Claude Code plugins or with `claude mcp add`. See
[CONNECTORS.md](plugins/astraler-mobile-pm/CONNECTORS.md) for what each `~~category` needs.
Confluence matters most: without it, documents are saved locally under `./pm-docs/`.

## First use, per app

1. Open Claude Code in the folder you work on that app from.
2. Run `/project-init <slug>`. The wizard collects Figma files, analytics IDs, team, OKRs and
   metric targets, and saves the manifest to `~/.claude-pm-data/project-context/<slug>.md`.
   It also writes `.claude/astraler-pm.json` in the current folder, which names the active app.
3. From then on the session hook loads the PM rules and the active app at the start of every
   session, and skills read the manifest with `get_project_context` instead of asking again.

Re-run `/project-init <slug> refresh` when Figma or the analytics setup changes.

## Team document standards

Templates and rubrics live in
[`plugins/astraler-mobile-pm/standards/`](plugins/astraler-mobile-pm/standards/), not in the
skills. `registry.yaml` lists every document type with its status, its Confluence source, and the
folder it is filed in (the Spark folder tree). When a team document is published, run:

```
/sync-standards <type> <Confluence page URL>
```

The skill shows a diff and writes only after you approve. Run it from a git checkout of this repo,
not the installed copy, which is overwritten on every update.

## Update and uninstall

| Piece | Update | Remove |
|---|---|---|
| `pm-assistant` (**update this first**) | `uv tool upgrade pm-assistant-mcp` | `uv tool uninstall pm-assistant-mcp` |
| Plugin | `/plugin marketplace update astraler-pm` | `/plugin uninstall astraler-mobile-pm@astraler-pm` |

The two pieces share the manifest schema (`schema_version: 5`). A server older than the manifest
refuses to read it on purpose. Otherwise it would drop fields it doesn't know and write the loss
back.

## For maintainers

```bash
python3 scripts/validate-skills.py   # tool names, /slash refs, frontmatter, manifest paths
```

The validator checks wiring only. To check that a skill still matches the playbook it cites, run
`/audit-skills <name>`, or `/audit-skills all` before a release. Progress on the port is tracked
in [docs/PROGRESS.md](docs/PROGRESS.md).

Do not install Anthropic's `product-management` plugin alongside this one. This toolkit is a fork
of it, and the duplicate skills collide.

## Troubleshooting

| Problem | Fix |
|---|---|
| `pm-assistant` tools missing | `which pm-assistant`; reinstall (step 2), then restart Claude Code. `/mcp` shows server status |
| Skills ask for the app every time | No `.claude/astraler-pm.json` in this folder: run `/project-init <slug>` here |
| A document was saved to `pm-docs/` instead of Confluence | The Atlassian connector isn't connected, or the target folder wasn't found. The skill names which |
| Knowledge search returns nothing | Say "sync knowledge base"; check `~/.claude-pm-data/raw/` has documents |
| Docling hangs on the first PDF | It is downloading OCR models (~200 MB); wait a few minutes |

## License

Internal use: Astraler Technology.
