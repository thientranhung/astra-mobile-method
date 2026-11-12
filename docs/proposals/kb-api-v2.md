> **Đã thay bằng [kb-api-v3.md](kb-api-v3.md) (2026-11-12): mỗi dự án một KB riêng.** Giữ lại để xem lịch sử.

# KB API v2: hợp đồng cho bước 2 (KB nhiều dự án)

Ngày 2026-11-12. Phiên `astraler-mobile-pm` viết; phiên `astraler-pm-knowledge-base` hiện thực trong repo KB; phiên `astraler-mobile-team` dùng phía đọc. Sửa hợp đồng thì sửa file này trước, rồi báo hai phiên.

## Mục tiêu

Một Worker chứa KB công ty và KB từng dự án. PM đẩy second brain của dự án lên ngăn riêng. Đội đọc ngăn dự án của mình, tìm tiếp sang KB công ty, câu chưa có đáp án vào hàng chờ cho PM.

## Bất biến (test phải chứng minh)

1. **Đường cũ chỉ là KB công ty.** `/docs`, `/ingest-doc`, `/delete-doc`, `/ingest-image`, `/stats`, `/doc`, `/section/:id` và các tool MCP khi không nêu dự án chỉ thấy và chỉ ghi KB công ty. `sync.mjs` của repo KB không bao giờ thấy, và vì vậy không bao giờ xoá, tài liệu dự án.
2. **Mọi đường đọc đều kiểm quyền**, không chỉ search: `get_section`, `get_document`, `list_documents`, phần FTS và phần vector của search. Section id đoán được, nên id thuộc dự án mà người gọi không có quyền thì trả 404 như không tồn tại.
3. **Key chung không mở được dự án.** `API_KEY` hiện tại chỉ dành cho KB công ty (sync của quản trị). Không có key nào đọc hay ghi được mọi dự án.
4. **Thêm dự án không đổi kết quả KB công ty.** Eval của KB công ty giữ nguyên điểm sau khi nạp Lumo.

## Dữ liệu (migration 0003, chỉ thêm, không đổi bảng cũ)

- `docs` và `sections` thêm cột `project TEXT NOT NULL DEFAULT '_company'`. Dòng cũ thành `_company`.
- Khoá: `docs.file_path` vẫn là khoá chính. Tài liệu dự án lưu với `file_path = 'p/<slug>/<đường dẫn trong dự án>'`. Tài liệu công ty không bao giờ bắt đầu bằng `p/` (ingest công ty từ chối đường dẫn đó). Section id băm từ `file_path` nên đã chứa dự án.
- Bảng mới:
  - `projects(slug PK, name, created_at)`; slug giống `kb.yaml` `project` (chữ thường, số, gạch ngang).
  - `members(email, project, role CHECK (role IN ('read','write')), PK(email, project))`. `project = '*'` với role `read` nghĩa là đọc mọi dự án (dành cho quản trị).
  - `project_tokens(token_hash PK, project, label, created_at, revoked_at)`: token ghi của PM, chỉ lưu SHA-256.
  - `questions(id PK AUTOINCREMENT, project, asked_by, channel, question, context, status CHECK IN ('open','answered','dropped'), answer_ref, created_at)`.
- Thêm vào `docs`: `kind` (`card` | `ledger` | `source` | `warning`, null cho tài liệu công ty), `maturity` (`draft` | `review` | `final` | `superseded` | `unknown`), `read` (0/1, chỉ có ý nghĩa với `source`).
- **Vector:** vector dự án phải không bao giờ lọt vào search công ty, kể cả khi vector công ty hiện có không mang namespace hay metadata. Phiên KB chọn cách (namespace theo dự án, hoặc metadata index + nạp lại vector công ty) **sau khi đọc tài liệu Vectorize hiện hành**, ghi lý do vào `docs/DESIGN.md` của repo KB.

## Ghi: PM đẩy second brain

Xác thực: `Authorization: Bearer <project token>`. Token chỉ ghi được dự án của nó. Quản trị cấp token bằng script admin; PM giữ trong Keychain, service `astraler-kb-<slug>-token`, không bao giờ nằm trong git.

| Route | Thân | Kết quả |
|---|---|---|
| `GET /p/:slug/docs` | | `[{path, file_hash, kind, maturity}]`. Chỉ tài liệu của dự án |
| `POST /p/:slug/ingest-doc` | `{path, content, kind, maturity, read?, file_hash}` | như `/ingest-doc` hiện tại |
| `POST /p/:slug/delete-doc` | `{path}` | |
| `GET /p/:slug/questions?status=open` | | hàng câu hỏi của dự án |
| `POST /p/:slug/questions/:id` | `{status, answer_ref}` | PM đóng câu hỏi (`answered` → `A-…`) |

Câu hỏi đội gửi qua `ask_pm` về máy PM bằng `kb.py pull-questions` (kênh ghi là `MCP #<id>`). Khi PM đánh dấu câu đó `answered → A-…` hoặc `dropped` trong `questions.md`, lần `kb.py push` sau gọi `POST /p/:slug/questions/:id` để đóng nó trên Worker.

Địa chỉ Worker của dự án nằm trong `kb.yaml`: `publish: {url: https://pm.kb.astraler.com}`.

`path` là đường dẫn tương đối trong dự án (`kb/cards/coin.md`, `docs/v1/prd-tong.md`); Worker tự thêm `p/<slug>/`.

**Hash quyết định "đã đổi":** `file_hash` do client gửi, là hash của `kb.py` (SHA-256 của văn bản đã chuẩn hoá NFC/LF, 12 ký tự đầu). Worker lưu nguyên giá trị đó và trả lại trong `GET /p/:slug/docs`. Client so hash của mình với hash đã lưu. Worker không tự băm lại để so.

## Đọc: MCP

Danh tính người đọc lấy từ đăng nhập (xem dưới). Người gọi chỉ thấy dự án mình là thành viên.

| Tool | Tham số mới | Hành vi |
|---|---|---|
| `search_knowledge` | `project?`, `scope?` = `project` \| `company` \| `both` (mặc định `both`) | `project` bỏ trống: dự án duy nhất của người gọi; có nhiều thì trả lỗi kèm danh sách. Phải là thành viên. `both`: tìm ngăn dự án trước, rồi KB công ty. Mỗi kết quả có `tier` (`project` / `company`), `project`, `maturity`, `kind`, `read`, `source` (đường dẫn + mục). Có `warning` (issue đang mở) liên quan thì trả kèm |
| `get_section`, `get_document`, `list_documents` | `project?` | Kiểm quyền như trên |
| `list_projects` | | Dự án người gọi đọc được |
| `ask_pm` | `question`, `project?`, `context?` | Ghi vào `questions` với `asked_by` = email người gọi, `channel` = `mcp`. Trả id |

Không gọi được thì nói rõ vì sao. Không trả kết quả rỗng thay cho lỗi quyền.

**Dạng lỗi** (thêm 2026-11-12 theo câu hỏi của phiên team): tool trả kết quả MCP với `isError: true`, nội dung là một khối text chứa JSON:

| `error` | Khi nào | Trường thêm |
|---|---|---|
| `project_required` | Không nêu `project` và người gọi thuộc từ 2 dự án | `projects: [{slug, name}]` |
| `not_member` | Nêu dự án mà người gọi không có quyền đọc | `project` |
| `unknown_project` | Dự án không tồn tại | `project` |
| `not_signed_in` | Phiên không có danh tính (ví dụ đăng nhập bằng key chung) mà gọi tới dự án | |

Ví dụ: `{"error":"project_required","message":"You are in 2 projects; pass project.","projects":[{"slug":"lumo","name":"Lumo"},{"slug":"demo","name":"Demo"}]}`.

**Dạng kết quả** của `search_knowledge`: mỗi kết quả có `tier`, `project` (null với KB công ty), `maturity` (một trong `draft`, `review`, `final`, `superseded`, `unknown`; null với KB công ty), `kind` (null với KB công ty), `read` (chỉ khi `kind = source`), `source: {path, heading_path, section_id}`, `snippet`, `score`. Mảng `warnings` ở mức phản hồi chứa các issue đang mở của dự án khớp với kết quả.

## Đăng nhập

**Quyết định 2026-11-12 (anh Thiện): Cloudflare Access, chỉ nhận email `@astraler.com`.** Không làm Google OAuth client ở bước này.

- Trong Zero Trust của tài khoản công ty: một app Access for SaaS kiểu OIDC, redirect về `/callback` của Worker; đăng nhập bằng **mã một lần qua email** (One-time PIN, không cần bên thứ ba); policy `Allow` với selector **Emails ending in** = `@astraler.com`. Cloudflare có mẫu cho MCP server trên Worker: `remote-mcp-cf-access` (tài liệu "SaaS-managed third-party MCP server").
- Worker đọc `ACCESS_CLIENT_ID`, `ACCESS_CLIENT_SECRET`, `ACCESS_TOKEN_URL`, `ACCESS_AUTHORIZATION_URL`, `ACCESS_JWKS_URL`, `COOKIE_ENCRYPTION_KEY` từ secret. Kiểm `id_token` bằng JWKS; danh tính phiên MCP là email trong token. Chưa có secret thì trang đăng nhập nói rõ là chưa cấu hình.
- Sau đăng nhập, Worker tra bảng `members` để biết email đọc được dự án nào. Email `@astraler.com` không có trong `members` vẫn đọc được KB công ty.
- `ask_pm` ghi `asked_by` = email. `not_signed_in` khi phiên đăng nhập bằng key chung mà gọi tới dự án.
- Trang key chung cũ (`API_KEY`) vẫn chạy trong lúc chuyển, và chỉ đọc KB công ty.
- **PM đẩy:** token dự án `write` như mục trên, không qua Access.
- Nối Google Workspace làm nhà cung cấp danh tính của Access là việc sau, khi demo cho Tech lead. Đổi chỗ đó không đổi code Worker.

## Script quản trị (repo KB)

`node scripts/admin.mjs project add <slug> <name>`, `member add <email> <slug> read|write`, `member rm`, `token issue <slug> <label>` (in token một lần, không lưu bản rõ), `token revoke`. Gọi qua route quản trị bảo vệ bằng `API_KEY`.

## Kiểm thử chung: dự án giả Lumo

`~/Documents/2.DEV/kb-sandbox/lumo-moi` (không dùng dữ liệu Spark). Phải đúng:

1. Đẩy Lumo, rồi `sync.mjs --dry-run` của KB công ty vẫn báo 0 đẩy, 0 xoá.
2. Người không là thành viên Lumo: search, `get_section` bằng id thật của Lumo, `get_document` đều không thấy Lumo.
3. Thành viên Lumo hỏi "dùng thử mấy ngày?": kết quả `tier: project`, có cả 7 và 3 ngày, có cảnh báo mâu thuẫn.
4. Thành viên Lumo hỏi một câu chỉ KB công ty có (ví dụ quy tắc đặt tên event): kết quả `tier: company`.
5. `ask_pm` từ thành viên Lumo hiện ở `GET /p/lumo/questions`.
6. Đẩy lại không đổi gì: 0 tài liệu gửi đi.
7. Eval KB công ty không đổi điểm.

## Thứ tự phát hành

1. Repo KB: code + test cục bộ. Không deploy, không migration remote, không sync thật.
2. Instance staging trên tài khoản công ty (cần anh Thiện cho phép tạo). Chạy 7 điểm trên staging với Lumo.
3. Repo KB xuất `kb-tools.json` mới sang repo plugin.
4. Skill của hai plugin dùng tool mới (`ask_pm`, `list_projects`).
5. Anh Thiện duyệt migration và deploy lên `pm.kb.astraler.com`. Sau đó mới phát hành plugin.

## Ngoài phạm vi bước 2

Slack, bộ đọc Confluence cho KB công ty, chuyển tài liệu Spark lên.

## Ghi chú hiện thực (phiên KB, 2026-11-12)

Chấp nhận các điểm sau từ bản hiện thực (repo KB, nhánh `step2-kb-api-v2`):

1. `GET /p/:slug/docs` trả mảng trần `[{path, file_hash, kind, maturity, read?}]`; `read` là 0/1 ở đây, true/false trong kết quả search.
2. Chỉ nhận `.md`; tệp khác bị 400. Frontmatter được cắt trước khi chia mục. `kind`, `maturity`, `file_hash` bắt buộc.
3. Cùng hash mà đổi `kind`/`maturity`/`read`: `skipped` + `metadata_updated: true`, không embed lại.
4. `search_knowledge` luôn trả JSON. Mỗi tầng tối đa `k` kết quả, dự án trước rồi công ty, không trộn điểm. Thêm `section_kind` (`text` | `image`).
5. Không cần `COOKIE_ENCRYPTION_KEY`. Secret Access: 5 biến `ACCESS_*`; redirect `<BASE_URL>/callback`.
6. Không có dự án và không nêu `project`: search trả KB công ty, không lỗi. `ask_pm`, `list_projects`, `scope=project` khi đó trả `not_member` (không kèm trường `project`) hoặc `not_signed_in`.
7. `get_section`/`get_document` không nêu `project`: id hay đường dẫn ngoài quyền thì "not found". Nêu `project` mà không có quyền thì `not_member`.
8. `ingest_log` có cột `project`.
9. Warning: mọi tài liệu `kind = warning` đều là issue đang mở (kb.py chỉ gửi dòng `open`).

Chưa kiểm được trên máy, chỉ kiểm được trên staging: Vectorize, Workers AI, luồng chuyển hướng của Access, và bất biến 4 ở quy mô thật (vector dự án không chiếm chỗ top-K của search công ty).

Đã thử từ phía PM trên server cục bộ: đẩy Lumo 6 tài liệu, đẩy lại 0, `/docs` công ty không thấy `p/…`.
