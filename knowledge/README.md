# knowledge/: kho kiến thức PM

Kho kiến thức PM của Astraler (`astraler-pm-kb`): nội dung, Worker trên Cloudflare, sync và bộ đo. Anh Thiện vận hành với vai quản trị KB. Nằm trong repo `astra-mobile-method` từ 2026-11-13 (trước đó là repo riêng `astraler-pm-knowledge-base`, tách khỏi `astraler-mobile-pm` ngày 2026-11-12.

Worker: `https://pm.kb.astraler.com`, trên account công ty (`Minhuyendo@gmail.com's Account`, `0f7fa74a…`).
MCP: `…/mcp`. Key nằm ở Keychain, service `astraler-pm-kb-api-key`.
Kết nối: plugin `astra-mobile-method` và `astra-mobile-team` đã khai sẵn MCP `astra-mobile-knowledge`; người dùng chỉ đăng nhập qua `/mcp` bằng key của team.
Thiết kế và quyết định: [docs/DESIGN.md](docs/DESIGN.md). Cập nhật nội dung: lệnh `/knowledge-update` (xem `CLAUDE.md`).

```
content/
  upstream/          bản chụp bundled_data/raw của pm-assistant-mcp (commit trong UPSTREAM.json)
  standards/         bản chụp tài liệu CPO (Experiments Template, Bet Quality Bar)
  astraler/          tài liệu Astraler tự viết, nạp dưới Astraler/
worker/              Worker: D1 (FTS5) + Vectorize (bge-m3) + R2, REST và MCP
instances/           cấu hình từng instance (pm.jsonc)
sync/sync.mjs        đẩy content/ lên Worker: chỉ phần đã đổi, xoá phần đã mất
sync/images.mjs      đồng bộ ảnh theo images/manifest.json
images/              manifest.json và captions/ (mô tả ảnh do Claude viết)
eval/                bộ câu hỏi đã đóng băng + script đo
```

## Khi bên pm-assistant-mcp cập nhật tài liệu

Dùng `/knowledge-update`. Nó làm các bước dưới đây theo thứ tự và dừng chờ duyệt trước khi đẩy.

```bash
node sync/sync.mjs --dry-run   # xem trước file mới / đổi / bị xoá
node sync/sync.mjs             # đẩy thật; chỉ embed lại mục có nội dung đổi
node sync/images.mjs           # ảnh: chỉ nạp lại ảnh có ảnh hoặc mô tả đổi
node eval/run-eval.mjs         # đo lại; so với kết quả lần trước trong docs/PROGRESS-before-split.md
```

Vectorize nạp bất đồng bộ. `run-eval.mjs` tự dừng nếu vector chưa nạp xong. Khi đó chờ một lúc
rồi chạy lại.

## Thêm một ảnh

1. **Khai ảnh** trong `images/manifest.json`:
   - `pdf`, `page`, `index` (theo `pdfimages -list`);
   - `file_path` và `heading_path` của mục chứa ảnh;
   - `name`.
2. **Mô tả ảnh.** Có hai cách:
   - **Ảnh quan trọng** (sơ đồ, quy trình, bảng số): nhờ Claude trong một phiên Claude Code.
     - Chạy `node sync/images.mjs --extract-to /tmp/img` để lấy ảnh ra.
     - Nhờ Claude xem ảnh và viết `images/captions/<tên>.md` theo 4 phần: TITLE, DESCRIPTION,
       TEXT IN IMAGE (chép đúng từng chữ), VIETNAMESE.
     - Khai `caption_file` và `caption_by` trong manifest.
     - Đọc lại phần chép chữ, so với ảnh rồi mới đẩy.
   - **Ảnh hàng loạt:** bỏ trống `caption_file`. Worker tự nhờ model vision của Workers AI
     (`VISION_MODEL` trong `worker/src/index.ts`) mô tả. Model này rẻ nhưng chép chữ trong ảnh hay
     sai, nên câu trả lời phải dựa trên ảnh gốc.
3. **Đẩy lên:** `node sync/images.mjs`.

`get_section` của một mục ảnh trả cả ảnh gốc (để model nhìn) lẫn một link xem ảnh có hạn 1 giờ.

## Cấu trúc nhiều KB

Một codebase (`worker/`), mỗi KB một file `instances/<kb>.jsonc` và một bộ tài nguyên riêng:
Worker, D1, R2 và KV đặt tên `astraler-<kb>-kb`, Vectorize `astraler-<kb>-kb-bge-m3`, domain
`<kb>.kb.astraler.com`. Địa chỉ công khai của instance lấy từ `vars.BASE_URL` trong file đó,
không nằm trong code. Hiện có: `pm`.

## Tài liệu ngoài upstream (`Standards/`)

`sync.mjs` nạp thêm các snapshot chuẩn của team mà upstream không có, đọc thẳng từ
`plugins/astra-mobile-method/standards/` (danh sách `EXTRA_DOCS` trong script):
`Standards/Experiments Template.md` và `Standards/Bet Quality Bar.md`. Sửa snapshot thì lần sync
sau tự cập nhật; bước xoá không đụng tới chúng. Muốn thêm tài liệu nữa thì thêm một dòng vào
`EXTRA_DOCS`, không nạp tay qua `/ingest-doc` (lần sync sau sẽ xoá).

## Sửa Worker

```bash
cd worker
npx vitest run && npx tsc
npx wrangler d1 migrations apply astraler-pm-kb --remote -c ../instances/pm.jsonc
npm run deploy:pm
```

Luôn truyền `-c ../instances/<kb>.jsonc`. `account_id` ghim trong file đó **đè lên** biến môi trường
`CLOUDFLARE_ACCOUNT_ID`, và wrangler login trên máy này truy cập nhiều account. Chạy wrangler từ
thư mục có config sẽ lặng lẽ đi vào account trong config, đã từng liệt kê nhầm sang account cá nhân.

Key: `API_KEY` là secret của Worker (`wrangler secret put API_KEY -c ../instances/pm.jsonc`).
Bản sao nằm ở Keychain, service `astraler-pm-kb-api-key`; hai nơi phải cùng một giá trị. Đừng dùng
`security … -U` khi đã có mục cũ khác tên tài khoản: nó tạo mục thứ hai và `find-generic-password`
trả mục cũ.

## Thêm một KB mới (ví dụ Spark)

1. Copy `instances/pm.jsonc` thành `instances/spark.jsonc`, đổi mọi `pm` thành `spark`: `name`,
   `database_name`, `bucket_name`, `index_name`, `routes`, `BASE_URL`. Bỏ trống `id` / `database_id`.
2. Tạo tài nguyên trên account công ty: `wrangler d1 create`, `vectorize create --dimensions=1024
   --metric=cosine`, `kv namespace create`, `r2 bucket create`; điền ID vào file instance.
3. Thêm script `deploy:spark` vào `worker/package.json`, chạy migration rồi `npm run deploy:spark`.
4. Đặt `API_KEY` riêng cho KB đó và lưu Keychain service `astraler-spark-kb-api-key`.
5. Domain hai cấp (`spark.kb.astraler.com`) cần vài phút để cấp chứng chỉ; trong lúc đó TLS báo
   `handshake failure` hoặc 500, chờ rồi thử lại.
6. Nạp tài liệu bằng script sync riêng của KB đó (`sync.mjs` hiện chỉ dành cho KB PM).
