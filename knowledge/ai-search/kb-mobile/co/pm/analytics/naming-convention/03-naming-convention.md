# Product Index & Naming Convention — NAMING CONVENTION; Product ID format

> **Playbook · Công ty · v1.0 · final · 2026-08-25 · phần 3/3**
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

## NAMING CONVENTION

*(Lead-in added by the transcription, same reason as above.)*

How the product key and product name are used in each platform: what to call a Jira workspace
and its key, how Firebase projects are named per platform, the Slack channel naming for
development and for PM & Growth, the document prefix, and Amplitude project names for staging
and production.

| Usage in Platform | Format | Example |
|---|---|---|
| Workspace Name in Jira, Confluence | Product Name | Smart Printer, MyDMV, KeyConnect |
| **Workspace Key** in Jira Workspace — Development | `PRODUCT_KEY + 0` | PRINT0, DMV0, CARKEY0 |
| **Workspace Key** in Jira Workspace — PM & Growth | `PRODUCT_KEY + 1` | PRINT1, DMV1, CARKEY1 |
| Firebase Project Name (iOS) | `product-name-ios` | smart-printer-ios, keyconnect-ios |
| Firebase Project Name (Android) | `product-name-aos` | smart-printer-aos, keyconnect-aos |
| Firebase Project Name (Web) | `product-name-web` | smart-printer-web, keyconnect-web |
| Document Prefix | `Product Name \| Document Name` | myDMV \| Data taxonomy |
| Slack Channel (Development) | `product-name-dev` | smart-printer-dev, mydmv-dev, keyconnect-dev |
| Slack Channel (PM & Growth) | `product-name-pm-growth` | smart-printer-pm-growth, mydmv-pm-growth, keyconnect-pm-growth |
| Amplitude Project Name (iOS + Android + Web) | `[Product Name] Staging` / `[Product Name] Production` | myDMV Staging, myDMV Production |

## Product ID format

**Subscription**

```
{product_key}_{tier}_{price}_{duration}_{trial duration}_{introductory price}
```

Examples:

- `dmv_1999_1w_0d`
- `print_photo_999_1w_3d`
- `print_doc_999_1w_3d`

**Consumable, Non-consumable, One-time purchase**

```
{product_key}_{type}_{price}_{description}
```

Examples:

- Consumable: `dmv_cons_399_coins100`
- Non-consumable: `dmv_noncons_999_noads`
- One-time purchase: `dmv_otp_5999_lifetime`, `dmv_otp_2999_upgrade`
