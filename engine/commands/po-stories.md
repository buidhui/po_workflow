# /po-stories

Sau gate 2.4 Story Breakdown: sinh file Story Brief cho từng story, kiểm điều kiện sẵn sàng, đưa story lên Jira theo một trong hai đường: đẩy thẳng qua Jira MCP, hoặc import file CSV. Mỗi story là một story trên Jira và một intent AWS AI-DLC. Quy tắc ở `engine/standards/handoff-rules.md`, mã ở `engine/standards/id-conventions.md`, quyết định ở `engine/standards/adr/0005-story-la-dau-vao-cua-aws.md`.

## Chuẩn bị

1. Xác định intent từ tham số lệnh; thiếu thì hỏi. Intent phải có mã tính năng trong `intent.md`. Chưa có thì chạy `po-tools.py feature-id --assign intents/<slug>` sau khi PO đồng ý.
2. Xem trước: `python3 engine/scripts/po-tools.py stories intents/<slug>`. Script in mỗi story, mã `<tính năng>-ST<n>`, kèm tên, ưu tiên, phụ thuộc, Epic, kết quả điều kiện sẵn sàng và mã issue trên Jira nếu đã đẩy; báo nếu `domain.md` thiếu `jira_project_key`, `jira_project_name`, nếu `intent.md` thiếu Epic. Bảng Danh sách story không khớp các mục `## ST<n>` làm lệnh dừng; báo PO, vì sửa `stories.md` sau khi đã duyệt phải qua change request.
3. Trình PO bảng xem trước. Story chưa đạt vì brief thiếu mục, còn `❓PO`, câu hỏi còn mở có chữ chặn, rule mới trích lệch, hoặc story phụ thuộc chưa đạt thì nói rõ từng lý do.
4. Ghi file brief khi `stories.md` đã duyệt và PO đồng ý: `po-tools.py stories intents/<slug> --write`. Script ghi `stories/<tính năng>-ST<n>.md` cho mỗi story, mã đầy đủ, kèm dòng ghi bản danh sách story và người duyệt; và `stories/story-list-v<phiên bản>.csv` cho đường B. Đây là đầu vào của intent AWS.
5. Lần đầu ghi file brief của intent: ghi tính năng vào bảng tính năng của `domain/00-index.md` với trạng thái Planned, dẫn mã tính năng, theo `engine/standards/domain-kb.md` mục 5 bước 1. Không ghi rule hay dữ liệu của story chưa merge.
6. Chọn đường: phiên có công cụ Jira của MCP, như `createJiraIssue`, `editJiraIssue`, `searchJiraIssuesUsingJql`, thì dùng đường A; không có thì dùng đường B. PO muốn import CSV thì dùng đường B.

## Đường A: đẩy qua Jira MCP

Script lập kế hoạch và ghi kết quả; AI gọi công cụ Jira. Script không gọi Jira.

1. Lập kế hoạch: `python3 engine/scripts/po-tools.py jira-sync intents/<slug>`. Script so `stories.md` với `stories/jira-map.json` và xếp mỗi story vào một việc: tạo, cập nhật, giữ nguyên, hoặc gắn nhãn `removed-from-stories` cho story không còn trong danh sách. Story chưa đạt điều kiện sẵn sàng vẫn được đẩy, mang nhãn `not-ready` và comment ghi lý do. Nội dung từng issue nằm ở `stories/jira-plan.json`; Description là Story Brief.
2. Đối chiếu bản trên Jira khi kế hoạch có việc cập nhật: lấy Summary và Description của từng issue cần cập nhật bằng công cụ đọc issue của MCP, ghi vào một file JSON tạm ngoài repo dạng `{"<mã issue>": {"summary": "...", "description": "..."}}`, chạy lại `jira-sync intents/<slug> --remote <file>`. Issue bị sửa trên Jira sau lần đẩy trước hiện là "đã sửa trên Jira, chờ PO".
3. Trình PO bảng kế hoạch. Với mỗi issue đã sửa trên Jira, hỏi PO giữ bản trên Jira, tức bỏ qua story đó, hoặc ghi đè; PO chọn ghi đè thì chạy lại với `--overwrite <mã story>`. Chờ PO đồng ý bằng lời; không đẩy khi PO chưa trả lời.
4. Đẩy theo `stories/jira-plan.json`, từng mục:
   - `create`: trước khi tạo, tìm bằng câu JQL ở trường `jql` của mục; thấy issue có sẵn thì không tạo, ghi kết quả `found` kèm mã issue. Không thấy thì tạo issue với `issue_type`, Summary, Description dạng Markdown, Priority, nhãn ở `labels`, Epic qua trường `parent` hoặc Epic Link theo `epic_mode`; sau đó thêm comment ở `comment`.
   - `update`: thay Summary, Description, Priority, Epic; thêm nhãn ở `labels_add`, bỏ nhãn ở `labels_remove`, giữ các nhãn khác; thêm comment.
   - `remove`: không xoá issue; thêm nhãn ở `labels_add` và comment.
   - `unchanged`, `conflict` mà PO chọn giữ: không làm gì.
   - Sau khi tạo xong, với mỗi story có `blocked_by` hoặc `links_add`, tạo liên kết "is blocked by" tới issue của story được nêu.
5. Ghi kết quả vào một file JSON tạm ngoài repo dạng `{"<mã story>": {"key": "<mã issue>", "status": "ok"}}`. `status` là `ok`, `found`, `failed` hoặc `skipped`; lỗi thì ghi `failed` kèm `error`. Chạy `po-tools.py jira-sync intents/<slug> --record <file> --words "<lời đồng ý của PO, nguyên văn>"`. Script ghi `stories/jira-map.json` và một DEC.
6. Báo PO số issue đã tạo, cập nhật, gắn nhãn, issue lỗi, kèm mã issue. Nhắc PO commit `stories/`, `decisions.md`, gắn tag theo lệnh script in ra, chạy `po-tools.py index --write`.

## Đường B: import CSV

1. Dùng file `stories/story-list-v<phiên bản>.csv` đã ghi ở bước Chuẩn bị 4.
2. Có story đổi so với bản CSV trước: script liệt kê; PO sửa các story đó trên Jira; story mới thì PO import riêng.
3. Nhắc PO commit `stories/`, gắn tag theo lệnh script in ra, sau đó import file lên Jira.

## Sau khi story lên Jira

- Mỗi story mở một intent AWS AI-DLC ở repo code, theo `engine/standards/handoff-rules.md` mục Mở intent AWS: plan bỏ Ideation như `classic`, nêu tên file brief khi bắt đầu.
- Ghi bảng Story trong `state.md` theo template: mỗi story một dòng, mã đầy đủ, mã issue Jira nếu đã đẩy, trạng thái `chưa mở`. Story bỏ khỏi danh sách thì giữ dòng, ghi bỏ ở cột Ghi chú.
- Phía phát triển mở intent cho một story: chạy `/story-status <intent> ST<n> started`. Story merge hoặc phát hành: `/story-status ... merged` hoặc `released`, để cập nhật KB, ghi số sprint thực tế và biết khi nào viết User Guide.

## Quy tắc chung

- Không sửa nội dung nghiệp vụ trong file brief, CSV hoặc trên Jira; nghiệp vụ chỉ đổi khi `stories.md` đổi qua change request, sau đó chạy lại lệnh này.
- Không sửa tay `stories/jira-map.json` và `stories/jira-plan.json`; hook chặn.
- Không xoá issue trên Jira, kể cả story đã bỏ khỏi danh sách.
- Mã issue không ghi vào `stories.md`; bảng của lệnh `stories` và `intents/INDEX.md` đọc từ `jira-map.json`.
