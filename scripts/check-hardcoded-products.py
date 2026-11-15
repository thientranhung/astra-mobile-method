#!/usr/bin/env python3
"""Flag skills that tell the reader to CREATE or FILE work in a named product.

Narrowed deliberately to that case. Descriptive prose — "the Amplitude SDK sets
event_type", "discovered from this one Figma file" — is schema-bound and correct;
trying to police it produced 32 findings of which most were legitimate, and a
validator that cries wolf gets switched off.

CLAUDE.md: skills reference `~~category` placeholders, never products. The exceptions
are real and this script encodes them, because the rule is only enforceable if the
legitimate cases are enumerated rather than left to judgement each time:

  - naming a product as an EXAMPLE beside its placeholder — the documented pattern
  - naming a product to say what it does NOT hold ("cost data is not in Amplitude")
  - schema-bound names: `analytics.amplitude.*`, `figma:`, `team.jira_project`
  - the bundled doc MCPs `apple-docs` / `android-docs`
  - event names the project actually fires, e.g. `[AppsFlyer] Install`
"""
import re
import sys
from pathlib import Path

PRODUCTS = ["Jira", "Linear", "Confluence", "Notion", "Asana", "Mixpanel",
            "Amplitude", "AppsFlyer", "Adjust", "Figma", "Miro", "Slack"]
PLACEHOLDER = re.compile(r"~~[a-z]")
NEGATED = re.compile(r"\bnot in\b|\bdoes not\b|\bisn't in\b|\bno longer\b", re.I)
SCHEMA = re.compile(r"analytics\.\w+|team\.\w+|`\[(?:Amplitude|AppsFlyer)\]|apple-docs|"
                    r"android-docs|figma[:_.]|_amplitude|amp_|amplitude\.com|monetization\.\w+",
                    re.I)
CREATE_OR_FILE = re.compile(
    r"\b(creat\w*|file|document|log|raise|open)\b[^.]{0,40}?"
    r"\b(tickets?|issues?|epics?|tasks?|pages?|docs?|specs?|cards?)\b", re.I)

root = Path(__file__).resolve().parent.parent / "plugins/astra-mobile-method/skills"
findings = []
# astra-mobile-setup owns the manifest's figma:/analytics: blocks; its prose names those
# products because the schema does. Nothing else gets this exemption.
for f in sorted(root.glob("*/SKILL.md")):
    if f.parent.name == "astra-mobile-setup":
        continue
    for i, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
        if PLACEHOLDER.search(line) or NEGATED.search(line) or SCHEMA.search(line):
            continue
        if not CREATE_OR_FILE.search(line):
            continue
        for p in PRODUCTS:
            if re.search(rf"\b{p}\b", line):
                findings.append((f.parent.name, p, i, line.strip()[:90]))

for name, prod, i, ctx in findings:
    print(f"ERROR  {name}/SKILL.md:{i}: instructs use of `{prod}` with no ~~category — {ctx}")
print(f"\n{len(findings)} hardcoded product reference(s)")
sys.exit(1 if findings else 0)
