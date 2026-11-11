# Mobile PM Assistant — By Situation

> **Who this is for:** PMs, Product Owners, Growth, Marketing, anyone who works on an app without needing to know the technology. There are no installation steps and no system terms here. Installation is done once by a technical teammate following the *Full Guide*; after that you open the right Project and type.

## Three things to know first

**1. One app, one Project.** In Claude Desktop each app has its own Project, for example "Smart Printer PM". A command typed in an app's Project works on that app. The wrong Project means the wrong app.

**2. Every number has a source.** Each figure in a result links to the query that produced it, or is marked *"assumed"*. When something cannot be measured, the assistant says *"not measurable because…"* instead of guessing. That is correct behaviour, not a failure.

**3. The assistant recommends, you decide.** Results end with a recommendation and its evidence. Shipping, stopping or changing course is still your call.

How to type: open the app's Project, type `/` followed by the command, then a sentence in English or Vietnamese. Example: `/astra-mobile-metric-investigation trial starts down 20% vs last week`.

---

## Quick lookup

| Your situation | Type |
|---|---|
| Monday morning, last week's numbers | `/astra-mobile-weekly-report` |
| A number just dropped, no idea why | `/astra-mobile-metric-investigation` |
| Leadership asks "why is revenue flat" | `/astra-mobile-diagnose-monetization` |
| People install but do not use the app | `/astra-mobile-activation-audit` |
| People use it for a few days, then stop | `/astra-mobile-retention-deep-dive` |
| Keep or drop feature X | `/astra-mobile-feature-health-check` |
| Just ran an A/B test, read the result | `/astra-mobile-experiment-analysis` |
| Store reviews are complaining | `/astra-mobile-app-review-analysis` |
| Rank higher in store search | `/astra-mobile-aso-keywords` |
| Installs plateau, ad costs rising | `/astra-mobile-diagnose-acquisition` |
| Are automated pushes / emails running | `/astra-mobile-campaign-audit` |
| Which printer / car / drone models fail most | `/astra-mobile-outcome-breakdown` |
| A new app idea | `/astra-mobile-triage-brief` |
| Prove a new app will make money | `/astra-mobile-lean-business-case` |
| Need a product strategy | `/astra-mobile-growth-strategy-canvas` |
| Compare with competitors | `/astra-mobile-competitive-brief` |
| A pile of interview or survey notes | `/astra-mobile-synthesize-research` |
| User profiles for design | `/astra-mobile-user-persona` |
| Write a quarterly bet | `/astra-mobile-write-bet` |
| The bet has run, quarter is ending | `/astra-mobile-write-bet retro` |
| Write a PRD | `/astra-mobile-write-prd` |
| Have an existing PRD checked | `/astra-mobile-write-prd review` |
| PRD done, before engineering starts | `/astra-mobile-pre-mortem` |
| Plan a sprint | `/astra-mobile-sprint-planning` |
| Change roadmap priorities | `/astra-mobile-roadmap-update` |
| A release is coming | `/astra-mobile-release-notes` |
| An update for leadership / the team | `/astra-mobile-stakeholder-update` |
| Look something up in the team playbooks | `/astra-mobile-knowledge-search` |
| Not sure what you want yet | `/astra-mobile-brainstorm` |

---

# Watching the product every week

## Monday morning: last week's numbers

**Type:** `/astra-mobile-weekly-report`

**You get:** a one-page report you can send to the team. It shows free, trial and paying users; the funnel from app open to purchase; revenue actually kept after refunds and App Store / Google Play fees; and a table of the devices that fail most. The week runs Monday to Sunday.

**Then:** read revenue, refunds and store fees together. Gross up while net down is common and the report says so. Anything odd goes to `/astra-mobile-metric-investigation`.

**Easy to misread:** a week that has not ended always looks lower than it is because data is still arriving. The report only uses complete weeks.

## A number just dropped

**Type:** `/astra-mobile-metric-investigation trial starts down 20% vs last week`

**You get:** the cause narrowed step by step. First the assistant rules out a change in how things are measured (a new version, a changed event). Then it splits by iOS/Android, version, install source and country, until the group causing the drop shows up.

**Then:** if the cause is measurement, nothing in the product needs fixing. If it is a specific user group, you have its name to bring to the team.

**Easy to misread:** a rate sometimes "drops" only because its denominator grew. The result shows both numbers so you can see.

## A scorecard, no file needed

**Type:** `/astra-mobile-metrics-review week 17–23/08`

**You get:** the main metrics against the app's baselines. If the team has not set targets, the scorecard says it is comparing to baselines and invents no targets.

**Easy to misread:** a "baseline" is today's number, not a goal. The scorecard does not flag a row red just because it is below a reference figure from a book.

## Leadership asks "why is revenue flat while users grow"

**Type:** `/astra-mobile-diagnose-monetization`

**You get:** the revenue funnel, one step at a time: how many see the paywall, how many start a trial, how many convert, how many are lost to failed cards. Each leak is priced per month.

**Then:** the biggest leak is the first thing to work on. If it is the paywall, run an experiment and read it with `/astra-mobile-experiment-analysis`.

**Easy to misread:** on a real app, 71% of new-subscriber revenue came from people who **never took a trial** and bought outright. Looking only at the trial funnel misses most of the money.

---

# Users and behaviour

## People install but cannot get going

**Type:** `/astra-mobile-activation-audit`

**You get:** which screen users drop on between opening the app and first value (printer connected, first page printed). It separates "they could not find it" from "they found it and did not do it".

**Real example:** on a printer app, paying and free users reached the home screen alike. But on one brand-selection screen, free users continued 24 times less often. The problem was one screen, not the whole flow.

## People use it a few days, then stop

**Type:** `/astra-mobile-retention-deep-dive`

**You get:** a definition of "retained" that fits your app (how often, doing what, who), and retention curves by user group.

**Easy to misread:** "opened the app" is not "retained". For a printer app, retained means still printing.

## Keep or drop a feature

**Type:** `/astra-mobile-feature-health-check the Fax feature`

**You get:** the feature placed in one of four boxes: core, liability, growing project, or over-performing, based on how many see it, use it, come back to it, and like it.

## Store reviews

**Type:** `/astra-mobile-app-review-analysis`

**You get:** the last 30 days of iOS reviews pulled straight from the App Store (a technical teammate plugs in the key once), compared with the previous 30: what people complain about, the share of each theme, which reviews got a reply. Android needs you to export the reviews file from Play Console and paste it.

**Easy to misread:** written reviews are a **severity** signal, not frequency. 82% one-star among written reviews does not mean 82% of users are unhappy when the store rating is 4.2 on 76 thousand ratings. The result states this itself.

## A pile of interview notes, surveys, support tickets

**Type:** `/astra-mobile-synthesize-research` and paste the notes, or point at the folder.

**You get:** recurring themes ranked by frequency and impact, with quotes as evidence.

**Then:** need user profiles for design, type `/astra-mobile-user-persona`. Need it in a PRD, `/astra-mobile-write-prd`.

---

# Experiments and growth

## Just ran a paywall or onboarding A/B test

**Type:** `/astra-mobile-experiment-analysis` and pick the test from the list.

**You get:** the "fairness" part first: is there a real control group, were users split randomly, did both groups see the test screen equally. Then the result: is the difference statistically meaningful, the revenue impact, and a ship / extend / stop recommendation.

**Real example:** re-reading every arm of one test found a variant killed by mistake: it produced fewer trials, but three times as many **outright purchases**, and no less money overall. The test measured "trial started", so it could not see that.

**Easy to misread:** reading before two full weeks gives wrong answers. Purchases within 7 days of seeing a paywall only "mature" after 7 days.

## Only need to know whether one variant won

**Type:** `/astra-mobile-ab-test-analysis`

**You get:** whether the difference is statistically meaningful, and more importantly whether the test was **big enough to see** the difference you care about. "No difference" on a too-small sample is not "no difference".

## Installs plateau, ad costs rising

**Type:** `/astra-mobile-diagnose-acquisition`

**You get:** which channels work, cost per user by channel, organic vs paid share, store page to install rate.

**Easy to misread:** install counts come from the attribution tool (AppsFlyer), not from in-app analytics. If attribution is not connected, the assistant says so instead of using a weaker number.

## Rank higher in store search

**Type:** `/astra-mobile-aso-keywords US market, competitor HP Smart`

**You get:** the keywords you have, the ones competitors have that you lack, and proposed title, subtitle and keyword field.

## Are automated pushes and emails running

**Type:** `/astra-mobile-campaign-audit P0` (P0 means only the most important group of campaigns)

**You get:** which campaigns the team's playbook says must run (failed-card reminders, save-the-canceller…), how many people qualify each month, and which ones **actually** send. Each gap is priced.

**Real example:** 14 thousand people a month hit a billing error with no message asking them to update their card.

## Which printer, car or drone models fail

**Type:** `/astra-mobile-outcome-breakdown`

**You get:** a table per model: how many tried to connect, how many failed, how much it cost. Ranked by money lost, not by rate.

**Easy to misread:** this table only sees brands the app **already** supports. To decide which brand to add next, look at the brand-selection screen (`/astra-mobile-activation-audit`) and at reviews, not at this table.

---

# Ideas and strategy

## A new app idea

**Type:** `/astra-mobile-triage-brief an app that finds hidden cameras in hotel rooms`

**You get:** one page: the problem, who has it, how it makes money, and evidence on the store and Google that people are searching. Verdict: dig further or park.

**Then:** if it is worth digging, `/astra-mobile-growth-strategy-canvas` for the strategy, then `/astra-mobile-lean-business-case` to prove the money before engineering starts.

## Prove a new app will make money

**Type:** `/astra-mobile-lean-business-case`

**You get:** a one-page memo: market size, projected monthly revenue, payback, go or no-go. This is the mandatory gate before building any new app.

## Need a product strategy

**Type:** `/astra-mobile-growth-strategy-canvas`

**You get:** the strategy map in the team's template: who you sell to, what they need, how you differ, which channel, how it earns, and the growth loop.

## Compare with competitors

**Type:** `/astra-mobile-competitive-brief HP Smart, Canon PRINT`

**You get:** how competitors position, features, pricing, strengths and weaknesses, and a comparison table for a battle card.

## Evaluate a feature idea

**Type:** `/astra-mobile-idea-evaluation`

**You get:** a score out of 10 on user value, differentiation and evidence, with up to three pivot rounds if the score is low. Below 7 after three rounds, park it.

---

# From idea to release

## Write a quarterly bet

**Type:** `/astra-mobile-write-bet leaderboard for myDMV`

**You get:** before it writes anything, the assistant asks the questions that decide the bet — which metric moves, from what to what, by when, how confident you are and why, what it costs in PM / Designer / Developer time, and who owns it. Then a bet in the *Bets and Roadmapping v2* format: the SMART header with its starting point, a narrative carrying Expected Impact, Confidence and the reason for it, Effort, ICE = Impact × Confidence / Effort, and one owner. What the assistant adds beyond the document — what has to be true, a guardrail, kill criteria — sits separately below and is labelled as the toolkit's; you can drop it. Finally it reviews its own draft, again labelling which findings are the toolkit's.

**Easy to misread:** a small onboarding or paywall test belongs to the continuous experimentation backlog, not the bets. A major onboarding rebuild can still be a bet — the line is the kind of effort, not the screen.

## The bet has run, quarter is ending

**Type:** `/astra-mobile-write-bet retro leaderboard myDMV`

**You get:** preparation for the End-of-Quarter Bet Review meeting (Leadership + PMs, week 13): Hit / Partial / Miss against the goal as originally written, the actual numbers with charts linked, why it turned out that way, what was learned, and a **proposed** decision — kill it, iterate a refined version, scale it to more apps, or hand it to the experimentation backlog. The meeting decides.

**Easy to misread:** "the hypothesis was wrong" is a legitimate reason. The document says it directly: learning comes from committing and testing.

## Write a PRD

**Type:** `/astra-mobile-write-prd print from email`

**You get:** a PRD in the team's template — Context, Scope with numbered REQs, Technical Scope, Non-goals, Experience, Launch plan, Instrumentation, Decision log. It asks before it writes: six questions at most, only the ones that change the document, and nothing the manifest already knows (users, competitors, baseline numbers). Then it grades its own draft against the CPO's PRD Quality Bar rubric, check by check — Pass, Blocking or Advisory — a Blocking one has to be fixed, or you record why you are shipping anyway in the Decision log, before the PRD counts as ready for engineering. To have it check a PRD that already exists, type `/astra-mobile-write-prd review` with the link.

**Easy to misread:** if the team has not set targets, the PRD records the baseline and says "no target yet"; it does not promote the baseline to a target.

## PRD done, before engineering starts

**Type:** `/astra-mobile-pre-mortem print from email`

**You get:** the assistant assumes the feature failed three months from now and lists the causes. For each cause: which metric, what threshold triggers an alarm, who owns it. The cause teams skip most is "there is no way to tell whether it worked".

**Then:** the "needs measuring" list goes to the data team through `/astra-mobile-data-taxonomy`.

## Plan a sprint

**Type:** `/astra-mobile-sprint-planning`

**You get:** what goes into the sprint and what is stretch, based on the team's real capacity after leave and meetings.

## Change roadmap priorities

**Type:** `/astra-mobile-roadmap-update add feature X, move Y to next quarter`

**You get:** the new Now / Next / Later roadmap and what was pushed to make room.

## A release is coming

**Type:** `/astra-mobile-release-notes 4.2.0`

**You get:** three versions: "What's New" for the store, an internal changelog, a blog post.

## An update for leadership or the team

**Type:** `/astra-mobile-stakeholder-update this week, for leadership`

**You get:** the update in the right voice for the audience: leadership, engineering, or customers. Attach the weekly report if there is one.

---

# When you do not know where to start

## Look something up in the team playbooks

**Type:** `/astra-mobile-knowledge-search how to name events`

**You get:** the relevant passages from the team's 23 documents, with document and section names.

## Not sure what you want yet

**Type:** `/astra-mobile-brainstorm`

**You get:** a thinking partner that pushes back, with no fixed output format.

## A brand-new app, nothing set up

Type `/astra-mobile-project-init <short-name>` (for example `smart-printer`) **together with a technical teammate** for 15 minutes: the assistant asks for the app's name, Figma link, analytics ids, team. Done once; every other command then knows the app. To add one piece of information later, `/astra-mobile-project-init <app-name> fill` asks only for what is still empty.

---

# How to read a result

- **A link means measured. No link means assumed.** The result writes *assumed* next to assumptions.
- **"Not measurable" is a real answer.** The assistant records the reason in the app's file so it does not ask again.
- **A baseline is not a target.** A target exists only when the team agreed one.
- **Two numbers from two different tables divided by each other are not a conversion rate.** When you see that shape, ask.
- **Recommendations come with evidence.** Read the evidence and decide; you do not have to trust the recommendation.

# When a result looks wrong

Ask directly: *"where does this number come from, with which filters?"* The assistant must answer with the specific query. If you have a different number from a dashboard, paste it and ask *"why the difference?"*; its rule is to reproduce your filters before saying which side is wrong.
