TITLE: Amplitude branch workflow for adding or changing events and properties in the data taxonomy.

DESCRIPTION: A left-to-right flowchart with a feedback loop.
1. "Create a new branch".
2. "Define new events & properties".
3. A loop: "Define new events & properties" → "Publish changes to your branch" → "Instrument" → "Request feedback" → back to "Define new events & properties". The loop repeats until the change is agreed.
4. From "Instrument": "Send a merge request" → "Merge into the main branch".
Two settings hang off the flow with dotted lines (purple boxes): "Set rules for events and properties" (attached between creating the branch and defining events) and "Configure merge requests" (attached between instrumenting and sending the merge request).

TEXT IN IMAGE: Create a new branch · Define new events & properties · Publish changes to your branch · Instrument · Request feedback · Send a merge request · Merge into the main branch · Set rules for events and properties · Configure merge requests

VIETNAMESE: Quy trình thêm hoặc sửa event và property trong Amplitude bằng branch: tạo branch mới, định nghĩa event và property, publish lên branch, instrument (dev gắn tracking), xin feedback rồi lặp lại cho tới khi thống nhất, sau đó gửi merge request và merge vào main branch; có thiết lập luật đặt tên event/property và cấu hình merge request đi kèm.
