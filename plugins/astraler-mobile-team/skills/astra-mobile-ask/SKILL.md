---
name: astra-mobile-ask
description: Ask Astraler's mobile knowledge base a question about the app you are building (a rule, a price, a screen, a data field, a decision) or about the team's mobile playbooks. Answers come with where they came from and how settled they are (draft, in review, final). When the KB has no answer, drafts the question for the PM. Use when a developer, designer, backend engineer or QA needs a product fact and would otherwise ask the PM in Slack.
argument-hint: "<question>"
---

# Ask the KB

Answers product questions from the knowledge base, read-only. The KB has two tiers: the
**project KB** (this app's PRDs, decisions, open points, the PM's answers) and the **company KB**
(Astraler's mobile playbooks and standards). Project facts win over company guidance.

Reply in the asker's language. Keep the team's terms (retention, paywall, PRD, sprint) as they are.

## Workflow

1. **Search.** Call `search_knowledge` with the question. Read the top results with
   `get_section` when a snippet is cut off. Do not answer from memory or from general knowledge:
   if the KB does not say it, it is not a project fact.
2. **Label every fact** with three things:
   - **tier**: project KB or company KB;
   - **maturity**: final, in review, draft, superseded or unknown. Lead with final content. Draft
     and in-review content is shown with its label, never presented as settled;
   - **source**: document and section, plus the Jira ticket when the source names one.
   Use only what the result itself says. A result that states no maturity is labelled "not
   stated", never guessed. Until the project compartments ship, every result is company KB.
3. **Show conflicts.** Two sources that disagree, or a result flagged as an open issue: show both,
   say they disagree, and do not choose. An open point (`O-…`) is shown with who decides it.
4. **No answer.** Say plainly that the KB does not have it. Then draft a short message for the PM:
   the question, why it matters for the asker's work, and what was found nearby. Tell the asker to
   post it in the project's Slack channel. (A tool that queues it for the PM directly comes with the
   multi-project KB.)

## Rules

- Read only. Never try to add to or change the KB.
- Never turn a draft into a requirement. "The PRD draft says X" is not "X is required".
- A number marked provisional stays provisional in the answer.
