# Feature Strategy - Detailed Rewrite

## 1. What is Feature Strategy?

Feature Strategy is the discipline of improving product value through individual features. If product strategy answers:

- what product you are building,
- for whom,
- and why it should win,

then feature strategy answers:

- which features are actually creating value,
- which ones are underperforming,
- which ones should be improved,
- and which ones should be removed, expanded, or monetized.

The deck makes one idea very clear:

> A product can look healthy at the product level while specific features inside it are weak, confusing, underused, or strategically misaligned.

That is why feature strategy must be evaluated at the feature level, not only through top-line product metrics.

The deck frames feature value through three business outcomes:

- **Acquisition**: helps attract new users.
- **Retention**: helps users keep coming back.
- **Monetization**: helps the business capture revenue.

A feature has **feature-product fit** when it clearly contributes to one or more of those outcomes.

---

## 2. Common mistakes teams make

### 2.1. Looking only at product-level performance

This is the biggest mistake. A product may be growing overall, but individual features inside it may still be:

- weak but hidden by the strength of the broader product,
- strong but undervalued because the product as a whole has problems,
- or strategically important but poorly executed.

If a team never separates the product bundle into feature-level performance, it will often make the wrong decisions:

- keep low-value features alive,
- ignore features with hidden upside,
- or keep investing in the wrong area.

### 2.2. Undervaluing existing features and overvaluing new ones

Many teams default to: “There is a problem, so we need a new feature.”

The deck argues that this is often wrong. In many cases, the problem is not missing functionality. The problem is that an existing feature:

- is not surfaced well,
- is too hard to use,
- is too weak,
- is poorly explained,
- or is delivering less value than expected.

So before building something new, a PM should ask:

- Should we improve an existing feature first?
- Should we simplify or remove a feature?
- Are we over-investing in something that users do not truly value?

---

## 3. Feature vs Product

A product is a bundle of features. Users often perceive the total experience, not a single isolated feature.

But if you want to manage a product well, you need to unpack that bundle and ask:

- Which features are core?
- Which ones create friction?
- Which ones are strategically critical?
- Which ones are well-loved but not central to the strategy?

### Uber example from the deck

The slides show that even after Uber X had clear product-market fit, Uber still reevaluated its feature bundle.

The company did not assume:

- “we already have PMF, so the feature set must already be correct.”

Instead, feature strategy included three kinds of actions:

- **Add a new feature**: allow riders to schedule rides in advance.
- **Improve an existing feature**: show driver profiles and anonymize phone numbers.
- **Remove or replace a weak feature**: replace the old surge-pricing multiplier system with a better approach.

This is an important lesson:

- feature strategy is not just about shipping more,
- it is also about improving,
- simplifying,
- repositioning,
- and removing.

---

## 4. How should feature success be measured?

The core framework in the deck is **TARS**:

- **T** = Target
- **A** = Adoption
- **R** = Retention
- **S** = Satisfaction

These four layers answer four different questions:

1. Is this feature built for the right users?
2. Are those users starting to use it?
3. Are they continuing to use it?
4. Are they actually happy with it?

The deck’s logic is strong:

- high adoption alone is not enough,
- high retention is a stronger signal,
- and satisfaction is the final validation that the feature is creating real value rather than forced usage.

---

## 5. The overall feature strategy workflow

The deck structures feature strategy as a sequence:

1. Define the feature qualitatively.
2. Measure it quantitatively with TARS.
3. Evaluate the feature bundle as a whole.
4. Decide what to improve, remove, expand, monetize, or build next.

This is a useful reminder that feature strategy should not start with brainstorming ideas. It should start with understanding:

- who the feature is for,
- what problem it solves,
- how important it is,
- and how well it is working today.

---

## 6. Qualitatively define a feature with the Feature Map

Before looking at metrics, the deck recommends building a **Feature Map**. It includes seven components.

### 6.1. Target Description

Describe the intended user group in a specific way.

Do not write vague definitions like:

- “all users,”
- or “anyone who needs this.”

A good target description explains:

- who the feature is for,
- in what context,
- and why they need it.

### 6.2. Target Size

Estimate what percentage of active users belong to the target group.

The deck emphasizes **active users**, not all registered users. Otherwise, you might confuse a product-level engagement problem with a feature problem.

### 6.3. User Problem Description

Clearly state the user problem the feature solves.

If you cannot name the user problem, you are likely building from instinct or trend-following rather than actual value creation.

### 6.4. User Problem Frequency

How often does the problem occur?

This matters because a daily problem should not be evaluated the same way as a monthly or occasional problem.

Frequency affects:

- expected adoption,
- expected retention cadence,
- and how prominent the feature should be in the product.

### 6.5. User Problem Severity

How painful is the problem for the target user?

The deck suggests thinking in simple levels such as:

- low,
- medium,
- high.

Severity shapes expectations. If a problem is severe and frequent, adoption should usually be high if the feature is surfaced well.

### 6.6. Business Impact

The deck distinguishes two kinds of business impact:

- **Offensive features**: directly help acquisition, retention, or monetization.
- **Defensive features**: help the product meet market expectations or avoid losing against competitors.

This matters because not every valuable feature needs to be a growth engine. Some are essential because the market expects them.

### 6.7. Strategic Importance

How important is the feature to the overall product proposition?

A feature has high strategic importance when it:

- serves an important segment,
- solves a core problem,
- supports long-term direction,
- or unlocks future strategic moves.

---

## 7. Example Feature Map: Slack Shared Channel

The deck uses Slack’s shared channel feature as an example:

- **Target description**: highly engaged Slack users who frequently have high-priority communication with people outside their company.
- **Target size**: 15% of active users.
- **User problem description**: they need to communicate with external stakeholders directly inside Slack.
- **Problem frequency**: weekly.
- **Problem severity**: high.
- **Business impact**: offensive, because it can help acquisition, retention, and monetization.
- **Strategic importance**: high, because it supports the broader Slack Connect direction.

The lesson is important:

- a feature can target a relatively small population,
- yet still be highly strategic.

---

## 8. Quantitative measurement with TARS

Once the feature is defined, the deck moves into measurement.

### 8.1. Target

How many active users actually belong to the intended audience for this feature?

This is the base denominator. If the target population is wrong, everything after that will be misleading.

### 8.2. Adoption

How many target users start using the feature?

Formula:

**Adoption = Active Adopted Users / Active Target Users**

Adoption reflects:

- whether the right users can discover the feature,
- whether the value proposition is understandable,
- and whether the initial friction is low enough.

### 8.3. Retention

Among users who adopted the feature, how many continue to use it?

Formula:

**Retention = Active Retained Users / Active Adopted Users**

Retention is a much stronger signal of user value than adoption. It suggests the feature is good enough to remain part of the user’s workflow.

### 8.4. Satisfaction

Among retained users, how many are genuinely satisfied with the feature?

Formula:

**Satisfaction = Satisfied Retained Users / Active Retained Users**

Satisfaction helps teams avoid a dangerous trap:

- a feature can show usage because it is mandatory or unavoidable,
- not because users actually like it.

---

## 9. S/T score: how much of the target audience becomes satisfied?

The deck introduces a summary metric called **S/T score** or **Satisfaction-to-Target score**.

It answers:

- out of the intended target audience,
- how many users ultimately end up satisfied?

Formula:

**S/T score = % satisfied users / % target users**

Deck example:

- target audience = 80%
- 50% of target users adopt the feature = 40% of all users
- 70% of adopters are retained = 28% of all users
- 90% of retained users are satisfied = about 25% of all users

So:

- **S/T = 25% / 80% = 31%**

Interpretation:

- the feature is only satisfying 31% of the users it was built for.

This is powerful because it compresses the whole TARS funnel into one comparable outcome metric.

---

## 10. The Feature Matrix

After you have:

- **Strategic Importance** from the Feature Map,
- and **S/T score** from TARS,

you place the feature in a **Feature Matrix**.

Axes:

- horizontal axis = **Strategic Importance**
- vertical axis = **S/T score**

This creates four categories.

### 10.1. Core Features

Condition:

- high strategic importance
- high S/T score

These are the strongest features in the product. They matter strategically and are working well.

Recommended actions:

- maximize their value,
- expand their reach,
- deepen retention,
- monetize where appropriate.

### 10.2. Liability Features

Condition:

- high strategic importance
- low S/T score

These are the riskiest features in the portfolio. They matter a lot, but they are underperforming.

If ignored, they can:

- damage the core proposition,
- create churn,
- slow growth,
- and weaken long-term strategy.

Recommended actions:

- prioritize improvement,
- run fast iterations,
- gather feedback,
- reduce friction,
- revisit UX, onboarding, architecture, and positioning.

### 10.3. Project Features

Condition:

- low strategic importance
- low S/T score

These are the lowest-priority features. But the right response is not to ignore them indefinitely. The right response is to make a clear decision.

Recommended actions:

- invest intentionally,
- sunset them,
- or replace them.

Do not let them stay alive as historical leftovers with no strategic purpose.

### 10.4. Over-performing Features

Condition:

- low strategic importance
- high S/T score

These are features users love even though they are not central to today’s strategy.

This can mean:

- the product strategy should be revisited,
- the feature is an expansion opportunity,
- or the feature could become a monetization lever.

Recommended actions:

- examine value capture,
- consider expanding the audience,
- reassess whether its strategic importance should increase.

---

## 11. Niche features are not automatically bad

The deck calls out **niche features** explicitly:

- small target population,
- but strong adoption, retention, and satisfaction.

That is not necessarily a problem.

A niche feature can still be highly valuable if:

- the target segment is strategically important,
- the feature contributes disproportionate value,
- and maintenance cost is reasonable.

So the right question is not:

- “Is the audience small?”

It is:

- “Is this audience strategically worth serving?”

---

## 12. Deeper interpretation of TARS

### 12.1. Adoption does not equal quality

This is one of the strongest messages in the deck.

Adoption tells you:

- whether the feature is surfaced well,
- whether the promise is clear,
- and whether users start using it.

It does **not** automatically prove:

- that the feature works well,
- that it solves the problem deeply enough,
- or that users are happy.

The deck gives three warnings:

1. Users often discover the real value only after adopting.
2. More adoption is not always the goal, because some features are intentionally narrow.
3. Adoption can be inflated by nudges, pop-ups, or aggressive onboarding.

That means:

- bad features can have high adoption,
- good features can have low adoption,
- and adoption alone is easy to misread.

### 12.2. Retention is a stronger signal of user value

If users keep using a feature after trying it, that usually means it is solving a real problem.

But even retention is not enough on its own, because repeat usage can still come from:

- lack of alternatives,
- mandatory workflow placement,
- or dependence on the broader product.

### 12.3. Satisfaction is the final validation layer

Satisfaction helps confirm whether usage comes from real value rather than workflow coercion.

The deck suggests measuring satisfaction through methods such as:

- direct feature-level satisfaction surveys,
- recommendation intent,
- CSAT,
- NPS-style prompts,
- or targeted feature feedback.

Useful questions include:

- How satisfied are you with this feature?
- How well does this feature solve your problem?
- Would you recommend this feature to someone else?

---

## 13. Defining the right target population

The target population should include only the segments the feature was actually built for.

The deck suggests scoping target population through dimensions such as:

- product use case,
- user demographics,
- level of product engagement,
- level of product experience,
- customer type such as free, paid, or premium.

It also separates users into three layers:

- **Core users**: the users the product is primarily built for.
- **Adjacent users**: users who still get value, but are not the main design center.
- **Non-adjacent users**: users the product is not really built for.

This is important because:

- low adoption outside the intended audience is not always a failure,
- and expanding the denominator too broadly can make metrics look falsely weak or falsely strong.

---

## 14. How to evaluate adoption

The deck describes adoption evaluation in two parts.

### 14.1. Measurement

- define the adoption event,
- then calculate the metric.

### 14.2. Analysis

- read historical data,
- compare against external or internal benchmarks,
- combine the metric with context from the product.

### What counts as an adoption event?

A good adoption event is when the user experiences the feature’s value for the first time.

Deck examples:

- Spotify Podcasts: listening to one minute of a podcast.
- Slack Shared Channel: sending the first message in a shared channel.

This matters because teams often define adoption too early or too late:

- too early creates inflated adoption,
- too late creates artificially low adoption.

### Adoption benchmarks by problem severity

The deck suggests rough benchmark thinking:

- **High-severity problem**: 80%+
- **Mid-severity problem**: 50-60%
- **Low-severity problem**: 30-40%

These are not rigid rules. They must be interpreted in context:

- who the target users are,
- how often the problem occurs,
- how visible the feature is,
- and whether usage is voluntary or required.

---

## 15. How to evaluate retention

The deck recommends defining retention with three parts:

- **Core action**: which action shows the user is returning to use the feature?
- **Frequency**: daily, weekly, monthly, or some other natural cadence?
- **Who**: which user segment are you measuring?

The point is simple:

- not every feature should be used daily,
- and the right retention cadence depends on the nature of the problem.

Retention is the test of whether the feature can live inside the user’s ongoing habit or workflow.

---

## 16. How to evaluate satisfaction

The deck does not prescribe one exact formula, but it gives a clear approach:

- ask users directly after they have enough experience,
- measure satisfaction with the feature,
- measure willingness to recommend,
- and combine survey data with behavioral data when possible.

Satisfaction should be measured only after users:

- are actually in the right target group,
- have adopted the feature,
- and have used it enough to make a fair judgment.

If you ask too early, the signal is noisy. If you ask too late, the response may be distorted by too many other factors.

---

## 17. The feature adoption funnel

The deck breaks feature adoption into four stages.

### 17.1. Exposed

The user becomes aware that the feature exists.

This can happen through:

- product discovery,
- onboarding,
- guided tours,
- pop-ups,
- notifications,
- tooltips,
- or direct prompts.

### 17.2. Activated

The user completes the first meaningful step that starts the feature flow.

Examples:

- importing data,
- inviting teammates,
- starting to build a dashboard.

### 17.3. Used

The user tries the feature for the first time.

This is often the best moment for:

- follow-up guidance,
- onboarding reinforcement,
- help content,
- or targeted offers.

### 17.4. Used Again

The user comes back and uses the feature another time.

This is the bridge between initial adoption and deeper retention.

---

## 18. Feature adoption metrics to track

The deck lists several useful feature metrics:

- **Adoption Rate**: percentage of active users who try the feature in a given period.
- **Exposed Rate**: percentage of users who were shown or introduced to the feature.
- **Activation Rate**: percentage of users who completed the initial setup or entry action.
- **Used Rate**: percentage of users who truly used the feature.
- **Used Again Rate**: percentage of users who returned to use it again.
- **Time-to-First Use**: how long it takes from signup or eligibility to first use.
- **Frequency of Use**: how often users return to the feature.
- **Time-to-Adoption**: how long it takes from having access to the feature to actually adopting it.

These help answer whether the feature is:

- easy to discover,
- easy to start,
- valuable enough to repeat,
- and well positioned in the product experience.

---

## 19. How to apply this deck in day-to-day PM work

If you turn the deck into a working process, it looks like this:

1. List the major features in the product.
2. Build a Feature Map for each important feature.
3. Define the correct target population for each one.
4. Measure TARS consistently.
5. Calculate S/T score.
6. Place each feature in the Feature Matrix.
7. Decide which features to:
   - improve,
   - expand,
   - monetize,
   - keep niche,
   - or remove.
8. Reevaluate regularly, because feature quality changes over time.

This turns feature strategy from opinion-based debate into a more disciplined system.

---

## 20. Key takeaways

- Product-level metrics are not enough. You need feature-level evaluation.
- Feature strategy is not just about building new things. It is also about improving, simplifying, and removing.
- Start with qualitative clarity through the Feature Map before jumping into metrics.
- TARS provides a practical measurement model: Target, Adoption, Retention, Satisfaction.
- S/T score helps compare how much of the intended audience ends up truly satisfied.
- The Feature Matrix helps prioritize action across the whole feature bundle.
- Niche features can still be valuable if the audience is strategically important.
- Adoption is easy to misread. Retention and satisfaction are stronger signals of real value.

---

## 21. One-sentence summary

Feature Strategy is the process of defining who each feature is for, measuring how well it performs through TARS, and making deliberate decisions about which features to improve, expand, monetize, keep niche, or remove.
