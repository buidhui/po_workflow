# Quy tắc bàn giao

Áp cho đầu ra PO giao cho phía phát triển chạy AWS AI-DLC. Quyết định ở `adr/0005-story-la-dau-vao-cua-aws.md`; quy ước mã ở `id-conventions.md`; cách đặt tên brief, intent AWS, nhánh, commit ở `naming-conventions.md`; giao việc trên Jira ở `adr/0002-story-tren-jira.md` phần còn hiệu lực.

## Mốc bàn giao

| Mốc | Khi nào | Đầu vào | Kết quả |
|---|---|---|---|
| Bàn giao story | Sau gate 2.4 Story Breakdown | `stories.md` đã duyệt; `/po-stories` sinh file brief và đẩy story lên Jira | Mỗi story một issue Jira và một file brief, đạt điều kiện sẵn sàng |
| Mở intent AWS | Story tới lượt trong sprint, story nó phụ thuộc đã merge | File brief theo tag | Một intent AWS AI-DLC cho story đó |
| Story bắt đầu, merge, phát hành | PO được phía phát triển báo | `/story-status` với `started`, `merged`, `released` | Bảng Story có trạng thái từng story; KB cập nhật theo story; số sprint thực tế; xét viết User Guide |

Không có bước nào của Design hay Tech ở repo PO. Thiết kế, đặc tả chi tiết và cách làm diễn ra trong intent AWS của từng story.

## Story Brief

`po-tools.py stories --write` tách mỗi mục `## ST<n>` của `stories.md` đã duyệt thành `stories/<tính năng>-ST<n>.md`:
- Frontmatter: `feature`, `story`, `version` là phiên bản `stories.md`, `status: approved`.
- Dòng đầu: tên yêu cầu, mã story đầy đủ, bản danh sách story và người duyệt.
- Mười mục của brief, mã ngắn đổi sang mã đầy đủ.

Brief tự đứng được: người đọc chỉ có brief và knowledge base của sản phẩm. Không có file tổng quan dùng chung, theo ADR 0005.

## Mở intent AWS

- Plan bỏ Ideation, như `classic`. Plan chạy Ideation sẽ làm lại Intent Capture và Scope Definition đã làm ở repo PO.
- Lời mở intent nêu tên file brief, để AWS ghi brief vào knowledge của intent đó và các stage Inception đọc nó; nhãn intent chứa mã story đầy đủ, theo `naming-conventions.md` mục 6.
- KB của sản phẩm đặt trong knowledge của space AWS, để mọi intent cùng đọc rule đang có; đồng bộ lại mỗi khi KB đổi, nhất là sau `/story-status`. KB chỉ mô tả hệ thống như nó đang có; rule mới của story chưa merge chỉ nằm trong brief.
- Story ghi "bắt đầu sau ST<n> đã merge" thì không mở intent trước khi story đó merge, để AWS đọc được code thật.
- Câu hỏi AWS gắn vai Product owner: PO trả lời trong intent. Câu trả lời chạm tới story chưa bắt đầu thì PO sửa brief của story đó qua `/change-request` trước khi mở intent của nó.
- AWS Units Generation cho thấy story vượt một sprint: dừng, PO tách story qua `/change-request`, theo `story-splitting.md` mục 5 và 9. Intent đang chạy giữ mã story cũ: phía phát triển nạp lại brief của story đó theo tag mới vào intent và bỏ phần đã chuyển sang story mới; phần chuyển đi chạy trong intent mới.

## Story List cho Jira

`stories/story-list-v<phiên bản>.csv`, mỗi story một dòng, theo mẫu import CSV của Jira:

| Cột | Nội dung | Nguồn |
|---|---|---|
| Project key, Project name, Project type | Dự án Jira | Frontmatter `domain/domain.md`: `jira_project_key`, `jira_project_name`, `jira_project_type` |
| Issue Type | `Story` | Khoá `jira_story_type` ở frontmatter `domain.md`, mặc định `Story` |
| Summary | Tên story | Cột Tên của bảng Danh sách story |
| Priority | Must thành Highest, Should thành High, Could thành Medium | Cột Ưu tiên |
| Description | Story Brief theo cú pháp Jira, mã đầy đủ | Mục `## ST<n>` của `stories.md` |
| Epic Link | Mã Epic | Dòng Jira Epic của `intent.md` |
| Labels | Mã tính năng, mã story đầy đủ | `stories.md` |
| Comment | Bản danh sách story và tag, kết quả điều kiện sẵn sàng, story phải merge trước | `stories.md` |

- `stories.md` là nguồn duy nhất của nội dung nghiệp vụ. Không sửa mô tả trên Jira hay file brief ngoài change request.
- Chỉ ghi file brief và CSV từ `stories.md` đã duyệt. Chưa duyệt thì lệnh chỉ in bản xem trước.
- Bảng Danh sách story phải khớp các mục `## ST<n>`: mỗi story trong bảng có một brief, mỗi brief có một dòng. Không khớp thì `stories`, `dor`, `jira-sync` dừng và báo lỗi; `check` của 2.4 báo trước.
- Sơ đồ trong `stories.md` không chép sang Jira.

## Đẩy story qua Jira MCP

Phiên AI có công cụ Jira của MCP thì `/po-stories` đẩy story thẳng lên Jira thay cho import CSV. Nội dung story giống bản CSV, khác ở hai điểm: Description viết bằng Markdown, và story được phụ thuộc thành liên kết "is blocked by", lấy từ cột Phụ thuộc.

| Việc | Khi nào | Trên Jira |
|---|---|---|
| Tạo | Story chưa có trong `stories/jira-map.json` | Tìm theo nhãn mã story bằng JQL trước, loại các issue đã có trong map; không thấy thì tạo issue, gắn nhãn mã tính năng, mã story, thêm comment nguồn |
| Cập nhật | Nội dung, nhãn, Epic hoặc liên kết đổi so với lần đẩy trước | Thay mô tả, thêm comment ghi bản danh sách story mới |
| Giữ nguyên | Không đổi | Không làm gì |
| Gắn nhãn `removed-from-stories` | Story có trong map, không còn trong danh sách hoặc ghi 'bỏ', 'gộp vào' | Thêm nhãn và comment; không xoá issue |

- Story chưa đạt điều kiện sẵn sàng vẫn được đẩy, mang nhãn `not-ready` và comment ghi lý do. Story đạt ở lần đẩy sau thì nhãn được bỏ.
- Trước khi cập nhật, AI lấy bản trên Jira để script so với bản đẩy lần trước. Issue đã bị sửa tay trên Jira thì PO quyết định giữ bản trên Jira hoặc ghi đè.
- PO đồng ý bằng lời trước khi đẩy. `jira-sync --record` ghi kết quả vào `stories/jira-map.json` và một DEC, chỉ khi lời đồng ý có trong 3 lượt gần nhất của PO.
- `stories/jira-map.json` và `stories/jira-plan.json` do script ghi, hook chặn sửa tay. Mã issue không ghi vào `stories.md`.
- Engine không phụ thuộc MCP. Không có MCP thì dùng CSV.

## Ai làm gì

| Bên | Việc |
|---|---|
| PO | Đẩy story, kiểm Epic, trả lời câu hỏi nghiệp vụ trong intent AWS, báo `/story-status`. Đổi nghiệp vụ thì đi change request, sau đó đẩy lại |
| Phía phát triển | Mở intent AWS cho từng story theo mục Mở intent AWS; thiết kế, đặc tả, xây, kiểm thử trong intent; báo PO khi mở intent, khi story merge, phát hành, hoặc khi story vượt sprint |

## Điều kiện sẵn sàng, DoR

Story được mở intent AWS khi đạt năm điều kiện:
1. `stories.md` đã duyệt.
2. Brief đủ mười mục, mục không có ghi "không có".
3. Brief không còn `❓PO`, và mục Câu hỏi còn mở không có câu ghi `(chặn)`.
4. Rule mới trích trong brief đúng nguyên văn mục Rule mới.
5. Story ở cột Phụ thuộc cũng đạt các điều kiện trên.

Đây là bản hẹp phía PO của Definition of Ready. Thiết kế, ước lượng và tiêu chí chấp nhận chi tiết diễn ra trong intent AWS. Kiểm bằng `python3 engine/scripts/po-tools.py dor intents/<intent>`. Kết quả cũng ghi ở cột Comment của CSV.

## Phiên bản và thay đổi

- File brief và CSV mang phiên bản `stories.md` đã sinh ra chúng. Mỗi lần duyệt có tag `<intent>/stories-v<version>`.
- `stories.md` lên bản mới qua change request thì sinh lại brief và CSV. Script so với bản CSV trước và in story nào đổi, story nào mới.
- Dùng đường MCP thì chạy lại `/po-stories`: `jira-sync` chỉ cập nhật story đổi, tạo story mới, gắn nhãn `removed-from-stories` cho story bị bỏ.

## Git

Commit `stories.md` đã duyệt cùng thư mục `stories/` trước khi gắn tag. Đẩy qua MCP thì commit `stories/jira-map.json` cùng `decisions.md` sau mỗi lần đẩy.
