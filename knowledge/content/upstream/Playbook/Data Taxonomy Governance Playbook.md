# [Playbook] Data taxonomy & data governance playbook

> **Transcribed from `Data Taxonomy Governance Playbook.pdf` on 2026-08-25.** The original is
> kept alongside as `.pdf.original`. Two diagrams were images; both are described where they
> appeared rather than reproduced, since neither carries information the text does not.

The intent of this playbook is to provide assistance to product managers when defining new
events, event properties, and user properties for a new app or new functionality. We have
split this playbook into two parts:

1. Introduction to data taxonomy and our best practices that are mandatory to follow across
   our full app portfolio
2. Definition of our data governance process for adding/editing events or properties

## Introduction to data taxonomy and best practices

Within this chapter, we provide some background data taxonomy principles.

## What are events and event/user properties?

Events and properties are the foundation for product analytics. They help us understand
what's going on in our apps. It is critical to understand the difference of events, event
properties, and user properties:

- **Events are actions a user takes in the product.** This could be anything from pushing a
  button, completing a lesson, or making a payment. Events help us understand how users are
  engaging with the app. Events can be triggered by the front end (mobile app, website) or
  back end (our own back end or 3rd party tools).
- **Event properties are attributes of a particular event.** The values they contain are
  current for the moment at which the event occurred. For example, the event Song Played
  could have an event property called "genre" (folk, rock, metal…), which denotes the genre
  of this particular Song Played event.
- **User properties are the attributes of individual users.** Common user properties include
  platform (iOS, Android), subscription status (active, cancelled…), country (US, CA, VN…),
  User ID, push permission (true, false) and so on. An attribute can reflect either current
  or previous values, depending on its nature and how often it updates.

*(A diagram here illustrates this with a music-streaming example: a user "Fan" produces
several `Song played` events across Monday–Wednesday, each carrying event properties such as
Genre: Folk/Rock/Metal, while user properties such as Plan: Free → Paid and Browser:
Chrome/Safari sit on the user's timeline and change over time.)*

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

## How to get started with tracking events for a new app?

There are two processes on getting started with tracking events for a new app:

1. Take a look at the **data taxonomy template** and ensure that you are tracking the must
   have events and properties according to the same nomenclature as defined in the template.
2. Review the most important use cases and user journeys of the app. Make sure that you
   understand the Key Events of the app, the Setup moment, Aha moment, and Habit moment, and
   that you have defined the required events and properties to capture these.
3. Review whether there are any other business objectives that you need to understand via
   dedicated events and properties.
4. By going through steps 1–3, the core events should already be defined. You can review once
   more and move to a lower abstraction level to see if there is any additional detail or
   nuance needed.

## Why do we not track every functionality?

Adding events adds cost, so we need to be clever around what we want to track and what not.
The core functionality that we want to track enables us to **measure the success around the
defined key metrics** (see data taxonomy template) across all our apps.

In addition, we may decide to track other events to understand their impact on improving key
metrics. For example, a new functionality may help increase the install-to-Aha moment
conversion rate. To understand this new functionality's impact we need to track it.

## What are key events?

We define different **Key Events** across our apps depending on the app's purpose. The key
event could be, for example, a "Lesson Completed" in case of myDMV or a "Kegel Exercise
Performed" in case of the Kegel app. **The Key Event can also be a combination of multiple
events.** For example, in case of myDMV the key event might be "Lesson Completed" OR "Test
Completed".

We need to define Key Events for each app so that we can calculate key metrics such as the
install-to-Aha moment conversion rate. While the Aha moment will be defined differently
across our apps, we will refer to the event(s) that make up the Aha moment as **Key
Event(s)**. For example, the Aha moment could be when the user has performed the Key Event
for the first time.

## How we define active users (DAU / WAU / MAU) and retention

*(This heading is added by the transcription. The paragraph below is the source's, verbatim,
and sits inside "What are key events?" in the original — where a search for "how do we measure
active users" does not find it. Chunks split on headings, so the definition needs its own.)*

We also **use Key Events as the basis to measure user retention or daily/weekly/monthly
active users**. For example, only users who have performed the Key Event in a week are
considered as weekly active user and we only care about retention of performing the Key
Events. **We do not calculate active users or retention purely based on opening the app.**

## Data governance process

This chapter describes our data governance process for adding/editing events or properties.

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
