# Thiết kế astraler-pm-knowledge-base

Chuyển từ `astraler-mobile-pm/docs/DESIGN.md` § 9 ngày 2026-11-12, khi tách repo. Đường dẫn `kb/...` trong phần dưới nay là gốc của repo này.

## 9. Kho kiến thức trên Cloudflare (`astraler-pm-kb`)

Anh chốt ngày 2026-11-10:
- dựng instance **riêng**, không dùng chung `astraler-news`;
- đặt trên account Cloudflare công ty `Minhuyendo@gmail.com's Account` (`0f7fa74a…`), chuyển từ account cá nhân `6c1e5df4…` ngày 2026-11-11;
- dùng **một API key duy nhất**, cùng kiểu với `astraler-news`.

Ở lại Cloudflare, không dùng Supabase: `bge-m3` đa ngôn ngữ có sẵn, chi phí nằm trong gói Workers Paid.

**Bốn tầng:**

1. **Nguồn.** Shallow clone repo `pm-assistant-mcp` (GitLab, public), lấy
   `src/pm_assistant/bundled_data/raw/**/*.md`, bỏ `.xlsx` và `.pdf.original`. Mỗi mục giữ
   provenance: `page_id`, `fetched_at` và tác giả lấy từ dòng đầu file, cùng commit SHA của upstream.
   Sau này có quyền vào space `PM` thì thêm bộ đọc Confluence theo `page_id` + `version`.
2. **Cắt.** Cắt theo heading, mỗi mục là một item, giữ đường dẫn heading. Mục quá dài thì tách
   theo đoạn văn, vì embedding chỉ nhận khoảng 2.000 ký tự đầu. Tìm theo item, trả về cả mục,
   hoặc cả tài liệu khi cần.
3. **Tìm.** Worker `astraler-pm-kb` gồm D1 (FTS5 BM25), Vectorize (`bge-m3`, 1024 chiều, cosine)
   và R2 (bản gốc). Hai cách tìm gộp bằng RRF. Code lấy từ `astraler-news` nhưng cấu hình, D1,
   Vectorize, R2, KV và key đều riêng. Có MCP (bearer key + OAuth bằng key) với các tool
   `search_knowledge`, `get_section`, `get_document`, `list_documents`.
4. **Đo.** `kb/eval/queries.yaml` là bộ câu hỏi Việt + Anh, mỗi câu ghi tài liệu và mục đúng.
   Bộ này đóng băng trước lần tìm đầu tiên trên index mới. Mỗi lần sync thì chạy và ghi
   recall@5 + MRR. Mốc so sánh là Chroma cũ: 8/8 câu tiếng Anh, 3/5 câu tiếng Việt.

**Sync:** `kb/sync/sync.mjs` so SHA256 từng file với danh sách trên Worker, rồi đẩy file mới
hoặc đã đổi và xoá file đã mất. Có chặn an toàn: nguồn ra 0 file thì dừng, không xoá index.
Chạy tay từ Mac. Anh quyết **không** dùng GitHub Actions (2026-11-10).

**Chưa làm:** nối plugin. Có 19 chỗ gọi `search_knowledge` và tên tool trùng với pm-assistant.
Phần này chờ anh xem kết quả đo trước.
