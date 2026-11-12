> **Superseded** by `astra-mobile-method.md` (2026-11-13). Two BMAD facts below are out of date: `workflow-init` is gone (now `bmad setup`), and v7 phases are not a fixed sequence.

# Astraler PM Method: plugin dẫn đường cho PM (bản nháp 1)

Ngày 2026-11-13. Chưa làm; chờ anh Thiện duyệt.

## Vấn đề

Plugin có hơn 40 skill. Một PM mới cài xong không biết bắt đầu từ đâu, không biết bước sau là gì,
không biết hỏi kho kiến thức PM cái gì. Init xong thì dừng.

## Học từ hai bộ có sẵn

| | BMAD Method | Matt Pocock skills | Astraler PM (đề xuất) |
|---|---|---|---|
| Bản đồ quy trình | 4 phase: Analysis → Planning → Solutioning → Implementation | "main flow" idea → ship, kèm on-ramp | các giai đoạn trong `stages.json`, nối với quy trình PRD và Bets của CPO |
| Lệnh dẫn đường | `bmad-help`: xem dự án đã làm gì, chỉ bước kế | `ask-matt`: router chỉ skill hợp tình huống | **`/astra-mobile-help`** |
| Cuối mỗi workflow | luôn chỉ bước kế | mỗi skill chỉ sang skill sau | mỗi skill tài liệu kết thúc bằng một dòng "bước kế" |
| Cài đặt lần đầu | `workflow-init` | `setup-matt-pocock-skills` | `/astra-mobile-project-init` |

## Thứ tự bắt buộc

```mermaid
flowchart LR
  A["Cài plugin<br/>cho thư mục dự án"] --> B["Đăng nhập kho kiến thức PM<br/>/mcp → astraler-pm-kb"]
  B --> C["/astra-mobile-project-init"]
  C --> D["Kho kiến thức dự án<br/>(Tech lead tạo)"]
  D --> E["Dựng kho từ tài liệu<br/>/astra-mobile-project-kb"]
  E --> F["Đi theo quy trình<br/>/astra-mobile-help"]
```

- Bước B là **cổng**: chưa đăng nhập thì init dừng, hướng dẫn đăng nhập, kiểm lại rồi mới đi tiếp.
  Phải thử thật xem đăng nhập xong có dùng được ngay trong phiên không, hay phải mở lại phiên.
- Bước D không chặn: thiếu thì init đưa tin nhắn gửi Tech lead, các bước khác vẫn làm được.

## Quy trình chính (main flow)

```mermaid
flowchart LR
  DIS["discovery<br/>tìm vấn đề"] --> STR["strategy<br/>business case"] --> DEF["definition<br/>PRD + taxonomy"]
  DEF --> DES["design<br/>Figma theo PRD"] --> BUI["build"] --> LAU["launch"] --> GRO["growth<br/>bet, experiment"]
  GRO -. "quý sau" .-> DEF
```

Mỗi giai đoạn trong `stages.json` có thêm:
- **Tài liệu cần có** và **cổng ra**, trích từ playbook. Ví dụ definition: PRD qua *Readiness gate*
  (PRD Guideline and Template) trước khi chuyển design.
- **2 đến 3 câu hỏi mẫu** để khai thác kho kiến thức PM. Chỉ giữ câu đã thử và có kết quả.
  Hiện thị bằng ngôn ngữ của PM, tìm bằng tiếng Anh.

## `/astra-mobile-help`: lệnh dẫn đường

Chạy khi PM gõ lệnh, hoặc khi PM hỏi tự nhiên "giờ làm gì?", "tôi mới, bắt đầu sao?". Init kết thúc
bằng lệnh này.

1. **Kiểm thứ tự bắt buộc.** Thiếu bước nào thì chỉ bước đó, dừng.
2. **Đọc trạng thái dự án**: giai đoạn, tài liệu đã có và trạng thái duyệt, điểm còn mở, mâu thuẫn,
   câu hỏi của đội đang chờ.
3. **Tra kho kiến thức PM** xem giai đoạn này cần gì.
4. **Trả lời**: bạn đang ở đâu; **một** việc nên làm kế, vì sao (trích playbook), lệnh để làm;
   việc sau đó; và 3 câu hỏi mẫu để hỏi thêm.
5. **Giới thiệu skill khi PM hỏi** ("có những skill nào?"): theo giai đoạn, mỗi skill một dòng, không đổ cả 40.

Ví dụ với Lumo:

```
Bạn đang ở: giai đoạn design. PRD tổng quan đang review, PRD mobile còn nháp.

Việc nên làm kế: chốt độ dài dùng thử. Hai PRD ghi khác nhau (7 ngày và 3 ngày).
Vì sao: PRD chỉ được "Ready for dev" khi qua Readiness gate (PRD Guideline and Template).
Làm: hỏi người chốt, rồi /astra-mobile-write-prd để sửa PRD mobile.

Sau đó: /astra-mobile-data-taxonomy cho event v1 (PRD Template § 7 Instrumentation).

Hỏi thêm:
- "PRD cần gì để được Ready for dev?"
- "Phần Instrumentation trong PRD viết thế nào?"
- "Một PRD đi qua những bước nào?"
```

## Đã thử kho kiến thức PM (2026-11-13)

| Câu hỏi (tiếng Anh) | Kết quả tốt nhất | Dùng được |
|---|---|---|
| PRD ready for dev criteria | PRD Guideline › Readiness gate | có |
| PM workflow stages | Bets and Roadmapping v2 › PRD stages | có |
| event taxonomy before launch | PRD Template › 7. Instrumentation | có |
| how to write a bet | Bets and Roadmapping v2 › Example bet format | có |
| design stage handoff Figma | PRD Template › 5. Experience | có |
| discovery triage brief | Feature Strategy › adoption funnel | **không** |
| lean business case go/no-go | Amplitude template | **không** |

Kho kiến thức PM chưa có playbook cho discovery và strategy. Hai giai đoạn này `/astra-mobile-help`
nói rõ "playbook chưa có, đang theo mặc định của plugin", và việc bổ sung tài liệu là của KB admin.

## Làm theo thứ tự

1. Cổng kho kiến thức PM trong init (sau khi thử đăng nhập thật).
2. `/astra-mobile-help` và phần thêm vào `stages.json` (tài liệu cần có, cổng ra, câu hỏi mẫu).
3. Init và các skill tài liệu kết thúc bằng một dòng "bước kế".
4. Gộp tra cứu: `/astra-mobile-knowledge-search` tra cả hai kho, tách rõ hai phần.
5. Test trên Lumo từng bước; chỉ gắn tag phát hành khi phần A qua.
