# KB API v3: mỗi dự án một KB riêng (thay v2)

Ngày 2026-11-12. Thay [kb-api-v2.md](kb-api-v2.md) theo chỉ đạo của anh Thiện trong phiên KB. Phiên `astraler-mobile-pm` viết; phiên `astraler-pm-knowledge-base` hiện thực; phiên `astraler-mobile-team` dùng phía đọc. Sửa hợp đồng thì sửa file này trước.

## Hai loại KB

**Tên gọi (anh Thiện, 2026-11-12):** **KB PM** là kiến thức của PM (CPO, Data, playbook), MCP `astraler-pm-kb`. **KB Prj** là kiến thức của một dự án, MCP `astraler-<project>-kb` (ví dụ `astraler-lumo-kb`). PM dùng KB PM và bộ skill của plugin `astraler-mobile-pm` để làm tài liệu, phân tích, feature, taxonomy, rồi đẩy kết quả lên KB Prj.

| | KB PM (`astraler-pm-kb`) | KB dự án (`astraler-<slug>-kb`) |
|---|---|---|
| Chứa | Triết lý, playbook, tài liệu CPO, cách đọc dữ liệu. Nhỏ, chọn lọc, ít đổi | Kiến thức một app: PRD, card, quyết định, điểm mở, taxonomy... Lớn, đổi liên tục |
| Ví dụ câu hỏi | "Số Amplitude này đọc thế nào?" | "Vừa rồi taxonomy nâng cấp gì?" |
| Ai ghi | Quản trị KB, qua `/kb-update` (repo KB) | PM của dự án, qua `/astra-mobile-project-kb push` |
| Ai đọc | Mọi người | Đội của dự án đó |
| Địa chỉ | `https://pm.kb.astraler.com` (giữ nguyên) | `https://<slug>.kb.astraler.com` |

Cùng một code Worker. Mỗi KB một file `instances/<slug>.jsonc` với D1, Vectorize, R2, KV và key riêng. Không có cột `project`, không có ngăn, không có tool tìm hai nơi một lần. KB PM không đổi gì.

Lý do kỹ thuật: probe trên staging (2026-11-12) cho thấy truy vấn Vectorize không nêu namespace vẫn quét vector có namespace. Dồn chung thì vector dự án chiếm chỗ kết quả của KB PM khi dự án lớn.

## Người dùng nạp MCP nào

- Mọi người: MCP `astraler-pm-kb`.
- Ai làm dự án nào: thêm MCP `astraler-<slug>-kb` của dự án đó.
- Skill dạy dùng từng MCP: câu hỏi về app thì hỏi KB dự án; câu hỏi về cách làm thì hỏi KB PM; mỗi câu trả lời ghi rõ lấy từ KB nào.

## Tool (giống nhau trên mọi KB)

`search_knowledge`, `get_section`, `get_document`, `list_documents`: như hiện tại. Mô tả tool nói KB này chứa gì (lấy từ biến `KB_DESCRIPTION` của instance).

Kết quả của KB dự án có thêm `kind` (`card` | `ledger` | `source` | `warning` | `changelog`), `maturity` (`draft` | `review` | `final` | `superseded` | `unknown`), `read` (chỉ với `source`), và `warnings` ở mức phản hồi (issue đang mở khớp câu hỏi). KB PM trả các trường đó là null.

Chỉ KB dự án (instance có `KB_KIND = "project"`):

| Tool | Tham số | Hành vi |
|---|---|---|
| `ask_pm` | `question`, `context?` | Ghi hàng chờ; `asked_by` = danh tính phiên đăng nhập. Trả id |
| `recent_changes` | `since?` (ngày ISO, mặc định 14 ngày trước), `limit?` | Tài liệu và mục đổi từ `since`, mới nhất trước, mỗi dòng có ngày, `path`, `heading_path`, `kind`, `maturity`, `change` (`added` / `changed` / `removed`). Kèm các mục của `kb/CHANGELOG.md` trong khoảng đó, vì đó là lời PM giải thích thay đổi |

`recent_changes` lấy dữ liệu từ hai nơi: Worker ghi `changed_at` cho mỗi mục khi `content_hash` đổi (và ghi mục bị xoá); PM đẩy `kb/CHANGELOG.md` với `kind = changelog`, mỗi bản là một tiêu đề `## <kb_version> · <ngày>`.

## Ghi: PM đẩy second brain

Xác thực: `Authorization: Bearer <token ghi>`. Quản trị KB cấp bằng `admin.mjs token issue <label>` trên instance của dự án; PM giữ trong Keychain `astraler-kb-<slug>-token`. `API_KEY` của instance chỉ dành cho quản trị.

| Route | Thân | Kết quả |
|---|---|---|
| `GET /docs` | | `[{path, file_hash, kind, maturity, read}]` |
| `POST /ingest-doc` | `{path, content, kind, maturity, read?, file_hash}` | `file_hash` là hash của `kb.py`; Worker lưu nguyên và dùng để so |
| `POST /delete-doc` | `{path}` | |
| `GET /questions?status=open` | | hàng câu hỏi |
| `POST /questions/:id` | `{status, answer_ref}` | PM đóng câu hỏi |

Trên KB PM các route này giữ nguyên như hôm nay (sync bằng `API_KEY`); không có `/questions`.

`kb.yaml` của dự án: `publish: {url: https://<slug>.kb.astraler.com}`.

## Đăng nhập đọc

KB Prj được nhiều loại client đọc: Claude Code, claude.ai, Cowork, và công cụ của designer (Figma) hay AI khác qua MCP. Vì vậy Worker nhận **hai cách**:

1. **Trang nhập key** (`/authorize`, như KB PM hiện nay): client hỗ trợ OAuth mở trang này, người dùng dán key đọc của KB Prj một lần.
2. **Header cố định** `Authorization: Bearer <key đọc>` trên `/mcp`: cho client chỉ cấu hình được header, không chạy được luồng OAuth.

Key đọc khác token ghi của PM, do quản trị KB cấp (`admin.mjs token issue <label> read`), thu hồi được. Figma và Claude Design hỗ trợ cách nào thì chưa kiểm; kiểm khi thử thật.


**Chưa chốt (anh Thiện):** khoá đọc riêng mỗi KB dự án (dán một lần qua trang `/authorize`), hay đăng nhập email `@astraler.com` qua Cloudflare Access. Code giữ trang `/authorize` hiện tại, nhận `API_KEY` của instance hoặc một token đọc do quản trị cấp; Access làm sau mà không đổi tool.

## Bỏ so với v2

Migration project/members, route `/p/:slug/*`, `list_projects`, tham số `project`/`scope`, `tier`, lỗi `project_required`/`not_member`/`unknown_project`, Access ở bước này.

## Kiểm thử: dự án giả Lumo

Instance thử: staging hiện có (`astraler-pm-kb-staging`) dùng làm KB dự án Lumo (`KB_KIND = "project"`).

1. Đẩy Lumo, đẩy lại: 0 tài liệu gửi đi.
2. Hỏi "dùng thử mấy ngày?": thấy cả 7 và 3 ngày, có cảnh báo mâu thuẫn.
3. Sửa §2 của `prd-tong.md`, cập nhật, đẩy: `recent_changes` trả đúng mục đó và mục CHANGELOG mới.
4. `ask_pm` hiện ở `GET /questions`; `kb.py pull-questions` kéo về; PM trả lời, đẩy lại: câu hỏi đóng.
5. KB PM (`pm.kb.astraler.com`) không đổi gì: sync dry-run 0 thay đổi, eval giữ điểm.

## Thứ tự phát hành

1. Repo KB: code + test cục bộ.
2. Deploy lên staging (Lumo), chạy 5 điểm.
3. Anh Thiện duyệt: tạo instance thật cho dự án đầu tiên, deploy code mới lên `pm.kb.astraler.com` (chỉ khi code đổi phần dùng chung).
4. Skill hai plugin dùng tool mới; phát hành plugin.
