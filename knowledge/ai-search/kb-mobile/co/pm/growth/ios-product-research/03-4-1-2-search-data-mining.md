# iOS Product Research — 4.1 Idea Sourcing Channels › **4.1.2 Search Data Mining**; 4.1 Idea Sourcing Channels › **4.1.3 Review Mining**

> **Playbook · Công ty · v1.0 · final · 2026-09-03 · phần 3/5**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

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
