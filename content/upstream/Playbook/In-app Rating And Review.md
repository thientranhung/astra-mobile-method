# [Playbook] In-app Rating And Review

> **Fetched from Confluence 2026-09-03**, space `PM`, page `1363804316`, author Minh Ho.

# 1. Goal

This playbook defines how to maximize in-app star ratings and motivates users to leave written reviews on the App Store and Play Store.

# 2. When to use this playbook

Product manager use this playbook when

* Before launching an app
* Improve store rating
* Maximize 4 - 5 star ratings
* Maximize positive user reviews

# 3. Strategic objectives

* Increase the volume of 4-5 star reviews on both the App Store and Play Store.
* Improve the store rating average above 4.5 stars
* Build a structured system for capturing and acting on user feedback.
* Achieve 100% developer response coverage on all new reviews within 7 days.
* Reduce negative review volume by resolving top complaint drivers.

# **4. Overall In-App Rating & Review Goals**

The strategy separates two distinct objectives that are often conflated.

In-app rating maximises the volume and speed of star-rating submissions through the OS-native dialog.

In-app review motivates users who are already satisfied to go further and write a public, text-based review on the App Store or Play Store.

Both are necessary but require different triggers, UX, and success metrics.

|  | **In-App Rating** | **In-App Review** |
| --- | --- | --- |
| **Objective** | Maximise volume & speed of star-rating submissions | Motivate satisfied users to write a public text review |
| **Mechanism** | Pre-rating popup → OS native dialog (SKStoreReviewRequest / In-App Review API) | Custom branded prompt → deep-links to App Store / Play Store review form |
| **Primary KPI** | Store rating average; rating submission rate | Monthly written review count; % 4-5 star written reviews |
| **Frequency control** | OS-enforced cap (iOS: 3×/year). | Fully custom. Show multiple times along the user core-app experience |

## 4.1 In-app Rating Strategy

The goal is to surface the native star-rating dialog to as many engaged users as possible, as early as possible, without creating friction. Because Apple limits the dialog to 3 showings per year per device, every impression must count. A pre-rating sentiment filter ensures only users in a positive emotional state reach the OS dialog.

⭐ Principle:  Strike when sentiment is highest. The two best windows are (1) the moment a user first experiences genuine value, their Wow/Aha moment, and (2) after they have deeply engaged with the app's core features. Both are defined by emotional peak, not arbitrary time elapsed.

### **4.1.1 The Rating Flow**

#### With Pre-rating popup

The same three-step flow applies at both timing windows:

| **01** | **Pre-Rating Popup (Custom)** A branded, in-house popup asks: 'Is this app helping you prepare for your test?' with primary CTA 'Yes, it's really helpful!' and a secondary 'Close' / 'Not really' option. Show with a 2-second entry delay after the trigger event fires. |
| --- | --- |
| **02** | **Sentiment Gate** If the user taps the positive CTA → proceed to Step 03. If the user taps Close/Not really → dismiss silently. Log the negative signal for product insight but do NOT show the native dialog. Optionally show a feedback prompt instead. |
| **03** | **OS Native Rating Dialog** Trigger SKStoreReviewRequest (iOS) or the In-App Review API (Android) 2 seconds after the positive CTA tap. The OS controls the dialog display; it may be suppressed if the user has already rated recently. |

#### Without Pre-rating popup

Trigger SKStoreReviewRequest (iOS) or the In-App Review API (Android) 2 seconds after the qualifying in‑app action . The OS controls the dialog display; it may be suppressed if the user has already rated recently.

### 4.1.2 Timing

Place in-app rating triggers to maximize user reach. Prioritize placements from higher reach to lower reach.

#### Onboarding (Wow / Aha Moment)

🎯 When:  Trigger during the user's first meaningful success in the app, the moment they experience the core value for the first time. This is the highest-sentiment window in the user lifecycle and should be prioritised above all other timing options.

#### Aha Moment After Core Feature Experience

🎯 When:  Trigger after the user has experienced the app's most differentiated features, particularly AI tutoring, and after they have accumulated enough repetition to feel confident. This window targets returning users whose sentiment is built on real progress.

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

### **5.1  Core Response Principles**

* **Respond to every review, without exception.** A review that receives no response signals indifference. Even a brief, warm acknowledgment of a 5-star review improves brand trust.
* **Personalize, don't template-paste.** Mention the specific feature, issue, or state the user named. Generic responses feel automated and reduce credibility.
* **Own bugs and errors immediately.** Never deflect or minimize. Acknowledge, apologize, and give a concrete next step (email contact or fix ETA).
* **Use reviews as a product backlog signal.** Tag every review by theme (content accuracy, ads, UI bug, paywall, feature request) and route to the relevant PM weekly.
* **Never incentivize reviews.** Offering rewards for reviews violates App Store and Play Store guidelines. The review prompt copy must be neutral and voluntary.

### **5.2  Response Templates**

#### **Template A, Positive Review (No Actionable Feedback)**

Use for: 4-5 star reviews that express general satisfaction.

| **💬 Template A:**  Hi \[Name\], thank you so much, this made our day! We're really glad myDMV is helping you prepare with confidence. If you ever have suggestions, we'd love to hear them at support@kainsuite.com. Good luck on your test!, The myDMV Team |
| --- |

#### **Template B, Positive Review with Feature Request**

Use for: 4-5 star reviews that mention a specific request or improvement.

| **💬 Template B:**  Hi \[Name\], thank you for the kind words and for the suggestion about \[FEATURE REQUEST\]! We've passed this along to our product team, it's exactly the kind of feedback that shapes our roadmap. Keep an eye on updates. Any questions? support@kainsuite.com., The myDMV Team |
| --- |

#### **Template C, Bug or Technical Issue**

Use for: 1-3 star reviews citing a specific bug (e.g., text cutoff, scroll failure, purchase error).

| **💬 Template C:**  Hi \[Name\], we're genuinely sorry about the issue with \[ISSUE\]. This is not the experience we want you to have. Our team is actively working on a fix. Please email support@kainsuite.com with your device model and OS version so we can prioritize and follow up with you directly. Thank you for your patience., The myDMV Team |
| --- |

#### **Template D, Content Accuracy Complaint**

Use for: Reviews citing wrong answer keys, incorrect explanations, or wrong state content.

| **💬 Template D:**  Hi \[Name\], thank you for flagging this, for a test prep app, accuracy is everything and we take this very seriously. Please email support@kainsuite.com with the specific question, your state, and the answer shown, and our content team will review and correct it immediately. We truly appreciate you helping us improve., The myDMV Team |
| --- |

#### **Template E, Subscription or Purchase Issue**

Use for: Reviews citing billing, access problems, or the ad-free purchase bug.

| **💬 Template E:**  Hi \[Name\], we sincerely apologize for the issue with your subscription/purchase. This should not happen and we want to make it right. Please contact support@kainsuite.com with your purchase receipt and we will resolve this for you promptly., The myDMV Team |
| --- |

#### **Template F, Inappropriate Content Report**

Use for: Any review flagging content that is inappropriate, especially in the context of a minor-focused app.

| **💬 Template F:**  Hi \[Name\], thank you for bringing this to our attention. This is taken very seriously and has been escalated to our content team immediately. We are committed to providing a safe, appropriate learning environment for all users. Please email support@kainsuite.com with details if you wish to follow up directly., The myDMV Team |
| --- |

### **5.3  Response SLA & Ownership**

| **Review Type** | **Response SLA** | **Owner** |
| --- | --- | --- |
| 1-star, critical bug, content error, or inappropriate content | Within 4 hours | PM |
| 1-2 star, general complaint or billing issue | Within 24 hours | UA/Support Team |
| 3-star, mixed or neutral feedback | Within 48 hours | UA/Support Team |
| 4-5 star, positive (no issue) | Within 7 days | UA/Support Team |
| 4-5 star with feature request | Within 7 days, tagged to PM | UA/PM |

### **5.4  Weekly Review Triage Process**

1. Every Monday: pull all new reviews from App Store Connect and Google Play Console since the previous Monday.
2. Tag each review by theme: Content Accuracy | Ads/Purchase | UI Bug | Feature Request | General Positive | Inappropriate Content.
3. Escalate any P0 tag (Content Accuracy, Inappropriate Content, Billing Bug) to the PM before responding.
4. Respond to all unaddressed reviews within the SLA defined in Section 4.3, using templates as a starting point, personalize for each review.
5. Log theme tag counts in the weekly product metrics dashboard. Spikes in any theme signal an active issue.
6. Every month: report the 'unanswered review backlog' count to leadership. Target: 0 reviews older than 7 days without a response.
