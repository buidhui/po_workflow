# ADR 0005: PO chia yêu cầu thành story nghiệp vụ, mỗi story là một intent của AWS AI-DLC

| | |
|---|---|
| Trạng thái | Đã quyết. Thay ADR 0003 và ADR 0004; thay phần Unit và Story List của ADR 0002. Bổ sung ngày 2026-12-02: trạng thái story và vòng hiệu chỉnh cỡ, xem mục cuối |
| Ngày | 2026-12-01 |
| Người quyết định | PO phụ trách PO-Workflow |

## Bối cảnh

Luồng trước đi tới PRD chi tiết ở 2.42, sau đó ba team viết thiết kế và thống nhất trên Decision Brief ở 2.43. Cách vận hành mới: phía phát triển chạy AWS AI-DLC, mỗi story là một intent của AWS và phải xong trong một sprint. Trong mỗi intent, AWS tự làm phần đặc tả: plan `classic` bỏ phase Ideation, luôn chạy Requirements Analysis và Units Generation, chạy User Stories, Refined Mockups, Domain Design khi cần (`core/scopes/aidlc-classic.md`, bản 2.11.5). PRD chi tiết vì thế trùng việc với AWS và dễ lệch.

Ba câu hỏi đã xét:
1. PO phân tích tới mức nào thì không trùng với phần phân tích của AWS.
2. AWS có nhìn được bài toán của cả yêu cầu khi mỗi story là một intent riêng không.
3. Yêu cầu nhỏ có cần đi qua repo này không.

## So với AWS AI-DLC 2.11.5

| Điểm | AWS | Ảnh hưởng tới quyết định |
|---|---|---|
| Một yêu cầu lớn | Một intent có nhiều Unit; danh sách hạng mục của Scope Definition nằm trong intent đó | Unit của AWS do agent kiến trúc chia theo loại kỹ thuật `service`, `ui`, `library`, `spec`, `packaging` (`units-generation.md`), không ánh xạ được sang story nghiệp vụ. Vì vậy PO chia story, mỗi story một intent |
| Ngữ cảnh chung giữa các intent | Chỉ `memory/`, `knowledge/` và `codekb/` của space; intent sau thấy code của intent trước sau khi merge | Mỗi Story Brief phải tự đứng được; story dựng khái niệm mới chạy tuần tự |
| Đầu vào của một intent | Lời yêu cầu, hoặc tài liệu nêu tên khi bắt đầu; với codebase có sẵn gồm hiện trạng, phần thêm hoặc đổi, trong và ngoài phạm vi, điều không được thay đổi, câu hỏi mở (`docs/guide/writing-inputs/vision-document-guide.md`) | Story Brief theo đúng các mục này |
| Câu tài liệu đã trả lời | Gom thành một câu xác nhận đầu tiên ở các stage Inception (2.11.3) | Brief chốt quyết định nghiệp vụ thì phần hỏi của AWS chỉ còn xác nhận |

## Quyết định

### Luồng
- Repo này chỉ phân tích nghiệp vụ, không có bước nào của Design hay Tech. Đầu ra là danh sách story; mỗi story có một Story Brief và là đầu vào của một intent AWS.
- Bỏ stage 2.3 Requirements Analysis, 2.42 PRD Generation, 2.43 Design Alignment, ba file thiết kế, Decision Brief, lệnh `sign-start`. Stage 2.4 User Stories thành 2.4 Story Breakdown.
- Giữ 1.1, 1.2, 1.4, 1.7, 2.31 chỉ phần nghiệp vụ, 2.32 chỉ phương án nghiệp vụ.
- Bỏ profile S. Yêu cầu chỉ là một story thì không tạo intent ở repo này; PO đưa thẳng vào AWS AI-DLC. Còn hai profile M và L.
- Phía phát triển chạy AWS bằng plan bỏ Ideation, như `classic`, và nêu tên file Story Brief khi mở intent. Plan chạy Ideation sẽ làm lại phần Intent Capture và Scope Definition đã làm ở đây.

### Mức chi tiết
PO chốt ở đây mọi điều mà nếu để trống thì AWS phải quay lại hỏi PO giữa sprint: phạm vi, rule nghiệp vụ, quyết định, điều không được thay đổi. AWS làm phần đặc tả: mã FR và NFR, user story bên trong story, tiêu chí chấp nhận Given/When/Then, field, validate, thông báo, màn hình, NFR có chỉ số. Brief có điều kiện nghiệm thu ở mức kết quả nghiệp vụ, không có tiêu chí chấp nhận chi tiết.

### Story Brief tự đứng được, không có file tổng quan
- Không có file tổng quan dùng chung cho các intent. File dùng chung là tài liệu sống: một quyết định đổi giữa chừng thì intent đang chạy và intent sắp chạy đọc hai bản khác nhau. Brief là bản chụp của từng story, khớp với vòng đời của intent.
- Brief có mười mục: Bối cảnh · Vai và mục tiêu · Vị trí trong yêu cầu · Trong phạm vi · Ngoài phạm vi · Luồng nghiệp vụ · Business rule · Không được thay đổi · Điều kiện nghiệm thu · Câu hỏi còn mở. Mục Vị trí trong yêu cầu ghi mục tiêu story phục vụ, phần do story khác làm, story phải merge trước và phần đã có từ story trước.
- Rule đã có trong hệ thống nằm trong domain KB; PO đưa KB vào knowledge của space AWS để mọi intent cùng đọc.
- Rule mới của yêu cầu mang mã `BR<n>`, có một story gốc. Brief của mọi story dùng rule đó trích nguyên văn; script kiểm các bản trích giống nhau.

### Chia story
- Story là lát cắt dọc nghiệp vụ, nghiệm thu được và phát hành được riêng. Unit của luồng trước đổi tên thành story, mã `ST<n>`, mã đầy đủ `<tính năng>-ST<n>`. Hạng mục In scope giữ mã `S<n>`.
- Số story do tiêu chí nghiệp vụ quyết: tiêu chí trần T1 tới T9, tiêu chí sàn S1 tới S5, tiêu chí bắt buộc, ở `engine/standards/story-splitting.md`. Thời gian kế hoạch chỉ dùng để kiểm: số story nhiều hơn số sprint được cấp thì PO quyết cắt phạm vi hoặc xin thêm thời gian; ít hơn thì không tách thêm. Lý do: ngân sách thời gian không phải ước lượng công việc.
- Độ dài sprint ghi một lần trong `domain.md`, vì sprint là nhịp của team, không phải thuộc tính của yêu cầu.
- Không có Tech xác nhận cỡ. Hai cách giảm rủi ro story vượt sprint: AWS Units Generation cho thấy story quá lớn thì PO tách qua change request; sau mỗi sprint ghi story vượt hoặc xong quá sớm kèm đặc điểm nghiệp vụ, đưa vào `memory/project.md` qua vòng học, để tiêu chí T1 có ngưỡng thật.

### Sau khi story vào AWS
- KB cập nhật theo từng story khi story đó merge: code có nhưng người dùng chưa thấy thì ghi Hidden; phát hành thì ghi Active; rule mới của story đưa vào KB lúc này. Rule chưa được xây không vào KB, vì KB mô tả hệ thống như nó đang có và AWS đọc knowledge của cả space.
- User Guide viết theo việc của người dùng, khi việc đó đã phát hành trọn vẹn. Mỗi story ghi nó hoàn thành việc nào của người dùng hay chỉ làm một phần. Nguồn của User Guide là sản phẩm đang chạy, artifact AWS của các intent liên quan và Story Brief.
- Quyết định PO đưa ra trong một intent AWS mà chạm tới story chưa bắt đầu thì PO sửa brief của story đó qua change request.

## Hệ quả

- Repo không còn PRD làm nguồn cho Dev; Dev đọc Story Brief. Chỉ mục `intents/INDEX.md` liệt kê story và đường dẫn brief.
- Script bỏ phần đọc PRD, tiêu chí chấp nhận, ba file thiết kế, lượt duyệt Decision Brief và lệnh `migrate`. Truy vết rút còn mục tiêu O → hạng mục In scope S → story ST, cộng kiểm rule mới giữa các brief.
- Intent đang chạy theo luồng PRD không chuyển tự động: làm xong trên bản engine cũ trước khi nhận bản này, hoặc làm lại từ 2.4 theo CHANGELOG bản 3.0.0.
- Rủi ro còn lại: thiết kế dữ liệu có thể lệch giữa các story vì Domain Design chạy riêng trong mỗi intent. Giảm bằng cách cho story dựng khái niệm mới chạy trước và brief của story sau ghi phần đã có.

## Cách đo hiệu quả

- Số câu hỏi gắn vai Product owner mà AWS hỏi lại PO trong mỗi intent: giảm dần khi brief chốt đủ quyết định.
- Tỉ lệ story xong trong một sprint, theo vòng hiệu chỉnh ở mục Chia story.
- Số change request mở lại 2.4 vì story quá lớn.

## Bổ sung ngày 2026-12-02: trạng thái story và vòng hiệu chỉnh cỡ

### Bối cảnh
Rà soát engine 3.0.0 cho thấy hai cơ chế của ADR này không có lệnh nào thực hiện. Một là cách xử lý thay đổi phụ thuộc vào việc story đã mở intent AWS chưa, nhưng không đâu ghi điều này. Hai là vòng hiệu chỉnh cỡ story, cơ chế thay cho bước Tech xác nhận cỡ, cần gate để ghi bài học trong khi sau 2.4 không còn gate nào, và không có dữ liệu về số sprint thực tế.

### Quyết định
- `/po-stories` tạo bảng Story trong `state.md`, mỗi story một dòng, trạng thái `chưa mở`.
- Lệnh `/story-done` đổi tên thành `/story-status`, nhận ba trạng thái: `started` khi phía phát triển mở intent AWS, ghi nhãn intent và ngày bắt đầu; `merged`; `released`. Change request đọc trạng thái này để chọn cách xử lý.
- Khi story merge, lệnh ghi số sprint thực tế và số câu AWS hỏi lại PO vào bảng Story. Story vượt một sprint hoặc xong trong chưa tới nửa sprint thì hỏi PO có ghi lại không; PO đồng ý thì ghi thẳng vào `memory/project.md` dưới heading `## Cỡ story`, coi là lời PO dặn giữ, không chờ gate.

### Hệ quả
- Ba chỉ số ở mục Cách đo hiệu quả có dữ liệu ở bảng Story.
- PO phải báo `started` cho từng story; thiếu bước này thì change request hỏi lại PO trước khi xử lý.
