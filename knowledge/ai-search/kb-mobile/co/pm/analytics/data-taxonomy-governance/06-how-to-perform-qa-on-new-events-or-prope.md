# Data Taxonomy & Data Governance Playbook — How to perform QA on new events or properties in Amplitude?

> **Playbook · Công ty · v1.0 · final · 2026-08-25 · phần 6/6**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

## How to perform QA on new events or properties in Amplitude?

1. Within the mobile app, perform the newly tracked event.
2. Within Amplitude, make sure that you are in the right environment (e.g. development/staging
   vs. production).
3. Look for new event data, e.g. by using the user lookup functionality to see events
   triggered by yourself or your colleagues.
4. Perform the following checks on the events and properties:
   a. Is the event triggered as intended?
   b. Does the event follow the data governance rules (e.g. Title Case, Noun + Verb format,
      description available)?
   c. Does the property follow the data governance rules (e.g. lower case, description
      available)?
