# astra-mobile-team

The thin plugin for the people who build the app: mobile developers, designers, backend, QA. It
declares the PM knowledge base's remote MCP and one skill, `/astra-mobile-ask`. Nothing runs on the machine.

**Not handed out to the team yet.** This version (0.2.0) is written for the one-KB-per-project design
(`docs/proposals/kb-api-v3.md` in `astra-mobile-method`) and calls tools that exist only on the new
Worker (`ask_pm`, `recent_changes`). Until that Worker is deployed and the read sign-in is decided,
do not give the team this plugin. Remove this note when it is live.

## Two kinds of KB

- **The PM knowledge base** (`astra-mobile-knowledge`, declared by this plugin): how Astraler works. Playbooks, standards,
  how to read data. Everyone loads it.
- **The project knowledge base** (`astra-<slug>-knowledge`, one per app): what is true for that app. You add the one
  for your project yourself; the plugin declares none.

The skill asks the project knowledge base about the app (and what changed lately) and the PM knowledge base about how to
work, says which KB each answer came from, and queues a question for the PM on the project knowledge base when
it has no answer.

## Who installs what

| Person | Install |
|---|---|
| Developer, designer, backend, QA on Claude Code or Cowork | this plugin, then your project's KB (below) |
| Anyone on claude.ai | nothing: the organisation Owner adds the KBs as connectors once |
| PM | `astra-mobile-method`, not this one. Both together declare the PM knowledge base twice |

```
/plugin marketplace add thientranhung/astra-mobile-method
/plugin install astra-mobile-team@astra-mobile
```

## Add your project knowledge base

Each project knowledge base is created by its Tech lead. If you do not have the address and a read key
yet, ask the project's PM or Tech lead. The key is revocable and is not the shared
API key. Keep it in an environment variable, never in git, in `.mcp.json`, or in the chat.

**Clients that open a sign-in page** (Claude Code, claude.ai, Cowork): add the server, then sign in
through `/mcp` and paste the read key into the page once.

```
claude mcp add --transport http astra-<slug>-knowledge https://<slug>.knowledge.astraler.com/mcp
```

**Clients that can only set headers** (some design tools and other AI clients): send the key as a
fixed header.

```
claude mcp add --transport http astra-lumo-knowledge https://lumo.knowledge.astraler.com/mcp \
  --header "Authorization: Bearer $KEY"
```

Do this once per project you work on. Nothing project-specific lives in this repo. Later the read
sign-in may change to your `@astraler.com` email; the KB admin will say so.

## Related repos

- `knowledge/` and `workers/project-knowledge/` (this repo): the Worker behind every KB (the PM knowledge base and each project knowledge base), content, sync,
  admin script.
- `astra-mobile-method`: the PM plugin, which builds each project's KB.
- Contract between the three: `docs/proposals/kb-api-v3.md` in `astra-mobile-method`.

Split out of `astra-mobile-method` on 2026-11-12, history kept.
