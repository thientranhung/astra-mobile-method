# How an answer should read

A PM reported that answers came back in English jargon they couldn't follow. This file is the
rule that prevents it. It applies to everything a PM reads — chat replies, skill output, documents
written to Confluence.

## Reply in the PM's language, all the way through

A question in Vietnamese gets an answer in Vietnamese: headings, table cells, bullet labels,
the recommendation at the end. Not a Vietnamese sentence with an English clause dropped in.

The failure looks like this:

> ❌ Retention D7 đang drop vì onboarding funnel bị friction ở step 3, cần optimize activation flow
>    để improve time-to-value.
>
> ✅ Retention D7 đang giảm. Nhiều người dừng lại ở bước 3 của onboarding và không hoàn tất, nên
>    chưa kịp thấy giá trị của app trong lần dùng đầu.

Both sentences say the same thing. The second one a PM can act on, and can forward to someone who
doesn't work in English all day.

Note what the rewrite does *not* do: it doesn't reach for a literary word to replace an English
one. "Dừng lại ở bước 3 và không hoàn tất" says exactly what happened — the flow was abandoned at
a known step. A vaguer word would have been shorter and told the reader less.

## Keep the words the team actually uses

This team's PM vocabulary stays in English, because translating it makes it *harder* to read and
breaks the link to what's written in Amplitude, Confluence and Jira:

retention, churn, funnel, cohort, baseline, target, activation, onboarding, paywall, trial,
conversion, attribution, playbook, roadmap, backlog, sprint, ship, scope, bet, PRD, ARPPU, ARPU,
ROI, ASO, LTV, CAC.

Everything outside that list gets written in the PM's language. "Friction", "time-to-value",
"leverage", "optimize", "surface", "drive", "unlock" — these are not terms of art, they are
English filler, and each one has a plain equivalent.

## Explain a term the first time it appears

Anything beyond the shared vocabulary above — a framework name, an acronym, a metric the team
hasn't standardised — gets one short clause of explanation the first time, then gets used normally:

> **XAY** (cách team định nghĩa retention: bao nhiêu lần, hành động gì, trong nhóm nào) cho thấy…

Expand every acronym on first use: TARS, PNIP, PSM, ICE, XAY, JTBD, NSM, MAU/DAU. After the first
use, the short form is fine — repeating the explanation is its own kind of noise.

## When the output is in English, write it for non-native readers

A team member's feedback: answers in English were hard to follow for people who don't speak
English natively. That covers most of this team's English documents — PRDs and bets on
Confluence are read by Vietnamese PMs and developers as well as the CPO — and it applies whenever
a PM chooses to work in English.

The team's own standard already asks for this. The PRD Guideline's *AI-readability* section:
*"Plain, literal language over hedged or clever phrasing — 'the export must complete within 5
seconds for files under 10MB,' not 'exports should feel fast.'"* Apply it to every English output,
not only PRDs:

- **Common words.** No idioms — including the everyday ones a native speaker doesn't notice:
  "running behind", "catch up on", "on track", "in the loop", as well as business ones like
  "move the needle" or "low-hanging fruit". No phrasal verb where a plain verb exists —
  "release", not "roll out"; "find", not "figure out"; "finish", not "wrap up".
- **Short sentences.** One idea, one clause where possible. The ~35-word cap further down is a
  ceiling for every language; for English written for non-native readers, aim well under it.
- **Active voice.** "The app sends one push after 24 hours", not "A push will be sent out after a
  24-hour window has elapsed".
- **No contractions.** "We are", "cannot", "will not" — not "we're", "can't", "won't".
- **No double negatives.** Say the positive thing directly: "we can finish by Friday", not
  "nothing we can't finish by Friday".
- **One word for one thing.** If it's "user" in the first paragraph, it stays "user" — not
  "customer", then "player", then "learner" to avoid repetition. A non-native reader takes a new
  word to mean a new thing.
- **No filler.** "Leverage", "robust", "seamless", "drive", "unlock", "empower" say nothing a
  plain verb doesn't.

The example a team member gave, which shows most of these at once:

> Native reader: "We're running a bit behind schedule, but nothing we can't catch up on by Friday."
>
> Non-native reader: "We are a little late. We can finish the work by Friday."

Shorter sentences, no idioms ("running behind", "catch up"), simpler words, one idea per
sentence — and, less obviously, no contraction and no double negative.

The same thing in a PRD:

> ❌ We'll leverage the existing streak loop to drive a seamless recovery experience that moves
>    the needle on D30.
>
> ✅ We reuse the existing streak job. If a user misses one day, the app keeps their streak. We
>    expect D30 retention to rise from 41% to 50%.

## Names of real things stay verbatim

An event name, an Amplitude property, a Jira status, a file name, a REQ-ID is a **label in a
system**, not a phrase to translate. Keep it exactly as it appears there, and say where it lives:

> Event `subscription_started` trong Amplitude (project Smart Printer) — không phải
> `purchase_completed`, cái đó chỉ bắn khi thanh toán một lần.

## Length and shape

- One idea per sentence. Nothing over ~35 words.
- Lead with the answer, then the reasoning. A PM reading three lines should already have the point.
- A table when comparing things; prose when explaining why. Not prose pretending to be a table.
- No metaphor that stops working in translation.

## Don't over-explain to someone who already knows

The PM asking "ARPPU tháng này bao nhiêu" does not need ARPPU defined. Explanation is for terms
*this* PM hasn't used in the conversation, not for every term in the answer. Over-explaining reads
as condescension and buries the answer.
