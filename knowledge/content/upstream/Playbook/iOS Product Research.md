# [Playbook] iOS Product Research

> **Fetched from Confluence 2026-09-03**, space `PM`, page `1363575019`, author Minh Ho. Four screenshots in the source (keyword trends, chart growth, Keyword Planner, Google Trends) are not reproducible here; their captions are kept.

# 1. Goal

This playbook defines how to find, evaluate, and validate new mobile iOS app ideas based on real user demand.

# 2. When to use this playbook

Product managers use this playbook when:

* Looking for new app ideas to build.
* Evaluating if a personal app idea is actually worth developing.

# 3. Strategic objectives

* Base all new product decisions on real search data, avoiding guesswork.
* Focus strictly on building apps that solve immediate, high-intent user problems.
* Filter out weak or unprofitable ideas quickly to save time and engineering resources.
* Ensure every new app has a clear way to make money before development starts.

# 4. Overall Product Discovery Goals

The strategy separates two distinct objectives that must happen in order.

Idea Sourcing maximizes the volume of potential opportunities by looking at search data.

Idea Validation proves that the best opportunity can actually be built and sold to users. Both are necessary but require different tools and success metrics.

The following table:

|  | **Idea Sourcing** | **Idea Validation** |
| --- | --- | --- |
| **Objective** | Find high-demand problems with weak competition. | Prove that users will understand our solution and pay for it. |
| **Mechanism** | Web search data, App Store search tools, identifying platform gaps. | Competitor review analysis, user interviews, simple visual prototypes. |
| **Primary KPI** | High search volume + Low competition score. | Successful prototype tests + User willingness to pay. |

## 4.1 Idea Sourcing Channels

The goal is to scan app ideas using objective data to find market gaps. Product Managers can source raw opportunities through any of the following five channels.

### **4.1.1 App Intelligence**

Using AppTweak to monitor trending keywords and apps with sudden ranking growth.

The Goal: Find sudden spikes in what people are searching for, or spot bad apps that are getting lots of downloads simply because nothing better exists yet.

_**Step 1: Spot the Sudden Need**_

What people search for can change overnight because of news, social media, or the time of year.

The Action: Have your team check App Store tools once a week for search terms that suddenly jump in popularity.

[Screenshot: Keyword trends]

The Filter: Ignore the names of specific viral games. We are only looking for everyday problems that suddenly get popular, like a sudden spike in searches for "hidden camera finder" right before summer vacations start.

_**Step 2: Find the "Lucky" Bad Apps**_

Sometimes, you won't notice a search trend first; you will just see a specific app suddenly shoot up to the top of the charts.

[Screenshot: App growth on iOS chart]

The Action: Track apps in your categories that jump hundreds of spots in just a few days.

The Opportunity Check: If you see an app growing incredibly fast, check its reviews immediately. If an app has a terrible 3.2-star rating and an ugly design but is still getting thousands of downloads, it means people are desperate. They are using a bad app because nobody has made a good one yet. This gives us the green light to quickly build a cleaner, better version.

_**Step 3: The "Short-lived spike vs. Real Need" Check**_

The biggest danger with chasing trends is spending money to build an app for a problem that nobody cares about three weeks later.

The Action: Before anyone starts designing the app, your team must check the sudden trend on Google Trends to look at its history.

The Rule:

* Pull a **24-month** view of the term on Google Trends.
* If the term had fewer than 10% of its current search volume more than 12 months ago, treat it as a fad and do not build.
* If the term shows a pre-existing baseline with periodic spikes, it is a real problem with a seasonal or news-driven boost. Safe to proceed.
* If history is genuinely unavailable (the term is brand new — "Apple Vision Pro companion," a named regulation), apply the **six-week rule**: wait six weeks and re-check. If the curve is still rising or has flattened at a new baseline, the need is real. If it has collapsed, you just avoided a wasted sprint.

### **4.1.2 Search Data Mining**

Use Google Keyword Planner to find highly searched problems with a high advertiser cost (showing people spend money on this). Then, check App Store tools to ensure current apps ranking for this problem are weak.

[Screenshot: Get keyword traffic on Google keyword planner]

Use Google Trends to explore new keywords or valid keywords trends. PMs must identify the shape of the demand. Is it a steady, evergreen line (like a smart printer utility)? Or is it highly cyclical (like an education app spiking in September, or a DMV app spiking in early summer)? Understanding seasonality dictates exactly when your development team needs to ship the MVP to maximize launch velocity.

[Screenshot: Explore keywords on Google Trends]

### **4.1.3 Review Mining**

Read reviews for content, not rating. Many 1-star reviews are uselessly vague ("garbage"); many 4-star reviews are highly specific because they come from users who wanted to like the app and are telling you exactly what stopped them.

The Action: For each of the top three competitors, read \~50 reviews from the last 12 months. Keep only the ones that describe something specific.

Signal to read for:

* Specific failures: "crashes when I scan more than 5 pages," "can't export to PDF"
* Workarounds: any "I have to..." or "I just..." — the routing around pain is your opportunity
* Comparisons: "switched from X because...", "still better than Y" — reveals switching triggers
* Desperation cues: "tried every app in this category," "only one that almost works"
* Use-case reveals: "I'm a nurse and I use this to..." — who actually uses the category
* Feature requests: literal asks for things that don't exist

Skip: Empty praise, empty dismissal, template reviews. If you can't tell what the user actually did in the app, it's noise regardless of rating.

Cluster carefully: "can't export," "no PDF option," and "have to screenshot then convert" are the same problem — don't split them into three buckets, and don't lump unrelated complaints into one.

Pass criterion: One specific pain appears in ≥30% of signal-bearing reviews across at least two of the top three competitors. Scattered complaints mean no single wound to solve.

Ignore "too expensive" alone — that usually means "I'll use the free competitor," not "build me a cheaper version."

### **4.1.4 New Technology**

New ideas often emerge the moment a new technology becomes accessible to non-technical product teams via APIs.

* **API Mapping:** Keep a running list of new, accessible APIs (e.g., advanced OCR for scanning, new LLMs for specialized tutoring, or real-time webhooks for faster data syncing).
* **The "What's Now Possible?" Brainstorm:** Run a monthly session with your product managers asking: _"Given this new API capability, what manual, offline task can we now automate on a mobile device?"_

**Apple's WWDC annual events**

WWDC provides the raw materials to build faster, smarter, or entirely new products. Here is how to mine the event for ideas:

1. "New Real Estate" Opportunities

Every few years, Apple opens up a new physical or digital space on the iPhone for apps to live.

The Opportunity: When Apple introduces things like Lock Screen Widgets, Dynamic Island integrations, or customizable Control Center buttons, it is an immediate goldmine for utility apps. A single-purpose tool that requires fast action—like opening a camera to scan a math problem or tapping a button to detect a hidden camera—thrives in these new quick-access spaces.

2. Core Technology Unlocks (The API Brains)

Apple constantly improves the phone's native intelligence and hardware access. Instead of spending months building a complex backend system, you can just hook into Apple's new native tools.

The Opportunity: If the State of the Union announces a massive upgrade to the "Vision" framework (how the camera reads text and objects) or "CoreML" (on-device machine learning), it means building a highly accurate scanner or document reader just got incredibly cheap and fast. It turns ideas that were previously too technically difficult into easily executable MVPs.

3. The "Sherlocking" Threat & Pivot

"Sherlocking" is the industry term for when Apple builds a popular third-party app's core feature directly into the iPhone's operating system, essentially killing the need for that app.

The Opportunity: Watching the Keynote tells you immediately what not to build. If Apple announces a native password manager or a built-in journal, you instantly know to pivot your roadmap away from those categories. Conversely, it shows you where the gaps still exist.

4. The Day-One Launch Advantage

Apple's App Store editorial team aggressively promotes third-party apps that perfectly utilize their brand-new features the exact day the new iOS launches to the public in September.

The Opportunity: If you spot a new feature in June, validate it, and have your team build a lean utility app around it by September, your chances of getting a massive, free wave of organic traffic from an App Store feature are drastically higher.

### **4.1.5 Platform Gaps**

Look at the top-grossing Android apps. Find successful, simple tools that do not exist on iOS (or are built poorly there) and copy the core concept for our iOS products.

### **4.1.6 Personal Experience**

If you face a personal frustration, you can pitch an idea to solve it. However, you MUST check search tools first to prove thousands of other people are also searching for a solution.

## 4.2 The Idea Filter

Once ideas are sourced, they must be scored to remove emotion from the decision.

Score the idea on a scale of 1 to 5 for each category. An idea must score at least **18 out of 25** to move forward.

The following table:

| **Category** | **Scoring Criteria (Score 1-5)** |
| --- | --- |
| **Search Volume** | 5 = Massive search volume for a specific problem (e.g., "scan math equation"). 1 = Nobody is searching for this. |
| **Competition** | 5 = Top ranking apps have bad reviews, ugly designs, or are rarely updated. 1 = Top apps are perfect and heavily funded. |
| **Portability** | 5 = Very easy to build on both iOS and Android. 1 = Relies on complex features specific to only one phone type. |
| **Speed to Build** | 5 = A basic version can be built in under 4 weeks. 1 = Requires 6+ months of hard coding. |
| **Monetization** | 5 = Solves an urgent problem users will pay a subscription for. 1 = Hard to charge money for; relies on cheap ads. |
