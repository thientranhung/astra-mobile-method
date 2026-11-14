# Amplitude Feature Flags vs Firebase Remote Config — What they both do; Similarities; Differences

> **Hướng dẫn · Công ty · v1.0 · final · 2026-09-03 · phần 1/2**
> Tóm tắt: So sánh Firebase Remote Config (broadcast một giá trị cho mọi user) với Amplitude Feature Flags (gán theo từng user, target bằng cohorts và behavioral segments), và hướng dẫn chuyển: liệt kê Remote Config key, gom vào một flag có payload theo variant, rồi chuyển paywall, target theo country hoặc A/B test trên Amplitude. Dev thay Firebase fetch bằng Amplitude Experiment SDK một lần và đặt Paywall A làm fallback.
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

> **Fetched from Confluence 2026-09-03**, space `PM`, page `1456373835`, author Truc Tran. Lives in the "Amplitude" folder under Team Playbooks.

## What they both do

Both tools let you control app behavior remotely without a new app release. You can turn features on/off, change content, switch paywalls, adjust trial durations — all from a dashboard, instantly.

## Similarities

* Change app behavior without deploying a new app version
* Instant rollback if something goes wrong
* Target by country, app version, platform
* No code change needed after initial setup

## Differences

|  | Firebase Remote Config | Amplitude Feature Flags |
| --- | --- | --- |
| **How it works** | One config value for all users — you change it, everyone gets it | Per-user assignment — different users can see different variants simultaneously |
| **Targeting** | Country, app version, user property | Country, app version, user property, Amplitude cohorts, behavioral segments |
| **Kill switch** | ✅ | ✅ |
| **Rollout %** | ✅ | ✅ |

**Core difference**
 Firebase Remote Config → broadcast to everyone ("change this for all users")
 Amplitude Feature Flag → per-user ("show this to these users, that to those users")
