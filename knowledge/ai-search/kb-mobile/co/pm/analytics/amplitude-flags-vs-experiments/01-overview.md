# Amplitude - Feature Flags vs Experiments — Overview

> **Hướng dẫn · Công ty · v1.0 · final · 2026-09-03 · phần 1/3**
> Tóm tắt: So sánh Feature Flag ('Ship it safely': kiểm soát ai thấy tính năng, không phân tích thống kê) với Experiment ('Prove it works': control group, randomized assignment, metric, declare winner). Nêu khi nào dùng flag (gradual rollout, kill switch, beta access), giải thích Remote và Local evaluation, và cách kết hợp: chạy Experiment, declare winner, graduate sang Flag rồi giữ làm kill switch.
> Nguồn: pm-assistant-mcp@76c074e (snapshot) · Owner: anh Thiện

> **Fetched from Confluence 2026-09-03**, space `PM`, page `1456111657`, author Truc Tran. Lives in the "Amplitude" folder under Team Playbooks.

## Overview

|  | Feature Flags | Experiments |
| --- | --- | --- |
| **Primary purpose** | Control feature rollout | Measure causal impact of a change |
| **Has control group** | Optional | Required |
| **Statistical analysis** | ❌ | ✅ (p-value, confidence interval) |
| **Randomized assignment** | Optional | Required |
| **Metrics/goals defined** | ❌ | ✅ |
| **Winner declaration** | ❌ | ✅ |
| **Typical duration** | Indefinite | Fixed (until significance reached) |

> \[!tip\] Core distinction **Feature Flag** → "Ship it safely" **Experiment** → "Prove it works"

---
