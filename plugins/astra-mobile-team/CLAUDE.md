# CLAUDE.md

This repo is the **astraler-mobile-team** Claude Code plugin: read-only access to Astraler's mobile
knowledge bases for developers, designers, backend and QA. The repo root is the plugin
(`.claude-plugin/plugin.json`) and its own marketplace (`.claude-plugin/marketplace.json`).

- `.mcp.json` declares the KB's remote MCP (`https://pm.kb.astraler.com/mcp`). The Worker and its
  tools live in `../astraler-pm-knowledge-base`; check tool names against its
  `worker/src/index.ts` (`search_knowledge`, `get_section`, `get_document`, `list_documents`).
- Skills are named `astra-mobile-<name>`, like the PM plugin's, so they never collide with other plugins.
- Not for rollout until the KB has project compartments and Google sign-in (see README).
- A release bumps `version` in both `plugin.json` and `marketplace.json`.
- Validate: `claude plugin validate .`
