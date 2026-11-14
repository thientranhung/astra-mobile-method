# Mobile PM Assistant — Hướng Dẫn Đầy Đủ

> **Phiên bản:** mobile-pm 1.6.8 · pm-assistant-mcp 1.38.2 · cập nhật 14/10/2026. Bản này thay toàn bộ hướng dẫn cũ: mô tả đủ 36 skill và 1 command, 32 tool, cách manifest hoạt động, quy tắc đọc số liệu, và các lỗi đã gặp trên app thật.

> **Không làm kỹ thuật?** Đọc *PM-Assistant-Use-Cases.md* (cùng thư mục): chỉ có tình huống → gõ gì → nhận gì, không có bước cài đặt.

## Mục lục

1. Giới thiệu — hai mảnh, một câu lệnh chạy thế nào, 7 stage
2. Cài đặt — binary, plugin, kiểm tra, cập nhật, GA4, App Store Connect
3. Thiết lập từng app — Project, `/astra-mobile-project-init`, manifest và quy ước của nó
4. Connectors — category thay vì sản phẩm, quy tắc khi chưa kết nối
5. Knowledge base — hai lớp, 23 tài liệu, đồng bộ
6. Skills — bảng chọn skill theo tình huống, rồi 36 skill + 1 command theo stage
7. Đọc output thế nào — quy tắc bằng chứng
8. Nhịp làm việc — thứ hai, hàng tuần, theo experiment, hàng tháng, trước build, ngày release
9. Troubleshooting
10. FAQ
11. Tóm tắt 1 phút

---

# 1. Giới thiệu

## Mobile PM Assistant là gì?

Một bộ công cụ chạy trong Claude Desktop cho Product Manager làm mobile app. Bạn gõ tiếng Việt hoặc tiếng Anh, Claude chọn đúng skill, đọc bối cảnh app từ manifest, gọi analytics / tracker / knowledge base qua connector, và trả về output có cấu trúc, có link tới từng truy vấn đã tạo ra số.

Nó không thay PM quyết định. Nó làm phần đo, tra, đối chiếu, và nói rõ chỗ nào chưa đo được.

## Hai mảnh

| Mảnh | Chứa gì | Cài ở đâu |
|---|---|---|
| **Plugin `mobile-pm`** | 36 skill + 1 command (prompt, không phải code), `CONNECTORS.md`, `EVIDENCE.md`, `MEASURING-REVENUE.md`, `.mcp.json` tham chiếu các server | Claude Desktop → Plugins, từ marketplace GitLab |
| **Binary `pm-assistant`** | MCP server Python: 32 tool (15 PM + 5 GA4 + 12 App Store Connect) và knowledge base ChromaDB có sẵn 24 tài liệu | `uv tool install`, chạy local |
| **Connectors** | Amplitude, BigQuery, Atlassian, Figma, Slack, AppsFlyer… do bạn bật trong Settings | Claude Desktop → Settings → Connectors |

Plugin và binary là hai repo, phát hành độc lập, nối với nhau bằng schema của manifest và danh sách tool. Guide này ghi cả hai version ở đầu vì một số tính năng cần cả hai đủ mới.

## Một câu lệnh chạy thế nào

1. Bạn gõ `/astra-mobile-weekly-report` trong Project của app.
2. Skill gọi `get_project_context` để lấy manifest của app: Amplitude project id, BigQuery dataset, Figma flow, team, baseline.
3. Skill gọi connector theo **category**: `~~product analytics` cho hành vi trong app, `~~attribution` cho install và campaign, `~~project tracker` cho việc đã ship.
4. Output ra kèm link truy vấn cho mỗi con số, hoặc nhãn *assumed* nếu là giả định.
5. Điều skill học được về app (một control không có traffic, một bảng đang rebuild, một baseline vừa đo) được **ghi lại vào manifest** qua `update_project_context`, để skill sau không phải tìm lại.

Bước 5 là chỗ nhiều run làm sai nhất. Xem mục 7.

## PM Workflow 7 stage và skill tương ứng

| Stage | Câu hỏi | Skill |
|---|---|---|
| 1. Discovery | Thị trường có gì, gap ở đâu | `/astra-mobile-opportunity-map` |
| 2. Triage | Ý tưởng này đáng đào sâu không | `/astra-mobile-triage-brief`, `/astra-mobile-idea-evaluation` |
| 3. Strategy | Bán cho ai, khác gì, kênh nào | `/astra-mobile-growth-strategy-canvas`, `/astra-mobile-competitive-brief`, `/astra-mobile-synthesize-research`, `/astra-mobile-user-persona` |
| 4. Investment gate | Có ra ARR không, có đáng đặt cược một quý không | `/astra-mobile-lean-business-case`, `/astra-mobile-build-metric-tree`, `/astra-mobile-write-bet` |
| 5. Go-to-market | Kênh, giá, loop | `/astra-mobile-growth-strategy-canvas` (phần sau), `/astra-mobile-diagnose-acquisition` |
| 6. Spec & build | Làm gì, đo gì, hỏng kiểu gì | `/astra-mobile-write-bet`, `/astra-mobile-write-experiment`, `/astra-mobile-write-prd`, `/astra-mobile-pre-mortem`, `/astra-mobile-data-taxonomy`, `/astra-mobile-sprint-planning`, `/astra-mobile-roadmap-update` |
| 7. Measure & iterate | Đã chạy thì sao | `/astra-mobile-weekly-report`, `/astra-mobile-metrics-review`, `/astra-mobile-metric-investigation`, `/astra-mobile-experiment-analysis`, `/astra-mobile-ab-test-analysis`, `/astra-mobile-activation-audit`, `/astra-mobile-retention-deep-dive`, `/astra-mobile-feature-health-check`, `/astra-mobile-diagnose-monetization`, `/astra-mobile-campaign-audit`, `/astra-mobile-app-review-analysis`, `/astra-mobile-aso-keywords`, `/astra-mobile-outcome-breakdown`, `/astra-mobile-release-notes`, `/astra-mobile-stakeholder-update` |

Xuyên suốt: `/astra-mobile-project-init`, `/astraler-knowledge-search`, `/astra-mobile-audit-skills`, `/astra-mobile-first-product-analysis`, `/astra-mobile-brainstorm`.

---

# 2. Cài đặt

## Yêu cầu

- Claude Desktop (macOS hoặc Windows) với gói có Projects và Plugins
- Python 3.12+ và [uv](https://docs.astral.sh/uv/) (`curl -LsSf https://astral.sh/uv/install.sh | sh`)
- Quyền truy cập GitLab tới hai repo (public hoặc có PAT)

## Bước 1 — Cài binary `pm-assistant`

```bash
uv tool install "git+https://gitlab.com/hunghoang/pm-assistant-mcp.git"
```

Có SSH: `uv tool install "git+ssh://git@gitlab.com/hunghoang/pm-assistant-mcp.git"`. Cài xong có hai lệnh: `pm-assistant` (server) và `pm-assistant-install` (nối vào main chat, tuỳ chọn).

### (Tuỳ chọn) Wire vào main chat

Plugin đã tham chiếu `pm-assistant` trong `.mcp.json`, nên trong Cowork Project không cần làm gì. Nếu muốn dùng các tool cả ở chat thường: chạy `pm-assistant-install`, nó ghi block `pm-assistant` vào config MCP của Desktop.

### (Tuỳ chọn) GA4 auth

Chỉ cần khi dùng GA4 tool. Acquisition đã chuyển sang `~~attribution`; GA4 chỉ còn là nguồn thứ ba của `/astra-mobile-first-product-analysis`. Xem `docs/GA4-SETUP.md`; bản nhanh cho teammate là `docs/GA4-QUICKSTART.md` (service account key dùng chung, không cần `gcloud login`).

### (Tuỳ chọn) App Store Connect key — cho review, phân tích store, sales và cập nhật store text

**Vì sao cần:** Apple không cho đọc review qua API nếu không ký request bằng **team API key** của App Store Connect. Key gắn với *team* chứ không gắn với app, nên chỉ thấy app của team đã cấp nó. Không có key, `/astra-mobile-app-review-analysis` vẫn chạy được bằng RSS công khai (iOS, ~50 review/trang) hoặc CSV export; các tool phân tích, sales và ghi store thì bắt buộc phải có key.

**Role theo từng nhóm tool** — một key có thể mang nhiều role:

- Đọc review và rating: **Admin, App Manager hoặc Customer Support**.
- Analytics Reports và Sales Reports: **Admin, Sales and Reports hoặc Finance**.
- Trả lời review (`respond_to_app_store_review`, `delete_app_store_review_response`): **Admin, App Manager hoặc Customer Support**.
- Sửa store text (`update_app_store_metadata`): **App Manager hoặc Admin**.

Đừng đưa PM một key Admin toàn quyền. Key của team (Sales and Reports + Customer Support + App Manager) đủ cho mọi tool.

**Nếu team đã có key chung (cách thường dùng):**

1. Nhận tin nhắn riêng (DM, 1Password) từ người quản lý key, gồm Key ID, Issuer ID, vendor number và file `AuthKey_<KeyID>.p8` đính kèm.
2. Lưu file đính kèm. Để trong Downloads cũng được.
3. Chạy `/astra-mobile-project-init <app>`, hoặc gõ "cài key App Store Connect" rồi dán nội dung tin nhắn. Claude tự gọi `configure_app_store_connect`, tool tự tìm file trong Downloads, Desktop hoặc Documents, kiểm tra với Apple rồi chép file vào `~/.claude-pm-data/` (chỉ bạn đọc được). Xong thì xoá file trong Downloads.

Không cần gõ lệnh Terminal hay đường dẫn file. Không dán nội dung file `.p8` vào chat.

**Mẫu tin nhắn cho người quản lý key** (gửi riêng từng PM, đính kèm file `.p8`):

```
Key App Store Connect cho mobile-pm:
Key ID: <KeyID>
Issuer ID: <IssuerID>
Vendor number: <vendor number>
File đính kèm: AuthKey_<KeyID>.p8 — lưu lại, rồi trong Claude gõ "cài key App Store Connect" và dán tin nhắn này.
```

**Lấy key ở đâu** (một lần, ~2 phút):

1. Đăng nhập [App Store Connect](https://appstoreconnect.apple.com) bằng tài khoản thuộc team sở hữu app.
2. **Users and Access → Integrations → Team Keys → nút "+"** (Generate API Key).
3. Đặt tên, chọn các role cần dùng (xem danh sách ở trên), ví dụ **Sales and Reports**, **Customer Support** và **App Manager**.
4. **Download** file `AuthKey_XXXXXXXXXX.p8`. Apple chỉ cho tải **đúng một lần** — cất vào `~/.claude-pm-data/`.
5. Ghi lại **Key ID** (10 ký tự, trên dòng của key) và **Issuer ID** (UUID ở đầu trang Team Keys).

**Cắm vào toolkit** — gõ trong bất kỳ chat nào có plugin:

```
configure_app_store_connect(key_id="XXXXXXXXXX", issuer_id="<uuid>", private_key_path="~/.claude-pm-data/AuthKey_XXXXXXXXXX.p8", vendor_number="<vendor number>")
```

`private_key_path` có thể bỏ trống: tool tự tìm `AuthKey_<KeyID>.p8` trong `~/.claude-pm-data`, Downloads, Desktop và Documents.

Tool ký thử một request, hỏi Apple key này thấy app nào, **rồi mới** lưu (file chỉ chứa đường dẫn tới `.p8`, không chứa key). Key sai không bao giờ ghi đè key đang chạy. Đổi key: gọi lại đúng lệnh đó với giá trị mới. Kiểm tra key hiện tại (kèm vendor number): gọi không tham số. Chỉ thêm vendor number: gọi với mỗi `vendor_number`. Đổi sang key khác cùng team thì vendor number được giữ. Đừng bao giờ dán nội dung file `.p8` vào chat.

Apple trả **403** cho cả hai trường hợp "key thiếu role" và "app không thuộc team của key". Tool tự gọi thêm một lần để nói rõ là trường hợp nào. Google Play không có API tương đương trong toolkit — review Android vẫn cần CSV export từ Play Console.

**Sales Reports cần thêm vendor number** — cách dễ nhất là `vendor_number` trong `configure_app_store_connect` ở trên. `fetch_app_store_sales_report` nhận nó theo ba cách, thứ tự ưu tiên: tham số `vendor_number`, biến môi trường `ASC_VENDOR_NUMBER`, hoặc trường `"vendorNumber"` trong `~/.claude-pm-data/app-store-connect.json`. Vendor number nằm ở App Store Connect → Payments and Financial Reports, góc trên bên trái.

**Đọc số của Sales Reports.** Luôn truyền `app_id` của app: không có nó, con số là tổng của mọi app trong team. Có `app_id`, tool lấy cả in-app purchase của app đó. Giá Apple ghi theo từng đơn vị, nên tool tính `Developer Proceeds × Units` và đã trừ refund. Proceeds là số sau hoa hồng Apple và thuế (như VAT), chưa phải tiền Apple trả thật. Nguồn doanh thu chính vẫn là AppsFlyer ROI360 → Amplitude, đối chiếu với BigQuery khi có; số của Apple chỉ để đối chiếu phần iOS.

**Ghi vào store là công khai.** `respond_to_app_store_review`, `delete_app_store_review_response` và `update_app_store_metadata` đổi thứ khách hàng nhìn thấy. Mỗi tool trả về bản xem trước (preview) và không đổi gì cho tới khi gọi lại với `confirm=True`, sau khi PM duyệt đúng thay đổi đó — một lần duyệt cho một reply, một locale, một thay đổi, không bao giờ duyệt hàng loạt. Mọi lần ghi được ghi vào `<data dir>/app-store-connect-writes.jsonl`. Giới hạn ký tự (theo asc-cli) được kiểm trước khi gửi, và vượt giới hạn thì bị từ chối trước khi gửi. `update_app_store_metadata` bắt buộc chỉ rõ version, tool không tự đoán. Để làm trống promotional text, what's new hoặc marketing URL, dùng tham số `clear`; tool không xoá các trường khác (name, subtitle, description, keywords, support URL). Lệnh xoá chưa được thử thật; sau mỗi lần ghi, tool so giá trị Apple trả về với giá trị mong muốn và báo lỗi nếu lệch. Promotional text đổi được cả khi version đang live, không cần submit review — đã thử thật ngày 22/09/2026.

## Bước 2 — Cài plugin `mobile-pm`

Claude Desktop → vào bất kỳ Cowork Project → **Customize** → tab **Plugins**.

**Cách A — Add Marketplace (khuyến nghị):**

1. Bấm **Add Marketplace**
2. Dán `https://gitlab.com/hunghoang/mobile-pm-toolkit.git`
3. Tìm `mobile-pm` → **Install**

**Cách B — Upload zip:** chạy `./setup.sh` ở repo, nó tạo `mobile-pm.zip`. Upload dialog từ chối `.plugin`, chỉ nhận `.zip`.

> **Lưu ý:** Đừng cài plugin `product-management` của Anthropic song song. `mobile-pm` là fork của nó, cài cả hai sẽ trùng skill.

## Bước 3 — Restart Claude Desktop

Cmd+Q (Windows: thoát hẳn) rồi mở lại. Restart là bắt buộc sau khi cài hoặc nâng cấp binary: process MCP cũ vẫn chạy cho tới khi Desktop tắt.

## Xác nhận cài đặt

Trong Project, gõ: **"Liệt kê các PM tools có sẵn"**. Phải thấy **32 tool**:

| Nhóm | Tool |
|---|---|
| PM core (15) | `plan_sprint`, `analyze_ab_test`, `analyze_app_reviews`, `analyze_aso_keywords`, `generate_release_notes`, `export_taxonomy_to_xlsx`, `get_project_context`, `list_project_contexts`, `save_project_context`, `update_project_context`, `search_knowledge`, `index_documents`, `sync_knowledge_base`, `list_knowledge_documents`, `remove_knowledge_document` |
| GA4 (5) | `ga4_list_properties`, `ga4_get_property_details`, `ga4_get_custom_dimensions_and_metrics`, `ga4_run_report`, `ga4_run_realtime_report` |
| App Store Connect (12) | `fetch_app_store_reviews`, `fetch_app_store_review_summaries`, `fetch_app_store_ratings`, `configure_app_store_connect`, `list_app_store_analytics_reports`, `fetch_app_store_analytics`, `create_app_store_analytics_request`, `fetch_app_store_sales_report`, `fetch_app_store_metadata`, `respond_to_app_store_review`, `delete_app_store_review_response`, `update_app_store_metadata` |

Gõ `/` phải thấy các skill `mobile-pm`. Thiếu tool → restart chưa đủ, xem Troubleshooting.

## Cập nhật

| Mảnh | Cách |
|---|---|
| Plugin | Customize → Plugins → `mobile-pm` → **Check for updates** → Update. Version hiển thị là của Desktop, không phải của plugin; version plugin nằm ở `plugin.json`. |
| Binary | `uv tool upgrade pm-assistant-mcp` rồi restart Desktop. Nếu bản mới có tài liệu KB mới, chat thêm **"sync knowledge base"** (xem mục 5). |

> **Lên v1.6.8 / v1.38.2:** từ 1.6.6 hoặc 1.6.7 chỉ cần bước 2, 3 và 5 bên dưới, không đổi binary. Bản này đổi bước Amplitude của `/astra-mobile-write-experiment` (chỉ lưu, không bật; onboarding và paywall dùng lại feature flag và experiment có sẵn) và bỏ khỏi plugin các server trùng với connector của Claude (Atlassian, Amplitude, Gmail, Google Calendar). 1.6.7 đã thêm `/astra-mobile-write-experiment` và chuyển các skill sang tên tool mới của connector Amplitude. Từ bản cũ hơn 1.6.6 thì làm đủ sáu bước (thêm App Store Connect Sales Reports và các tool ghi store):
> 1. `uv tool upgrade pm-assistant-mcp`. Nếu trước đó đã chạy `pm-assistant-install` để nối vào main chat, chạy lại đúng lệnh đó sau khi upgrade.
> 2. Update plugin trong Desktop (Customize → Plugins → `mobile-pm` → Update).
> 3. Settings → Connectors: bật **Atlassian** và **Amplitude** (và Gmail, Google Calendar nếu dùng) nếu chưa bật. Plugin không còn mang các server này; ai trước đây chỉ dùng bản trong plugin sẽ không có tool Jira/Confluence/Amplitude cho tới khi bật.
> 4. Bản này **không đổi** bundled knowledge base, nên không cần chat "sync knowledge base".
> 5. Thoát hẳn Claude Desktop bằng **Cmd+Q** (đóng cửa sổ là chưa đủ), mở lại, và bắt đầu một **cuộc trò chuyện mới** — cuộc trò chuyện cũ vẫn thấy danh sách tool trước khi cập nhật.
> 6. Chạy lại `/astra-mobile-project-init <slug>` — system prompt đã đổi ở 1.6.6 (thêm các tool App Store Connect mới).

## Gỡ cài đặt

Plugin: Customize → Plugins → `mobile-pm` → Uninstall. Binary: `uv tool uninstall pm-assistant-mcp`. Nếu đã chạy `pm-assistant-install`, mở config MCP của Desktop và xoá block `"pm-assistant"`. Dữ liệu cá nhân ở `~/.claude-pm-data/` không tự xoá.

---

# 3. Thiết lập từng app

## Mỗi app một Project

Claude Desktop → Projects → New Project, đặt tên `<tên app> PM`. Mỗi Project = một app = một manifest. Custom Instructions của Project chứa system prompt và dòng `active_app: <slug>`, đó là cách mọi skill biết đang làm việc với app nào.

## `/astra-mobile-project-init` — ba chế độ

| Lệnh | Làm gì | Khi nào |
|---|---|---|
| `/astra-mobile-project-init <slug>` | Tạo mới: wizard hỏi app info, Figma, analytics id, team, khám phá flow từ Figma, chọn Key Event, ghi manifest | App mới |
| `/astra-mobile-project-init <slug> refresh` | Chạy lại khám phá Figma, giữ ghi chú của PM | Figma đổi cấu trúc, thêm flow |
| `/astra-mobile-project-init <slug> fill` | Chỉ hỏi các trường còn trống, không gọi Figma | Analytics id đến sau, thêm một giá trị |

Wizard luôn nói rõ chế độ trước khi làm. Chế độ tạo mới gặp manifest đã có sẽ dừng và hỏi, không ghi đè.

Wizard hỏi những gì:

- **App**: tên, platform, store id, bundle id, category. Store id lấy từ URL store; Android bundle id có thể trùng tên với app khác của cùng team, wizard đối chiếu `dim_app` trong warehouse nếu có.
- **Figma**: file key và các flow, cache screen của từng flow để skill sau không tốn token.
- **Analytics**: Amplitude project id là quan trọng nhất, chín skill suy giảm nếu thiếu. BigQuery dataset và GCP project cho revenue. GA4 property tuỳ chọn.
- **Revenue instrumentation**: cách đo ARPPU, churn, trial→paid, lưu *cách đo* chứ không lưu con số.
- **Team**: Jira project, Confluence space, sprint, velocity.
- **Chiến lược**: North Star, OKR, metrics target. PM có quyền **từ chối** đặt; wizard ghi lại là đã từ chối, không tự bịa.
- **App Store Connect key**: tuỳ chọn, xem mục 2.

## Bước cuối — dán vào Custom Instructions

Wizard ghi file `~/Desktop/<slug>-pm-setup.md`, mở nó trong editor và copy sẵn vào clipboard. Vào Project → Customize → Custom Instructions → Cmd+V → Save. Dòng cuối phải là `active_app: <slug>`. Kiểm tra bằng cách hỏi **"Project hiện tại là gì?"**: Claude phải nêu đúng app và đọc được manifest.

System prompt luôn là bản mới nhất bundled trong plugin. Sửa Custom Instructions bằng tay sẽ bị ghi đè ở lần `/astra-mobile-project-init` sau, nên đừng sửa ở đó.

## Manifest chứa gì

File `~/.claude-pm-data/project-context/<slug>.md`, schema version 5. Các khối:

| Khối | Nội dung |
|---|---|
| `app` | Tên, platform, store url, bundle id, category, thị trường |
| `figma` | File key, các flow đã khám phá, screen cache, Key Event |
| `analytics` | Amplitude project id, revenue property, BigQuery project/dataset/bảng, GA4, `migration` (mốc dữ liệu client/server bắt đầu dùng được) |
| `team` | PM, Jira, Confluence, sprint, North Star (hoặc "đã từ chối") |
| `okrs`, `metrics_targets` | OKR và baseline/target |
| `competitors`, `monetization`, `tech_stack`, `comm_preferences` | Bối cảnh tĩnh |
| `blocked_analyses` | Sổ cái những gì đã thử đo mà không đo được, kèm lý do và số lần gặp |
| `flows` | Từng flow Figma với screen và trạng thái |

## Quy ước của manifest, và vì sao

**`BASELINE, NOT A TARGET`.** Một giá trị đo được ghi kèm nhãn này và ngày đo. Skill đọc được số, nhưng không được coi nó là mục tiêu. Target chỉ có khi team đã thống nhất. Lý do: một run từng mở đầu bằng "không có target, không có gì là gate" rồi ở dòng dưới gắn cờ "dưới alert line" cho một con số lấy từ benchmark của playbook chép vào manifest.

**Trường cố ý bỏ trống được ghi là cố ý.** North Star bị PM từ chối bốn lần, `target_markets` không đặt vì 54% user không rõ country. Ghi lý do để skill sau không "phát hiện" lại và không tự điền.

**`blocked_analyses` là sổ cái.** Trước khi báo "không đo được X", skill đọc sổ; nếu đã có, tăng `hit_count` thay vì thêm dòng mới. Khi một mục được giải quyết, xoá mục đó bằng `blocked_analyses[-]`, không thêm ghi chú "đã hết".

**`migration` là ranh giới.** Dữ liệu client-side có ngày plateau; mọi so sánh bắt đầu từ đó. Đo qua ranh giới sẽ thấy "sụt giảm" thực ra là SDK chưa phủ hết.

**Cập nhật bằng `update_project_context`, từng trường.** `save_project_context` ghi đè cả file. Toán tử cho danh sách: `blocked_analyses[+]` thêm, `[=]` sửa, `[-]` xoá, khớp theo nội dung và từ chối nếu khớp nhiều hơn một phần tử. Dict ghi vào một trường kiểu model sẽ được **merge**, không thay thế; trường lạ bị từ chối. Đây là guard phía MCP sau một lần mất cả khối `migration`.

---

# 4. Connectors

## Category thay vì sản phẩm

Skill không viết "Amplitude" hay "Jira". Skill viết `~~product analytics`, `~~project tracker`, và connector bạn đã bật trong category đó sẽ được dùng. Bảng ánh xạ ở `plugins/mobile-pm/CONNECTORS.md`:

| Category | Placeholder | Có sẵn | Lựa chọn khác |
|---|---|---|---|
| Attribution | `~~attribution` | AppsFlyer | Adjust, Branch, Singular |
| Product analytics | `~~product analytics` | Amplitude, Pendo | Mixpanel, Heap |
| Project tracker | `~~project tracker` | Atlassian (Jira/Confluence), Linear, Asana, monday, ClickUp | Shortcut |
| Knowledge base | `~~knowledge base` | Notion, Confluence | Guru, Coda |
| Design | `~~design` | figma-astraler-mcp (bundled) | Figma MCP chính thức |
| Chat | `~~chat` | Slack | Teams |
| Email / Calendar | `~~email`, `~~calendar` | Gmail, Google Calendar | Microsoft 365 |
| User feedback | `~~user feedback` | Intercom | Productboard, Canny |
| Meeting transcription | `~~meeting transcription` | Fireflies | Gong, Otter |
| Competitive intelligence | `~~competitive intelligence` | Similarweb | Crayon, Klue |

Atlassian, Amplitude, AppsFlyer, Gmail, Google Calendar là connector chính thức của Claude: bật trong Settings → Connectors, plugin cố ý không khai báo lại trong `.mcp.json` vì khai báo hai lần là hai bộ tool trùng nhau, và bản trong plugin đứng yên ở URL lúc phát hành. Các server còn lại plugin khai báo sẵn.

BigQuery và GA4 không phải category: BigQuery là nguồn sự thật cho revenue (`fct_subscription_events`), GA4 là tool trong binary.

## Server bundled, gọi bằng tên

Ba server không có tương đương chung nên skill gọi thẳng tên: `apple-docs` (HIG, WWDC, API deprecation), `android-docs` (developer.android.com), `figma-astraler-mcp` (đọc + ghi Figma qua plugin bridge, không cần token). Chín skill dùng `apple-docs`/`android-docs`, chỉ khi chủ đề đúng platform.

## Ba quy tắc khi dùng connector

**Chưa kết nối thì nói ra.** Skill cần `~~attribution` mà AppsFlyer chưa bật thì phải nói "chưa có attribution, số install dưới đây lấy từ product analytics và thiếu X", không lặng lẽ lấy nguồn kém hơn. Quy tắc này ra đời sau khi hai run tự trả lời câu hỏi campaign bằng Amplitude.

**Mỗi con số có một hệ thống là nguồn sự thật.** Install, campaign, spend, ROAS: attribution. Hành vi trong app: product analytics. Việc đã ship: project tracker. Revenue: warehouse. Một số có ở hai hệ thống là câu hỏi "cái nào có thẩm quyền", không phải chênh lệch để lấy trung bình.

**Đọc tracker phải nhìn status thật.** "Waiting for Approval", "Pending Review", "Blocked" nằm trong nhóm Done của Jira nhưng không phải xong. Skill đọc tên status, không đọc category.

## Bật connector

Claude Desktop → Settings → Connectors → tìm tên → Connect → OAuth. Atlassian, Amplitude, Gmail, Google Calendar chỉ bật ở đây, plugin không mang theo. Chỉ bật những gì team dùng.

---

# 5. Knowledge base

## Hai lớp

| Lớp | Ở đâu | Ai thấy |
|---|---|---|
| **Team, bundled** | Trong binary: `bundled_data/raw/` và index ChromaDB đi kèm | Mọi người cài binary |
| **Cá nhân** | `~/.claude-pm-data/raw/` và index ở `~/.claude-pm-data/index/` | Chỉ máy bạn |

Lần đầu chạy, binary copy index bundled sang thư mục cá nhân. Từ đó thư mục cá nhân là chủ.

## 24 tài liệu có sẵn

Playbook của team, lấy từ Confluence, chép nguyên văn kèm page id: Data Taxonomy Governance, Operational Playbooks for Product Analytics, First Product Analysis, Paywall Experiment Analysis, Onboarding Experiment Analysis, Metric Investigation, Lifecycle Marketing Campaigns, Subscription events, In-app Rating And Review, Onboarding Optimization, iOS Product Research, Bets and Roadmapping v2, PRD Guideline and Template, Inside Product Naming Convention, bốn trang Amplitude (Feature Flags vs Experiments, Experiment Setup Instruction, Feature Flags Setup Instruction, Feature Flags vs Firebase Remote Config). Khung: Product Activation, Product Retention, Product Growth Strategy, Feature Strategy, Revised PSM. Template: Amplitude Events and Properties v3.0 (xlsx, giữ được cột).

Các playbook này là **nguồn sự thật cho skill**: `/astra-mobile-audit-skills` so từng skill với playbook nó trích để bắt lệch nghĩa.

## Đồng bộ — điểm hay quên

Nâng cấp binary **không** tự đưa tài liệu mới vào index cá nhân, vì bootstrap chỉ copy khi thư mục còn trống. Sau `uv tool upgrade`, chat **"sync knowledge base"**: tool so `raw/` của bundled với index của bạn và thêm/cập nhật/xoá cho khớp. Report trả về liệt kê Added / Updated / Unchanged.

## Thêm tài liệu

- **Cá nhân**: copy PDF, PPTX, DOCX, XLSX, MD vào `~/.claude-pm-data/raw/` rồi chat "sync knowledge base". PDF qua Docling; Markdown chia chunk theo heading, mỗi chunk mang tên tài liệu và section.
- **Cho cả team**: thêm vào `bundled_data/raw/` trong repo `pm-assistant-mcp`, rebuild index, bump version, push. Quy trình chi tiết trong README của repo đó.

## Dùng

`/astraler-knowledge-search <câu hỏi>` để tra trực tiếp. Các skill có ghi "Based on team playbook" tự gọi `search_knowledge` khi chạy.

---

# 6. Skills

## Chọn skill theo tình huống

Tra bảng này trước. Cột phải là skill đúng cho việc đó; cột giữa là lý do skill bên cạnh không phải câu trả lời.

| Bạn đang cần | Đừng dùng | Gõ |
|---|---|---|
| Bắt đầu với một app chưa có manifest | bất kỳ skill nào khác, chúng sẽ hỏi lại id | `/astra-mobile-project-init <slug>` |
| Thêm một analytics id đến muộn | `/astra-mobile-project-init <slug>` tạo mới, nó sẽ dừng | `/astra-mobile-project-init <slug> fill` |
| Số liệu tuần để gửi team | `/astra-mobile-metrics-review`, không ra file | `/astra-mobile-weekly-report` |
| Scorecard so baseline, không cần file | `/astra-mobile-weekly-report`, dài | `/astra-mobile-metrics-review <tuần>` |
| Một metric vừa sụt, vì sao | `/astra-mobile-metrics-review`, chỉ nhìn tổng | `/astra-mobile-metric-investigation <metric>` |
| Không biết metric nào kéo doanh thu | `/astra-mobile-metric-investigation`, cần cây trước | `/astra-mobile-build-metric-tree <metric đỉnh>` |
| App chưa từng được phân tích | `/astra-mobile-metrics-review`, chưa có baseline | `/astra-mobile-first-product-analysis` |
| Đọc kết quả một experiment paywall/onboarding | `/astra-mobile-ab-test-analysis`, thiếu fairness và revenue | `/astra-mobile-experiment-analysis <id>` |
| Chỉ cần significance cho một arm | `/astra-mobile-experiment-analysis`, nặng | `/astra-mobile-ab-test-analysis` |
| User cài mà không kết nối máy / không tới Aha | `/astra-mobile-retention-deep-dive`, đó là sau habit | `/astra-mobile-activation-audit` |
| Định nghĩa "retained" và đọc cohort | `/astra-mobile-activation-audit`, đó là trước habit | `/astra-mobile-retention-deep-dive` |
| Một feature nên giữ, sửa hay bỏ | `/astra-mobile-first-product-analysis`, cả app | `/astra-mobile-feature-health-check <feature>` |
| Revenue phẳng dù user tăng | `/astra-mobile-experiment-analysis`, một test | `/astra-mobile-diagnose-monetization` |
| Install chững, CAC tăng, một kênh tắt | `/astra-mobile-aso-keywords`, chỉ store | `/astra-mobile-diagnose-acquisition` |
| Campaign lifecycle có chạy không | `/astra-mobile-diagnose-monetization`, funnel chứ không phải messaging | `/astra-mobile-campaign-audit P0` |
| Setup thất bại theo model máy in / xe / drone | `/astra-mobile-weekly-report`, chỉ tóm tắt 5 dòng | `/astra-mobile-outcome-breakdown` |
| Review store nói gì | `/astra-mobile-synthesize-research`, cho interview | `/astra-mobile-app-review-analysis` |
| Interview, survey, ticket thành theme | `/astra-mobile-user-persona`, cần theme trước | `/astra-mobile-synthesize-research` |
| Persona cho thiết kế | `/astra-mobile-synthesize-research` nếu đã có theme | `/astra-mobile-user-persona` |
| Listing store, keyword | `/astra-mobile-competitive-brief`, rộng hơn keyword | `/astra-mobile-aso-keywords` |
| Đối thủ định vị thế nào | `/astra-mobile-aso-keywords`, chỉ keyword | `/astra-mobile-competitive-brief` |
| Thị trường mới, có gap không | `/astra-mobile-triage-brief`, cho một ý tưởng | `/astra-mobile-opportunity-map` |
| Một ý tưởng, đáng đào không | `/astra-mobile-opportunity-map`, cả thị trường | `/astra-mobile-triage-brief` rồi `/astra-mobile-idea-evaluation` |
| Chiến lược sản phẩm (PSM, loop) | `/astra-mobile-lean-business-case`, đó là gate | `/astra-mobile-growth-strategy-canvas` |
| App mới có ra ARR không | `/astra-mobile-idea-evaluation`, cho bet trong app | `/astra-mobile-lean-business-case` |
| Viết bet cho quý | `/astra-mobile-idea-evaluation`, đó là thẩm định sâu | `/astra-mobile-write-bet` |
| Bet chạy xong, cuối quý | `/astra-mobile-metrics-review`, đó là scorecard | `/astra-mobile-write-bet retro` |
| Lên kế hoạch một experiment onboarding/paywall | `/astra-mobile-write-bet`, đó là việc cả quý | `/astra-mobile-write-experiment` |
| Viết PRD | `/astra-mobile-idea-evaluation`, quyết định đã xong | `/astra-mobile-write-prd` |
| PRD có đủ chuẩn chưa | tự đọc lại | `/astra-mobile-write-prd review` |
| Spec xong, trước khi build | `/astra-mobile-write-prd` lại | `/astra-mobile-pre-mortem` rồi `/astra-mobile-data-taxonomy` |
| Event cho feature mới, hoặc audit dữ liệu | `/astra-mobile-project-init`, đó là config app | `/astra-mobile-data-taxonomy` |
| Xếp sprint theo capacity | `/astra-mobile-roadmap-update`, đó là ưu tiên | `/astra-mobile-sprint-planning` |
| Đổi ưu tiên, dời timeline | `/astra-mobile-sprint-planning`, đó là một sprint | `/astra-mobile-roadmap-update` |
| Nốt "What's New" cho store | `/astra-mobile-stakeholder-update` | `/astra-mobile-release-notes` |
| Cập nhật cho sếp / team | `/astra-mobile-release-notes` | `/astra-mobile-stakeholder-update <audience>` |
| Tra playbook của team | `/astra-mobile-audit-skills`, đó là so sánh | `/astraler-knowledge-search` |
| Skill có còn khớp playbook không | `/astraler-knowledge-search`, chỉ tìm | `/astra-mobile-audit-skills <skill>` |
| Nghĩ to về một vấn đề, chưa cần output cố định | mọi skill | `/astra-mobile-brainstorm` |

Nếu vẫn phân vân: mỗi skill có dòng **"không dùng khi"** ngay dưới tên, và skill nào chạy sai việc cũng sẽ tự chỉ sang skill đúng.

Mỗi skill dưới đây ghi: mục đích, khi nào không dùng (skill nào thay thế), và một prompt mẫu. Skill nào dựa trên playbook thì playbook được ghi tên; `/astra-mobile-audit-skills` giữ chúng khớp nhau.

## Setup và bảo trì

### `/astra-mobile-project-init <slug> [refresh|fill]`

Tạo hoặc cập nhật manifest của app. Xem mục 3. Không dùng để thiết kế event (`/astra-mobile-data-taxonomy`) hay kiểm tra skill (`/astra-mobile-audit-skills`).

### `/astra-mobile-data-taxonomy <feature | 'new app' | 'audit spec' | 'audit data'>`

Bốn chế độ: định nghĩa event cho feature mới hoặc app mới, audit taxonomy so với chuẩn team, audit dữ liệu thật để tìm giá trị bị tách (`Brother` và `brother`), property không được điền, event bắn mà không ai khai báo, event bị chặn ở ingestion. Dựa trên Data Taxonomy Governance Playbook và template Events & Properties. Export ra xlsx đúng template bằng `export_taxonomy_to_xlsx`.

Ví dụ trên app thật: `Printer Setup Result` có `failure reason` nhưng 7,307/7,343 lần thất bại là `(none)`. Đơn thuốc đúng là điền property đang có, không phải thêm `error_code` mới.

```
/astra-mobile-data-taxonomy audit data
/astra-mobile-data-taxonomy fax credit paywall
```

### `/astra-mobile-audit-skills <skill | all>`

So một skill với playbook nó trích: acronym, công thức, ngưỡng, trục framework, bước bị bỏ. Chạy sau khi sửa skill hoặc trước release. Validator `scripts/validate-skills.py` kiểm wiring (tên tool, tham chiếu `/slash`, frontmatter, trường manifest); skill này kiểm nghĩa.

### `/astraler-knowledge-search <chủ đề>`

Tra kho kiến thức Astraler (skill của plugin astraler-knowledge, cài cạnh plugin này). Chỉ tìm, không so sánh; muốn so skill với playbook dùng `/astra-mobile-audit-skills`.

### `/astra-mobile-first-product-analysis <app>`

Phân tích lần đầu một app: baseline, funnel, retention, monetization. Dựa trên First Product Analysis Playbook. Khi app đã có baseline, chuyển sang `/astra-mobile-metrics-review` và `/astra-mobile-weekly-report`.

## Discovery và chiến lược (stage 1–5)

### `/astra-mobile-opportunity-map <category>`

Stage 1. Problem space, TAM, gap đối thủ, khác biệt iOS/Android. Với một ý tưởng đơn lẻ dùng `/astra-mobile-triage-brief`.

### `/astra-mobile-triage-brief <ý tưởng>`

Stage 2. Giả thuyết vấn đề, target user, monetization ban đầu, tham chiếu store/search. Có bước kiểm tra platform qua `apple-docs`/`android-docs` khi liên quan. Không có tham chiếu store thì gần như PARK.

### `/astra-mobile-idea-evaluation <ý tưởng>`

Chấm điểm 8 bước với vòng pivot tối đa 3 lần; User Value, Differentiation, Evidence cùng trọng số 2×. Dưới 7 sau 3 pivot thì park. Cho app mới, đi theo thang `/astra-mobile-triage-brief` → `/astra-mobile-growth-strategy-canvas` → `/astra-mobile-lean-business-case`.

### `/astra-mobile-competitive-brief <đối thủ | feature area>`

Định vị, feature, giá, điểm mạnh yếu, battle card. Đọc `competitors[]` trong manifest trước. So keyword ở store dùng `/astra-mobile-aso-keywords`.

### `/astra-mobile-growth-strategy-canvas <sản phẩm>`

Product Strategy Map theo Revised PSM: audience, job, value prop, khác biệt, kênh, monetization, growth loop, Kano. Stage 3 và 5. Stage 4 ở giữa là `/astra-mobile-lean-business-case`.

### `/astra-mobile-lean-business-case <app>`

Memo đầu tư một trang: TAM/SAM/SOM, MRR, ROI, go/no-go. Stage 4, bắt buộc trước khi dev một app mới. Cho bet trong app đang chạy dùng `/astra-mobile-idea-evaluation`.

### `/astra-mobile-synthesize-research <chủ đề>`

Gom interview, survey, ticket thành theme, xếp theo tần suất và tác động. Quote là bằng chứng, không phải finding. Chạy trước `/astra-mobile-user-persona`. Review store dùng `/astra-mobile-app-review-analysis`.

### `/astra-mobile-user-persona <sản phẩm | segment>`

Persona từ theme đã có, dùng screen cache trong manifest làm bối cảnh. Cần theme, không nhận transcript thô.

### `/astra-mobile-build-metric-tree <metric đỉnh>`

Phân rã một metric thành cây input, gắn số thật vào từng node, tìm node thực sự dịch chuyển đỉnh. Dựa trên Product Growth Strategy §32–33. Trên app thật, cây này tìm ra direct purchase (mua không qua trial) chiếm 71% net revenue subscriber mới mà không có funnel nào đo.

### `/astra-mobile-outcome-breakdown <slug | outcome | 'weekly'>`

Phân rã một event thành công/thất bại theo thực thể được tác động: model máy in, hãng xe, model drone; xếp hạng theo chi phí. Chạy hàng tuần. `/astra-mobile-weekly-report` mang tóm tắt năm dòng của phân tích này.

### `/astra-mobile-brainstorm <chủ đề>`

Command, không phải skill: đối tác tư duy sắc, không có output cố định.

## Spec và build (stage 6)

### `/astra-mobile-write-bet <ý tưởng bet>`

Một bet là khoản đặt cược nguồn lực của cả quý: 1–3 bet mỗi app mỗi quý, chiếm khoảng 70% năng lực dev. Skill viết ứng viên bet đúng format trong *Bets and Roadmapping v2*: header SMART hướng kết quả, có điểm xuất phát ("by 5%, from x to y" — nếu header không ghi thì đoạn đầu narrative phải nêu, theo quyết định của CPO); narrative gồm Expected Impact, Confidence kèm lý do, Effort cho PM / Designer / Developer, và ICE = Impact × Confidence / Effort; một owner. Những gì skill thêm ngoài tài liệu (danh sách điều phải đúng, guardrail, kill criteria…) đều được ghi rõ là của toolkit và PM có thể bỏ. Ranh giới giữa bet và backlog thử nghiệm là quy mô công việc, không phải màn hình: một thử nghiệm paywall nhỏ thuộc backlog, còn làm lại onboarding lớn vẫn có thể là bet. Bet chưa chấm được ICE thì nằm ở Future, không ở Next. Rubric *Bet Quality Bar* đi kèm đã được CPO duyệt; ICE chấm mỗi yếu tố từ 1 (thấp nhất) tới 10 (cao nhất). `/astra-mobile-write-bet review` chấm lại một bet; `/astra-mobile-write-bet retro` chuẩn bị cho buổi End-of-Quarter Bet Review — Hit/Partial/Miss so với mục tiêu gốc, vì sao, học được gì, và *đề xuất* Kill/Iterate/Scale/Graduate để cuộc họp quyết.

Theo review của CPO trên một trang bet thật (22 và 28/09/2026): header giữ mỗi lever vài từ, chi tiết để ở narrative; narrative tối đa hai đoạn ngắn, chỗ nào là danh sách thì viết thành danh sách; confidence là điểm kèm vài gạch đầu dòng mỗi chiều; model impact là **bảng** một dòng một input kèm nguồn, hoặc link spreadsheet; impact tính theo model pLTV của team nếu có, và tính cả chu kỳ gia hạn khi hành vi bet tác động cũng đổi retention; metric của bet là funnel, hoặc một chart tính ra luôn, và **tách iOS/Android ngay trong metric**. Rubric bet lên v1.1, thêm một check chặn: câu "chưa từng đạt" hay "lần đầu tiên" phải đối chiếu với mọi số trên trang.

### `/astra-mobile-write-experiment <ý tưởng experiment>`

Viết trang experiment theo đúng *Experiments Template* của CPO: Background có baseline KPI, Hypothesis ("Because … we believe that … will result in …" kèm mức tự tin), Estimate, Targeting (Where / Who / When / Size), Allocation theo phase, ngày bắt đầu và kết thúc kèm lý do đủ để đạt significance, Variants có link Figma, Expected impact tách iOS/Android kèm owner, tool và tần suất theo dõi. Results và Learnings để trống, chạy xong thì `/astra-mobile-experiment-analysis` điền vào. Hỏi trước khi viết, tối đa sáu câu; viết xong thì chấm lại trong một lượt riêng. Chưa có rubric của CPO cho experiment, nên lượt chấm dùng chính các câu hỏi in nghiêng trong template làm tiêu chí và nói rõ điều đó. Nếu PM đồng ý, bước cuối tạo experiment trong Amplitude từ trang đã chấm: mỗi nền tảng một experiment, remote, chỉ nhận user mới (`first_seen` tính theo ngày launch), chia traffic theo bảng Allocation, Crash Free làm guardrail. Các quy ước này lấy từ skill Amplitude của Minh Hồ, là quy ước của team chứ không phải của template. Hai quy tắc sau là của toolkit: với onboarding và paywall thì ưu tiên dùng lại cái đã có — variant mới được thêm vào experiment có sẵn (nếu nó không đang chạy) và vào feature flag của surface đó (vd. `dmv-onboarding-ios`), để variant nào cũng có mặt ở cả hai, chỉ tạo mới khi chưa có; và skill chỉ lưu — không bật experiment, không chạy lại experiment đã kết thúc, flag đang bật vẫn serve đúng như trước. PM tự bật test trong Amplitude khi dev xác nhận app đọc được payload. `/astra-mobile-write-experiment setup <trang>` chỉ làm bước Amplitude; `/astra-mobile-write-experiment review <trang>` chỉ chấm.

### `/astra-mobile-write-prd <feature>`

PRD theo đúng template của team: khối metadata, Context, Scope với REQ-ID, Technical Scope, Non-goals, Experience, Launch plan, Instrumentation, Decision log — tên và thứ tự mục cố định để cả người và agent code đều tìm được "Scope" hay "Non-goals" mà không phải đoán. Hỏi trước khi viết, tối đa sáu câu và chỉ những câu làm đổi nội dung tài liệu; đọc persona, `metrics_targets`, competitor, Jira/Confluence từ manifest nên không hỏi lại thứ đã có. Viết xong thì chấm lại bản nháp trong một lượt riêng bằng rubric *PRD Quality Bar* của CPO — từng check ra Pass / Blocking gap / Advisory gap, rồi tới Scope Review — Blocking phải sửa, hoặc PM ghi lý do override vào Decision log, thì PRD mới lên "Ready for dev". Mục 7 (Instrumentation) viết sau cùng, từ các metric và REQ đã có, theo đúng quy tắc đặt tên của `/astra-mobile-data-taxonomy`: tái sử dụng event đã có, event mới đặt theo playbook của team. PRD chốt xong thì chạy `/astra-mobile-data-taxonomy <feature>` để ra bản spec đầy đủ dạng xlsx và gắn link vào mục 7. `/astra-mobile-write-prd review <PRD>` chỉ chấm chứ không viết lại, dùng được cho PRD của người khác. Baseline trong manifest là baseline, không được nâng thành target. Sau spec: `/astra-mobile-pre-mortem` rồi `/astra-mobile-sprint-planning`.

Skill cắt chữ thừa, không cắt nội dung. Ngân sách tính theo từng phần: Context, đoạn benefit và Launch plan không dài thêm dù tính năng lớn tới đâu; còn REQ, event, ràng buộc kỹ thuật và quyết định thì dài thêm theo phạm vi — 10 REQ là 10 dòng. PRD một tính năng thường rơi vào khoảng 1.000 từ, bằng hai bản mẫu của CPO. Dài hơn 1.500 từ thì skill phải nói rõ phần dài đó mua được gì, ví dụ "2.400 từ: 14 REQ cho ba tính năng con". Sau khi chấm rubric, skill chạy một lượt chỉ để cắt: bỏ phần kể lại cách đo, bỏ câu báo đã kiểm tra, bỏ tham chiếu giữa câu, chuyển nguồn số thành đuôi ngắn như `29.4% — Amplitude, 10-16/08/2026`, rồi nói cho PM biết đã cắt gì. Dòng success metric bắt đầu bằng metric và mức dịch chuyển; guardrail nằm ở gạch đầu dòng bên dưới.

### `/astra-mobile-pre-mortem <feature | launch | migration>`

Giả định đã thất bại, tìm nguyên nhân, đổi từng nguyên nhân thành tripwire có metric, ngưỡng, chủ. Nguyên nhân "không đo được" là loại team hay bỏ qua nhất. Cause kế thừa từ report cũ phải kiểm lại bằng một truy vấn trước khi thành cause. Rủi ro đã chấp nhận ghi vào manifest, không ghi vào memory riêng.

### `/astra-mobile-sprint-planning [sprint]`

Ghép việc đã thống nhất vào capacity thật qua `plan_sprint`: PTO, meeting, P0 và stretch, carryover. Không quyết cái gì nên có trong plan; đó là `/astra-mobile-roadmap-update`.

### `/astra-mobile-roadmap-update <thay đổi>`

Thêm, bỏ, dời ưu tiên; Now/Next/Later. RICE Reach nên lấy từ node của `/astra-mobile-build-metric-tree`. ICE dùng chung công thức với bet: Impact × Confidence / Effort, cả ba thang 1–10.

## Đo lường và lặp (stage 7)

### `/astra-mobile-weekly-report [slug]`

HTML report hàng tuần từ Amplitude: segment free/trial/premium từ subscription events, funnel, Key Event, revenue net-of-everything, refund, commission. Tuần thứ hai tới chủ nhật, re-run tới khi zero drift. Có phần setup theo model từ `/astra-mobile-outcome-breakdown`. Với app iOS, thêm một dòng đối chiếu proceeds theo Apple Sales Reports.

### `/astra-mobile-metrics-review <kỳ | focus>`

Scorecard L1 so với baseline và target. Được phép lấy số từ report tuần đã zero-drift, nhưng phải rà đủ sáu mảng L1 và ghi "chưa đo" cho mảng report thiếu. "Tuần trọn gần nhất" tính từ ngày chạy. Không tạo artefact gửi team; đó là `/astra-mobile-weekly-report`. Với app iOS, dòng revenue đối chiếu thêm Apple Sales Reports.

### `/astra-mobile-metric-investigation <metric giảm>`

Chẩn đoán một metric sụt theo playbook Metric Investigation: phân đoạn, tách theo platform/version/source, loại trừ thay đổi đo lường trước khi kết luận hành vi.

### `/astra-mobile-stakeholder-update <loại, audience>`

Bản cập nhật theo audience và nhịp: exec, engineering, customer. Copy "What's New" cho store dùng `/astra-mobile-release-notes`.

### `/astra-mobile-retention-deep-dive <câu hỏi>`

Định nghĩa retention bằng XAY (tần suất + core action + ai), Use Case Map, Power User Curve, đọc cohort. Dựa trên Product Retention. Trước habit là `/astra-mobile-activation-audit`.

### `/astra-mobile-activation-audit <vấn đề>`

Setup/Aha/Habit Moment, Four Fits, PNIP. Dựa trên Product Activation. Kiểm tra được cả gate Figma: skill phải đọc flow từ manifest, không hỏi lại URL. Trên app thật, audit tìm ra khoảng cách 24–66× ở một màn chọn brand, không phải ở routing.

### `/astra-mobile-feature-health-check <feature | all>`

TARS (Target, Adoption, Retention, Satisfaction), điểm S/T, ma trận Core/Liability/Project/Over-performing. Dựa trên Feature Strategy.

### `/astra-mobile-diagnose-acquisition <triệu chứng>`

Kênh, CAC theo segment, organic/paid, store conversion, loop. Install và spend lấy từ `~~attribution`; chưa nối thì nói. Bước store (impression, product page view) đọc từ Apple Analytics Reports cho app iOS.

### `/astra-mobile-diagnose-monetization <triệu chứng>`

Đi từng stage funnel revenue: paywall reach, trial→paid, billing recovery, giá. ARPPU, churn, trial→paid được **đo** theo `MEASURING-REVENUE.md`, không đọc số cũ trong manifest. Band 40–60% cho trial→paid là benchmark của playbook Lifecycle Marketing §8.1, không phải target; skill ghi rõ khi so. Với app iOS, đối chiếu revenue với Apple Sales Reports (`MEASURING-REVENUE.md`, *Cross-check*).

### `/astra-mobile-campaign-audit <slug | campaign id | 'P0'>`

Playbook nói campaign nào phải chạy, đếm ai đủ điều kiện, đo cái nào thực sự bắn. So ba nguồn: playbook, spec cấu hình, delivery. Bắt đầu từ `client_plateau`. Một id dùng chung hai platform phải đếm delivery từng platform trước khi báo cả hai đang chạy. Bảng warehouse vừa rebuild thì không trích số dưới mức tổng.

### `/astra-mobile-experiment-analysis <experiment>`

Fairness (control thật, random, SRM tính lại trên exposure event của đúng cửa sổ, exposure đều, localization), significance, segment, revenue. Arm định nghĩa bằng **exposure event**, không bằng paywall id, vì id mặc định cũng phục vụ user ngoài experiment. Dựa trên Onboarding và Paywall Experiment Analysis. Trên app thật, đọc lại toàn bộ arm phát hiện một arm bị kill nhầm vì goal metric là trial start trong khi 72% paid của arm không qua trial.

### `/astra-mobile-ab-test-analysis <test>`

Bản nhẹ: significance, MDE ở 80% power, SRM, guardrail. Định nghĩa primary phải giữ nguyên với lần phân tích trước hoặc nói rõ đã đổi. Secondary rate phải là step-to-step trong một funnel trên cùng user.

### `/astra-mobile-app-review-analysis`

Review iOS lấy thẳng từ App Store Connect (cần key, mục 2), Android qua CSV. Đọc rating và summary của Apple trước, rồi so cửa sổ 30 ngày với 30 ngày trước, theme theo tỷ lệ reviewer, reply coverage. Review viết là tín hiệu **mức độ nghiêm trọng**, không phải tần suất: 82% 1★ trong review viết không có nghĩa 82% user bất mãn khi store đang 4.21★ trên 76k rating. Baseline rating đo được ghi vào `metrics_targets.app_store_rating`. Có thể soạn và đăng reply cho từng review — mỗi review một lần PM duyệt riêng.

### `/astra-mobile-aso-keywords <app, keyword, market>`

Gap keyword, so đối thủ, tối ưu title/subtitle/keyword field. Cho iOS, đo baseline search (impression, tap, download từ search) trước khi đổi, và có thể áp keyword, subtitle, promo text mới sau khi PM duyệt đúng giá trị. Cho vị thế cạnh tranh rộng hơn dùng `/astra-mobile-competitive-brief`.

### `/astra-mobile-release-notes <version | thay đổi>`

"What's New" cho store, changelog nội bộ, blog. Cho iOS, có thể đẩy thẳng "what's new" vào version đang chuẩn bị, sau khi PM duyệt đúng bản text. Cho stakeholder dùng `/astra-mobile-stakeholder-update`.

---

# 7. Đọc output thế nào

Mọi skill chạm vào số đều liên kết tới `EVIDENCE.md`. Những quy tắc bạn cần biết để đọc và chất vấn output:

**Mỗi con số có link tới truy vấn tạo ra nó, hoặc nhãn *assumed*.** Không có link thì chưa được đo. Tỷ lệ phần trăm phải truy được về hai số đã hiển thị.

**Baseline không phải target.** Dòng nào so với benchmark của playbook phải ghi "so với industry band", không ghi "alert".

**Tỷ số hai count độc lập không phải conversion rate.** Paid trong 7 ngày chia cho trial trong 1 ngày cho ra "48% vs 40%"; cohort cùng user cho ra 32.6% vs 31.2%. Lỗi này lặp bốn lần trên một app; nếu thấy hai con số từ hai truy vấn chia cho nhau, hỏi lại.

**Cửa sổ chuyển đổi của funnel mặc định một ngày.** Trial→paid đọc ở 1 ngày là 4/32,593; ở 30 ngày là 27%. Output phải ghi cửa sổ cạnh mỗi rate.

**Bucket theo tuần/tháng neo vào lịch, không neo vào cửa sổ bạn hỏi.** Dấu hiệu: ngày của bucket nằm ngoài khoảng bạn yêu cầu. Cách đúng cho uniques trên cửa sổ lẻ là đếm bước 1 của một funnel.

**Truy vấn nhóm chỉ trả về nhóm có metric.** Nhóm bằng 0 biến mất, không phải không tồn tại. Muốn chứng minh "không có", hỏi thẳng.

**Chưa kết nối thì nói.** "Không có attribution" là câu trả lời hợp lệ; số install từ analytics thay vào mà không ghi chú thì không.

**Trước khi bảo số của người khác sai, tái hiện đúng filter của họ.** Một run từng tuyên bố report thấp 35% vì so `placement = onboarding` với tất cả placement.

**Retraction phải sửa cả report đã lưu.** Report có ngày tháng là bản khó thu hồi nhất. Một mục "Verification note" ghi ngày được thêm vào cuối report khi số không tái hiện.

**Bài học đi tới chỗ người đọc sau sẽ nhìn.** Sự thật về app → manifest (`blocked_analyses`, note, trường). Bẫy đo lường chung → `EVIDENCE.md`. Memory riêng của assistant không được tính: skill sau không đọc, PM khác không thấy. Output có câu "đã ghi memory" là dấu hiệu bài học đã đi nhầm chỗ.

---

# 8. Nhịp làm việc

## Thứ hai, 15 phút

```
/astra-mobile-weekly-report
```

Tuần trọn gần nhất, chờ số final. Đọc phần refund-% of gross và commission cùng với net revenue; ba dòng đó phải xuất hiện cùng nhau. Tuần nào có release, phần setup theo model (`/astra-mobile-outcome-breakdown`) là nơi thấy ảnh hưởng đầu tiên.

## Trong tuần

- Một metric sụt → `/astra-mobile-metric-investigation <metric>`. Nó loại thay đổi đo lường trước khi bàn hành vi.
- Muốn scorecard so baseline → `/astra-mobile-metrics-review tuần <x>`. Chọn full suite để không bỏ sót retention.
- Cần gửi lãnh đạo → `/astra-mobile-stakeholder-update weekly exec`, đính report tuần.

## Theo experiment

- Trước khi bật: `/astra-mobile-write-experiment` viết trang theo template của CPO và lưu experiment (và feature flag, với onboarding/paywall) trong Amplitude, không bật.
- Ngày bật: kiểm tra control có traffic, goal metric là revenue nếu là paywall/pricing, exposure event mặc định, hold-out. Playbook Amplitude Experiment Setup Instruction trong KB có checklist.
- Sau tối thiểu 2 tuần trọn, paid chín 7 ngày → `/astra-mobile-experiment-analysis <id>`. Không đọc sớm.
- Chỉ cần significance cho một arm → `/astra-mobile-ab-test-analysis`.
- Tắt experiment xong, kiểm tra rollout weights không còn trỏ vào arm thua.

## Hàng tháng

- `/astra-mobile-app-review-analysis` 30 ngày, iOS qua API; theo dõi reply coverage và refund.
- `/astra-mobile-aso-keywords` khi có thay đổi listing hoặc thị trường mới.
- `/astra-mobile-feature-health-check all` theo quý; `/astra-mobile-campaign-audit P0` theo quý.

## Trước khi build

```
/astra-mobile-write-bet <ý tưởng>  →  (workshop chọn bet)  →  /astra-mobile-write-prd <feature>  →  /astra-mobile-pre-mortem <feature>
                                     →  /astra-mobile-data-taxonomy <feature>  →  /astra-mobile-sprint-planning
```

Pre-mortem ra instrumentation bundle; data-taxonomy biến nó thành event và property cụ thể, ưu tiên điền property đang có.

## Ngày release

`/astra-mobile-release-notes <version>` cho store, `/astra-mobile-stakeholder-update launch` cho team. Hai tuần sau: `/astra-mobile-app-review-analysis` và `/astra-mobile-outcome-breakdown` để xem release rơi vào đâu.

---

# 9. Troubleshooting

| Triệu chứng | Nguyên nhân | Làm gì |
|---|---|---|
| Không thấy PM tool hoặc thiếu tool mới | Process MCP cũ còn chạy | Cmd+Q Desktop, mở lại. Kiểm tra bằng `pm-assistant` trong terminal: thấy banner FastMCP là OK |
| Skill hỏi lại Amplitude id, Figma URL | Manifest thiếu trường | `/astra-mobile-project-init <slug> fill` |
| Claude không biết app hiện tại | Custom Instructions thiếu dòng `active_app` | Dán lại từ `~/Desktop/<slug>-pm-setup.md` |
| "Sync knowledge base" không thấy tài liệu mới | Chưa `uv tool upgrade`, hoặc quên restart | Upgrade → restart → chat "sync knowledge base" |
| `fetch_app_store_reviews` trả 403 | Key thiếu role, **hoặc** app không thuộc team của key | Gọi `configure_app_store_connect()` không tham số; nó nói rõ trường hợp nào |
| Experiment analysis toàn `nan` | Control khai báo có 0% traffic | Đặt control là arm đang chạy trong config Amplitude |
| Số tuần cao bất thường so với tuần trước | Bucket tuần/tháng neo vào lịch | Xem ngày bucket; dùng funnel step 1 cho uniques |
| Một arm "thắng" nhưng số user lệch với allocation | Arm đếm theo paywall id, gộp user ngoài experiment | Định nghĩa arm theo exposure event |
| BigQuery lệch xa Amplitude đột ngột | Bảng warehouse đang rebuild (creation time hôm nay) | Chờ rebuild xong, không trích số dưới tổng |
| Version plugin hiện "48" | Đó là version của Desktop | Xem `plugin.json` hoặc changelog |
| Docling chậm lần đầu | Tải model | Chờ 2–5 phút, chỉ lần đầu |

---

# 10. FAQ

**PM cần biết code không?** Không. Prompt tiếng Việt tự nhiên là đủ. Phần duy nhất chạm terminal là cài binary.

**Tốn phí gì?** Claude Desktop. Amplitude, BigQuery, Jira theo gói team đang có. Binary và KB chạy local.

**Nhiều PM dùng chung thế nào?** Mỗi người cài binary và plugin trên máy mình. Manifest của từng app nằm trong `~/.claude-pm-data/` của mỗi người; team chia sẻ qua repo nếu muốn. KB team đi theo binary.

**Vì sao skill hay nói "chưa đo được" thay vì trả lời?** Vì đó là câu trả lời đúng khi nguồn không có. Sổ `blocked_analyses` trong manifest ghi lại để lần sau không hỏi lại.

**Dùng cho app không phải máy in được không?** Được. Mọi thứ gắn với app nằm trong manifest; skill viết theo category connector, không theo sản phẩm. `/astra-mobile-outcome-breakdown` được thiết kế để chạy không đổi trên máy in, xe, drone.

**Tôi thấy skill đưa ra quyết định sản phẩm, có nên làm theo?** Skill đưa ra khuyến nghị kèm bằng chứng và ghi rõ giả định. Quyết định là của PM. Khi test plugin, finding về sản phẩm là bằng chứng về skill, không phải việc phải làm.

**Offline được không?** Không. Desktop cần mạng. Binary và KB local.

---

# 11. Tóm tắt 1 phút

```
1. uv tool install "git+https://gitlab.com/hunghoang/pm-assistant-mcp.git"
2. Claude Desktop → Cowork Project → Customize → Plugins → Add Marketplace
   → https://gitlab.com/hunghoang/mobile-pm-toolkit.git → Install mobile-pm
3. Cmd+Q, mở lại
4. Settings → Connectors: bật Amplitude, Atlassian, BigQuery, Figma, AppsFlyer nếu có
5. New Project "<app> PM" → /astra-mobile-project-init <slug> → Cmd+V vào Custom Instructions → Save
6. Chat "sync knowledge base"
7. /astra-mobile-weekly-report
```
