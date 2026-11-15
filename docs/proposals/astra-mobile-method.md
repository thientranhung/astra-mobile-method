# astra-mobile-method: kế hoạch làm lại (bản nháp 1)

Ngày 2026-11-13. Chờ anh Thiện duyệt; chưa sửa code.

Căn cứ: `docs/research/bmad-method.md`, `docs/research/mattpocock-skills.md`,
`docs/research/plugin-audit.md`. Thay cho `astraler-pm-method.md` và phần chia repo của
`refactor-3-repo.md`.

## Mục tiêu

1. **PM mới tự đi được.** Chỉ cần nhớ một lệnh, `/astra-mobile`. Lệnh này cho biết đang ở đâu,
   **một** việc nên làm kế, vì sao, và gõ gì.
2. **Một phương pháp, một repo.** Triết lý, kiến thức, cách phỏng vấn, hội đồng lăng kính,
   retrospective nằm cùng một chỗ với các skill, như BMAD. Cách viết skill gọn như Matt Pocock.
3. **Một kho kiến thức Astraler trên Cloudflare AI Search** (`knowledge.astraler.com`): kiến thức chung và mọi dự án
   trong cùng một instance, chia theo thư mục. Đổi ngày 2026-11-13, xem `docs/history/mot-kho-kien-thuc.md` trong repo astraler-knowledge-plugin; trước đó là hai lớp, mỗi dự án một kho.
   Cả hai lớn dần.
4. **Tên rõ ràng:** bỏ "kb", dùng "knowledge", kể cả trên Cloudflare.

## Cấu trúc repo

Repo mới `astra-mobile-method`, thư mục mới `~/Documents/5.GITHUB/astra-mobile-method`, tạo từ một bản
clone của `astraler-mobile-pm` (giữ lịch sử ở gốc), rồi gộp hai repo kia vào bằng `git subtree add`.
Repo cũ không bị đổi: phiên test Lumo, Orca và bộ nhớ của phiên này còn trỏ vào nó, và nó là đường lui
cho tới khi bản mới chạy được.

```
astra-mobile-method/
├── METHOD.md                    triết lý: đi từ vấn đề, bằng chứng trước ý kiến, một bước kế,
│                                PM chốt, AI soạn; các giai đoạn; hai lớp kiến thức
├── .claude-plugin/marketplace.json   2 plugin: astra-mobile-method (PM), astra-mobile-team
├── plugins/
│   ├── astra-mobile-method/     plugin PM (đổi tên từ astraler-mobile-pm)
│   │   ├── method/              help.md (nguồn của lệnh dẫn đường), stages.json,
│   │   │                        CHALLENGE.md, LANGUAGE.md, EVIDENCE.md, MEASURING-REVENUE.md
│   │   ├── skills/  agents/  hooks/  standards/  lenses/  astraler-pm-server/
│   │   └── project-knowledge/   mẫu kho dự án + script (từ kb-template/)
│   └── astra-mobile-team/       plugin của đội (từ repo astraler-mobile-team)
├── knowledge/                   kho kiến thức PM: content/, sync/, eval/, images/
│                                (từ repo astraler-pm-knowledge-base)
├── workers/
│   ├── knowledge/               Worker của kho kiến thức PM
│   └── project-knowledge/       Worker cho mỗi dự án (từ kb-prj/)
└── docs/  research/  proposals/
```

Ai làm gì vẫn tách theo **thư mục**, không theo repo:

| Thư mục | Vai | Ghi chú |
|---|---|---|
| `knowledge/`, `workers/knowledge/` | quản trị kho kiến thức PM | `/kb-update` đổi thành `/knowledge-update` |
| `workers/project-knowledge/` | Tech lead | tạo instance cho từng dự án |
| `plugins/astra-mobile-method/` | người làm plugin | PM chỉ cài, không sửa |
| `plugins/astra-mobile-team/` | người làm plugin | dev, design, QA cài |

Hai repo cũ chuyển sang archived (chỉ đọc), README trỏ về repo mới.

## Tên mới

| Hiện tại | Mới |
|---|---|
| repo, plugin `astraler-mobile-pm` | `astra-mobile-method` |
| plugin đội `astraler-mobile-team` | `astra-mobile-team` |
| `/astra-mobile-project-kb` | `/astra-mobile-project-knowledge` |
| agent `astra-mobile-kb-keeper` | `astra-mobile-knowledge-keeper` |
| MCP `astraler-pm-kb`, `pm.kb.astraler.com` | `astra-mobile-knowledge`, `knowledge.astraler.com` |
| MCP `astraler-<app>-kb`, `<app>.kb.astraler.com` | `astra-<app>-knowledge`, `<app>.knowledge.astraler.com` |
| Worker staging `astraler-lumo-kb-staging` | `astra-lumo-knowledge-staging` |
| thư mục `kb/` trong dự án, `kb.yaml`, `kb.py` | `knowledge/`, `knowledge.yaml`, `knowledge.py` |
| Keychain `astraler-kb-<app>-token` | `astra-<app>-knowledge-token` |

Validator giữ danh sách **tên đã bỏ**: nhắc tới tên cũ ở đâu thì báo lỗi.

**Giữ nguyên (tên kỹ thuật, PM không gõ):** server `astraler-pm` và package `pm_assistant` (để còn
port từ upstream), `~/.claude-astraler-pm/`, `.claude/astraler-pm.json`, biến `ASTRALER_PM_*`.
Đổi tên plugin thì tiền tố tool `mcp__plugin_<plugin>_…` cũng đổi; không skill nào ghi cứng tiền tố này.

**Spark** đã có thư mục `kb/` và không được đụng: script đọc được cả `knowledge/` lẫn `kb/`
(ưu tiên `knowledge/`), và token Keychain tên cũ vẫn dùng được khi chưa có tên mới.

**Cloudflare, từng tài nguyên có chữ "kb":**

| Tài nguyên | Kho PM (đang chạy thật) | Staging Lumo |
|---|---|---|
| Worker | `astraler-pm-kb` | `astraler-lumo-kb-staging` |
| D1 | `astraler-pm-kb` | `astraler-lumo-kb-staging` |
| R2 | `astraler-pm-kb-raw` | `astraler-lumo-kb-staging-raw` |
| Vectorize | `astraler-pm-kb-bge-m3` | `astraler-lumo-kb-staging-bge-m3` |
| KV (OAuth) | id `67ff…` | id `2239…` |
| Tên miền | `pm.kb.astraler.com` | `*.workers.dev` |

D1, R2 và Vectorize không đổi tên tại chỗ được: phải tạo mới rồi nạp lại. Staging thì xoá tạo lại.
Kho PM: tên MCP đổi ngay ở bước 2 nhưng vẫn trỏ `pm.kb.astraler.com`; dựng bản mới và chuyển là bước
cuối, riêng, khi anh duyệt.

**Trên Cloudflare:**
- Staging Lumo: xoá, tạo lại bằng tên mới, đẩy lại.
- Kho kiến thức PM đang chạy thật: dựng Worker mới ở `knowledge.astraler.com`, đồng bộ cùng nội dung,
  chạy bộ đo (41 câu) cho bằng điểm cũ, chuyển plugin sang, để `pm.kb.astraler.com` chạy song song
  một tuần, rồi xoá. Việc này làm cùng phiên quản trị kho kiến thức PM.

## Phần lõi của phương pháp

| Thành phần | Học từ | Làm gì |
|---|---|---|
| `/astra-mobile` (dẫn đường) | `bmad`, `ask-matt` | Đọc `method/help.md`, `stages.json` và trạng thái dự án; trả lời: đang ở đâu, một bước kế, vì sao, gõ gì; rồi dừng. Đọc SKILL.md của skill trước khi giới thiệu nó. Skill mà model gọi được (khác `ask-matt`), để init gọi và câu "giờ làm gì?" kích hoạt. |
| `/astra-mobile setup` | `bmad setup`, `setup-matt-pocock-skills` | Thay `project-init` (603 dòng): lõi ~150 dòng, phần Figma/analytics nạp khi cần. Cổng: kho kiến thức PM phải nối. Mỗi phần hỏi một câu, kèm câu trả lời đề xuất. |
| Phỏng vấn | `grilling`, BMAD elicitation | Mở rộng `CHALLENGE.md` §1: danh sách điểm còn mở, xong khi danh sách rỗng; câu hỏi viết sao cho "có" là đồng ý đề xuất. Các skill tài liệu trỏ vào đây, không chép lại luật. |
| Hội đồng (party mode) | `bmad-party-mode` | `/astra-mobile-review-board` sẵn có (lăng kính ceo, cpo, da theo vai trò). Đổi tên gọi trong lời dẫn thành "hội đồng". |
| Retrospective | `bmad-retrospective` | Skill mới `/astra-mobile-retro`: sau một việc lớn (PRD bàn giao, bản phát hành, experiment có kết quả, hết quý). Đọc chính tài liệu đã làm, so với mục tiêu ban đầu, ghi bài học vào kho kiến thức dự án, đề xuất sửa playbook cho quản trị kho kiến thức PM. |
| Trạng thái | BMAD frontmatter `status` | Mọi tài liệu của giai đoạn có `status`. Không thêm bộ từ mới: dùng `status_map` sẵn có của script kho dự án (draft, review, final…, và các bước PRD của CPO: Drafting → Ready for dev → Handed off). Lệnh dẫn đường đọc trạng thái từ chính tài liệu. Chỉ PM chuyển sang final. |

## Sửa theo audit

| # | Việc | Ưu tiên |
|---|---|---|
| 1 | `stages.json`: sửa chỗ đặt sai (`idea-evaluation`), thêm exit cho growth, thêm nhóm "dùng lúc nào cũng được" và lối nhập (app đang chạy, số liệu tụt); validator kiểm mọi skill đều có chỗ | P1 |
| 2 | Hook: trong mọi thư mục đều nhắc `/astra-mobile`; bỏ WELCOME và QUICK COMMANDS không bao giờ được nạp | P1 |
| 3 | 7 skill của discovery và strategy lưu tài liệu có `status` (triage brief, opportunity map, strategy canvas, lean business case…) | P1 |
| 4 | Sửa 3 chỗ "experiment" dẫn nhầm sang `experiment-analysis`; bỏ luật ngôn ngữ riêng ở `weekly-report` | P1 |
| 5 | Mô tả skill: dạng "làm gì + dùng khi PM nói '…'"; thêm bộ test trigger như BMAD | P2 |
| 6 | Mỗi skill kết thúc bằng **một** bước kế (nay 27 skill đưa 3 tới 6 lựa chọn). Bước kế lấy từ `stages.json` qua lệnh dẫn đường, không viết tay trong 42 skill | P2 |
| 7 | Cắt khoảng 650 dòng chữ chung chung chép từ plugin Anthropic (4 skill); khối analytics 9 dòng lặp 10 lần thành một file chung; `data-taxonomy` 600 dòng tách theo chế độ | P2 |
| 8 | 7 skill hỏi đầu vào bằng danh sách trường trỏ về `CHALLENGE.md` §1 | P2 |
| 9 | Tra cứu gộp: `/astra-mobile-knowledge-search` tra cả hai kho, tách rõ hai phần | P2 |

Kho kiến thức PM chưa có playbook cho discovery và strategy: ghi vào việc của quản trị kho, và
lệnh dẫn đường nói thẳng "chưa có playbook, đang theo mặc định của plugin".

## Thứ tự làm

Mỗi bước có test riêng; chạy Lumo sau các bước 4, 6 và 7.

```mermaid
flowchart TD
  S0["0. Chốt mốc: tag v2.9.1, dừng phát hành"] --> S1["1. Gộp repo, đổi tên repo và plugin<br/>không đổi hành vi"]
  S1 --> S2["2. Đổi kb → knowledge trong code<br/>+ danh sách tên đã bỏ"]
  S2 --> S3["3. Cloudflare: staging tạo lại;<br/>kho PM chạy song song rồi chuyển"]
  S3 --> S4["4. /astra-mobile + setup + stages.json + hook"]
  S4 --> S5["5. status trong tài liệu, một bước kế, sửa route"]
  S5 --> S6["6. Phỏng vấn chung, retrospective, tra cứu gộp"]
  S6 --> S7["7. Gọn skill (P2), test trigger"]
  S7 --> R["Phát hành v3.0.0"]
```

## Đã làm đêm 2026-11-13 (anh duyệt "e làm đi")

Repo mới `thientranhung/astra-mobile-method` (riêng tư), thư mục `~/Documents/5.GITHUB/astra-mobile-method`,
đã thêm vào Orca. Bản 3.0.0-alpha.1, chưa gắn tag phát hành.

| Bước | Trạng thái |
|---|---|
| 1. Gộp repo (clone + `git subtree add` hai repo kia, giữ lịch sử), đổi tên plugin, một marketplace `astra-mobile` | xong |
| 2. kb → knowledge trong code; `kb/` cũ (Spark) vẫn đọc được; token Keychain tên cũ vẫn dùng được; validator chặn tên cũ | xong, 15 test |
| 3. Staging Lumo tạo lại: `astra-lumo-knowledge-staging` (D1, KV, R2, Vectorize mới; key mới trong Keychain); đẩy thử 8 tài liệu, tìm được; staging cũ đã xoá (bucket R2 cũ tự rỗng sau 1 ngày, rồi xoá) | xong |
| 3b. Kho kiến thức PM đang chạy thật | **chưa đụng**; tên MCP đã là `astra-mobile-knowledge`, vẫn trỏ `pm.kb.astraler.com` |
| 4. `/astra-mobile-help`, `setup/help.md`, `stages.json` (tài liệu, cổng ra, câu hỏi mẫu đã thử, on-ramps, anytime), hook, cổng kho PM ở init, init kết thúc bằng guide; validator: mọi skill có chỗ trong bản đồ | xong; thử không tương tác: "tôi là PM mới…" gọi đúng guide |
| 5. Tài liệu giai đoạn có `status` (7 skill), sửa route experiment, luật ngôn ngữ weekly-report | xong |
| 6. Phỏng vấn chung (`CHALLENGE.md` § 1, 10 skill trỏ về), `/astra-mobile-retro`, tra cứu gộp hai kho | xong |
| 7. Gọn skill: cắt ~650 dòng chép từ plugin Anthropic, khối analytics lặp 10 lần, tách `data-taxonomy` và `project-init` (~150 dòng), test trigger, mỗi skill một bước kế | **chưa**: để sau khi Lumo chạy qua phần A và B |

Chưa làm được: bản đo trên Lumo (cần anh đăng nhập `/mcp` bằng key). Kịch bản mới:
`~/Documents/2.DEV/kb-sandbox/lumo/KICH-BAN-TEST.md`.

## 2026-11-15: lên 3.0.0

- Không chạy Lumo trước phát hành (anh quyết).
- Kho kiến thức đã rời repo này từ 2026-11-14, nên câu 1, 3, 4 và 5 dưới đây không còn là việc ở đây.
- Câu 2: đổi `/astra-mobile-project-init` thành `/astra-mobile-setup`. `/astra-mobile-help` giữ tên,
  vì `/astra-mobile` trơn phá quy ước `astra-mobile-<name>` và trùng tên marketplace cũ.
- Bước 7 đã làm: cắt chữ chung chung ở 4 skill, tách `setup` và `data-taxonomy` sang `references/`,
  gộp khối analytics vào `ANALYTICS-SETUP.md` (có luật giai đoạn), mỗi skill một bước kế. Hai skill
  bảo trì là `sync-standards` và `audit-skills` chỉ chạy khi gõ lệnh.
- Phát hành qua marketplace chung `astraler-plugins`, có dependency `astraler-knowledge ^0.3.0`.
  Các bước ghi trong `README.md` § Releasing, thay đổi ghi trong `CHANGELOG.md`.

## Cần anh quyết (2026-11-13, đã cũ: xem mục trên)

1. **Một repo là một quyền đọc:** ai cài plugin từ repo riêng tư này cũng đọc được `knowledge/content/`
   (có bản chụp tài liệu của anh Hùng), code Worker và cấu hình instance. Chấp nhận (đều là người
   trong công ty), hay để nội dung kho PM ở repo riêng?
2. **Tên lệnh:** lệnh dẫn đường đang đặt `/astra-mobile-help`, cài đặt vẫn là `/astra-mobile-setup`.
   Đổi thành `/astra-mobile` và `/astra-mobile-setup` không?
3. **Tên kho kiến thức PM:** đang đặt `astra-mobile-knowledge`; hay bỏ "mobile" vì là kiến thức PM chung?
4. **Chuyển kho PM đang chạy thật** sang tên mới (`knowledge.astraler.com`): mọi người đang dùng phải
   đăng nhập lại. Làm khi nào?
5. **Phiên quản trị kho kiến thức PM:** em nhắn phiên đó về repo mới và việc chuyển, anh đồng ý chứ?
