# Mobile PM Assistant — Dùng Theo Tình Huống

> **Dành cho ai:** PM, Product Owner, Growth, Marketing, bất kỳ ai làm việc với app mà không cần biết kỹ thuật. Tài liệu này không có bước cài đặt, không có thuật ngữ hệ thống. Phần cài đặt do một người kỹ thuật làm một lần theo *Hướng Dẫn Đầy Đủ*; sau đó bạn chỉ cần mở đúng Project và gõ.

## Trước khi bắt đầu, ba điều cần biết

**1. Mỗi app một Project.** Trong Claude Desktop, mỗi app có một Project riêng, ví dụ "Smart Printer PM". Gõ lệnh trong Project của app nào thì trợ lý làm việc với app đó. Gõ nhầm Project là nhầm app.

**2. Con số nào cũng có nguồn.** Mọi số trong kết quả đều kèm link tới truy vấn đã tạo ra nó, hoặc ghi rõ *assumed* (nghĩa là giả định, chưa đo) nếu là số ước lượng. Khi không đo được, trợ lý sẽ nói *"chưa đo được vì…"* thay vì đoán. Đó là hành vi đúng, không phải lỗi.

**3. Trợ lý đề xuất, bạn quyết.** Kết quả luôn có phần khuyến nghị kèm bằng chứng. Quyết định ship, dừng, hay đổi hướng vẫn là của bạn.

Cách gõ: mở Project của app, gõ dấu `/` rồi tên lệnh, kèm một câu mô tả bằng tiếng Việt hoặc tiếng Anh. Ví dụ: `/astra-mobile-metric-investigation trial start giảm 20% từ tuần trước`.

---

## Bảng tra nhanh

| Bạn đang ở tình huống | Gõ |
|---|---|
| Sáng thứ hai, cần số tuần trước | `/astra-mobile-weekly-report` |
| Một con số vừa sụt, không biết vì sao | `/astra-mobile-metric-investigation` |
| Sếp hỏi "doanh thu sao phẳng" | `/astra-mobile-diagnose-monetization` |
| Người cài app nhưng không dùng | `/astra-mobile-activation-audit` |
| Người dùng vài ngày rồi bỏ | `/astra-mobile-retention-deep-dive` |
| Có nên giữ / bỏ tính năng X | `/astra-mobile-feature-health-check` |
| Vừa chạy A/B test, đọc kết quả | `/astra-mobile-experiment-analysis` |
| Review trên store chê nhiều | `/astra-mobile-app-review-analysis` |
| Muốn app lên cao hơn khi tìm kiếm trên store | `/astra-mobile-aso-keywords` |
| Lượt cài chững, chi phí quảng cáo tăng | `/astra-mobile-diagnose-acquisition` |
| Push / email tự động có chạy không | `/astra-mobile-campaign-audit` |
| Máy in / xe / drone loại nào hay lỗi | `/astra-mobile-outcome-breakdown` |
| Có ý tưởng app mới | `/astra-mobile-triage-brief` |
| Cần chứng minh app mới sẽ ra tiền | `/astra-mobile-lean-business-case` |
| Cần chiến lược sản phẩm | `/astra-mobile-growth-strategy-canvas` |
| Cần so với đối thủ | `/astra-mobile-competitive-brief` |
| Có đống ghi chú phỏng vấn, khảo sát | `/astra-mobile-synthesize-research` |
| Cần chân dung người dùng để thiết kế | `/astra-mobile-user-persona` |
| Viết bet cho quý | `/astra-mobile-write-bet` |
| Bet chạy xong, cuối quý | `/astra-mobile-write-bet retro` |
| Viết PRD | `/astra-mobile-write-prd` |
| Nhờ đọc lại PRD đã viết | `/astra-mobile-write-prd review` |
| PRD xong, trước khi dev làm | `/astra-mobile-pre-mortem` |
| Xếp việc cho sprint | `/astra-mobile-sprint-planning` |
| Đổi ưu tiên roadmap | `/astra-mobile-roadmap-update` |
| Sắp phát hành bản mới | `/astra-mobile-release-notes` |
| Cần báo cáo cho sếp / team | `/astra-mobile-stakeholder-update` |
| Muốn tra playbook của team | `/astra-mobile-knowledge-search` |
| Chưa rõ muốn gì, cần nghĩ cùng | `/astra-mobile-brainstorm` |

---

# Theo dõi sản phẩm hàng tuần

## Sáng thứ hai: số tuần trước

**Gõ:** `/astra-mobile-weekly-report`

**Bạn nhận được:** một trang báo cáo gửi được cho team. Trong đó có số người dùng miễn phí, dùng thử và trả phí; funnel từ mở app tới mua; doanh thu thực nhận sau khi trừ hoàn tiền và phí store; và bảng thiết bị hay lỗi. Tuần được tính từ thứ hai tới chủ nhật.

**Làm gì tiếp:** đọc ba dòng doanh thu, hoàn tiền, phí store cùng nhau. Doanh thu gộp tăng mà thực nhận giảm là chuyện thường gặp và báo cáo sẽ nói rõ. Số nào lạ thì chuyển sang `/astra-mobile-metric-investigation`.

**Dễ hiểu sai:** số của tuần chưa kết thúc luôn thấp hơn thật vì dữ liệu chưa về hết. Báo cáo chỉ dùng tuần đã trọn.

## Một con số vừa sụt

**Gõ:** `/astra-mobile-metric-investigation trial start giảm 20% so với tuần trước`

**Bạn nhận được:** nguyên nhân được khoanh dần. Trước hết trợ lý loại trừ khả năng chỉ là cách đo thay đổi (đổi phiên bản, đổi cách ghi nhận). Rồi tách theo iOS/Android, phiên bản, nguồn cài, quốc gia, tới khi thấy nhóm nào gây ra sụt.

**Làm gì tiếp:** nếu nguyên nhân là đo lường, không có gì phải sửa ở sản phẩm. Nếu là một nhóm người dùng cụ thể, bạn có tên nhóm để bàn với team.

**Dễ hiểu sai:** một tỷ lệ "giảm" đôi khi chỉ vì mẫu số tăng. Kết quả sẽ ghi cả tử số và mẫu số để bạn thấy.

## Cần một bảng điểm tổng, không cần file

**Gõ:** `/astra-mobile-metrics-review tuần 17–23/08`

**Bạn nhận được:** bảng điểm các chỉ số chính so với baseline của app. Nếu team chưa đặt target, bảng sẽ nói rõ là đang so với baseline, không tự bịa target.

**Dễ hiểu sai:** baseline là số hiện tại, không phải target. Bảng không gắn cờ đỏ chỉ vì thấp hơn một benchmark trong playbook.

## Sếp hỏi "doanh thu sao phẳng dù người dùng tăng"

**Gõ:** `/astra-mobile-diagnose-monetization`

**Bạn nhận được:** funnel doanh thu, từng bước một: bao nhiêu người thấy màn trả phí, bao nhiêu bắt đầu dùng thử, bao nhiêu chuyển sang trả tiền, bao nhiêu mất vì thẻ lỗi. Mỗi chỗ rò rỉ được quy ra tiền mỗi tháng.

**Làm gì tiếp:** chỗ rò lớn nhất là việc nên làm trước. Nếu là màn trả phí, chạy thử nghiệm và đọc bằng `/astra-mobile-experiment-analysis`.

**Dễ hiểu sai:** ở một app thật, 71% doanh thu từ người mua mới đến từ những người **không** dùng thử mà mua thẳng. Nếu chỉ nhìn funnel trial, bạn bỏ qua phần lớn tiền.

---

# Người dùng và hành vi

## Người cài app nhưng không dùng được

**Gõ:** `/astra-mobile-activation-audit`

**Bạn nhận được:** người dùng rơi ở màn nào trên đường từ mở app tới lần đầu thấy giá trị (kết nối được máy in, in được trang đầu). Có phân biệt "họ không tìm thấy" với "họ tìm thấy nhưng không làm".

**Ví dụ thật:** trên một app máy in, người trả phí và người miễn phí tới màn hình chính gần như nhau. Nhưng ở một màn chọn hãng máy, người miễn phí bấm tiếp ít hơn 24 lần. Vấn đề nằm ở một màn, không phải ở cả luồng.

## Người dùng vài ngày rồi bỏ

**Gõ:** `/astra-mobile-retention-deep-dive`

**Bạn nhận được:** định nghĩa "còn dùng" đúng với app của bạn (dùng bao lâu một lần, làm việc gì, ai), và đường cong giữ chân theo nhóm người dùng.

**Dễ hiểu sai:** "mở app" không phải "còn dùng". Với app máy in, còn dùng là còn in.

## Có nên giữ hay bỏ một tính năng

**Gõ:** `/astra-mobile-feature-health-check tính năng Fax`

**Bạn nhận được:** tính năng được xếp vào một trong bốn ô: cốt lõi, gánh nặng, dự án đang lớn, hay vượt kỳ vọng. Căn cứ là bao nhiêu người thấy nó, dùng nó, dùng lại, và hài lòng.

## Review trên store

**Gõ:** `/astra-mobile-app-review-analysis`

**Bạn nhận được:** review iOS 30 ngày gần nhất, lấy thẳng từ App Store (người kỹ thuật cắm key một lần là được), so với 30 ngày trước: người ta phàn nàn về gì, mỗi chủ đề chiếm bao nhiêu, review nào đã được trả lời. Android cần bạn tải file review từ Play Console rồi dán vào.

**Dễ hiểu sai:** review viết là tín hiệu **mức độ nặng**, không phải tần suất. 82% review viết là 1 sao không có nghĩa 82% người dùng bất mãn, khi điểm chung trên store vẫn là 4.2 trên 76 nghìn lượt chấm. Kết quả sẽ tự ghi câu này.

## Có đống ghi chú phỏng vấn, khảo sát, ticket hỗ trợ

**Gõ:** `/astra-mobile-synthesize-research` rồi dán ghi chú, hoặc chỉ tới thư mục tài liệu.

**Bạn nhận được:** các chủ đề lặp lại, xếp theo tần suất và mức ảnh hưởng, kèm trích dẫn làm bằng chứng.

**Làm gì tiếp:** cần chân dung người dùng cho thiết kế thì gõ tiếp `/astra-mobile-user-persona`. Cần đưa vào PRD thì `/astra-mobile-write-prd`.

---

# Thử nghiệm và tăng trưởng

## Vừa chạy A/B test màn trả phí hoặc onboarding

**Gõ:** `/astra-mobile-experiment-analysis` rồi chọn thử nghiệm từ danh sách.

**Bạn nhận được:** trước hết là phần "công bằng": có nhóm đối chứng thật không, chia người dùng có ngẫu nhiên không, hai nhóm có thấy màn thử nghiệm đều nhau không. Sau đó mới là kết quả: khác biệt có ý nghĩa thống kê không, ảnh hưởng doanh thu, và khuyến nghị ship / kéo dài / dừng.

**Ví dụ thật:** đọc lại toàn bộ nhóm của một thử nghiệm phát hiện một phương án đã bị dừng nhầm. Nó cho ít người dùng thử hơn, nhưng số người **mua thẳng** cao gấp ba, tổng tiền không kém. Thử nghiệm chỉ đo "bắt đầu dùng thử" nên không nhìn thấy.

**Dễ hiểu sai:** đọc sớm trước hai tuần cho ra kết quả sai. Người mua trong 7 ngày sau khi xem màn trả phí chỉ "chín" sau 7 ngày.

## Chỉ cần biết một phương án có thắng không

**Gõ:** `/astra-mobile-ab-test-analysis`

**Bạn nhận được:** có ý nghĩa thống kê hay không, và quan trọng hơn: thử nghiệm này **có đủ lớn để nhìn thấy** mức khác biệt bạn cần hay không. "Không thấy khác biệt" trên một mẫu quá nhỏ không phải là "không khác".

## Lượt cài chững, chi phí quảng cáo tăng

**Gõ:** `/astra-mobile-diagnose-acquisition`

**Bạn nhận được:** kênh nào đang hiệu quả, chi phí mỗi người dùng theo kênh, tỷ lệ tự nhiên so với trả tiền, tỷ lệ xem trang store rồi cài.

**Dễ hiểu sai:** số lượt cài lấy từ attribution (AppsFlyer), không lấy từ analytics trong app. Nếu attribution chưa được kết nối, trợ lý sẽ nói vậy thay vì dùng số kém hơn.

## Muốn app lên cao hơn khi tìm kiếm trên store

**Gõ:** `/astra-mobile-aso-keywords thị trường Mỹ, đối thủ HP Smart`

**Bạn nhận được:** từ khoá bạn đang có, đối thủ đang có mà bạn thiếu, và đề xuất tiêu đề, phụ đề, trường từ khoá.

## Push và email tự động có chạy không

**Gõ:** `/astra-mobile-campaign-audit P0` (P0 nghĩa là chỉ xem nhóm chiến dịch quan trọng nhất)

**Bạn nhận được:** playbook nói chiến dịch nào phải chạy (nhắc thẻ lỗi, giữ người sắp huỷ…), bao nhiêu người đủ điều kiện mỗi tháng, và chiến dịch nào **thực sự** gửi được. Mỗi chỗ hổng được quy ra tiền.

**Ví dụ thật:** 14 nghìn người mỗi tháng gặp lỗi thanh toán mà không có thông báo nào nhắc họ cập nhật thẻ.

## Máy in, xe, drone loại nào hay lỗi

**Gõ:** `/astra-mobile-outcome-breakdown`

**Bạn nhận được:** bảng theo từng model: bao nhiêu người thử kết nối, bao nhiêu thất bại, mất bao nhiêu tiền. Xếp theo tiền mất, không theo tỷ lệ.

**Dễ hiểu sai:** bảng này chỉ thấy các hãng app **đã** hỗ trợ. Muốn biết nên thêm hãng nào, nhìn ở màn chọn hãng (`/astra-mobile-activation-audit`) và review, không nhìn bảng này.

---

# Ý tưởng và chiến lược

## Có ý tưởng app mới

**Gõ:** `/astra-mobile-triage-brief app tìm camera ẩn trong phòng khách sạn`

**Bạn nhận được:** một trang: vấn đề là gì, ai gặp, kiếm tiền cách nào, và bằng chứng trên store và Google là có người đang tìm. Kết luận: đào tiếp hay để đó.

**Làm gì tiếp:** nếu đáng đào, `/astra-mobile-growth-strategy-canvas` để có chiến lược, rồi `/astra-mobile-lean-business-case` để chứng minh ra tiền trước khi dev làm.

## Chứng minh app mới sẽ ra tiền

**Gõ:** `/astra-mobile-lean-business-case`

**Bạn nhận được:** bản đề xuất một trang: thị trường lớn bao nhiêu, dự kiến doanh thu tháng, ROI và thời gian hoàn vốn, làm hay không. Đây là cửa bắt buộc trước khi bắt đầu dev một app mới.

## Cần chiến lược sản phẩm

**Gõ:** `/astra-mobile-growth-strategy-canvas`

**Bạn nhận được:** bản đồ chiến lược theo mẫu của team: bán cho ai, họ cần gì, mình khác gì, đi kênh nào, kiếm tiền ra sao, và vòng lặp tăng trưởng.

## So với đối thủ

**Gõ:** `/astra-mobile-competitive-brief HP Smart, Canon PRINT`

**Bạn nhận được:** đối thủ định vị thế nào, tính năng, giá, mạnh yếu, và bảng so sánh để làm battle card.

## Muốn đánh giá một ý tưởng tính năng

**Gõ:** `/astra-mobile-idea-evaluation`

**Bạn nhận được:** điểm trên thang 10 theo giá trị cho người dùng, khác biệt, bằng chứng, và tối đa ba vòng xoay ý tưởng nếu điểm thấp. Dưới 7 sau ba vòng thì để lại.

---

# Từ ý tưởng tới phát hành

## Viết bet cho quý

**Gõ:** `/astra-mobile-write-bet leaderboard cho myDMV`

**Bạn nhận được:** trước khi viết, trợ lý hỏi vài câu bắt buộc — chỉ số nào chạy, từ bao nhiêu lên bao nhiêu, tới khi nào, bạn tự tin tới đâu và vì sao, tốn bao nhiêu thời gian của PM / Designer / Developer, ai là owner. Sau đó là một bet đúng format trong *Bets and Roadmapping v2*: câu header SMART có điểm xuất phát, narrative gồm Expected Impact, Confidence kèm lý do, Effort, ICE = Impact × Confidence / Effort, và một owner. Phần trợ lý thêm ngoài tài liệu — điều gì phải đúng, guardrail, kill criteria — nằm tách riêng bên dưới và ghi rõ là của toolkit; bạn bỏ đi được. Cuối cùng trợ lý tự phản biện bản vừa viết, cũng ghi rõ phần đó là của toolkit.

**Dễ hiểu sai:** thử nghiệm nhỏ ở onboarding hay paywall thuộc backlog thử nghiệm chạy song song, không phải bet. Nhưng một lần làm lại onboarding lớn vẫn có thể là bet — ranh giới là quy mô công việc, không phải màn hình.

## Bet chạy xong, tổng kết cuối quý

**Gõ:** `/astra-mobile-write-bet retro leaderboard myDMV`

**Bạn nhận được:** bản chuẩn bị cho buổi End-of-Quarter Bet Review (Leadership + PM, tuần 13): Hit / Partial / Miss so với đúng mục tiêu viết lúc đầu, số thực tế kèm link biểu đồ, vì sao ra kết quả đó, học được gì, và một **đề xuất**: dừng, làm lại bản tinh chỉnh, mở rộng sang app khác, hay chuyển xuống backlog thử nghiệm. Quyết định cuối cùng là của buổi họp.

**Dễ hiểu sai:** "giả thuyết sai" là một lý do hợp lệ. Tài liệu viết rõ: bài học đến từ việc cam kết và thử.

## Viết PRD

**Gõ:** `/astra-mobile-write-prd tính năng in từ email`

**Bạn nhận được:** PRD đúng template của team — Context, Scope đánh số REQ, Technical Scope, Non-goals, Experience, Launch plan, Instrumentation, Decision log. Trợ lý hỏi trước khi viết, tối đa sáu câu và chỉ những câu làm đổi nội dung; những gì manifest đã có (người dùng, đối thủ, số nền) thì không hỏi lại. Viết xong nó chấm lại chính bản nháp đó theo rubric PRD Quality Bar của CPO, từng tiêu chí ra Đạt / Blocking / Advisory — Blocking phải sửa hoặc bạn ghi lý do bỏ qua vào Decision log thì PRD mới được coi là sẵn sàng giao dev. Muốn nó chấm một PRD đã có sẵn thì gõ `/astra-mobile-write-prd review` kèm link.

**Dễ hiểu sai:** nếu team chưa đặt mục tiêu, PRD sẽ ghi số nền và nói "chưa có mục tiêu", không tự nâng số nền thành mục tiêu.

## PRD xong, trước khi dev bắt đầu

**Gõ:** `/astra-mobile-pre-mortem tính năng in từ email`

**Bạn nhận được:** trợ lý giả định tính năng đã thất bại sau ba tháng và liệt kê nguyên nhân. Với mỗi nguyên nhân: đo bằng chỉ số nào, tới ngưỡng nào thì báo động, ai chịu trách nhiệm. Nguyên nhân hay bị bỏ qua nhất là "không có cách nào biết nó có hiệu quả không".

**Làm gì tiếp:** danh sách "cần đo" đưa cho team dữ liệu qua `/astra-mobile-data-taxonomy`.

## Xếp việc cho sprint

**Gõ:** `/astra-mobile-sprint-planning`

**Bạn nhận được:** việc nào vào sprint, việc nào dự phòng, dựa trên năng lực thật của team sau khi trừ nghỉ phép và họp.

## Đổi ưu tiên roadmap

**Gõ:** `/astra-mobile-roadmap-update thêm tính năng X, dời Y sang quý sau`

**Bạn nhận được:** roadmap Now / Next / Later mới và việc nào bị đẩy để nhường chỗ.

## Sắp phát hành bản mới

**Gõ:** `/astra-mobile-release-notes 4.2.0`

**Bạn nhận được:** ba bản: "What's New" cho store, changelog nội bộ, bài blog.

## Báo cáo cho sếp hoặc team

**Gõ:** `/astra-mobile-stakeholder-update tuần này, cho ban lãnh đạo`

**Bạn nhận được:** bản cập nhật đúng giọng cho người nhận: lãnh đạo, kỹ thuật, hay khách hàng. Đính kèm báo cáo tuần nếu có.

---

# Khi không biết bắt đầu từ đâu

## Tra playbook của team

**Gõ:** `/astra-mobile-knowledge-search cách đặt tên event`

**Bạn nhận được:** đoạn liên quan trong 23 tài liệu của team, kèm tên tài liệu và mục.

## Chưa rõ mình muốn gì

**Gõ:** `/astra-mobile-brainstorm`

**Bạn nhận được:** một người nghĩ cùng, hỏi ngược, không có mẫu kết quả cố định.

## App mới, chưa có gì

Gõ `/astra-mobile-project-init <tên-rút-gọn>` (ví dụ `smart-printer`) **cùng với một người kỹ thuật** trong 15 phút: trợ lý hỏi tên app, link Figma, id analytics, đội ngũ. Làm một lần, các lệnh khác từ đó tự biết app. Sau này thêm một thông tin thì `/astra-mobile-project-init <tên-app> fill`, nó chỉ hỏi phần còn trống.

---

# Đọc kết quả thế nào

- **Có link thì đã đo. Không link thì là ước lượng.** Kết quả ghi rõ chữ *assumed* cạnh số ước lượng.
- **"Chưa đo được" là câu trả lời thật.** Trợ lý ghi lại lý do vào hồ sơ app để lần sau không hỏi lại.
- **Baseline không phải target.** Target chỉ có khi team đã thống nhất.
- **Hai con số từ hai bảng khác nhau chia cho nhau không phải tỷ lệ chuyển đổi.** Thấy kiểu đó, hỏi lại.
- **Khuyến nghị đi kèm bằng chứng.** Bạn đọc bằng chứng rồi quyết, không cần tin khuyến nghị.

# Khi kết quả có vẻ sai

Gõ thẳng: *"số này lấy từ đâu, filter gì?"* Trợ lý phải trả lời bằng truy vấn cụ thể. Nếu bạn có số khác từ dashboard, dán vào và hỏi *"vì sao khác?"*; quy tắc của nó là tái hiện đúng filter của bạn trước khi nói bên nào sai.
