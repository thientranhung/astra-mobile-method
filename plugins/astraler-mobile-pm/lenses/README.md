# Review lenses

A **lens** is one role's way of questioning a document: the CEO asks whether it is the right
problem, the CPO whether it is done the right way, the data analyst whether it can be measured.
Each lens is a skill (`/astra-mobile-ceo`, `/astra-mobile-cpo`, `/astra-mobile-da`) that a PM can run
alone, and [registry.yaml](registry.yaml) lists them so `/astra-mobile-review-board` can run them
together, as a review or as a meeting (`party` mode).

## Rules every lens follows

1. **Named by role, never by person.** People change seats; the role's questions stay. Inside the
   skill, sources are cited by role and document title ("the CPO's PRD Quality Bar"), not by name.
2. **Only documented sources.** A lens asks what its sources ask: the role's own documents, the
   team's playbooks, and recorded review comments. It never invents what someone "would say".
   Anything beyond the sources is labelled **(toolkit)** in the skill.
3. **A rubric is reproduced, not merged into.** A lens that has an owner's rubric (the CPO's quality
   bars) runs it as written, through the skill that owns it.
4. **One table of checks.** Every lens skill has a `## Lens checks` section: numbered checks, each
   reported as Pass, Blocking or Advisory and citing the line it judged (see CHALLENGE.md). That
   section is what the review board runs.
5. **Lenses don't file anything.** Their output is for the PM.

## Adding a lens

Any role whose questions a PM keeps meeting in reviews can become a lens: an engineering lead
("can we build it in this scope?"), a design lead, marketing or UA, QA, finance.

1. Collect the role's sources: their documents, playbooks in the knowledge base, review comments
   they have given. No sources, no lens.
2. Write `skills/astra-mobile-<role>/SKILL.md`, using an existing lens as the pattern: a *Source*
   block, *When to Use*, the workflow for running it alone, `## Lens checks` with a prefix letter
   not yet taken (C, P, D are used), and *Output*.
3. Add an entry to [registry.yaml](registry.yaml): `role`, `skill`, `order` (where its question
   falls: problem, then approach, then evidence, then delivery), `asks`, `when`, `sources`.
4. Add it to the plugin README and run `python3 scripts/validate-skills.py`.
