---
intent: <slug>
artifact: scope-document
version: 0.1
status: draft
inputs: <artifact đầu vào@version, ví dụ intent-statement@1.0>
---
# Scope: <Tên tính năng>

## In scope
| Mã | Hạng mục | Story | Vì sao | Nguồn |
|---|---|---|---|---|
| S1 | | ST1 | | |

<Mỗi hạng mục một mã `S<n>` và thuộc ít nhất một story nháp, để `po-tools.py trace` nối phạm vi với story. Mã không đánh lại.>

## Out of scope
| # | Không làm | Vì sao: chưa yêu cầu, chờ tính năng khác, đã cân nhắc và loại, thuộc tính năng khác | Nguồn |
|---|---|---|---|

## Potential scope <!-- tuỳ chọn -->
| # | Để sau | Điều kiện để làm | Nguồn |
|---|---|---|---|

## Constraints
- Nghiệp vụ: <...> [nguồn]
- Tenant và hằng số: <cứng hay cấu hình> [KB]
- Tích hợp: <...>
- Dữ liệu cũ: <...>

## Intent backlog, story nháp
| Story | Tên | Phục vụ | Portal | MoSCoW | Phụ thuộc | Trùng tính năng có sẵn? | Nguồn |
|---|---|---|---|---|---|---|---|
| ST1 | | O1 <kèm một câu mục đích> | | Must | | <mã KB hoặc "không"> | |

Thứ tự gợi ý: <ST1, ST2... theo rủi ro, giá trị, hay phụ thuộc, kèm lý do> [Q4]
<Tuỳ chọn, từ hai story: sơ đồ luồng giá trị, các bước từ nhu cầu của người dùng tới kết quả, ghi story phục vụ từng bước; AWS gọi là value stream map. Theo `engine/standards/diagrams.md`.>
Thời gian kế hoạch: <ví dụ 1 tháng theo kế hoạch năm, hoặc "không có"> [Q5]
Mốc cứng: <...> [Q5]
<Story nháp chia theo `engine/standards/story-splitting.md`; 2.4 chốt danh sách và viết brief. Mỗi story sẽ là một intent AWS AI-DLC, xong trong một sprint.>

## Assumptions & Open Questions
| # | Nội dung | Loại | Chặn | Owner |
|---|---|---|---|---|
