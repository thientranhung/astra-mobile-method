# CLAUDE.md

This folder (`knowledge/` in the **astra-mobile-method** repo, imported from `astraler-pm-knowledge-base` on 2026-11-13) holds the content and the infrastructure of the PM knowledge base (MCP name `astra-mobile-knowledge`; the Worker and its Cloudflare resources are still named `astraler-pm-kb`, at `pm.kb.astraler.com`, until the planned cut-over),
Astraler's PM knowledge base on Cloudflare (`https://pm.kb.astraler.com`). The PM plugin
(`../plugins/astra-mobile-method`) and the team plugin (`../plugins/astra-mobile-team`) read it over MCP.

The KB admin (anh Thiện) runs this repo. Reply in Vietnamese.

## What lives here

- `content/` is the only source of what the KB holds. `sync/sync.mjs` pushes it and deletes indexed
  documents that are no longer in it.
  - `content/upstream/`: snapshot of Hùng Hoàng's `pm-assistant-mcp` `src/pm_assistant/bundled_data/raw`.
    `content/UPSTREAM.json` records which upstream commit it is.
  - `content/standards/`: snapshots of the CPO's documents, copied from the plugin's `standards/`.
  - `content/astraler/`: Astraler's own documents, indexed under `Astraler/`. This grows as the company
    stops depending on upstream.
- `worker/`, `instances/`: the Worker behind `astraler-pm-kb`. This repo is only the company PM KB
  (philosophy, playbooks, CPO and Data documents). Project knowledge is not served from here and is
  never mixed into this KB.
- `sync/`, `images/`, `eval/`: see `README.md`.

## Updating content: `/knowledge-update`

Pull upstream → diff since the synced commit → copy into `content/upstream/` → dry run → **stop for
the admin's approval** → push → eval → commit. Never push to the Worker without that approval.

## Rules

- Never push to Hùng Hoàng's repos. The local clone `../pm-assistant-mcp` is read-only for us.
- Never print the API key (Keychain service `astraler-pm-kb-api-key`).
- Never write to Confluence space SPARK. Reading Confluence to import documents is fine.
- Deploying the Worker, migrations and real syncs change the live KB: ask first.
- Do not upload to `/ingest-doc` by hand; anything not in `content/` is deleted by the next sync.
- When an MCP tool is added or renamed in `worker/src/index.ts`, refresh the plugin repo's contract:
  `node scripts/export-tools.mjs > ../scripts/knowledge-tools.json`, then run the plugin's validator.

## Commands

```bash
node sync/sync.mjs --dry-run          # what would change on the Worker (reads the live index)
cd worker && npx vitest run && npx tsc
npx wrangler deploy --dry-run -c ../instances/pm.jsonc
```
