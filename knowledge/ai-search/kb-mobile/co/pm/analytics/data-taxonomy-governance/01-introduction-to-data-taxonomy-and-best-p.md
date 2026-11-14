# Data Taxonomy & Data Governance Playbook — Introduction to data taxonomy and best practices; What are events and event/user properties?

> **Playbook · Công ty · v1.0 · final · 2026-08-25 · phần 1/6**
> Tóm tắt: Hướng dẫn PM định nghĩa event, event property và user property cho app hoặc tính năng mới, kèm quy trình governance trong Amplitude. Quy tắc bắt buộc: ít PII nhất có thể, tên event dạng Noun + Verb và Title Case (Tapped, không Clicked), property viết lower case, ưu tiên property thay cho event mới, DAU/WAU/MAU và retention tính theo Key Event. Quy trình: kiểm taxonomy template, tạo branch, publish event có tài liệu, PM hoặc data analyst review rồi merge, dev implement trên staging, QA, rồi lên production.
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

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
