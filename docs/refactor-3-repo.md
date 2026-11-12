# Tách thành ba repo: kế hoạch refactor (bản nháp 1)

Ngày 2026-11-12. Theo bức tranh anh Thiện đưa ra. Chưa làm gì; chờ duyệt.

## Bức tranh

```mermaid
flowchart LR
  subgraph UP["Repo anh Hùng (GitLab, chỉ đọc)"]
    PMA["pm-assistant-mcp<br/>tool + raw/"]
    TK["mobile-pm-toolkit<br/>skill"]
  end
  CONF["Confluence, PDF, ảnh<br/>(anh tự kéo về sau này)"]

  subgraph KBR["astraler-pm-knowledge-base · anh Thiện vận hành"]
    CONTENT["content/<br/>upstream/ + astraler/"] --> SYNC["sync, eval"] --> W[("Worker chung<br/>pm.kb.astraler.com")]
  end

  subgraph PMR["astraler-mobile-pm · plugin cho PM"]
    SK["skill (từ toolkit)"]
    SRV["server tool (từ pm-assistant)"]
    PKB["second brain dự án<br/>kb-template, agent"]
  end

  subgraph TR["astraler-mobile-team · plugin cho đội"]
    ASK["/astra-mobile-ask"]
  end

  PMA -->|raw/| CONTENT
  CONF -.->|sau này| CONTENT
  TK -.->|port tay| SK
  PMA -.->|port tay| SRV
  SK -->|đọc KB công ty| W
  PKB -->|đẩy KB dự án| W
  ASK -->|chỉ đọc| W
```

| Repo | Giữ gì | Ai làm việc ở đây |
|---|---|---|
| `astraler-pm-knowledge-base` (mới) | Nội dung KB công ty (`content/upstream`, `content/astraler`), Worker, sync, ảnh, bộ đo, lệnh `/kb-update` | Anh Thiện, vai quản trị KB |
| `astraler-mobile-pm` (repo hiện tại) | Plugin PM: skill, server tool, standards, lăng kính, second brain dự án | Anh Thiện khi sửa plugin; PM cài plugin |
| `astraler-mobile-team` (mới) | Plugin đội: `.mcp.json` + `/astra-mobile-ask` | Dev, designer, backend, QA cài |

Worker chung nằm ở repo KB. Cả KB công ty và KB các dự án đều chạy trên Worker này, nên bước 2 (tách dự án, đăng nhập Google) sẽ làm ở repo KB.

## Các bước

### Bước 0. Chốt mốc ở repo plugin

Commit toàn bộ việc hôm nay (bước 1 second brain, đổi tên, validator, `docs/proposals/`) thành v2.3.0. Từ mốc này mới tách, để lịch sử rõ ràng.

### Bước 1. Tạo `astraler-pm-knowledge-base`

1. `git subtree split --prefix=kb` để lấy `kb/` kèm 5 commit lịch sử của nó sang repo mới `~/Documents/5.GITHUB/astraler-pm-knowledge-base`.
2. Sắp lại thư mục:
   ```
   astraler-pm-knowledge-base/
   ├── CLAUDE.md                  luật vận hành: kéo, diff, duyệt, đẩy, đo; không push lên repo anh Hùng
   ├── .claude/commands/kb-update.md
   ├── content/
   │   ├── upstream/              bản chụp raw/ của anh Hùng + UPSTREAM.md (commit đã đồng bộ)
   │   └── astraler/              tài liệu Astraler tự viết (rỗng lúc đầu)
   ├── standards/                 2 bản chụp tài liệu CPO mà sync đang đẩy (xem điểm cần quyết 2)
   ├── worker/  instances/  sync/  images/  eval/
   └── docs/                      phần KB của DESIGN.md § 9 và PROGRESS chuyển sang
   ```
3. Sửa `sync.mjs`: đọc `content/` trên máy, không tự clone GitLab nữa; nội dung trong `astraler/` không bao giờ bị xoá vì không có ở upstream.
4. Lệnh `/kb-update`: `git pull` bản sao repo anh Hùng → diff `raw/` từ commit đã đồng bộ → chép vào `content/upstream/` → `sync --dry-run` → **dừng chờ anh duyệt** → đẩy → chạy bộ đo → ghi commit.
5. Kiểm: test Worker chạy được; `wrangler deploy --dry-run` qua; `sync --dry-run` báo **0 thay đổi** so với Worker đang chạy. Đó là bằng chứng nội dung không lệch. Không deploy.

### Bước 2. Tạo `astraler-mobile-team`

1. `git subtree split --prefix=plugins/astraler-mobile-team` sang repo mới.
2. Thêm `.claude-plugin/marketplace.json` riêng, để đội cài: `/plugin marketplace add <repo>` rồi `/plugin install astraler-mobile-team`.
3. README nói rõ: chưa phát cho đội cho tới khi xong bước 2 của KB.

### Bước 3. Dọn repo plugin

1. Xoá `kb/` và `plugins/astraler-mobile-team/`; bỏ dòng team khỏi `marketplace.json`.
2. Validator: danh sách tool KB lấy từ file hợp đồng `scripts/kb-tools.json`, chép từ repo KB. Repo plugin tự kiểm được mà không cần repo KB nằm cạnh. Repo KB có một lệnh để cập nhật file này khi thêm tool (ví dụ `ask_pm` ở bước 2).
3. Sửa chỗ nhắc `kb/...` trong `CLAUDE.md`, `docs/DESIGN.md`, `docs/PROGRESS.md`, `setup/pm-assistant.md` và 3 skill (`knowledge-search`, `audit-skills`, `data-taxonomy`): đổi thành "repo `astraler-pm-knowledge-base`".
4. Chạy validator, test server, test `kb.py`, `claude plugin validate`. Lên v2.4.0.

### Bước 4. Ghi lại

Cập nhật memory (đường dẫn repo, ai vận hành gì) và CLAUDE.md cả ba repo. `CLAUDE.md` của repo plugin trỏ sang hai repo kia.

## Không đổi

- Worker đang chạy, domain `pm.kb.astraler.com`, key trong Keychain `astraler-pm-kb-api-key`, tài khoản Cloudflare công ty.
- PM không phải làm gì: tên plugin, tên lệnh, cách cài MCP của KB giữ nguyên.
- Không push gì lên repo anh Hùng.

## Điểm cần anh quyết

1. **Remote GitHub cho hai repo mới.** Tạo repo riêng tư trên GitHub giống repo plugin (`thientranhung/...`), hay để trên máy trước? Tạo remote là việc ra ngoài, em làm khi anh bảo.
2. **Hai bản chụp tài liệu CPO** (Experiments Template, Bet Quality Bar) hiện nằm trong `standards/` của plugin, và sync đẩy chúng lên KB. Sau khi tách, em đề xuất KB giữ một bản sao trong `standards/` của repo KB, đồng bộ bằng `/kb-update`. Plugin vẫn giữ bản của nó, vì skill đọc bản đó.
3. **Thứ tự.** Em đề xuất làm Bước 0 → 1 → 3 → 2 trong một lượt. Repo team nhỏ, tách sau cùng.
