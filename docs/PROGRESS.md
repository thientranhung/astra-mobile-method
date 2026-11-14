> **2026-11-14:** mọi thứ về kho kiến thức đã rời repo này: dữ liệu ở `astraler-pm-knowledge-base`, plugin và Worker ở `astraler-knowledge-plugin`. Phần dưới là lịch sử.

# Tiến độ chuyển sang Claude Code

Cập nhật 2026-11-10. Thiết kế: [DESIGN.md](DESIGN.md). Repo gốc để đối chiếu:
`../mobile-pm-toolkit-main` (giữ nguyên, không sửa).

## Giai đoạn 1: đã xong

- Đổi tên plugin: `plugins/astraler-mobile-pm/`, `plugin.json` và `marketplace.json` lên v2.0.0
  (marketplace `astraler-pm`).
- `.mcp.json` rút gọn còn `pm-assistant`, `apple-docs`, `android-docs`, `figma-astraler-mcp`.
- Tầng chuẩn `standards/`: `registry.yaml` (14 loại, ánh xạ vào thư mục Spark), `README.md`, và
  ba chuẩn `prd/`, `bet/`, `experiment/` ở trạng thái `unverified`, có `REVISIONS.md`. Template
  bet và experiment đã tách khỏi SKILL.md, còn template và rubric PRD chuyển từ `references/`.
- Skill mới `/sync-standards` (list / check / `<type> <URL>`). Skill này ghi vào bản git checkout,
  không ghi vào bản plugin đã cài.
- Hook `SessionStart` (`hooks/hooks.json` + `hooks/session_start.py`): nạp MANDATORY RULES,
  SKILL vs TOOL, KNOWLEDGE BASE (khoảng 8 KB) cùng `active_app` từ `.claude/astraler-pm.json`.
  Đã chạy thử cả hai trường hợp có app và không có app.
- `setup/pm-assistant.md`: thêm quy tắc 9 (đi theo tầng chuẩn và nộp tài liệu vào Spark), bỏ các
  chỗ ghi riêng cho Desktop.
- `/project-init` bước 9 giờ ghi `.claude/astraler-pm.json`, không còn bước dán Custom Instructions.
- Bỏ "Custom Instructions" và "Claude Desktop" trong write-prd/bet/experiment, data-taxonomy,
  first-product-analysis, weekly-report.
- `scripts/validate-skills.py` trỏ sang plugin mới, quét thêm `standards/*/*.md`.
  Kết quả: **0 lỗi, 3 cảnh báo** (cả ba đã có từ trước).

## Giai đoạn 1: làm thêm (phiên 2, 2026-11-10)

- `standards/README.md` có thêm mục **Filing a document**: chọn space, dò thư mục bằng
  `searchConfluence`, hỏi PM, gọi `createConfluenceContent`. Không có kết nối thì lưu
  `./pm-docs/<type>/`. Không bao giờ tự tạo thư mục.
- Bước nộp tài liệu của `write-prd`, `write-bet` và `write-experiment` giờ trỏ vào mục đó.
  - PRD chọn thư mục con theo track: bet → `bet`, experiment → `experiment`, maintenance → `fix`.
  - Experiment chọn `ios` hoặc `android` theo *Targeting*. Test chạy cả hai nền tảng thì hỏi PM để
    ở thư mục nào, không tách trang.
- `data-taxonomy` bước 8: file xlsx giờ chép vào `./pm-docs/data-taxonomy/`, bỏ đoạn Desktop Project.
- Viết lại cho Claude Code: `README.md` (gốc repo và trong plugin), `CONNECTORS.md`, `CLAUDE.md`.
- `.gitignore`: thêm `pm-docs/` và `.claude/astraler-pm.json`, đổi đường dẫn sang `plugins/*/`.
- Validator chấp nhận thêm `/mcp`. Kết quả: **0 lỗi, 3 cảnh báo** (cả ba đã có từ trước).

## Giai đoạn 1: còn lại

1. ~~Kiểm tra folder làm parent~~: **xong**, kiểm bằng schema của tool, không ghi lên SPARK.
   `parent.parentContentId` nhận ID của bất kỳ nội dung nào, và `parentContentUrl` nhận đường dẫn
   `/folder/{id}`. Bước 4 của "Filing a document" đã thêm `getConfluenceSpace` và
   `getContentFormatGuide` như tool yêu cầu.
2. ~~Cài thử plugin~~: **đã kiểm** bằng `claude --plugin-dir` (Claude Code 2.1.322).
   `claude plugin validate` qua cả marketplace lẫn plugin (chỉ cảnh báo thiếu icon). Nạp được
   38 lệnh, hook SessionStart và 4 MCP server. Hook in đúng khối `<astraler-mobile-pm>`. Gõ lệnh
   không cần tiền tố cũng chạy. Bước tiếp theo: anh tạo folder `spark`, cài qua marketplace và
   chạy `/project-init`.
3. `docs/PM-Assistant-*.md` và `docs/GA4-*.md` vẫn mô tả cách cài Desktop. Viết lại hoặc bỏ đi.
   Bộ sinh `.docx` không chuyển sang repo này.

## Kho kiến thức trên Cloudflare (2026-11-10)

Thiết kế: [DESIGN.md § 9](DESIGN.md). Code nằm ở `kb/` (worker, sync, eval).

**Đã chạy thật:**
- Worker `https://pm.kb.astraler.com`, account công ty `0f7fa74a…` (chuyển từ account cá nhân ngày 2026-11-11; eval cấp mục r@1 0.784 → 0.811, cấp tài liệu không đổi).
- D1 `astraler-pm-kb`, Vectorize `astraler-pm-kb-bge-m3`, R2 `astraler-pm-kb-raw`, KV `astraler-pm-kb-oauth`.
- Key mới nằm ở Keychain `astraler-pm-kb-api-key`. Không có key thì `/search`, `/docs`, `/mcp` đều trả 401.
- Sync lần đầu từ GitLab @ `76c074e`: 23 tài liệu, 758 mục, embed đủ 758. Chạy lại ra 0 thay đổi.
- Eval (`kb/eval/results/2026-11-10-first.json`): 25 câu, 2 câu ngoài kho không tính điểm.
  Mức tài liệu, so với Chroma cũ trên cùng 23 câu:

  | | R@1 en | R@1 vi | R@5 en | R@5 vi |
  |---|---|---|---|---|
  | Chroma cũ (MiniLM) | 91% | **50%** | 100% | 83% |
  | Mới, semantic | 100% | **92%** | 100% | 100% |
  | Mới, hybrid | 91% | 83% | 100% | 100% |
  | Mới, keyword | 91% | 67% | 100% | 75% |

  Mức mục, chế độ semantic: R@1 91%, R@5 100%. Hybrid đang **kém hơn** semantic, vì keyword
  yếu với câu tiếng Việt (tài liệu viết bằng tiếng Anh) mà RRF lại cho hai bên trọng số ngang nhau.

**Ảnh (thử ngày 2026-11-10):**
- 3 ảnh tách từ PDF gốc theo `kb/images/manifest.json` bằng `node kb/sync/images.mjs`.
- Mỗi ảnh lưu vào R2 và được Llama 4 Scout (Workers AI) mô tả. Phần mô tả được embed thành một
  mục `kind='image'`.
- `get_section` trả cả ảnh gốc (MCP image content) lẫn link có chữ ký, hạn 1 giờ. Sửa chữ ký,
  bỏ chữ ký hay link hết hạn đều bị 403.
- Tìm bằng câu tiếng Việt: ảnh ở hạng 1–2 cả 4 câu thử. Eval chữ không đổi, tức không bị tụt điểm.
- **Yếu:** Llama 4 Scout chép chữ trong ảnh sai nhiều ("Calculate standard error…" thành
  "Cataloged…", "By Use Case" thành "By User Case"). Phần mô tả dùng tốt để tìm, nhưng câu trả
  lời phải dựa vào ảnh gốc. Đã chuyển sang **mô tả do Claude viết trong phiên**:
  `kb/images/captions/`, khai `caption_file` trong manifest, đã đối chiếu với ảnh. Worker chỉ tự
  gọi model vision khi ảnh không có `caption_file`. Quy trình ghi trong `kb/README.md`.

**Còn lại:**
1. Thêm vào eval những câu hỏi tra mã và tên riêng (tên event, `raw_subscription_events`, ARPPU),
   vì đây là chỗ keyword có lợi. Sau đó mới chọn chế độ mặc định hoặc trọng số RRF. Không chỉnh
   theo đúng bộ 25 câu này.
2. ~~GitHub Actions~~: anh quyết không dùng (2026-11-10). Sync chạy tay: `node kb/sync/sync.mjs`
   (thêm `--dry-run` để xem trước).
3. Nối plugin (19 chỗ gọi `search_knowledge`, `.mcp.json`): chờ anh duyệt.

## Gộp pm-assistant vào plugin (2026-11-11)

Anh quyết: đưa nguyên server vào plugin (không viết CLI), dữ liệu mỗi project một thư mục, JSON.
- `plugins/astraler-mobile-pm/astraler-pm-server/`: fork pm-assistant-mcp 1.38.2.
  - Bỏ Chroma, Docling, `bundled_data` và installer. Từ 225 gói còn 102, không còn torch. 27 tool.
  - `.mcp.json` chạy server bằng `uv run --project ${CLAUDE_PLUGIN_ROOT}/astraler-pm-server`, venv
    nằm ở `~/.claude-astraler-pm/_runtime/venv`. Đã thử qua `claude --plugin-dir`: server connected.
- Dữ liệu (`pm_assistant/storage.py`): `~/.claude-astraler-pm/<slug>/project.json`, `_shared/`
  (App Store, schema), `_runtime/`. Lần đầu khởi động thì **chép** từ `~/.claude-pm-data/`, không sửa
  bản cũ. Test: 20/20, gồm migration (bản cũ giữ nguyên từng byte) và round-trip JSON. Thử toàn trình
  qua MCP: list, get, update, save đều chạy đúng.
- Kho: skill gọi `search_knowledge` của `astraler-pm-kb`. Đã nạp thêm file xlsx Amplitude Events
  Template (chuyển bằng `kb/sync/xlsx2md.py`). Thiếu file này thì 6–7 câu `search_knowledge` của
  `/data-taxonomy` không tìm ra.
- Eval 37 câu (thêm `sk-*` là câu nguyên văn của skill): semantic R@1 mức tài liệu 97%, R@5 100%.
- Validator đọc tên tool từ mã nguồn server và Worker: 0 lỗi.

**Còn lại:** chuyển script `kb/` sang Python (chờ anh duyệt), cài thử trong folder `spark`, và đăng
nhập `astraler-pm-kb` qua `/mcp` một lần.

## Tiền tố và phạm vi (2026-11-11)

- 37 skill và 1 command đổi thành `astra-mobile-*`: thư mục, frontmatter, mọi tham chiếu, kể cả câu
  trả về của server. Validator 0 lỗi, `claude plugin details` liệt kê đủ 38 lệnh có tiền tố.
- Cài theo folder: `claude plugin install astraler-mobile-pm@astraler-pm --scope local`. Folder không
  có `.claude/astraler-pm.json` thì hook chỉ in một dòng, không nạp luật PM.

## Đang chặn

- `figma-astraler-mcp` chưa cài (không bắt buộc).
- Chưa có link ba trang chuẩn của CPO (space PM), hoặc chưa được cấp quyền xem.

## Đã quyết

- Spark là space của một dự án công ty, dùng thí điểm. Mỗi app có một space riêng theo cây
  thư mục này, mặc định là `SPARK`.
- Các skill vẫn gọi nhau bằng `/write-prd`. Đã kiểm ngày 2026-11-10: gõ không có tiền tố vẫn chạy.
- Không ghi gì lên SPARK khi thử nghiệm (anh dặn, 2026-11-10).


## 2026-11-12: tách ba repo

`kb/` chuyển sang `astraler-pm-knowledge-base` (giữ lịch sử), gói team sang `astraler-mobile-team`. Các mục KB ở trên nhắc `kb/...`: nay là gốc repo KB. Kế hoạch: `docs/proposals/refactor-3-repo.md`.
