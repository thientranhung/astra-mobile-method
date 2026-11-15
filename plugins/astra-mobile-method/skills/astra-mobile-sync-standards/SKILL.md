---
name: astra-mobile-sync-standards
description: Pull one team document from Confluence into the plugin's standards layer — template, rubric, filing folder — so every skill that drafts that document type follows it. Reads only the page URL given, shows the diff against the current snapshot, and writes only after the PM approves. Use when a team standard (PRD guideline, bets doc, experiment template, report template…) is published or revised, when adding a new document type, or to list which standards are synced, unverified or still empty.
argument-hint: "<type> <Confluence page URL>  |  list  |  check <type>"
disable-model-invocation: true
---

# Sync Standards

> Toolkit skill. It maintains [standards/](../../standards/README.md); it does not write documents.

Skills never carry a team template themselves. They read their entry in
[standards/registry.yaml](../../standards/registry.yaml) and the snapshot files it points to. This
skill is the one way those snapshots change.

## Usage

```
/astra-mobile-sync-standards list                          # every type, its status, source and sync date
/astra-mobile-sync-standards check prd                     # compare the snapshot with its source, change nothing
/astra-mobile-sync-standards prd <Confluence page URL>     # pull or re-pull one standard
/astra-mobile-sync-standards dev-spec <Confluence page URL> # a type not in the registry yet: create it
```

## Workflow

### 0. Find the repo to write to

The installed plugin is a copy that updates overwrite, so **never write the snapshot into the
installed plugin**. Write into the plugin's git checkout:

1. `$ASTRALER_PM_REPO` if set, else ask the PM for the path to their `astra-mobile-method` checkout.
2. Confirm `plugins/astra-mobile-method/standards/registry.yaml` exists there. If not, stop and say so.

`list` and `check` only read, so they can run against the installed copy
(`${CLAUDE_PLUGIN_ROOT}/standards/`).

### 1. Mode: list

**Trigger:** `list`

Print one row per type in `registry.yaml`: type, status, source page title (or "—"), synced_at,
destination path, used_by. End with the count of `empty` types — those are the documents the team
has not standardised yet.

### 2. Mode: check

**Trigger:** `check`

Read the source page of that type (Step 3), build the snapshot it would produce (Step 4), and show
the diff against the current files. Change nothing. If `source` is empty, say the type has no source
yet and stop.

### 3. Read exactly one page

Fetch the URL with the Atlassian connector (`getConfluenceContent`, `content_format: markdown`,
`detail: full`). If the page has child pages that are part of the standard (a rubric, a sample),
list them and ask which to include — do not include any on your own.

**Do not search for other pages, and do not read existing documents of this type.** PRDs, bets and
experiment pages already in Confluence were written to their authors' own taste before the
standards existed; they are what the standard replaces, not a second source. If the page only links
to a template elsewhere, ask the PM for that URL.

If the page cannot be read (no access, not found), report the exact error and the account in use
(`atlassianUserInfo`), and stop. Never fill a snapshot from memory or from a similar page.

### 4. Split the page into the snapshot

- `template.md` — the skeleton: section names in the document's order, the document's own prompts
  under each, its examples. Open with a two-line header: source title, URL, page version, sync date.
- `quality-bar.md` — only if the document carries a rubric or checklist. **Copy it verbatim.** Don't
  merge toolkit checks into it; if the toolkit has its own checks, they stay in a separate file with
  a label.
- Anything the page says about **where** the document lives (a folder, a parent page) updates
  `destination` — ask the PM to confirm.

Write nothing the page does not say. If a section is unclear, keep the page's wording and add the
question to the report in Step 6.

### 5. Show the diff, then write

Show the PM, per file: sections added, removed, renamed, and changed wording, plus any change to
`destination`. For a type new to the registry, also ask: which skills draft it (`used_by`), which
read it (`reads`), and which Spark folder it is filed in.

Only after the PM approves:

1. Write the snapshot files under `standards/<type>/`.
2. Update the registry entry: `status: synced`, `source: <URL>`, `synced_at: <today, YYYY-MM-DD>`,
   `snapshot`, and `destination` if it changed.
3. Append a line to `standards/<type>/REVISIONS.md`: date, page title and version, what changed.
4. Run `python3 scripts/validate-skills.py` in the checkout and report the result.

### 6. Hand off

Say what changed, which skills now follow it (`used_by`), and what the PM has to do for the change
to reach users: commit, push and release (root `README.md` § Releasing); PMs then run `/plugin marketplace update astraler-plugins`. List open questions
from Step 4.

If a skill's own text contradicts the new snapshot (a section it names that no longer exists, a
status it sets that the document renamed), list the lines — that skill needs editing, and this
skill does not edit skills.

## Tips

- One URL, one type, one run. Two documents for one type means two runs.
- A standard is a snapshot. When its owner revises the page, re-run this skill; don't edit the
  snapshot by hand.
