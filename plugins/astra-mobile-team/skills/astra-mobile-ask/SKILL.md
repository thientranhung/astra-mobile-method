---
name: astra-mobile-ask
description: Ask Astraler's mobile knowledge bases a question about the app you are building (a rule, a price, a screen, a data field, a decision, what changed recently) or about how the team works (playbooks, standards, how to read a metric). Answers say which KB they came from, where, and how settled they are (draft, in review, final). When the project knowledge base has no answer, queues the question for the PM. Use when a developer, designer, backend engineer or QA needs a product fact and would otherwise ask the PM in Slack.
argument-hint: "<question>"
---

# Ask the KB

Answers questions from knowledge bases, read-only. There are two kinds, each its own MCP server:

- **The PM knowledge base** (`astra-mobile-knowledge`): how Astraler works. Philosophy, playbooks, CPO guidance, how to
  read data. Everyone loads it.
- **The project knowledge base** (`astra-<slug>-knowledge`, one per app): what is true for one app. PRDs, decisions,
  open points, taxonomy, the PM's answers. Only people on that project load it.

Both have `search_knowledge`, `get_section`, `get_document` and `list_documents`. Only the project
KB also has `ask_pm` and `recent_changes`. Project facts win over the PM knowledge base's guidance.

Reply in the asker's language. Name the two knowledge bases in full: "kho kiến thức PM" and "kho kiến thức của dự án <tên app>" (English: "the PM knowledge base", "the <app> project knowledge base"). Never shorten them to "KB PM" or "KB Prj". Keep the team's terms (retention, paywall, PRD, sprint) as they are.

## Workflow

1. **Choose the KB.**
   - About the app (a rule, a price, a screen, a field, a decision, an open point): the project knowledge base.
   - About how to work (a playbook, a standard, how to read a metric): the PM knowledge base.
   - Unclear, or the app question needs a method too: ask the project knowledge base first, then the PM knowledge base.
   - **The project knowledge base is not loaded.** If the question is about the app and no `astraler-*-kb` server
     other than `astra-mobile-knowledge` is available, say so, answer nothing from memory, and tell the
     asker how to add it (the KB admin gives the slug):
     `claude mcp add --transport http astra-<slug>-knowledge https://<slug>.knowledge.astraler.com/mcp`
     then sign in through `/mcp` with the read key from the KB admin (or pass it as an
     `Authorization: Bearer` header; never ask the asker to paste the key into the chat). If more than one project knowledge base is
     loaded and the asker did not say which app, ask which one. Never pick for them.
2. **Search.** Call `search_knowledge` with the question as `q` on the chosen KB. Read the top results with `get_section`
   on the same KB when a snippet is cut off. The two KBs return different shapes: the project knowledge base
   returns JSON (`results` with `kind`, `maturity`, `read`, `source`, `snippet`, plus `warnings`),
   and `get_section` takes that result's `source.section_id`; the PM knowledge base returns text lines, each
   with an id, a file path, a score and a snippet, and has no maturity, kind or warnings. For "what changed lately" questions (an upgrade, a
   revision, what is new) call the project knowledge base's `recent_changes` (`since` as an ISO date, `limit`
   if the list is long) and read both parts: the `changelog` entries (`version`, `date`, `body`) are the PM's own
   explanation, so lead with them; then list the `changes` (`at`, `path`, `heading_path`, `change`
   = added, changed or removed) the changelog does not cover. Times are UTC: say so.
   Do not answer from memory or from general knowledge: if the KB does not say it, it is not a
   fact.
3. **Say which KB each fact came from**, plus what the result itself carries, never a guess:
   - **KB**: the PM knowledge base or the project knowledge base (name the project);
   - **maturity**: final, review, draft, superseded or unknown. Lead with final content. Draft
     and review content is shown with its label, never presented as settled. Superseded content
     is named as superseded and not used as the answer. The PM knowledge base states no maturity: say "not
     stated", not "unknown";
   - **kind** (the project knowledge base): card, ledger, source, warning or changelog, when it helps the reader
     weigh the item;
   - **source**: the document and heading path, plus the Jira ticket when the text names one.
4. **Unchecked sources.** A project result with `kind: source` and `read: false` is a document
   nobody has checked for contradictions yet. Use it if nothing better exists, and say it has not
   been checked against the rest of the KB.
5. **Warnings and conflicts.** Read the response-level `warnings` array (not the individual
   results): each entry is an open issue that matches the question. State the relevant ones next
   to the answer. Two sources that disagree: show both, say they disagree, and do not choose. An
   open point (`O-…`) is shown with who decides it.
6. **No answer.** Say plainly that the KB does not have it. For an app question, call `ask_pm` on
   the project knowledge base with `question` and a short `context`: why it matters for the asker's work and
   what was found nearby. Tell the asker the question went to the PM, and give the `id` it returned (its `status` is `open`).
   Do not promise an answer time. If `ask_pm` fails, say why, and fall back to a short draft the
   asker can post in the project's Slack channel. The PM knowledge base has no `ask_pm`: for a how-to question
   it cannot answer, say so and point the asker to the PM.

## Errors

Say what the KB said and never present an error as "no results". A sign-in or access error means
the asker should sign in through `/mcp` with the read key the KB admin issued, or ask the KB admin for
access to that KB. Do not try another KB to get around it.

## Rules

- Read only. Never try to add to or change a KB. `ask_pm` queues a question; it changes no
  document.
- Never turn a draft into a requirement. "The PRD draft says X" is not "X is required".
- A number marked provisional stays provisional in the answer.
- Call `ask_pm` only after a real search came back without an answer, not for every question.
