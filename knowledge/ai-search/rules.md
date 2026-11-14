# Quy tắc biên tập trước khi đẩy lên AI Search

AI Search tự cắt tài liệu theo token (chunk 1024, chồng 10%). Mình chỉ điều khiển được **ranh giới
file** và **chữ trong file**. Các quy tắc dưới nhằm cho mỗi đoạn bị cắt ra vẫn tự hiểu được.

## Ba quy tắc cứng

1. **Không bịa, không đổi số liệu hay quyết định** của tài liệu gốc. Chỉ đổi định dạng và thêm khối đầu file.
2. **Chỗ mơ hồ thì đánh dấu `[HỎI LẠI: …]`** và ghi vào cột `hoi_lai` của manifest. Không tự điền.
3. **Bản biên tập là bản riêng** trong `kb-mobile/`. Bản gốc trong `sources/` không bị sửa.

## Khối đầu file (bắt buộc)

Mỗi file mở đầu bằng khối này. Nó thay cho trường "context" mà docs cũ nhắc tới: docs ngày 2026-11-13
không còn trường đó, nên tóm tắt nằm trong chữ, không tốn slot metadata.

```markdown
# <Tên tài liệu> — <mục, nếu file là một mục tách ra>

> **<Loại> · <Dự án hoặc Công ty> · v<version> · <status> · <doc_date>**
> Tóm tắt: <2–3 câu: tài liệu nói gì, cho ai, quyết định chính>
> Nguồn: <link Confluence/Jira hoặc tên file gốc> · Owner: <người> · Thay cho: <key bản cũ, nếu có>
```

## Chia file

- Tài liệu ngắn hơn khoảng **1.000 token** (khoảng 700 từ tiếng Anh, hoặc 3–4 đoạn dài tiếng Việt): một file.
- Dài hơn: **mỗi mục `##` một file** trong thư mục mang tên tài liệu, ví dụ
  `prj/lumo/2-prd/prd-bet/paywall/02-goi-tra-phi.md`. Mỗi file đều có khối đầu file, ghi "mục 2/6".
- Một mục vẫn quá dài thì tách tiếp theo `###`. Không cắt giữa một bảng.

## Viết cho dễ tìm

- Heading rõ ràng, một ý một mục.
- Câu trả lời nằm cùng đoạn với bối cảnh của nó. Viết "Lumo dùng thử 7 ngày (PRD v3, §2)", không viết
  "như trên".
- Bảng giữ nguyên vẹn. Bảng rộng quá 1 chunk thì tách theo nhóm dòng, và lặp lại hàng tiêu đề ở mỗi phần.
- Từ viết tắt lần đầu xuất hiện thì viết đầy đủ, và phải có trong `co/_glossary.md`.
- Hình ảnh: mô tả bằng chữ những gì hình truyền đạt mà chữ chưa nói.

## Version

- Key bản mới nhất **không** mang version: `prj/lumo/2-prd/prd-bet/paywall.md`, metadata
  `version = "3"`, `is_latest = true`.
- Khi có v4:
  - đẩy v4 vào đúng key đó;
  - đẩy bản v3 sang `prj/lumo/9-arc/2-prd/prd-bet/paywall@v3.md`, với `is_latest = false` và
    `status = superseded`.
- AI Search không có API sửa metadata, nên đổi `is_latest` nghĩa là đẩy lại file.
- Bản cũ còn `draft` hoặc `review` thì **thay thẳng** ở cùng key, không lưu trữ: chưa ai dựa vào nó như bản chốt.
  Chỉ bản đã `final` mới chuyển sang `9-arc/…@v<cũ>` (2026-11-14).
- Tài liệu không có version thì **không đẩy**. Ghi `?` vào `hoi_lai` và hỏi anh Thiện.

## Không bao giờ đưa lên

- Token, mật khẩu, khoá API, thông tin cá nhân của khách hàng hay người dùng.
- Những gì anh Thiện ghi trong cột `loai_bo` của manifest.
- Endpoint hiện chưa có Access: chưa đẩy tài liệu nhạy cảm.
