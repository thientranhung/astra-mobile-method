# ai-search/: tài liệu chuẩn bị cho Cloudflare AI Search

Thư mục này chỉ phục vụ **Cloudflare AI Search** (namespace `astraler`, instance `kb-mobile`,
`https://knowledge.astraler.com`). Cách tổ chức ở đây theo giới hạn của AI Search. Nếu sau này tự dựng
kho, kho đó tổ chức theo cách khác và không dùng lại thư mục này.

Làm việc ở đây bằng skill `/astraler-knowledge-ingest` của plugin astraler-knowledge (script trong `ingest/scripts/` của plugin đó; nó tìm thư mục này qua `brief.yaml`, hoặc đặt `ASTRALER_KNOWLEDGE_ROOT`).

## Cấu trúc

```
ai-search/
├── brief.yaml        cấu hình đích: instance, model, chunk, 5 trường metadata
├── slugs.yaml        tên thư mục SPARK → mã ngắn dùng trong key
├── rules.md          quy tắc biên tập tài liệu trước khi đẩy
├── manifest.template.csv   mẫu manifest cho mỗi lô
├── sources/          bản gốc nguyên vẹn (PDF, DOCX, export), mỗi lô một thư mục. Không commit
├── batches/<lô>/     manifest.csv + ghi chú của từng lô
├── kb-mobile/        cây sẽ đẩy lên. Đường dẫn trong đây chính là key trên AI Search
│   ├── _map.md       mục lục toàn instance
│   ├── co/           kiến thức chung của mảng mobile
│   │   ├── _glossary.md   thuật ngữ của công ty
│   │   └── pm/       playbook PM
│   └── prj/<slug>/   mỗi dự án một thư mục, xếp theo cây SPARK (slugs.yaml)
└── eval/questions.yaml   câu hỏi thật, đáp án kỳ vọng, tài liệu nguồn
```

## Một lô tài liệu đi thế nào

1. **Gốc:** anh Thiện đưa file gốc vào `sources/<lô>/`, và nói file nào là bản chính, file nào đã hết
   hạn hoặc bị thay. Ghi rõ ngôn ngữ chính của lô.
2. **Manifest:** Claude lập `batches/<lô>/manifest.csv` từ mẫu. Mỗi file gốc một dòng: key đích,
   5 trường metadata, owner, ngày review. Chỗ nào không chắc thì ghi `?` vào cột `hoi_lai`, không tự điền.
3. **Biên tập:** Claude viết bản markdown vào `kb-mobile/<key>` theo `rules.md`. Bản gốc không bị
   sửa hay ghi đè.
4. **Duyệt:** anh Thiện duyệt manifest và phần diff. Chưa duyệt thì không đẩy.
5. **Đẩy và kiểm:** đẩy qua Items API, rồi chạy các câu trong `eval/questions.yaml` có liên quan tới lô.

Token không bao giờ dán vào chat. Lệnh lấy token từ `npx wrangler auth token` ngay trong lệnh, hoặc từ
biến môi trường.
