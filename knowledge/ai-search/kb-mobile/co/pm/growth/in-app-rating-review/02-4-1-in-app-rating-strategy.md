# In-app Rating And Review — 4.1 In-app Rating Strategy; **4.1.1 The Rating Flow**; With Pre-rating popup; Without Pre-rating popup; 4.1.2 Timing; Onboarding (Wow / Aha Moment); Aha Moment After Core Feature Experience

> **Playbook · Công ty · v1.0 · final · 2026-09-03 · phần 2/6**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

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
