# 2.4 Story Breakdown

| | |
|---|---|
| Stage | 2.4 Story Breakdown |
| Slug | story-breakdown |
| Thư mục | `inception/story-breakdown` |
| Phase | inception |
| Plugin | (stage gốc AWS, đổi mục đích) |
| Lệch so với AWS | AWS 2.4 User Stories viết user story kèm tiêu chí chấp nhận bên trong một intent. Ở đây PO chia một yêu cầu thành các story nghiệp vụ, mỗi story là một intent AWS chạy trong một sprint, theo ADR 0005; user story và tiêu chí chấp nhận do AWS viết trong từng intent. Không mob, không personas file. Cần 2.31 xong trước |
| Execution | always ở M và L |
| Lead | product |
| Produces | `inception/story-breakdown/stories.md` · `story-breakdown-questions.md` |
| Consumes | `scope-document.md`, `impact-matrix.md` (bắt buộc) · `intent-statement.md` · `solution-options.md` (tuỳ) · `requirements.md` (tuỳ, chỉ ở intent tạo trước engine 3.0.0) · `decisions.md` · KB |
| Requires | impact-analysis |
| Profiles | M, L |
| Reviewer | ai-reviewer |
| Summary confirmation | required |
| Template | `engine/templates/stories.md` |
| Checklist | `engine/verification/story-breakdown.md` |
| Knowledge | `engine/standards/story-splitting.md` · `engine/knowledge/user-story-patterns.md` §INVEST, §Story Splitting Patterns, §Anti-Patterns · `product-guide.md` §Story Decomposition Patterns · `domain/domain.md` mục 4 phần 2.4 |

Chạy theo `engine/protocol/stage-protocol.md`.

## Mục đích
Chia yêu cầu thành các story nghiệp vụ, mỗi story xong trong một sprint, và viết cho mỗi story một Story Brief tự đứng được. Brief là đầu vào của một intent AWS AI-DLC: PO chốt ở đây mọi điều mà nếu để trống thì AWS phải quay lại hỏi PO giữa sprint, gồm phạm vi, rule, quyết định, điều không được thay đổi. Phần đặc tả, gồm user story, tiêu chí chấp nhận, field, màn hình, AWS làm trong intent. Không có bước nào của Design hay Tech.

## Load
intent-statement (mục tiêu); scope-document (hạng mục In scope, story nháp, thời gian kế hoạch, mốc); impact-matrix (conflict đã quyết, rule bị chạm, vùng không được đổi, coverage gap, chuyển đổi); solution-options (phương án đã chọn); decisions; KB của các module bị chạm; độ dài sprint ở `domain.md`; ngưỡng cỡ story đã hiệu chỉnh ở `memory/project.md` nếu có; `domain/corner-checklist.md` để mỗi brief xét đủ góc ở Luồng nghiệp vụ, Business rule hoặc Ngoài phạm vi.

## Ask
1. Cách chia theo `engine/standards/story-splitting.md`: AI dựng bản đồ story theo vai và bước trong hành trình, áp tiêu chí trần và sàn, đề xuất sẵn danh sách story kèm tiêu chí đã áp.
2. Story nháp ở 1.4 còn đúng không. Cần tách, gộp, thêm không, vì sao.
3. Thứ tự và phụ thuộc: story nào dựng khái niệm, rule hay dữ liệu mà story khác dùng.
4. Thời gian kế hoạch so với số story: số sprint được cấp, story nào bỏ được khi thiếu thời gian, story nào chạy song song được.
5. Rule mới: nội dung từng rule, story gốc. Rule mà Impact Matrix ghi conflict phải đã có DEC.
6. Với từng story: điều không được thay đổi, điều kiện nghiệm thu ở mức kết quả, nhánh đáng kể.
7. Story hoàn thành việc nào của người dùng, hay chỉ làm một phần cùng story nào.

Mỗi mục trên là một chủ đề của bảng Độ phủ trong questions file, theo `engine/protocol/question-format.md`. Câu nào mà AWS sẽ hỏi lại PO giữa sprint nếu để trống thì hỏi ở đây và gắn Chặn: có. Câu chỉ là chi tiết đặc tả thì không hỏi, ghi vào mục Câu hỏi còn mở của brief để AWS hỏi tiếp.

## Generate
`stories.md` theo template:
- Mục 1 Danh sách story: mã `ST1`, `ST2`...; tên theo hành vi người dùng; vai; cột Phục vụ ghi mục tiêu `O<n>`; cột In scope ghi hạng mục `S<n>`; ưu tiên MoSCoW; phụ thuộc; việc của người dùng mà story hoàn thành hay làm một phần. Thứ tự kèm lý do; từ ba story vẽ sơ đồ phụ thuộc theo `engine/standards/diagrams.md` mục 4; thay đổi so với 1.4 kèm lý do.
- Mục 2 Kiểm cỡ: thời gian kế hoạch, độ dài sprint, số sprint được cấp, số story; mỗi story một dòng với dấu hiệu trần, sàn còn giữ kèm lý do.
- Mục 3 Rule mới: mã `BR<n>`, nội dung một câu khẳng định, story gốc, các story dùng.
- Mỗi story một mục `## ST<n>. <tên>` là Story Brief, đủ mười mục theo template. Mục không có ghi "không có".
  - Brief viết như tài liệu bàn giao: không thẻ nguồn, không viết tắt, mã nào cũng kèm nội dung. Không dùng mã `O<n>`, `S<n>` trong brief; viết nội dung mục tiêu và phạm vi bằng lời.
  - Business rule: rule mới ghi `BR<n>: <nội dung>` đúng nguyên văn ở mục 3; rule có trong KB ghi mã KB, chữ `(KB)` và trích nguyên văn.
  - Điều kiện nghiệm thu là kết quả nghiệp vụ quan sát được, không viết Given/When/Then, không field, không màn hình.
  - Không viết user story con, tiêu chí chấp nhận chi tiết, validate, thông báo, mô tả giao diện, cách làm kỹ thuật.

## Verify
`po-tools.py check` cho stage: mục bắt buộc của mỗi brief, rule mới trích giống nhau giữa các brief, mã `O<n>`, `S<n>` lọt vào brief, phụ thuộc hai chiều, story có từ hai vai, luồng hơn 7 bước. `po-tools.py trace intents/<slug> --write`: mọi mục tiêu và hạng mục In scope có story, mọi story truy về mục tiêu và hạng mục có thật, rule mới có story gốc đứng trước story dùng; ghi `verification/phase-check-inception.md`. GAP hoặc ORPHAN thì sửa trước. Checklist. Reviewer ai-reviewer.

## Gate
Trình: danh sách story theo thứ tự kèm phụ thuộc; số story so với số sprint được cấp; story còn giữ dấu hiệu trần hoặc sàn; rule mới và story gốc; câu hỏi còn mở chuyển sang AWS; finding review. Approve là xác nhận cả danh sách lẫn nội dung từng brief, vì brief đi thẳng vào AWS.

Sau gate: chạy `/po-stories` để sinh file brief, Story List và đẩy lên Jira. Không còn stage kế trong repo này; mỗi story đi vào một intent AWS AI-DLC.
