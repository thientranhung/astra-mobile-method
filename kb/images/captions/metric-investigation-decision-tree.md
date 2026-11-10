TITLE: Metric investigation decision tree (Elena Verna) — what to check, in order, when a metric or conversion rate drops.

DESCRIPTION: A top-down flowchart. Orange boxes are questions, green boxes are actions. Each question has a Yes and a No branch.
1. "Metric/conversion rate is down" — No → "Carry on! 🚀". Yes → 2.
2. "Data issue?" — Yes → "Fix the data :)". No → 3.
3. "Is it a significant trend?" — No → "Calculate standard error to prevent future fires. Keep watching the metric as it may materialize into trend." Yes → 4.
4. "Is it seasonality?" — Yes → "Educate team on the expected seasonal fluctuations. Look at 'Year over Year' trends going forward." No → 5.
5. "Did you have a big release?" — Yes → "Perform release analysis. Instrument post-release 24-hour, 7-day, and 28-day read outs across major KPIs." No → 6.
6. "Did acquisition volume change (aka denominator of the conversion rate)?" — the tree splits in two:
   6a. No → "Do cohort analysis. Is the decline gradual across new cohorts?"
       - No → "Is the decline sudden, pronounced across all cohorts?" (shown with a small cohort line chart) → two actions: "Check for releases & bugs again." and "Check for external events."
       - Yes → "Do Segmentation to understand what's different across new cohorts." (with a small chart) → four cuts: "By Geo", "By Channel", "By Use Case", "By Device/Browser".
   6b. Yes → "Did channel composition change?"
       - Yes → "Did we lose good channel or do new channels perform worse? If new channel, optimize user journey." (with a small stacked bar chart of channel mix)
       - No → "Did volume change uniformly across channels?" → two actions: "Check external events: market, competitors, google trends, etc." and "Check for bugs in the user experience."
The order matters: rule out data problems, noise and seasonality before looking at releases, acquisition mix, cohorts and segments.

TEXT IN IMAGE: Metric/conversion rate is down · Yes · No · Carry on! · Data issue? · Fix the data :) · Is it a significant trend? · Calculate standard error to prevent future fires. Keep watching the metric as it may materialize into trend. · Is it seasonality? · Educate team on the expected seasonal fluctuations. Look at "Year over Year" trends going forward. · Did you have a big release? · Perform release analysis. Instrument post-release 24-hour, 7-day, and 28-day read outs across major KPIs. · Did acquisition volume change (aka denominator of the conversion rate). · Do cohort analysis. Is the decline gradual across new cohorts? · Is the decline sudden, pronounced across all cohorts? · Check for releases & bugs again. · Check for external events. · Do Segmentation to understand what's different across new cohorts. · By Geo · By Channel · By Use Case · By Device/Browser · Did channel composition change? · Did volume change uniformly across channels? · Check external events: market, competitors, google trends, etc. · Check for bugs in the user experience. · Did we lose good channel or do new channels perform worse? If new channel, optimize user journey.

VIETNAMESE: Cây quyết định điều tra khi chỉ số hoặc tỷ lệ chuyển đổi bị tụt: kiểm tra lần lượt lỗi dữ liệu, xu hướng có ý nghĩa thống kê hay chỉ là nhiễu, tính mùa vụ, bản phát hành lớn, rồi thay đổi lượng user mới (acquisition). Nếu acquisition không đổi thì phân tích cohort và phân khúc theo quốc gia, kênh, use case, thiết bị/trình duyệt; nếu có đổi thì xem cơ cấu kênh, kênh tốt bị mất hay kênh mới kém hơn.
