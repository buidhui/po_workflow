# 1.4 Scope Definition

| | |
|---|---|
| Stage | 1.4 Scope Definition |
| Slug | scope-definition |
| Thư mục | `ideation/scope-definition` |
| Phase | ideation |
| Plugin | (stage gốc AWS) |
| Lệch so với AWS | AWS sinh scope-document và intent-backlog riêng, kèm value stream map; ở đây backlog là bảng story nháp trong scope-document, AWS gọi là proto-Unit, value stream map tuỳ chọn. AWS cần 1.3 Feasibility chạy trước; ở đây không chạy 1.3 |
| Execution | always ở M và L |
| Lead | product |
| Produces | `ideation/scope-definition/scope-document.md` · `scope-definition-questions.md` |
| Consumes | `intent-statement.md` (bắt buộc) · `competitive-analysis.md` (tuỳ) |
| Requires | intent-capture |
| Profiles | M, L |
| Reviewer | none |
| Summary confirmation | required |
| Template | `engine/templates/scope-document.md` |
| Checklist | `engine/verification/scope-definition.md` |
| Knowledge | `domain/domain.md` mục 3 (vùng KB chưa phủ) và mục 4 phần 1.4 · product: `prioritization-frameworks.md` §MoSCoW, `product-guide.md` §MVP Definition Criteria |

Chạy theo `engine/protocol/stage-protocol.md`.

## Mục đích
Vạch biên: làm gì, không làm gì, để sau. Chia nhu cầu thành story nháp, là hạng mục của intent backlog, nhóm theo giá trị và ưu tiên; AWS gọi là proto-Unit. Story ở đây là bản nháp: 2.4 chốt danh sách và viết brief; mỗi story là một story trên Jira và một intent AWS AI-DLC chạy trong một sprint, theo `engine/standards/story-splitting.md`. AWS: stage 1.4.

## Load
intent-statement; vùng KB chưa phủ theo `domain.md` mục 3; `decisions.md`.

## Ask
1. Phạm vi nhỏ nhất vẫn có giá trị là gì.
2. Hạng mục nào Must, Should, Could, Won't.
3. Phụ thuộc giữa các hạng mục.
4. Ưu tiên theo rủi ro trước, giá trị trước, hay phụ thuộc trước.
5. Thời gian kế hoạch của yêu cầu, như mốc trong kế hoạch năm; mốc cứng nào gắn với hạng mục nào.
6. Thứ người đọc dễ tưởng là có mà không làm. Thứ từng nằm trong yêu cầu nhưng sau đó bị loại.
7. Hạng mục nào trùng tính năng đã có: tra KB, nêu mã, hỏi mở rộng hay làm mới. Vùng KB chưa phủ thì ghi `❓PO`.

Mỗi mục trên là một chủ đề của bảng Độ phủ trong questions file, theo `engine/protocol/question-format.md`.

## Generate
`scope-document.md` theo template: In, Out, Potential mỗi dòng một câu kèm lý do và nguồn; mỗi hạng mục In scope có mã `S1`... và cột Story; constraints; intent backlog là bảng story nháp `ST1`... với tên, cột Phục vụ ghi mục tiêu `O<n>` kèm một câu mục đích, portal, MoSCoW, phụ thuộc, trùng tính năng có sẵn hay không; thứ tự gợi ý kèm lý do; thời gian kế hoạch; mốc cứng; Assumptions & Open Questions.
Chạy `python3 engine/scripts/po-tools.py check intents/<intent> scope-definition`: script báo hạng mục In scope chưa có mã hoặc chưa thuộc story nháp nào, story chưa ghi mục tiêu, mục tiêu chưa có story phục vụ.
Từ hai story trở lên, tuỳ chọn vẽ sơ đồ luồng giá trị, tức value stream map của AWS: các bước từ nhu cầu tới kết quả và story phục vụ từng bước, theo `engine/standards/diagrams.md`. Chia story nháp theo `engine/standards/story-splitting.md`: lát cắt dọc nghiệp vụ, không theo màn hình; tìm hạng mục nền; tách hạng mục chạm mọi thứ như phân quyền, bật tắt, lịch sử; phụ thuộc một chiều. Định nghĩa hết, kể cả Won't, để Impact Analysis quét đúng.

## Gate
- Profile M: gate chung với 1.1. Thông điệp hoàn thành gộp intent-statement và scope-document. Request Changes nêu rõ sửa artifact nào.
- Profile L: gate riêng.

Stage kế: 1.7 ở L; 2.31 ở M.
