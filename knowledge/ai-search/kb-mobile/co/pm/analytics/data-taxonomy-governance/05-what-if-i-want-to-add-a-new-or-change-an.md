# Data Taxonomy & Data Governance Playbook — What if I want to add a new or change an existing event or property?

> **Playbook · Công ty · v1.0 · final · 2026-08-25 · phần 5/6**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

## What if I want to add a new or change an existing event or property?

> *Marked TBD in the source: "TBD if we use Amplitude data (see process below) or spreadsheets
> to document the data taxonomy of our apps."*

Maintaining events has to be embedded into the development process.

In Amplitude, we use the following methodology to add/change new/existing events and
properties.

*(A diagram here shows the branch workflow: Create a new branch → Define new events &
properties → Publish changes to your branch → Request feedback → Instrument → Send a merge
request → Merge into the main branch, with "Set rules for events and properties" and
"Configure merge requests" as supporting settings.)*

1. First of all, the product manager looks up our **data taxonomy template** to see if the
   events or properties to be added are not already defined in the template (to avoid that we
   create different names for the same events). If they are not defined in the template yet,
   the product manager ensures to follow the best practices outlined in the template.
2. Product manager creates a **new branch**. This can be performed in the **Data** tab.
3. Product manager adds fully documented events (including descriptions, event properties,
   event property descriptions, sample values, data sources, etc.) and publishes these
   changes on the new branch. When publishing, always document the changes you made.
4. A fellow product manager or data analyst has to review the new events and properties in
   the branch and approve them. **Once the changes are approved by the creator and one
   reviewer, the branch can be merged to the main branch.** These actions of approving and
   merging can be found in the Activity tab of the branch. In addition, it is recommended
   that the team is informed in the Slack Analytics channel about the changes.
5. Developers implement the events accordingly and can immediately see if there are any
   deviations. These changes are only published to the **development/staging environment**
   first.
6. Product manager and/or QA tester performs QA on the events implemented by the developers
   on the development environment, and if everything looks good gives a green light to the
   developers to publish to the production environment.
7. Developer publishes to production environment.
