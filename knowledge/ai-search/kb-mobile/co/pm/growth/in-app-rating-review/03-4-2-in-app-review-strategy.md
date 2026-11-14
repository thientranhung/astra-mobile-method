# In-app Rating And Review — 4.2 In-app Review Strategy; **5. Review Management Strategy**; **4.2.1 The Prompt Flow**; 4.2.2 Timing; After Experiencing Core App Features; Returning / Habit Users

> **Playbook · Công ty · v1.0 · final · 2026-09-03 · phần 3/6**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

## 4.2 In-app Review Strategy

In-app review is a custom-built prompt that asks satisfied users to write a text review on the App Store or Play Store. Unlike the native rating dialog, this prompt is fully under our control, it can be designed, timed, and worded to maximise both the probability of a review being written and the quality (star rating + sentiment) of that review.

✍️ Principle:  Only ask users who have already demonstrated satisfaction to write a review. A custom prompt reaching a high-sentiment user converts at far higher rates than a generic pop-up, and every written review compounds visibility and social proof in store algorithms.

### **4.2.1 The Prompt Flow**

| **01** | **Custom Review Prompt** A branded, full-screen or bottom-sheet prompt appears at a high-sentiment moment. Copy example: 'You're on a roll! Would you take 60 seconds to share your experience on the App Store? It helps other drivers find us.' Primary CTA: 'Write a Review →'. Secondary: 'Maybe Later'. |
| --- | --- |
| **02** | **Deep Link to Store Review Form** On primary CTA tap, immediately open the store's native review composer (iOS: itms-apps://... with action=write-review parameter; Android: Play Store intent with review overlay). Do not go to the store listing home page, go directly to the review form. |

### 4.2.2 Timing

Place in-app rating triggers to maximize user excitement. Prioritize placements from higher excitement to lower excitement.

#### After Experiencing Core App Features

🎯 When:  Show the review prompt after the user has completed an experience that represents the full depth of app's value.

#### Returning / Habit Users

🎯 When:  Habit users  those who return to the app regularly over multiple sessions, represent the highest-satisfaction segment. They have proven the app works for them through repeated behaviour. Their reviews are also more credible and detailed because they reflect real sustained use.

For returning users, personalise the review prompt copy with their progress data to increase conversion

Example:

"You've studied with myDMV for 7 days in a row and answered 142 questions. That's impressive dedication! Would you spend 60 seconds telling others about your experience?"

## **5. Review Management Strategy**

Responding well to every review  (both positive and negative) directly affects store ranking, user retention. This section defines the response framework, SLA, and escalation process.
