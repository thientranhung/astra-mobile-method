# Amplitude - Experiment Setup Instruction — Step 2: Key & Variant Naming Convention; Experiment Key; Variant Name & Key

> **Hướng dẫn · Công ty · v1.0 · final · 2026-09-03 · phần 2/4**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

## Step 2: Key & Variant Naming Convention

### Experiment Key

The key is the identifier used in code to fetch the variant. Follow this convention:

```
{product key}-{area}-{platform (optional)}-experiment}
```

| Segment | Example values |
| --- | --- |
| `{product key}` | `dmv`, `print`, `carkey` |
| `{area}` | `paywall`, `onboarding`, `pricing` |
| `{platform}` | `ios, android` |

**Examples:**

```
dmv-paywall-layout-experiment / dmv-paywall-layout-ios-experiment
dmv-pricing-experiment
dmv-onboarding-experiment
print-paywall-offer-ios-experiment
print-paywall-layout-aos-experiment
```

Lowercase and hyphens only. Describe what changed, not the expected outcome — avoid "new", "improved", "better". Always prefix with app name. Re-run the same type of experiment with new variants to prevent from creating multiple experiment feature flags.

### Variant Name & Key

Variant names and keys must describe exactly what is being tested — not generic labels like "treatment" or "variant-1".

| Rule | Detail |
| --- | --- |
| **Name, Key** | Lowercase, identical (e.g. `dmv_ob_original`, `dmv_pricing_799monthly`) |

**Examples by experiment:**

| Experiment Key | Variant | Name, Key |
| --- | --- | --- |
| `dmv-pricing-experiment` | Control | `dmv_pricing_month599_year4999` |
| Treatment | `dmv_pricing_month699_year3999` |
| `dmv-onboarding-experiemnt` | Control | `dmv_ob_original` |
| Treatment | `dmv_ob_long_survey` |
| `print-paywall-layout-experiemnt` | Control | `print_pw_toggle_2_reminder` |
| Treatment | `print_pw_toggle_2_default` |
