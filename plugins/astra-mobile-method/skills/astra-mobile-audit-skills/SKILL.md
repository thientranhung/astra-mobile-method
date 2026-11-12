---
name: astra-mobile-audit-skills
description: Check whether a skill still matches the playbook it cites — acronym expansions, formulas, thresholds, framework axes, and dropped steps — using the bundled knowledge base as the source of truth. Use after editing a skill, before a release, or on a schedule to catch semantic drift that the static validator cannot see.
argument-hint: "<skill name, or 'all'>"
---

# Audit Skills

> Uses `search_knowledge` against the bundled team knowledge base. Complements `scripts/validate-skills.py`, which checks wiring; this checks meaning.
>
> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](../../CONNECTORS.md).

Two kinds of rot affect a skill library. The static validator catches the first: a tool name no server exposes, a `/command` that doesn't exist, a manifest field that was renamed. It cannot catch the second — a skill that cites a playbook and then describes the framework wrong. Every line still parses; the advice is just no longer the team's.

That second kind is what this audits, and it is only possible because the playbooks ship with the plugin as a searchable knowledge base.

## Usage

```
/astra-mobile-audit-skills $ARGUMENTS
```

- `/astra-mobile-audit-skills feature-health-check` — one skill, cheap, use after editing
- `/astra-mobile-audit-skills all` — every skill that cites a playbook; slower, use before a release

## When to Use

- After editing any skill that carries a "Based on team playbook/knowledge" line
- Before a release, alongside `scripts/validate-skills.py`
- After the knowledge base changes — a new playbook version can silently orphan a skill
- Quarterly, as maintenance

**When not to use:** for tool names, `/slash` references, frontmatter, or manifest fields, run `python3 scripts/validate-skills.py` — it is instant and deterministic. This skill is for meaning, and it costs KB queries.

## Workflow

### Step 1: Establish scope and sources

For each skill in scope, read the **citation line in its header block** — the `> Based on team playbook…` line that sits directly under the `# Title`, before any workflow step — and pull out the cited source. It looks like:

`> Based on team playbook: Metric Investigation. Uses search_knowledge for team-specific context.`

**Match only that header line.** A naive text search for the phrase also hits examples quoted inside other skills — including inside this one — and produces a skill that appears to cite a playbook it never claimed. Anchor on position, not on the phrase.

Skills with no citation line are **out of scope** — they claim no source, so there is nothing to drift from. Note them in the output as unaudited rather than passing them silently.

If a skill cites a source that `search_knowledge` cannot find, that is finding class **E** below — the most serious kind, because the skill is claiming authority it doesn't have.

### Step 2: Extract the skill's checkable claims

Not everything in a skill is auditable. Pull only claims the KB can adjudicate:

| Claim type | Example |
|------------|---------|
| **Acronym expansion** | "TARS (Target, Adoption, Retention, Satisfaction)" |
| **Letter/variable assignment** | "X = Frequency, A = Core Action, Y = Who" |
| **Formula** | "S/T score = % satisfied / % target" |
| **Threshold or range** | "trial→paid healthy 40-60%, alert below 30%" |
| **Framework axes** | "horizontal = Strategic Importance, vertical = S/T" |
| **Named steps in order** | the 7 questions of Metric Investigation |
| **Quadrant/category definitions** | "Liability = high importance + low S/T" |

Prose, tone, and workflow scaffolding are **not** auditable — don't report them.

### Step 3: Query the source for each claim

For each extracted claim, run a targeted `search_knowledge` using the framework's own vocabulary, not the skill's paraphrase — searching the skill's wording will find the skill's assumptions reflected back.

Good: `search_knowledge("S/T score satisfaction target formula")`
Bad: `search_knowledge("how feature-health-check computes S/T")`

Read what comes back before comparing. If the KB is silent on a claim, that is finding class **D**, not a pass.

### Step 4: Classify each discrepancy

These classes are drawn from defects that actually occurred in this library, so look for these shapes specifically:

**A — Contradicts the source.** The skill states something the playbook states differently. Highest severity, because the skill reads as authoritative.
*Seen: TARS expanded as "Traffic, Action, Retention, Scale"; XAY with X and Y swapped; the Feature Matrix using Adoption as an axis where the deck uses Strategic Importance, which inverted three of four quadrant recommendations.*

**B — Formula or unit mismatch.** The arithmetic is stated in a way that cannot produce the source's result. Check units divide, check ranges are attainable.
*Seen: S/T as "Satisfaction(1-10) / Target(%)" with a ">1 exceeds expectations" branch that could never fire; ARPU chained from rates and then divided by user count again; LTV per all-users compared against CAC per paying-user.*

**C — Dropped or reordered steps.** The skill implements a subset of the playbook's sequence, or moves a step whose position carries meaning.
*Seen: Metric Investigation shipped 4 of the playbook's 7 questions, missing both early stop gates, and demoted seasonality from third to last — after the expensive segmentation work.*

**D — Unsourced specificity.** The skill states a number or rule the cited playbook does not contain. Not automatically wrong, but it should say where it came from.
*Seen: benchmark ranges presented as team standards with no playbook behind them.*

**E — Orphaned citation.** The cited playbook isn't in the KB, or no longer covers the framework. The skill claims authority it cannot back.

**G — Unauditable source.** The playbook is present but too damaged to check against — OCR that split words letter by letter, a scan with no extractable structure, a deck whose section headings did not survive. The skill may be perfectly faithful; you simply cannot tell.
*Seen: a Metric Investigation deck indexed as "Analys i s" and "th i s", leaving four extractable sections and no way to verify the skill's question sequence against it.*

Report class G separately from a passing audit. It is not a defect in the skill and no skill edit fixes it — the fix is re-indexing a clean source into the KB. What makes it worth reporting is that every future audit of that skill will silently return nothing, and a reader will read that as confirmation.

**F — Vague where the source is precise.** The playbook gives a number and the skill gives an adjective. This is how a stop gate becomes decorative.
*Seen: "is the sample size sufficient?" where the source specifies a confidence check.*

### Step 5: Cross-skill consistency

Drift also happens between skills, with no playbook involved. After the per-skill pass, check the shared contracts:

- **The same concept defined twice.** Does every skill that counts active users use the Key Event definition, or do some count app opens?
- **Producer/consumer agreement.** Where one skill writes a value another reads — manifest labels, event prefixes, category names — do the two ends still agree?
- **Boundary claims.** Where skills say "use X instead for Y", does X exist and actually do Y?
- **Duplicated frameworks.** The same framework rendered in two skills should render identically, or one should defer to the other.

*Seen: `/astra-mobile-project-init` wrote Figma labels `all-in-one|onboarding|paywall|feature` while `/astra-mobile-weekly-report` selected on a `production` label that was never written — the report's screen links silently produced nothing.*

### Step 6: Output

```markdown
# Skill Audit: [scope]

**Audited:** [N] skills citing [M] playbooks · **Unaudited:** [list, no citation]

## Findings
| Skill | Class | Claim | Source says | Severity |
|-------|-------|-------|-------------|----------|

## Cross-skill
[Contract mismatches, with both ends named]

## Verified unchanged
[Frameworks checked and matching — worth listing, so a later audit can see
what was already confirmed and when]
```

Order findings by class severity: A and B first — those make the skill actively wrong — then C, F, D, E.

### Step 7: Follow Up

- Fix class A and B before the next release; they produce confidently wrong advice
- Class C is a judgment call: a deliberate simplification is fine, but the skill must say what it did and why — see the divergence-note rule below
- Class E means either restoring the playbook to the KB (`astra-mobile-knowledge`; the KB admin adds it with `/knowledge-update` in the `knowledge/` folder of the astra-mobile-method repo) or dropping the citation
- Run `python3 scripts/validate-skills.py` alongside this — the two cover different failure modes and neither substitutes for the other

## Tips

- Audit against the source's vocabulary, never the skill's. Searching the skill's paraphrase returns the skill's assumptions wearing the KB's clothes.
- A skill matching its playbook exactly can still be wrong for the team — playbooks age too. When the skill is right and the source is stale, the fix belongs in the KB, not the skill.
- Deliberate divergence is legitimate; **undocumented** divergence is the defect. But a divergence note is a **claim about the source**, and it gets checked like every other claim — never accepted as an exemption. Two rules follow:
  - **Verify the note's premise against the whole document, not the section it names.** A note saying "§22 gives no threshold" can be true about §22 and false about the deck, which states one three steps later. Then the note is not documenting a divergence; it is protecting an error, and it will do so forever.
  - **A note must never instruct a future audit to skip.** Wording like "stated so a later audit doesn't re-flag it" is alarm suppression with no expiry and no verification — the one annotation that guarantees the thing it covers is never looked at again. Record what was searched, what was found, and the date. Let the next run re-check it and confirm quickly.
- This costs KB queries. Run it per-skill after edits and `all` only before a release.
- What this cannot catch: whether the skill actually works when executed. Neither this nor the static validator substitutes for running it against real data.
