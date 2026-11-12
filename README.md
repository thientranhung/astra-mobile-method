# astraler-mobile-team

The thin plugin for the people who build the app: mobile developers, designers, backend, QA. It
declares the PM KB's remote MCP and one skill, `/astra-mobile-ask`. Nothing runs on the machine.

**Not handed out to the team yet.** This version (0.2.0) is written for the per-project KB design
(`docs/proposals/kb-api-v3.md` in `astraler-mobile-pm`) and calls tools that exist only on the new
Worker (`ask_pm`, `recent_changes`). Until that Worker is deployed and the read sign-in is decided,
do not give the team this plugin. Remove this note when it is live.

## Two kinds of KB

- **PM KB** (`astraler-pm-kb`, declared by this plugin): how Astraler works. Playbooks, standards,
  how to read data. Everyone loads it.
- **Project KB** (`astraler-<slug>-kb`, one per app): what is true for that app. You add the one
  for your project yourself; the plugin declares none.

The skill asks the project KB about the app (and what changed lately) and the PM KB about how to
work, says which KB each answer came from, and queues a question for the PM on the project KB when
it has no answer.

## Who installs what

| Person | Install |
|---|---|
| Developer, designer, backend, QA on Claude Code or Cowork | this plugin, then your project's KB (below) |
| Anyone on claude.ai | nothing: the organisation Owner adds the KBs as connectors once |
| PM | `astraler-mobile-pm`, not this one. Both together declare the PM KB twice |

```
/plugin marketplace add <path or git URL of this repo>
/plugin install astraler-mobile-team@astraler-team
```

## Add your project's KB

Get the project's slug from the KB admin, then:

```
claude mcp add --transport http astraler-<slug>-kb https://<slug>.kb.astraler.com/mcp
```

Do this once per project you work on. Nothing project-specific lives in this repo.

## Sign in

Run `/mcp`, pick the KB, and sign in as the KB admin instructs. Never put a key or token in git or
in `.mcp.json`. The shared API key is not a team credential: it also guards ingest and delete, so
do not hand it out.

## Related repos

- `astraler-pm-knowledge-base`: the Worker behind every KB (PM KB and project KBs), content, sync,
  admin script.
- `astraler-mobile-pm`: the PM plugin, which builds each project's KB.
- Contract between the three: `docs/proposals/kb-api-v3.md` in `astraler-mobile-pm`.

Split out of `astraler-mobile-pm` on 2026-11-12, history kept.
