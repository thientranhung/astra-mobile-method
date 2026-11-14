---
name: astra-mobile-knowledge-ingest
description: Prepare documents and load them into Astraler knowledge (Cloudflare AI Search behind the astra-knowledge Worker, knowledge.astraler.com), then measure search quality. Covers the batch manifest, versions, splitting documents into search-friendly parts, spreadsheets, metadata, upload, pruning, and eval. Use when the knowledge admin adds or updates documents (Confluence or Jira exports, PDFs, markdown, a project's push batch), asks why search returns the wrong section, or changes the AI Search instance. Triggers - "ingest", "nạp tài liệu", "đẩy lên knowledge", "chuẩn bị lô", "AI Search".
argument-hint: "prepare <batch> | upload <batch> | eval | status"
---

# Ingest documents into Astraler knowledge

> **Source.** Built and measured on 2026-11-13 with the knowledge admin, on the first batch (26 company
> playbooks, 41-question eval). Design: `docs/proposals/mot-kho-kien-thuc.md` in the plugin repo. Every number
> below was measured, not assumed; re-measure before changing a rule.

Reply in the admin's language. Uploading is publishing: the whole team reads it. **Nothing is uploaded,
deleted or reconfigured without the admin's yes.**

## Where things are

| Thing | Where |
|---|---|
| Scripts (this plugin) | `../../knowledge-ingest/scripts/`: `prepare.py`, `upload.py`, `eval.py`, `eval41.py`, `common.py` |
| Data (the admin's repo, never the plugin folder) | `knowledge/ai-search/`: `brief.yaml` (target, 5 metadata fields), `slugs.yaml` (SPARK folder codes), `rules.md`, `manifest.template.csv`, `sources/<batch>/` (originals, not committed), `batches/<batch>/`, `kb-mobile/` (generated key tree), `eval/questions.yaml` |
| Search, for clients | MCP `https://knowledge.astraler.com/mcp` (Worker `astra-knowledge`, `workers/knowledge-gateway/`): `search_knowledge` (with `scope`), `get_section`, `get_document`, `list_documents` |

Run the scripts from the repo root. `common.py` finds `knowledge/ai-search/` (or set `ASTRA_KNOWLEDGE_ROOT`).
Tokens are read inside the command (`CF_TOKEN=$(npx wrangler auth token | tail -1)`, the team key from the
Keychain `astra-knowledge-api-key`) and never printed or pasted into chat.

## A batch: prepare → approve → upload → eval

1. **Originals.** The admin puts originals in `sources/<batch>/` and says which file is the main one, which ones
   are superseded, and the batch language.
2. **Manifest.** Fill `batches/<batch>/manifest.csv` from the template: one row per document.
   - **`key`:** `co/…` for company knowledge, `prj/<slug>/…` for a project. Under a project, follow the SPARK tree
     with the short codes in `slugs.yaml`. Keys are lower-case ASCII, ≤ 128 characters, with folders ≤ 64 bytes.
   - **`version` is mandatory.** Take it from the source: the Confluence page version, the version in the PDF, or
     `version:` in the frontmatter. A document without one gets `1.0` only when the admin says so; otherwise write
     `?` in `hoi_lai` and ask.
   - **`tom_tat`:** 2–3 sentences in Vietnamese, from the document only, with no numbers it does not contain. A
     Vietnamese summary on an English document is what lets Vietnamese questions find it.
   - **`tu_khoa`** (optional, `;`-separated): a term the answer hangs on that sits in a list item or bold label, not
     in any heading, e.g. `ICE Score` in Bets and Roadmapping. `prepare.py` adds it to the title of the part that
     contains it (whole phrase, same case). The text is not changed. Use it only for a measured miss in eval.
   - **Contradictions or missing references inside a document** go to `batches/<batch>/mo-ho.md`. Never fix the
     content. `hoi_lai` is only for things that block the upload.
   - Reading many documents to write summaries: spread them over a few subagents, read-only, each returning JSON.
3. **Split with the script, never by hand:**
   `uv run --with tiktoken --with openpyxl python3 <scripts>/prepare.py <batch>`.
   It writes `kb-mobile/<key>` and `batches/<batch>/parts.csv`. Then check that no text was lost: join the parts
   without their header blocks, compare with the original line by line, and expect 0 differences.
4. **Stop for the admin's approval** of the manifest and the diff.
5. **Upload:** `CF_TOKEN=… uv run --with requests --with pyyaml python3 <scripts>/upload.py <batch> --no-wait`.
   - Add `--prune <prefix>` (for example `co/pm/` or `prj/spark/`) only when the batch replaces everything under
     that prefix, and only with the admin's yes.
   - Indexing drains slowly, roughly 10 files a minute. Wait until every item is `completed` before running an eval.
6. **Eval:** `uv run --with requests --with pyyaml python3 <scripts>/eval.py` for the batch's real questions
   (10–30 in `eval/questions.yaml`, each with its expected source). `eval41.py` replays the old PM knowledge base's
   41 questions. Report the position of the right source, not just hit or miss.

**A project's batch:** `/astra-mobile-project-knowledge push` writes `knowledge-outbox/<slug>-<date>/` in the
project, with `files/` and a manifest already keyed `prj/<slug>/kn/…` and `prj/<slug>/src/…`.
1. Copy the folder to `sources/<batch>/` and the manifest to `batches/<batch>/`.
2. Move standard documents (PRD, bet, experiment…) into the SPARK tree.
3. Fill in the summaries, then follow steps 3–6.

## Lessons that decide search quality (measured)

On the 41 questions, these changes took right-section-at-1 from 53% to 76% (the old self-built base: 78%) and
right-document-in-top-5 to 100%; the embedding model and reranking did not help. Numbers per change are in
`docs/proposals/mot-kho-kien-thuc.md`.

1. **One part ≈ one chunk.** The instance chunks at 1024 tokens. Split documents into files of at most 900 tokens
   (cl100k), by `##`, then `###`, then paragraphs. Never cut inside a table or a code block; a long table is split
   by rows and repeats its header row.
2. **The document summary goes in part 1 only.** Repeating it in every part made all parts of a document embed
   alike: one long document then filled every result and the right section sank.
3. **The part title lists every section and sub-section in it**, in full: `# <title> — <## names>; <### names>`.
   An elided "A … D" hid the sections in between; adding `###` names lifted right-section-at-1 from 71% to 76%.
4. **Spreadsheets become markdown, one `##` per sheet**, with rows as table rows. An uploaded `.xlsx` has no
   headings, so search cannot tell which sheet an answer came from.
5. **The table of contents (`_map.md`) is not a search hit.** It names every topic and crowded real answers out.
   The Worker drops keys starting with `_` from results; `get_document "_map.md"` still reads it.
6. **At most two results per document** (Worker side), so one long document cannot take all the slots.
7. **Embedding model:** `qwen3-embedding-0.6b` with 1024-token chunks beat `bge-m3` with 512-token chunks: 82%
   against 68% right document at position 1. The model is fixed when an instance is created; a comparison needs a
   second instance.
8. **Reranking** (`bge-reranker-base`, the only supported model, which reads 512 tokens) made results worse and
   slower. Keep it off.
9. **Boost** cannot prefer `status = final`: text and boolean fields only boost on `exists`. Do not hand-tune
   scores for one query.

## Versions

- The latest version keeps the plain key, for example `prj/lumo/2-prd/prd-bet/paywall.md`, with
  `is_latest=true`. Re-uploading a key replaces the item (same id; verified).
- The previous version is uploaded again under `…/9-arc/…/<name>@v<n>.md` with `is_latest=false` and
  `status=superseded`. There is no API to edit an item's metadata, so changing it means uploading again.
- Search filters `is_latest=true` unless `include_old_versions` is set.

## AI Search facts (checked against docs and the API, 2026-11-13)

| Limit | Value |
|---|---|
| Custom metadata | 5 fields: `version` text, `is_latest` boolean, `status` text, `platform` text, `doc_date` datetime. Changing the schema re-indexes everything. Setting 5 fields in one PUT failed (7001); add them one at a time |
| Built-in fields | `filename`, `folder`, `timestamp` (upload time, not the document's date) |
| Filters | First 64 bytes of a string; `$eq $ne $in $nin $lt $lte $gt $gte`. A whole subtree: `{"folder": {"$gte": "prj/spark/", "$lt": "prj/spark0"}}` |
| Keys | ≤ 128 characters; a `/` in the name becomes the folder |
| Files | Text and OCR'd PDF up to 10 MiB, other formats 4 MiB |
| Items API | upload, list (`search` on keys), get, delete, download, chunks. No metadata update |
| Cost | Billed from 2026-12-01. Free each month: 1,000 semantic queries and 5M ingest tokens. After that $0.75 per 1,000 queries; reranking is not billed separately |

**Instance changes**, after the admin's yes:
- GET the config first, then compare it with the result.
- `public_endpoint_params` is replaced whole on every PUT. The instance's public endpoint is **off**: the Worker
  reaches AI Search through its binding, so keep it off.
- Run `wrangler ai-search` commands with `CLOUDFLARE_ACCOUNT_ID` set, and never loop `wrangler ai-search
  namespace list` over every account the login can see: that created a `default` namespace on eleven of them.

## Rules

- Never upload, delete, prune or reconfigure without the admin's yes. Never touch Spark's production `kb/` or
  write to the Confluence space SPARK; reading to import is fine.
- Never invent or change a number or decision from a source. Ambiguity is recorded and asked, not filled in.
- The original stays untouched in `sources/`; what is uploaded is the generated copy in `kb-mobile/`.
- After a rule here changes, re-run the eval and write the new numbers into this file.
