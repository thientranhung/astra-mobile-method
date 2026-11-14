# Amplitude - Feature Flags Setup Instruction — Step 4. Define Variants; Step 5. Targeting Rules; Step 6. Rollout %; Step 7. Activate the Flag

> **Hướng dẫn · Công ty · v1.0 · final · 2026-09-03 · phần 2/3**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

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
