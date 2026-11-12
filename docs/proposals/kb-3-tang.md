> **Đã thay (2026-11-12):** thiết kế "một Worker chung, mỗi dự án một ngăn" trong file này không còn dùng. Bản hiện hành: [kb-api-v3.md](kb-api-v3.md), mỗi dự án một KB riêng (KB Prj), KB PM giữ riêng.

# Kho kiến thức ba tầng: bản nháp 2

Ngày 2026-11-12. Bản này thay bản HTML đầu tiên (`kb-3-tang.html`). Nó gộp góp ý của phiên Spark và ba thông tin anh Thiện cho: khoảng 10 app, PM dùng ba môi trường, tài liệu Spark là file markdown trong thư mục dự án.

Chưa có gì được thay đổi trong repo hay trên Cloudflare.

## Thay đổi so với bản 1

| Bản 1 | Bản 2 | Vì sao |
|---|---|---|
| Mỗi app một instance Cloudflare | Một Worker chung, tách theo dự án | 10 app thì 10 bộ Worker, D1, Vectorize, domain là quá nặng để vận hành |
| PM ghi thẳng vào KB trên Cloudflare | PM và agent giữ thư mục `kb/` trong thư mục dự án; Worker chỉ là bản xuất bản | Tài liệu Spark là file trong git. Spark đã có `kb/` chạy theo cách này |
| KB chỉ lập chỉ mục tài liệu gốc | Thêm lớp card tóm lược có kiểm mâu thuẫn | Tài liệu gốc Spark có 14 chỗ mâu thuẫn và lặp hai ngôn ngữ; tìm thẳng sẽ ra hai câu trả lời trái nhau |
| Độ chín 5 bậc, gắn theo tài liệu | 4 bậc, gắn được tới mục hoặc dòng, có thêm "không rõ" | Không file nào của Spark chốt toàn bộ, nhưng từng dòng thì có |
| PM ghi 2 thứ: quyết định, câu trả lời | Thêm thứ ba: điểm mở (chưa chốt, ai chốt, hạn nào) | Lúc đang design, đội hỏi loại này nhiều nhất |
| Tách repo `astraler-kb` ngay | Chưa tách | Chưa có người vận hành thứ hai |

## Sơ đồ

```mermaid
flowchart TB
  subgraph T1["Tầng 1 · KB mobile công ty"]
    HUNG["Chủ KB (đề xuất: anh Hùng)"] -->|sync| CKB[("Playbook, chuẩn, template")]
  end

  subgraph PRJ["Thư mục dự án (git) · ví dụ Spark"]
    DOCS["Tài liệu gốc<br/>docs/**/*.md"]
    KEEP["Agent giữ KB<br/>+ PM duyệt"]
    KB["kb/<br/>cards · decisions · open · issues · gaps"]
    DOCS --> KEEP --> KB
  end

  subgraph CF["Một Worker chung trên Cloudflare"]
    PKB[("KB dự án<br/>tách theo project")]
    Q[("Hàng câu hỏi")]
  end

  KB -->|"đẩy theo hash, PM chạy"| PKB
  TEAM["Dev · Designer · Backend<br/>một MCP, chỉ đọc"] -->|hỏi| PKB
  PKB -.->|"tìm tiếp"| CKB
  TEAM -->|"chưa có đáp án"| Q
  Q -.->|"kéo về gaps.md + báo PM"| KEEP
  KB -.->|"đề xuất bài học"| HUNG
```

## Ba tầng

**Tầng 1, KB công ty.** Giữ nguyên như hiện tại: sync một chiều từ repo của anh Hùng. Chưa cần làm gì thêm.

**Tầng 2, KB dự án.** Có hai nửa.

- *Nửa soạn*, nằm trong thư mục dự án, có lịch sử git:
  - `kb/cards/`: tóm lược theo chủ đề, mỗi ý dẫn nguồn tới file, mục § và hash.
  - `kb/decisions.md`: đã chốt gì, ai chốt, ngày nào, bỏ phương án nào và vì sao.
  - `kb/open.md`: điểm chưa chốt, ai chốt, hạn khi nào.
  - `kb/issues.md`: mâu thuẫn giữa các nguồn.
  - `kb/gaps.md`: câu hỏi chưa trả lời được, gồm cả câu đội gửi về.
  - Agent giữ KB soạn, PM duyệt. Spark đã có gần đủ bộ này, do agent `spark-kb-keeper` giữ.
- *Nửa xuất bản*, trên Cloudflare: PM chạy một lệnh, phần đã đổi được đẩy lên theo hash. Đội đọc ở đây.

**Tầng 3, đội dự án.** Cài một MCP chạy qua HTTP, không cần plugin, dùng được ở mọi môi trường có MCP từ xa. Mỗi câu trả lời mang ba nhãn: tầng (dự án hay công ty), độ chín, nguồn. Gặp hai nguồn mâu thuẫn thì trả cả hai kèm cảnh báo, không chọn giúp.

## Độ chín

| Bậc | Nghĩa | Đội thấy |
|---|---|---|
| Nháp | Còn đổi | Có, kèm nhãn |
| Gửi duyệt | Đang chờ quyết | Có, kèm nhãn |
| Chốt | Làm theo được | Mặc định |
| Đã thay thế | Có bản mới | Chỉ khi hỏi lịch sử |
| Không rõ | Nguồn không ghi trạng thái | Có, kèm cảnh báo |

Độ chín gắn được ở mức tài liệu, mục hoặc dòng. Nó được suy ra từ frontmatter và các dấu "chốt ngày..." trong thân bài. Nguồn nào không ghi thì là "không rõ", không mặc định là nháp.

Trục này khác `stage` của v2.2.0. `stage` nói app đang ở giai đoạn nào. Độ chín nói một nội dung đã đáng tin tới đâu.

## Kênh: Slack và Jira

Anh Thiện xác nhận ngày 2026-11-12: đội trao đổi qua Slack và Jira.

- **Slack là nơi đội hỏi.** Vì vậy cửa đọc chính của tầng 3 là Slack, MCP là cửa thứ hai cho người dùng Claude Code.
  - Hỏi trong Slack, câu trả lời về ngay trong thread, kèm tầng, độ chín và nguồn.
  - KB không trả lời được thì câu hỏi vào hàng chờ, và PM nhận tin nhắn Slack. PM trả lời xong thì thread gốc được báo lại.
  - Có hai cách làm, cần kiểm chứng trước khi chọn: dùng Claude có sẵn trong Slack nối với MCP của KB, hoặc viết một bot Slack nhỏ trên chính Worker. Cách đầu không phải viết bot.
- **Jira giữ công việc, KB giữ kiến thức.** Bản đầu không chép Jira vào KB.
  - Điểm mở và quyết định ghi kèm mã ticket Jira khi có.
  - Câu trả lời của KB dẫn mã ticket để đội bấm sang.

## Plugin

- Skill mới `astra-mobile-project-kb`: dựng `kb/` cho một dự án, cập nhật card khi tài liệu gốc đổi, đẩy lên Worker, kéo câu hỏi của đội về `gaps.md`.
- Agent giữ KB đi kèm plugin, tổng quát hoá từ `spark-kb-keeper`.
- Hook đầu phiên in số câu hỏi đang chờ và số điểm mở quá hạn.
- Phần đọc không cần plugin, nên không vướng chuyện ba môi trường. Plugin PM cho Cowork và Desktop là việc riêng, bàn sau.

## Thứ tự làm

1. **Spark làm mẫu.** Đọc quy ước `kb/` của Spark, chốt một định dạng chung, bổ sung `decisions.md` và `open.md`.
2. **Worker chung.** Thêm tách theo dự án, đăng nhập bằng email công ty, tool `ask_pm`, tìm tiếp sang KB công ty, báo PM qua Slack.
3. **Đẩy KB Spark lên, mời đội Spark dùng.** Đo 2 tuần: số câu hỏi, tỉ lệ KB tự trả lời, thời gian PM trả lời.
4. **Đóng gói vào plugin** (skill và agent) để 9 app còn lại dùng.
5. **Sau cùng:** đề xuất bài học lên tầng 1, tách repo, bản plugin cho Cowork và Desktop.

## Đã chốt (anh Thiện, 2026-11-12)

1. **Một Worker chung cho mọi app**, mỗi dự án một ngăn. Việc này thay quyết định "mỗi KB một instance" ngày 11/11. App nào cần giữ kín thì vẫn tách instance riêng được.
2. **Được đẩy KB Spark lên Cloudflare công ty.** Bản gốc nằm trong git của dự án; Cloudflare là bản sao để tìm kiếm.
3. **Mẫu master do plugin định nghĩa.** Spark là dự án đầu tiên xây theo mẫu. Xem [kb-master-template.md](kb-master-template.md).
4. **Kênh của đội là Slack và Jira.**

## Còn mở

1. **Đăng nhập:** `astraler.com` chạy Google Workspace (tra bản ghi MX), nên hướng là đăng nhập Google, chỉ nhận `@astraler.com`. Chưa thử trên tài khoản Cloudflare công ty và chưa thử với MCP.
2. **Cách nối Slack:** dùng Claude có sẵn trong Slack, hay viết bot riêng. Cần kiểm chứng và ước tính chi phí.
3. **Dev và designer có dùng Claude Code không.**
4. **Phiên Spark sửa `kb/` theo mẫu:** cần anh Thiện duyệt trong phiên Spark.
