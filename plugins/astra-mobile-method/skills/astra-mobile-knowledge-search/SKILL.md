---
name: astra-mobile-knowledge-search
description: Search the PM knowledge base (astra-mobile-knowledge) for how Astraler does product work, such as CPO standards, playbooks, frameworks and data methods. Use for how-to questions (how to write a bet, measure retention, run an experiment, what a stage needs). Not for facts about one app; those are in the project knowledge base (/astra-mobile-project-knowledge ask).
argument-hint: "<topic or question>"
---

# Knowledge Search

> Uses the `search_knowledge` tool of **The PM knowledge base**, `astra-mobile-knowledge` (a Cloudflare Worker).
>
> The PM knowledge base holds how Astraler works: playbooks, CPO standards, templates. For facts about this app (its
> PRDs, decisions, open points), use the project knowledge base: `/astra-mobile-project-knowledge ask`.

Search the team's indexed documents for relevant knowledge.

## Usage

```
/astra-mobile-knowledge-search $ARGUMENTS
```

## How It Works

The team's documents (Confluence pages and the upstream playbooks) are synced into the `astra-mobile-knowledge` Worker by a maintainer and indexed for hybrid semantic and keyword search. A search returns the most relevant sections with their source.

## Workflow

### 1. Search

Call `search_knowledge` with the user's query. The tool returns:
- Relevant text chunks from team documents
- Document name and section title for each result
- A relevance score

### 2. Synthesize

When using search results:
- **Always cite the source**: "According to [doc name]..."
- **Combine with general knowledge**: If the team docs cover a framework, explain it using both the team's version and general PM best practices
- **Acknowledge gaps**: If no relevant results found, say so and answer from general knowledge

### 3. Read deeper

The knowledge base is the `astra-mobile-knowledge` server (Cloudflare, hybrid semantic + keyword search, Vietnamese or English):
- `get_section <id>` — the whole section a result came from, with its provenance (Confluence page, author, date fetched). For an `[IMAGE]` result it also returns the image itself and a 1-hour link the PM can open.
- `get_document <file_path>` — a whole document.
- `list_documents` — what is indexed.

PMs don't add documents from a chat. The KB admin adds documents in the `knowledge/` folder of the astra-mobile-method repo (`/knowledge-update`); if the PM shares a document that should be in the KB, say so and name it.

If `astra-mobile-knowledge` is not connected (the plugin declares it; the PM signs in once through `/mcp` with the team key), say that once and answer from general knowledge, labelled as such.

## When to Use

- PM asks about frameworks or methodologies ("retention framework", "activation funnel")
- PM asks "according to the docs..." or "what does the team have on..."
- Any question about retention, activation, growth, feature strategy
- Before answering any product strategy question — check KB first


**When not to use:** to check whether a skill still matches the playbook it cites, use `/astra-mobile-audit-skills` — it compares, this one only retrieves. To find out which campaigns the playbook specifies and whether they run, use `/astra-mobile-campaign-audit`.

## Checking What's Indexed

Don't assume a fixed document list — the knowledge base changes as the team adds or removes docs. To see the current inventory, call `list_documents`, which returns each document with its source page, author and section count. The KB has typically covered **Product Retention**, **Product Activation**, **Feature Strategy**, and **Product Growth Strategy**, but treat that as a starting point, not an authoritative list.

## Tips

- Search with specific terms: "retention D7 benchmark" works better than "retention"
- The knowledge base grows as team adds more documents
- When a workshop or new framework produces a document, ask a maintainer to add it to the KB
- Combine KB search with BigQuery data for evidence-based answers
