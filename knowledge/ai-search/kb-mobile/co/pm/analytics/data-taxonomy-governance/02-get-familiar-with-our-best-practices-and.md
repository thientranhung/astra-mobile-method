# Data Taxonomy & Data Governance Playbook — Get familiar with our best practices and templates

> **Playbook · Công ty · v1.0 · final · 2026-08-25 · phần 2/6**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

## Get familiar with our best practices and templates

Before you start working on the data taxonomy, ensure that you are aware of our **data
taxonomy template**, which describes the main events, event properties, and user properties
that we expect across our app portfolio. It is important that we use the same definitions
across our app portfolio so that 1) anyone can get familiar with data from any app as quickly
as possible, and 2) our reporting does not break. For example, we will use the same event
**Paywall Viewed** with event properties **paywall id**, **placement**, and **from
background** across all our apps since there is no reason to reinvent the wheel.

For app-specific functionality that we believe is important to track, we can create new
events that are not defined in our template. If it is an event that we believe we will need
also in many other apps, we can add it to the template. If not, we keep it only in the data
taxonomy for the specific app.

Every new event, event property, or user property **follows the same best practices** defined
in our data taxonomy template. As such, we

1. Aim to collect as little PII (personally identifiable information) about users as possible.
2. **Event names follow a Noun + Verb scheme.** Popular Verbs used are Completed, Failed,
   Tapped (not Clicked!), Viewed, Selected, Submitted, Performed, Skipped, or Closed.
   Examples are: "Video Watched" or "Product Viewed".
3. **We use Title Case for event names.**
4. **We use lower case for event properties and user properties.**
5. We do not want to track every functionality, but rather **focus on key functionality that
   has the potential to drive business objectives**. We define the questions we want to
   answer before we decide whether to track data.
6. Before creating a new event, think whether this could be covered through an event property
   or user property. For example, an event **Settings Paywall Viewed** should be covered by
   the event **Paywall Viewed** using an event property **placement = settings**.
