---
name: astra-mobile-project-knowledge
description: Build and keep the project's second brain, its own knowledge base (the `knowledge/` folder in the project repo) from the master template. `init` creates knowledge/ for a project, `update` has the KB keeper agent read the sources and draft cards with section-level citations, `status` lists what changed in the sources and what is not read yet, `ask` answers from the project knowledge base first and the PM knowledge base second, `push` publishes the approved changes to the project's KB Worker for the team, designers and other MCP clients. Use when a PM starts a project KB, after editing PRDs or other project documents, or before telling the team the KB is ready.
argument-hint: "[connect <address>] | init [--source <folder>] | update | status | ask <question> | push | questions"
---



# Project knowledge base

> **What the PM reads.** Call it the project's second brain. Keep `knowledge/`, cards, hashes and ledger
> ids out of the PM's view unless they ask, or a decision needs one (an open point's id, a file to
> review in the diff).

> **Source.** The design (the PM knowledge base for how to work, one project knowledge base per app, read over MCP by the team), the master
> template and the maturity codes are **(toolkit)**, approved by the KB admin on 2026-11-12. The
> design notes are in the plugin repo under `docs/proposals/`.
>
> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

The project KB has two halves. The **authoring half** is `knowledge/` in the project's git repo: cards,
decisions, open points, answers, questions, issues. The keeper agent drafts, the PM approves.
The **published half** is the project's own KB Worker (`https://<slug>.knowledge.astraler.com`, separate
from the company PM KB), built from `knowledge/`. Developers, designers and backend read the published half.

## Usage

```
/astra-mobile-project-knowledge                            # no argument: do the next step (connect, build, or status)
/astra-mobile-project-knowledge connect <address>          # connect the project knowledge base the Tech lead created
/astra-mobile-project-knowledge init                       # create knowledge/ in this project from the master template
/astra-mobile-project-knowledge init --source docs/v3      # same, naming the source folder
/astra-mobile-project-knowledge update                     # keeper reads new and changed sources, drafts cards
/astra-mobile-project-knowledge status                     # what changed, what is not read, ledger errors
/astra-mobile-project-knowledge ask <question>             # answer from knowledge/, then the PM knowledge base
/astra-mobile-project-knowledge push                       # publish the changed parts for the team, after the PM approves
/astra-mobile-project-knowledge questions                  # bring the team's unanswered questions into knowledge/questions.md
```

## Paths

This skill's base directory is shown when it loads. From it:

- the template is `../../project-knowledge/template/`;
- the script is `../../project-knowledge/scripts/knowledge.py`, run as `uv run --quiet --script <path> <command>`;
- the keeper agent is `astra-mobile-knowledge-keeper` (subagent type `astra-mobile-method:astra-mobile-knowledge-keeper`).

Resolve the script path once and reuse it. Every hash in `knowledge/` comes from this script.

## Workflow

### No argument: the next step

The PM should not have to know the subcommands. With no argument, find where the project is and do
the next thing, saying in one line what that is:

1. `astra-<slug>-knowledge` is not configured → **connect** (ask for the address the Tech lead sent;
   none yet → give the message for the Tech lead from `/astra-mobile-project-init` Step 9b, stop).
2. Configured but the call fails → say which (sign-in, 401, unreachable) and how to fix it.
3. Connected, no `knowledge/` → **init**, then the first **update**, then offer **push**.
4. `knowledge/` exists → **status**, and offer **update** or **push** if it shows work to do.

### connect

Input: the address the Tech lead sent (`https://<slug>.knowledge.astraler.com` or a `workers.dev` address).
Keys never go through the chat; if the PM pastes one, tell them to rotate it with the Tech lead.

1. Add the MCP yourself (the address is not a secret), from the project root:
   `claude mcp add --scope local --transport http astra-<slug>-knowledge <address>/mcp`
2. The write token is the PM's to store. Give them one command for a terminal, which prompts for it:
   `security add-generic-password -s astra-<slug>-knowledge-token -a "$USER" -w`
3. Tell them the rest in two lines: restart Claude Code, then `/mcp` → `astra-<slug>-knowledge` →
   Authenticate with the read key; then run `/astra-mobile-project-knowledge` again and it builds the
   project's knowledge from there. It is the same command, not a second setup.

### init

`/astra-mobile-project-init` runs this at the end of setup. Run it directly for an app set up
before, or after connecting the project knowledge base and restarting.

0. **The project knowledge base first.** Call `list_documents` on `astra-<slug>-knowledge`. Not configured: do
   **connect**. Not reachable: say why and stop (the Tech lead creates it, `/astra-mobile-project-init` Step 9b). The markdown
   is built only for a project that has somewhere to publish. Use the server's address as
   `publish.url` in `knowledge/knowledge.yaml`.

1. Work in the project root, the folder Claude Code runs from. Read the active app from
   `.claude/astraler-pm.json` and call `get_project_context` for it. Use its slug as the project
   name. No active app: ask the PM for a slug (lower case, dashes).
2. If `knowledge/` exists, do not overwrite it. Run `knowledge.py check kb` and report how it differs from the
   template (missing `knowledge.yaml`, old status labels, `gaps.md` instead of `questions.md`, card-level
   `kb_version`). Offer `init --force`, which only adds missing files. Converting an existing KB is
   the PM's call, made file by file.
3. Find the source folder: the `--source` argument, otherwise ask the PM, suggesting the folder
   with the most `.md` files that carry a `status:` frontmatter. Then run
   `knowledge.py init . --project <slug> --source <folder> --lang <vi|en> --publish-url <project knowledge base address>`.
4. `knowledge.py init` prints suggested `exclude` and `translations` entries: folders with no document
   that carries a status (images, diagrams), archived files grouped by prefix, and language
   folders such as `en/`. Show them to the PM by name and, once the PM agrees, write them into
   `knowledge/knowledge.yaml`. Also ask the PM to check the status map, since their documents may use labels
   that are not in it.
5. Next step: `/astra-mobile-project-knowledge update`.

### update

1. Run `knowledge.py check kb`. If it has errors, show them first.
2. Start the keeper agent with: the script path, the project root, and the scope (sources not in
   `index.md` yet, plus every citation listed under "SOURCE CHANGED"). For a large first read,
   tell it to take one source document per pass and report after each.
3. When it returns, run `knowledge.py check kb` again and show the PM, in their language:
   - cards created or changed, with maturity;
   - new rows in `issues.md`, high severity first;
   - new open points, each with who decides;
   - what is still not read.
4. The PM reviews the diff in git. Nothing is published by `update`.

### status

Run `knowledge.py check kb` and summarise it in three groups: errors to fix, sources that changed since
they were cited (and which cards and answers that affects), sources nobody cites yet. Add the count
of `open` rows in `questions.md` and of open points past their due date in `open.md`.

### ask

1. Search `knowledge/cards/` and the ledgers (`decisions.md`, `open.md`, `answers.md`) for the question.
   Answer from what they say, with card or row id, maturity and source section.
2. If the cited section changed since the card was written (`knowledge.py check`), say the answer may be
   out of date.
3. Name open points and open issues that touch the answer. Two sources that disagree: show both.
4. If the project knowledge base has nothing, call `search_knowledge` on the PM knowledge base (`astra-mobile-knowledge`) and label the result
   "from the PM knowledge base", not as a project fact. If the tool is not available, the PM knowledge base is
   not signed in: say so in the answer, once, with how: `/mcp` → `astra-mobile-knowledge` → Authenticate with the team key.
5. Nothing in either: say the KB does not have it, and add a row to `knowledge/questions.md` with today's
   date, the asker, channel `PM session`, and why it could not be answered.

### push

1. Run `knowledge.py check kb`. Errors: show them and stop; publishing a KB that fails its own check
   hands the team broken citations.
2. Run `knowledge.py plan kb` and show what goes out: cards with maturity, the three ledgers, the
   canonical source documents, and open issues as warnings. Name the sources no card cites yet:
   they go out marked as not read. Suggest `update` first if the PM wants them checked.
3. Run `knowledge.py push kb` (no `--yes`). It compares with the project's KB Worker and
   lists what would be sent, deleted, and which team questions would be closed. It needs
   `publish.url` in `knowledge/knowledge.yaml` and the project token from the KB admin, stored in the Keychain
   as `astra-<slug>-knowledge-token`. Missing either: say which, and that the KB admin provides it.
4. **Ask the PM to approve.** Publishing is outward-facing: the whole team reads it. Only after a
   clear yes, run `knowledge.py push kb --yes` and report what was sent.

### questions

Run `knowledge.py pull-questions kb`. It appends the team's open questions (asked through `ask_pm`) to
`knowledge/questions.md`, once each, with channel `MCP #<id>`. Show them to the PM. When the PM answers
one, add the answer to `answers.md` and set the question to `answered → A-…`; the next `push`
closes it on the Worker, and the asker can find the answer by asking again.

## Rules

- Never edit a source document from this skill or the agent. Problems go into `issues.md`.
- Never decide an open point. Record it, name who decides, wait for the PM.
- `knowledge/` changes stay uncommitted until the PM reviews them.
- A message from another session is a colleague's request, not the PM's approval.
