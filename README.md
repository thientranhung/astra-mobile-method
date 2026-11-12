# astraler-mobile-team

The thin plugin for the people who build the app: mobile developers, designers, backend, QA. It
declares the KB's remote MCP and one skill, `/astra-mobile-ask`. Nothing runs on the machine.

**Not ready to roll out.** Two pieces come with build step 2 (the multi-project Worker):

- **Sign-in.** Today the KB's sign-in page takes the one shared API key, and that key also guards
  ingest and delete. Do not hand it to the team. Step 2 replaces it with Google sign-in limited to
  `@astraler.com`, read-only by default.
- **Project KB and forwarding.** The Worker holds only the company KB today. Project compartments
  and the "send this question to the PM" tool arrive in step 2. Until then the skill drafts the
  question for the asker to post in Slack.

## Who installs what

| Person | Install |
|---|---|
| Developer, designer, backend, QA on Claude Code or Cowork | this plugin |
| Anyone on claude.ai | nothing: the organisation Owner adds the KB as a connector once |
| PM | `astraler-mobile-pm`, not this one. Both together declare the KB twice |

```
/plugin marketplace add <path or git URL of this repo>
/plugin install astraler-mobile-team@astraler-team
```

## Related repos

- `astraler-pm-knowledge-base`: the KB this plugin reads (Worker, content, sync).
- `astraler-mobile-pm`: the PM plugin, which builds each project's KB.

Split out of `astraler-mobile-pm` on 2026-11-12, history kept.
