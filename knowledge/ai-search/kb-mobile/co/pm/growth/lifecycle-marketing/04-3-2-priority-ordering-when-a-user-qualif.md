# Lifecycle Marketing Campaigns — 3. Cadence & sequencing › 3.2 Priority ordering when a user qualifies for multiple campaigns; 3. Cadence & sequencing › 3.3 Sequence templates

> **Playbook · Công ty · v1.2 · final · 2026-07-10 · phần 4/18**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

### 3.2 Priority ordering when a user qualifies for multiple campaigns

If a user is eligible for multiple campaigns in the same window, pick by descending priority:

| Order | Tier | Example |
| --- | --- | --- |
| 1 | P0 retention (time-sensitive) | SUB-08 Grace Period, SUB-09 Billing Issue |
| 2 | P0 conversion | ACT-09 Limit Hesitant 1d, SUB-07 Save Subscriber |
| 3 | Activation 3d windows (fresh intent) | ACT-03 Onboarding Quitters, ACT-05 Curious Explorers |
| 4 | Activation 7d / 14d + standard conversion | ACT-04, ACT-07, SUB-11 |
| 5 | Retention engagement | SUB-06 Active Premium nurture |
| 6 | Long-tail / nurture | ACT-08, ACT-10, SUB-10 |

### 3.3 Sequence templates

Campaigns that span multiple touches use sequence templates. Day numbers are relative to segment entry (Day 0 = the day user enters the segment).

**Trial conversion sequence (SUB-02)**:

* Day 1: Push — "Welcome to your trial — here's what to do today"
* Day 3: Email — "How [feature] helps you achieve [goal]"
* Day 5: Push — "Your trial ends in 2 days — here's what you'll keep with premium"
* Day 6: In-app — paywall preview on next app open
* Day 7: Push (final) — "Your trial ends today"

**Winback sequence (SUB-11)**:

* Day 30 post-expiration: Email — "We miss you" + 20% off
* Day 60: Email — testimonials + value reminder
* Day 90: Email — final 40% off offer (last touchpoint)
* After Day 90: drop from active sequence; user enters dormant pool

**Onboarding rescue (ACT-03 Onboarding Quitters)**:

* 3d after drop: Push — "Pick up where you left off, just 2 steps remain"
* 7d after drop (if still in segment): Email — simplified onboarding walkthrough
* 14d after drop: drop from sequence; user enters long-term dormancy pool
