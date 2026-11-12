# Amplitude - Feature Flags Setup Instruction

> **Fetched from Confluence 2026-09-03**, space `PM`, page `1458864151`, author Truc Tran. Lives in the "Amplitude" folder under Team Playbooks.

This guide covers how to set up a Feature Flag in Amplitude from scratch — from prerequisites to managing an active flag.

## Prerequisites

* **Deployments**: Same deployments used for Experiments (`API key, ios`, `android`) apply here. No separate setup needed if already done.
* **SDK**: Experiment SDK must be initialized alongside Amplitude Analytics SDK.
* **Evaluation mode decision**: Decide Remote or Local before creating the flag (see Step 3).
* **Implementation**: Draft the new variants (if having) and handle to the developers before building a new version.

## Step 1. Create the Flag

Select **Feature Flag** and fill in the following fields:

| Field | Description | Required |
| --- | --- | --- |
| **Name** | Human-readable label for future reference | ✅ |
| **Project** | Which Amplitude project this flag lives in | ✅ |
| **Key** | Code identifier used in SDK. Auto-generated from name, editable until flag is activated. Locked once turned on. | Auto |
| **Evaluation Mode** | Remote or Local (see Step 3) | ✅ |
| **Bucketing Unit** | User (default) or Group (e.g. company ID, city) | Optional |

## Step 2. Key Naming Convention

```
{app}-{area}-{platform (optional)}

dmv-paywall-id
print-paywall-id-aos
print-paywall-offer-aos
print-onboarding-id-aos
```

**Rules:** Lowercase with hyphens only. Describe what is controlled, not the state (not `dmv_paywall_enabled`). Always prefix with app name. No `on`/`off` in the key — that is what variants are for.

## Step 3. Evaluation Mode

|  | Remote | Local |
| --- | --- | --- |
| **Evaluation runs on** | Amplitude servers | Client device |
| **Network call** | ✅ on first fetch, cached after | ❌ rules downloaded once at startup |
| **Targeting** | Full: cohorts, user properties, country, behavioral segments | Limited: device ID, app version, platform, country |
| **Real-time rule updates** | ✅ immediate | ⚠️ periodic sync only |
| **Best for** | User-level personalization, paywall control, country targeting | Flags checked on every render, performance-sensitive cases |

For paywall switching and country-based targeting, always use **Remote**.

## Step 4. Define Variants

Naming Convention

```
{app}_{area}_{variant}

-- onboarding
{app}_ob_{description}
Example: dmv_ob_original

-- paywall
{app}_pw_{layout}_{plan count}_{description (optional)}
Example: print_pw_toggle_2 (flexible price), print_pw_toggle_2_year3999 (hardcode price)
print_pw_offer_1_lastchance

-- pricing
{app}_pricing_{}
-- limit
{app}_limit_{description (optional)}
Example: dmv_limit_1, print_limit_scan_button
```

Every flag needs at least two variants: `control` (off/default) and one or more active variants.

Control/Variant key Convention

| Rule | Detail |
| --- | --- |
| **Control/Variant key/name** | Lowercase hyphenated, identical to name  |
| **Payload** | Optional JSON config: use when the variant controls multiple values at once |

**Example:** `print-paywall-id-ios`

| Variant | Name | Key | Payload |
| --- | --- | --- | --- |
| Default | `print_pw_toggle_2_year3999` | `print_pw_toggle_2_year3999` | `{"paywall_id_android": "print_pw_toggle_2_year3999"}` |
| Active | `print_pw_toggle_2_year4999` | `print_pw_toggle_2_year4999` | `{"paywall_id_android": "print_pw_toggle_2_year4999"}` |
| Active | `print_pw_toggle_2_year5999` | `print_pw_toggle_2_year4999` | `{"paywall_id_android": "print_pw_toggle_2_year5999"}` |

## Step 5. Targeting Rules

Control which users receive which variant:

| Option | Use when |
| --- | --- |
| **All users** | Global switch: everyone gets the same variant |
| **Country** | Show different paywalls by market (e.g. VN vs US) |
| **Platform** | iOS only or Android only |
| **Cohort** | Target users who churned, users on trial, internal beta team |
| **User property** | Target by `access_level`, `subscription_status`, etc. |

Rules are evaluated **top to bottom**: the first matching rule wins. Put more specific rules above general ones.

## Step 6. Rollout %

Within each targeting rule, set a rollout percentage:

* **100%**: all users matching the rule get this variant (standard switch)
* **10–50%**: gradual rollout to reduce risk before going to 100%
* **0%**: effectively turns the variant off without deleting it

Rollout % is not an A/B test: there is no statistical analysis. If you need to measure impact, convert the flag into an Experiment instead.

## Step 7. Activate the Flag

Once targeting and variants are configured, toggle the flag **On**. The key locks at this point and cannot be changed.

Always test in your staging/dev project before activating in production.

## Step 8. Managing an Active Flag

| Action | How |
| --- | --- |
| Switch all users to a new variant | Set current variant to 0%, new variant to 100% |
| Kill switch: instant disable | Set all variants to 0%, or toggle flag Off |
| Add a new country rule | Add targeting rule above the default rule |
| Gradually expand rollout | Increase rollout % incrementally (10% then 50% then 100%) |
| Graduate to Experiment | Clone the flag as an Experiment, add primary metric and guardrails |
