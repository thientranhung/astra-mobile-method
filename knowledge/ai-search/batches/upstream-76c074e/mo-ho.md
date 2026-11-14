# Lô upstream-76c074e: chỗ mơ hồ trong tài liệu gốc

Các agent tìm ra những điểm dưới đây khi đọc từng tài liệu ngày 2026-11-13. Chúng nằm **trong nội dung
gốc**, nên không chặn việc đẩy lên: rules.md cấm tự sửa số liệu hay quyết định. Anh Thiện xem rồi quyết:
hỏi anh Hùng hay CPO, hoặc bỏ qua. Không có điểm nào đã được sửa trong bản biên tập.

## Mâu thuẫn giữa các tài liệu (nên hỏi CPO)

- **Template PRD:** PRD Guideline nói mọi track dùng **một** template; Bets and Roadmapping v2 nói
  "PRD templates also differ by scope".
- **Stage PRD:** PRD Guideline có 3 stage (Drafting → Ready for dev → Handed off); Bets v2 có 4 (thêm
  Identified).
- **Tên track PRD** lệch nhau giữa hai tài liệu: "maintenance/urgent" so với "Maintenance / unplanned".
- **PSM:** Product & Growth Strategy dùng mục "Problem", Revised PSM dùng "Customer jobs"; không rõ bản
  nào hiện hành.

## Tài liệu được dẫn tới nhưng không có trong kho

- Feature Launch Analysis: trang mục lục Operational Playbooks có trỏ tới, nhưng chưa có playbook này.
- PRD Quality Bar (rubric), Rolling Pipeline notes.
- Playbook User Segmentation & Lifecycle Campaigns, `Product_Metrics.xlsx` (Lifecycle Marketing dẫn tới).
- User Identity Mapping Spec, Application Opened Snapshot Pattern Deep Dive (file xlsx dẫn tới).
- Miro board vòng đời subscription; mã metric REV-01, REV-02, REV-21, REV-22.
- Các deck gốc của Feature Strategy, Activation, Retention, Growth Strategy.

## Lỗi trong từng tài liệu

| Tài liệu | Điểm |
|---|---|
| Lifecycle Marketing v1.2 | hold-out P0: mục 6.1 nói ≥10%, bảng 7.1 cho billing 5%; kênh ở bảng tổng quan lệch với brief (ACT-01, SUB-01, SUB-02); SUB-11 không có hướng dẫn cho ngày 14–30 |
| In-app Rating And Review | mục 5.4 dẫn tới "Section 4.3" (không có); mục 4.2.2 có vẻ chép nhầm từ 4.1.2; copy dành riêng cho myDMV |
| Amplitude Experiment Setup | ví dụ dùng "aos", bảng dùng "android"; hai key ví dụ không khớp; lỗi chính tả "experiemnt" |
| Amplitude Feature Flags Setup | quy tắc nói variant key dùng gạch nối, ví dụ dùng gạch dưới; một dòng ví dụ name ≠ key (5999 / 4999); quy ước pricing chưa viết xong |
| Onboarding Optimization | lỗi chính tả event "Onboarding Complated"; A/B test hay so cohort nối tiếp: chưa rõ |
| Inside Product Naming Convention | format Product ID 6 phần, ví dụ chỉ 4–5 phần |
| Data Taxonomy Governance | phần governance còn TBD; nói "two processes" nhưng có bốn bước |
| iOS Product Research | nói "five channels", liệt kê sáu; thiếu 4 ảnh chụp màn hình; giai đoạn Validation chưa có hướng dẫn |
| Bet Quality Bar | tiêu đề ghi "(v1)", nội dung là v1.1 |
| Revised PSM, PRD Guideline | còn nhắc tên skill cũ (`/growth-strategy-canvas`, `/write-prd`) không có tiền tố astra-mobile- |
| Amplitude Events and Properties Template v3.0 | sheet Screen Name có vẻ dành riêng cho một app; cột CHANGELOG bị lệch |
