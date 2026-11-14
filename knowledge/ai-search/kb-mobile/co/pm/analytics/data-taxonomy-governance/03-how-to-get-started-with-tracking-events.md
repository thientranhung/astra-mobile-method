# Data Taxonomy & Data Governance Playbook — How to get started with tracking events for a new app?; Why do we not track every functionality?; What are key events?

> **Playbook · Công ty · v1.0 · final · 2026-08-25 · phần 3/6**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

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
