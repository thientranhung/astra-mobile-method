# Standards: how skills follow the team's documents

Templates and rubrics live here, not inside the skills, so a team document can be published, revised
or added without editing any skill.

- [registry.yaml](registry.yaml) lists each document type: its status, its Confluence source, the
  local snapshot, and the Confluence folder documents of that type are filed in.
- `<type>/template.md` is the skeleton a skill drafts against. `<type>/quality-bar.md`, when present,
  is the rubric its review pass checks against.
- `<type>/REVISIONS.md` records every sync: date, source page and version, what changed.

## Rules every skill follows

1. **Read the registry entry before drafting.** `synced`: cite the source by name and sync date.
   `unverified`: use the snapshot and say once that it has not been checked against the source.
   `empty`: use the toolkit's default structure and put this line at the top of the document:
   *"Chưa có chuẩn team cho loại tài liệu này — khung mặc định của toolkit."*
2. **The snapshot is the only source of structure.** Documents already in Confluence were written to
   their authors' own taste; never copy their structure, phrasing or scales.
3. **Anything beyond the snapshot is labelled** as the toolkit's, below a separator.
4. **A rubric is reproduced, not merged into.** When its owner revises it, re-sync; don't edit in place.
5. **Ask before writing to Confluence.** Resolve the folder from `destination`, confirm it with the PM,
   then create the page. With nothing connected, save under `pm-docs/<type>/` and say where.

## Filing a document

Every skill that files a document follows these steps. The skill supplies its `<type>` and, where the
entry has `subfolders`, which key applies.

1. **Space.** `team.confluence_space` from the manifest; if empty, `defaults.space_key` (SPARK).
2. **Folder.** Take the last segment of `destination`, or the chosen `subfolders` value under it,
   or, where the entry has `areas`, the area folder under that (`area_title` filled in, e.g.
   `[Android] Paywall`), and resolve it with `searchConfluence` using CQL
   `space = "<key>" AND type = folder AND title = "<segment>"`. Exactly one hit: use its ID. Several
   hits: keep the one whose ancestors match the earlier `destination` segments. No hit: say which
   folder is missing, and offer the nearest parent that exists. Never create a folder.
3. **Confirm.** Show the PM the space, folder path and page title, and write only after they
   approve. Use the PM's choice if they point elsewhere.
4. **Write.** Before writing, call `getConfluenceSpace` once for the space's authoring
   instructions, and `getContentFormatGuide` (toolName `createConfluencePage`) once for the body
   markup. Both go through `executeRead`. Then call `createConfluenceContent` with
   `contentType: page`, `parent: { parentContentId: "<folder ID>" }`, and the body in HTML. Reply
   with the page link.
5. **Nothing connected, or the PM declines.** Save `./pm-docs/<type>/<YYYY-MM-DD>-<slug>.md` in the
   working directory, with the frontmatter from § Saving a stage document, and give the path.
6. **Into the project knowledge base.** If the working folder has `knowledge/knowledge.yaml` (or `kb/kb.yaml` in an older project), also save an **English** markdown version (everything pushed to the KB is English;
   the Confluence page can stay in the language the PM chose), with a `status:`
   frontmatter (`draft`, `review` or `final`, as the PM says), under the first folder in its
   `sources` (`<source>/<type>/<slug>.md`), and offer `/astra-mobile-project-knowledge update`. That is how
   the team, designers and other tools reading the project's MCP get the same document. Publishing
   (`push`) still waits for the PM's approval.

## Saving a stage document

Every document a stage leaves behind (the `documents` of each stage in `../setup/stages.json`) is
saved as markdown, even when it also goes to Confluence or stays short, so `/astra-mobile-help` can
read where the app is. Frontmatter:

```yaml
---
type: <the skill's document type, e.g. triage-brief>
status: draft          # draft | review | final; only the PM moves it to final
updated: <YYYY-MM-DD>
---
```

Where: the first `sources` folder in `knowledge/knowledge.yaml` (or `kb/kb.yaml`), as
`<source>/<type>/<slug>.md`, in English (step 6 above); with no project knowledge folder,
`./pm-docs/<type>/<YYYY-MM-DD>-<slug>.md`. A type with a registry entry is also filed to Confluence by
the steps above, after the PM agrees.

## Adding or updating a standard

Run `/astra-mobile-method:astra-mobile-sync-standards <type> <Confluence page URL>`. It reads that one page, shows
the diff against the current snapshot, and writes only after the PM approves.
