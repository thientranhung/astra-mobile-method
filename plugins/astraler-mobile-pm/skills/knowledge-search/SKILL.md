---
name: knowledge-search
description: Search the team's internal knowledge base for frameworks, methodologies, and best practices from indexed documents (PDF, PPTX, DOCX). Use when answering questions about retention, activation, growth, feature strategy, or any topic covered in the team's documentation.
argument-hint: "<topic or question>"
---

# Knowledge Search

> Uses the `search_knowledge` MCP tool from PM Assistant (Docling + ChromaDB).

Search the team's indexed documents for relevant knowledge.

## Usage

```
/knowledge-search $ARGUMENTS
```

## How It Works

The team's internal documents (PDFs, slides, docs) have been processed by Docling and indexed in ChromaDB. When you search, the system finds the most relevant chunks and returns them with source attribution.

## Workflow

### 1. Search

Call `search_knowledge` with the user's query. The tool returns:
- Relevant text chunks from team documents
- Document name and section title for each result
- Relevance score (only results above 40% relevance are returned)

### 2. Synthesize

When using search results:
- **Always cite the source**: "According to [doc name]..."
- **Combine with general knowledge**: If the team docs cover a framework, explain it using both the team's version and general PM best practices
- **Acknowledge gaps**: If no relevant results found, say so and answer from general knowledge

### 3. Document Management

Other knowledge tools available:
- `index_documents` — Add new PDFs/PPTX/DOCX to the knowledge base
- `list_knowledge_documents` — See what's indexed
- `remove_knowledge_document` — Remove outdated documents

## When to Use

- PM asks about frameworks or methodologies ("retention framework", "activation funnel")
- PM asks "according to the docs..." or "what does the team have on..."
- Any question about retention, activation, growth, feature strategy
- Before answering any product strategy question — check KB first


**When not to use:** to check whether a skill still matches the playbook it cites, use `/audit-skills` — it compares, this one only retrieves. To find out which campaigns the playbook specifies and whether they run, use `/campaign-audit`.

## Checking What's Indexed

Don't assume a fixed document list — the knowledge base changes as the team adds or removes docs. To see the current inventory, call `list_knowledge_documents`, which returns each indexed document with its chunk count. The bundled starter KB typically covers **Product Retention**, **Product Activation**, **Feature Strategy**, and **Product Growth Strategy**, but treat that as a starting point, not an authoritative list.

## Tips

- Search with specific terms: "retention D7 benchmark" works better than "retention"
- The knowledge base grows as team adds more documents
- Index new documents after training sessions, workshops, or when adopting new frameworks
- Combine KB search with BigQuery data for evidence-based answers
