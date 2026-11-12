# Product Index & Naming Convention

> **Transcribed from `Inside Product Naming Convention.pdf` on 2026-08-25.** The original is
> kept alongside as `.pdf.original`.
>
> The whole document is two tables. Extraction produced 406 words under three headings, with
> the rows flattened into prose — searchable in principle, unusable in practice for looking up
> a single product's key. Transcribed here as real markdown tables, one heading per section.

## PRODUCT INDEX

*(Lead-in added by the transcription so this section has text to match on; a bare table
embeds poorly and a short query like "KeyConnect product key" missed it.)*

The canonical list of every app in the portfolio and its **product key** — the short code that
appears in Jira workspace keys, Firebase project names, Slack channels, Amplitude project
names and product IDs. Look a product up here before inventing an identifier for it. Apps
include Smart Printer, KeyConnect, myDMV, Drone Controller v4 and v5, Fax, Camera Detector,
Route Planner and Kegel Training.

| Product Full Name (App Store, Play) | Product Name | Product Key |
|---|---|---|
| Smart Printer & Scan App | Smart Printer | PRINT / print |
| KeyConnect Digital Car Key | KeyConnect | CARKEY / carkey |
| myDMV DMV Learning | myDMV | DMV / dmv |
| LedRemote LED light controller | Led Remote | LED / led |
| Findspy Hidden Camera Detector | Camera Detector | SPYCAM / spycam |
| DVSA Learning | DVSA Learning | DVSA / dvsa |
| Skinfit Skincare Scanner | Skincare Scanner | SKINSCAN / skinscan |
| Snapcards Business Card Maker | Business Card Maker | BIZCARD / bizcard |
| Snapboards Business Keyboard | Business Keyboard | BIZBOARD / bizboard |
| SunRay Tanning Planner | Tanning Planner | TANNING / tanning |
| StyleFit Personal AI Stylist | AI Stylist | STYLIST / stylist |
| Landmap Property Line Finder | Property Finder | PROP / prop |
| enRoute Route Planner | Route Planner | ROUTE / route |
| FaxGo Send & Receive Fax | Fax | FAX / fax |
| MathGPT Math Solver & Homework | Math Solver | MATH / math |
| Lightning Tracker Radar Map | Lightning Tracker | LNGTRACK / lngtrack |
| CallProtect Spam Call Blocker | Call Protect | CALLERID / callerid |
| Drone Controller v4 | Drone v4 | DRONE4 / drone4 |
| Drone Controller v5 | Drone v5 | DRONE5 / drone5 |
| Capy Self-care Pet & Planner | Capy Planner | SELFCARE / selfcare |
| AI Note Taker - Noteleap AI | AI Note Taker | NOTETAKE / notetake |
| Chewy Food Calorie Tracker | Calorie Tracker | CALTRACK / caltrack |
| Kegel Prime Kegel Training | Kegel Training | KEGEL / kegel |
| DroneWX Drone Weather Forecast | UAV Weather | UAV / uav |
| Human Design Master | Human Design | HMDESIGN / hmdesign |
| Authenticator App - SafeID | Authenticator | AUTH / auth |
| Compello | Compello | COMPELLO / compello |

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
