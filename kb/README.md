# astraler-pm-kb: kho kiến thức PM trên Cloudflare

Worker: `https://astraler-pm-kb.thien-tranhung.workers.dev` (account Thien.tranhung, `6c1e5df4…`).
MCP: `…/mcp`. Key nằm ở Keychain, service `astraler-pm-kb-api-key`.
Thiết kế và quyết định: [docs/DESIGN.md § 9](../docs/DESIGN.md).

```
kb/
├── worker/          Worker: D1 (FTS5) + Vectorize (bge-m3) + R2, REST và MCP
├── sync/sync.mjs    đồng bộ tài liệu markdown từ pm-assistant-mcp
├── sync/images.mjs  đồng bộ ảnh theo images/manifest.json
├── images/          manifest.json và captions/ (mô tả ảnh do Claude viết)
└── eval/            bộ câu hỏi đã đóng băng + script đo
```

## Khi bên pm-assistant-mcp cập nhật tài liệu

```bash
node kb/sync/sync.mjs --dry-run   # xem trước file mới / đổi / bị xoá
node kb/sync/sync.mjs             # đẩy thật; chỉ embed lại mục có nội dung đổi
node kb/sync/images.mjs           # ảnh: chỉ nạp lại ảnh có ảnh hoặc mô tả đổi
node kb/eval/run-eval.mjs         # đo lại; so với kết quả lần trước trong docs/PROGRESS.md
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
     - Chạy `node kb/sync/images.mjs --extract-to /tmp/img` để lấy ảnh ra.
     - Nhờ Claude xem ảnh và viết `images/captions/<tên>.md` theo 4 phần: TITLE, DESCRIPTION,
       TEXT IN IMAGE (chép đúng từng chữ), VIETNAMESE.
     - Khai `caption_file` và `caption_by` trong manifest.
     - Đọc lại phần chép chữ, so với ảnh rồi mới đẩy.
   - **Ảnh hàng loạt:** bỏ trống `caption_file`. Worker tự nhờ model vision của Workers AI
     (`VISION_MODEL` trong `worker/src/index.ts`) mô tả. Model này rẻ nhưng chép chữ trong ảnh hay
     sai, nên câu trả lời phải dựa trên ảnh gốc.
3. **Đẩy lên:** `node kb/sync/images.mjs`.

`get_section` của một mục ảnh trả cả ảnh gốc (để model nhìn) lẫn một link xem ảnh có hạn 1 giờ.

## Sửa Worker

```bash
cd kb/worker
npx vitest run && npx tsc
CLOUDFLARE_ACCOUNT_ID=6c1e5df447e1aad46009468a8f9a100c npx wrangler d1 migrations apply astraler-pm-kb --remote
CLOUDFLARE_ACCOUNT_ID=6c1e5df447e1aad46009468a8f9a100c npx wrangler deploy
```

Luôn đặt `CLOUDFLARE_ACCOUNT_ID`, vì wrangler login trên máy này truy cập 12 account.
`wrangler.jsonc` cũng đã ghim `account_id`.
