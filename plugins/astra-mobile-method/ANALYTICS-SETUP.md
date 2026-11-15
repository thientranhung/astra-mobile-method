# When the manifest has no analytics section

Skills that query live data call `get_project_context` first. When it renders
`_(no analytics configured)_`, follow this file. Each skill names the ids it needs on the line that
links here.

**Before `launch`, this is expected.** If the session hook says the app is pre-launch (discovery,
strategy, definition, design, build), do not ask for an analytics id and do not call it a gap. Say in
one line that there is no live data yet, and work with what exists: the PRD's success metrics, the
taxonomy, research, benchmarks in Astraler knowledge.

**From `launch` on, or when no stage is set** (a live app), don't just ask and move on. Asking works
for this session and leaves the next one identical.

1. Ask for only the ids this skill needs, not the whole set.
2. Offer to persist them with `save_project_context`, so they are asked once, not every session.
3. If the PM declines or is unsure, proceed with the values they give for this run, and tell them
   `/astra-mobile-setup <slug> fill` fixes it permanently without re-running Figma discovery.

**Amplitude.** The team uses Amplitude. When its tools are missing, the PM adds it under
Settings → Connectors: `https://mcp.amplitude.com/mcp` (EU: `https://mcp.eu.amplitude.com/mcp`),
with OAuth login. It respects the PM's Amplitude permissions. Pull data directly rather than asking
for a paste or a JSON export.
