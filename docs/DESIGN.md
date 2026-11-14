# Thiết kế: plugin `astraler-mobile-pm` cho Claude Code

Bản nháp ngày 2026-11-10, chờ anh duyệt. Chưa sửa file nào trong repo.

## 1. Mục tiêu

1. Chạy 36 skill + 1 command hiện có trong Claude Code, không cần Claude Desktop.
2. Tài liệu skill tạo ra (PRD, bet, experiment, report…) theo đúng chuẩn của team. Các chuẩn
   này **sẽ được đưa lên dần**: skill phải chạy được ngay khi chưa có chuẩn, và tự dùng chuẩn
   khi chuẩn có mặt, không phải sửa lại skill.
3. Đọc và ghi tài liệu đúng chỗ trong Confluence, theo cây thư mục của space Spark.

## 2. Ý chính: tách "chuẩn tài liệu" ra khỏi skill

Hiện nay template và rubric nằm rải trong từng skill (`write-prd/references/`,
`write-bet/references/`, còn experiment thì viết thẳng trong `SKILL.md`). Thiết kế mới gom
chúng về **một tầng chuẩn (standards)** riêng:

```
plugins/astraler-mobile-pm/standards/
  registry.yaml            # một entry cho mỗi loại tài liệu
  prd/        template.md  quality-bar.md  REVISIONS.md
  bet/        template.md  quality-bar.md  REVISIONS.md
  experiment/ template.md  REVISIONS.md
  ...                      # loại mới thì thêm thư mục mới
```

Mỗi entry trong `registry.yaml`:

```yaml
prd:
  status: unverified        # empty | unverified | synced
  source: ""                # URL trang Confluence gốc; để trống cho tới khi có
  synced_at: ""
  snapshot: prd/            # template.md + quality-bar.md
  destination: ["2. Production", "2.1 PRD"]   # đường dẫn thư mục, theo TÊN
  subfolders:               # chọn theo track của PRD
    bet: "Bet PRDs"
    experiment: "Experiment PRDs"
    fix: "Bug fix, Enhance & Tech debt PRDs"
  used_by: [write-prd]
```

Skill đọc entry của mình, xử lý theo `status`:

| `status` | Skill làm gì |
|---|---|
| `synced` | Dùng snapshot và ghi nguồn: "Theo [tên trang], đồng bộ ngày …" |
| `unverified` | Dùng snapshot nhưng ghi rõ là chưa đối chiếu được với bản gốc |
| `empty` | Dùng khung mặc định của toolkit và **ghi rõ ngay đầu tài liệu** là chưa có chuẩn team |

Ba entry đầu (`prd`, `bet`, `experiment`) chuyển từ file cũ sang, để `status: unverified`.
Lý do: tài khoản Atlassian hiện tại không tìm thấy ba trang gốc của CPO trong space PM.

## 3. Đưa chuẩn lên dần: skill `/astra-mobile-sync-standards`

```
/astraler-mobile-pm:astra-mobile-sync-standards <loại> <URL trang Confluence>
```

1. Chỉ đọc **đúng trang ở URL được đưa**. Không tự tìm trong space, vì luật trong CLAUDE.md
   cấm lấy PRD hay bet cũ làm nguồn.
2. Tách trang thành `template.md` (khung mục) và `quality-bar.md` (rubric, nếu có).
3. Đưa diff so với snapshot cũ cho anh duyệt rồi mới ghi.
4. Ghi một dòng vào `REVISIONS.md` và đổi `status: synced`.
5. Nếu `<loại>` chưa có trong registry thì tạo entry mới, hỏi anh đặt vào thư mục Spark nào
   và skill nào dùng.

Rubric của CPO vẫn **chép nguyên văn**, không trộn ý của mình vào. Phần toolkit tự thêm thì để
ở file riêng và có nhãn.

## 4. Đọc và ghi đúng chỗ trong Confluence

- **Space key** lấy từ manifest của app (`team.confluence_space`, đã có sẵn trong schema).
  Không thêm field mới vào `ProjectContext`, nên không phải bump schema bên repo MCP.
- **Thư mục:** lúc chạy, skill dò ID thư mục theo tên trong `destination` bằng
  `searchConfluence(space=… AND type=folder AND title=…)`. Tên thư mục trong Spark đều có số
  thứ tự nên không trùng nhau, dò theo tên cuối là đủ. Space nào bỏ số thứ tự thì phải dò thêm
  thư mục cha (`expand=ancestors`). Đổi ID cũng không sao, chỉ khi đổi tên thư mục mới phải sửa
  registry.
- Trước khi ghi lên Confluence, skill luôn hỏi lại. Nếu không có kết nối Atlassian thì lưu bản
  markdown ở máy và báo đường dẫn.

Bảng ghép skill với thư mục Spark (dùng cho cả đọc lẫn ghi):

| Thư mục Spark | Ghi | Đọc |
|---|---|---|
| 1.1 Roadmap | `astra-mobile-roadmap-update` | `astra-mobile-write-bet`, `astra-mobile-sprint-planning` |
| 1.2 Bets | `astra-mobile-write-bet` | `astra-mobile-write-prd`, `astra-mobile-roadmap-update` |
| 1.3 Weekly Check-ins | `astra-mobile-weekly-report` | `astra-mobile-stakeholder-update` |
| 1.4 Plans & Reports | `astra-mobile-stakeholder-update`, `astra-mobile-lean-business-case` | |
| 2.1 PRD → 3 thư mục con | `astra-mobile-write-prd` | `astra-mobile-sprint-planning`, `astra-mobile-release-notes` |
| 2.3 Releases | `astra-mobile-release-notes` | `astra-mobile-feature-health-check` |
| 3.1 UA Campaigns | `astra-mobile-campaign-audit`, `astra-mobile-diagnose-acquisition` | |
| 3.2 Monetization | `astra-mobile-diagnose-monetization` | |
| 3.4 ASO & Product Page | `astra-mobile-aso-keywords`, `astra-mobile-competitive-brief` | |
| 3.5 Store Vitals | `astra-mobile-app-review-analysis` | |
| 4.1 / 4.2 Experiments | `astra-mobile-write-experiment`, `astra-mobile-experiment-analysis`, `astra-mobile-ab-test-analysis` | `astra-mobile-write-prd` |
| 4.3 Research | `astra-mobile-synthesize-research`, `astra-mobile-user-persona`, `astra-mobile-opportunity-map` | `astra-mobile-write-bet` |
| 4.5 Analytics Reports | `astra-mobile-metrics-review`, `astra-mobile-retention-deep-dive`, `astra-mobile-activation-audit`, `astra-mobile-metric-investigation` | |

Bảng này là đề xuất của em. Chỗ nào chưa đúng thì sửa registry, không phải sửa skill.
Các thư mục 2.2 Dev Specs, 2.4 QA, 2.5 Submission, 3.3 Notification chưa có skill nào phụ
trách, để dành cho tài liệu sau này.

## 5. Phần riêng của Claude Code

| Bên Desktop | Bên Claude Code |
|---|---|
| `/astra-mobile-project-init` bước 9 xuất prompt để dán vào Custom Instructions | Hook `SessionStart` (`hooks/hooks.json`) in system prompt kèm `active_app:` vào đầu mỗi phiên. `pm-assistant.md` nặng 21 KB, khoảng 5k token mỗi phiên, nên chỉ nạp khối MANDATORY RULES và dẫn link tới phần còn lại |
| Mỗi Desktop Project ứng với một app | App đang dùng ghi ở `.claude/astraler-pm.json` trong thư mục làm việc, do `/astra-mobile-project-init` tạo |
| Bật connector trong Settings | Atlassian, Slack, Linear… dùng plugin Claude Code hoặc `claude mcp add`. `CONNECTORS.md` viết lại theo hướng đó |
| `.mcp.json` khai 14 server | Chỉ giữ `pm-assistant`, `apple-docs`, `android-docs`, `figma-astraler-mcp` |
| Lệnh `/astra-mobile-write-prd` | Lệnh `/astraler-mobile-pm:astra-mobile-write-prd`. Cập nhật các chỗ skill gọi nhau và cho `validate-skills.py` chấp nhận tiền tố |
| `setup.sh` đóng zip, URL-encode `file://` | Bỏ. Cài bằng `/plugin marketplace add <git-url>` |

## 6. Repo

Đề xuất tạo **repo mới** `astraler-mobile-pm/`, chạy `git init` từ đầu, chỉ hướng tới Claude
Code. Thư mục hiện tại giữ nguyên làm bản gốc để đối chiếu, vì nó không có lịch sử git để quay
lại.

## 7. Làm theo từng giai đoạn

1. **Khung:** manifest, hook `SessionStart`, `.mcp.json`, tầng standards + `/astra-mobile-sync-standards`,
   validator mới (kiểm tra cả registry). Ba skill `astra-mobile-write-prd`, `astra-mobile-write-bet`, `astra-mobile-write-experiment`
   nối vào registry và vào Spark. Không ghi thử lên SPARK (anh dặn 2026-11-10).
   Việc folder có làm parent được không thì kiểm bằng tài liệu hoặc schema của tool.
2. **Chuyển 33 skill còn lại:** giữ nguyên nội dung, chỉ đổi tên lệnh, bỏ chữ Desktop và thêm
   `destination`.
3. **Lúc có tài liệu:** mỗi tài liệu team đưa lên chỉ cần chạy `/astra-mobile-sync-standards`.

## 8. Rủi ro và việc cần anh xác nhận

- **`pm-assistant` chưa có trên máy này** (`which pm-assistant` không tìm thấy, `uv tool list`
  cũng không có). Mọi skill gọi `get_project_context` hay `search_knowledge` đều cần nó. Phải
  cài từ repo `pm-assistant-mcp` trước giai đoạn 1. `figma-astraler-mcp` cũng chưa có.
- **Spark là space của một app hay của cả team?** Thiết kế đang hiểu Spark là cây thư mục mẫu,
  mỗi app có một space riêng theo đúng cây này. Nếu cả team dùng chung Spark thì phải thêm một
  tầng thư mục theo app.
- **Chưa kiểm tra được Atlassian MCP có tạo trang con thẳng trong *thư mục* (folder) không.**
  Nếu không được thì mỗi thư mục cần một trang neo, và trang mới sẽ tạo bên dưới trang neo đó.
  Giai đoạn 1 sẽ thử việc này trước.
- **Ba trang chuẩn của CPO** (PRD Guideline & Template, Bets and Roadmapping v2, Experiments
  Template): cần link, hoặc cần cấp quyền xem space PM cho tài khoản đang kết nối.

## 9. Kho kiến thức trên Cloudflare (`astraler-pm-kb`)

> **2026-11-14:** mọi thứ về kho kiến thức đã rời repo này: dữ liệu ở `astraler-pm-knowledge-base`, plugin và Worker ở `astraler-knowledge-plugin`. Phần dưới là lịch sử.

Chuyển sang repo `astraler-pm-knowledge-base` ngày 2026-11-12 (`docs/DESIGN.md` bên đó). Lý do tách: `docs/proposals/refactor-3-repo.md`.
