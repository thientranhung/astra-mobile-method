---
name: astra-mobile-knowledge-search
description: Ask the two knowledge bases in one go. Facts about this app (what was decided, trial length, event names, what is still open) come from the project knowledge base; how Astraler works (CPO standards, playbooks, frameworks, data methods) comes from the PM knowledge base. The answer keeps the two apart and cites both. Use when the PM asks a question rather than asking for a document, "theo playbook thì…", "đội mình làm X thế nào", "app này đã chốt gì về…", "what does the team have on…".
argument-hint: "<question>"
---

# Ask the knowledge bases

> Two knowledge bases, read over MCP. **The PM knowledge base** (`astra-mobile-knowledge`): how
> Astraler does product work. **The project knowledge base** (the
> project's own `knowledge/` folder, or `kb/` in an older project; published as `prj/<slug>/` in Astraler
> knowledge, `knowledge.astraler.com`): what is true about this app. Name
> them in full in the answer, in the PM's language ("kho kiến thức PM", "kho kiến thức của dự án <app>").

## Usage

```
/astra-mobile-knowledge-search $ARGUMENTS
```

## 1. Which base answers

- **About this app** (a decision, a number, an event, a screen, what is open): the project knowledge base.
- **About how to work** (how to write, measure, decide, what a stage needs): the PM knowledge base.
- **Both, or unclear** ("how should we measure Lumo's trial?"): ask both. Method from the PM base,
  facts from the project base.

Never answer a fact about the app from the PM knowledge base, and never present the app's own
documents as the team's standard.

## 2. Search

Everything in both bases is English. Translate the question to English first (keep product names,
event names and ids as they are), then:

- **Project knowledge base.** In the PM's folder, read `knowledge/` first: cards, `decisions.md`,
  `open.md`, `answers.md`, `issues.md`. It is the freshest copy, drafts included; follow
  `/astra-mobile-project-knowledge` § ask for citing, maturity and stale sections. No folder: the
  published copy is `prj/<slug>/` in Astraler knowledge, which the plugin connects at the cut-over
  (`docs/proposals/mot-kho-kien-thuc.md` in the plugin repo); until then, say in one line that this
  folder has no project knowledge.
- **PM knowledge base.** `search_knowledge` on `astra-mobile-knowledge`. Its tools may be named
  `mcp__plugin_astra-mobile-method_astra-mobile-knowledge__…` and may be deferred; look them up before
  deciding it is missing. Read deeper with `get_section <id>` (an `[IMAGE]` result also returns the
  image and a 1-hour link) or `get_document <file_path>`. `list_documents` shows what is indexed; do
  not assume a fixed list.

## 3. Answer

In the PM's language, in two labelled parts, each line with its source:

```
Về app <name> (kho kiến thức của dự án):
- <fact> — <card or row id, maturity, source section>. <open point or issue that touches it>

Theo cách làm của Astraler (kho kiến thức PM):
- <method> — <document › section>
```

Leave out a part that has nothing. Two sources that disagree: show both, do not pick. An open point:
name who decides.

## 4. Nothing found

- **Project question, nothing in the project base:** say so, and add a row to `knowledge/questions.md`
  (date, asker, channel `PM session`, why it could not be answered), as `/astra-mobile-project-knowledge`
  § ask step 5 does.
- **How-to, nothing in the PM base:** say the team has no playbook for it, then answer from general
  practice, labelled as such. The PM knowledge base admin adds documents in the `knowledge/` folder
  of the astra-mobile-method repo (`/knowledge-update`); if the PM has a document that belongs
  there, name it.
- **PM knowledge base not signed in:** say it once, with how: `/mcp` → `astra-mobile-knowledge` →
  Authenticate, with the team key.

**When not to use:** to check whether a skill still matches its playbook, `/astra-mobile-audit-skills`.
To find out which campaigns the playbook asks for and whether they run, `/astra-mobile-campaign-audit`.
For what to do next, `/astra-mobile-help`.
