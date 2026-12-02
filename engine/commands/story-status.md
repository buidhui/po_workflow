# /story-status

Ghi trạng thái một story sau gate 2.4: đã mở intent AWS, đã merge, hoặc đã phát hành tới người dùng. Theo ADR 0005: trạng thái này quyết định cách xử lý khi yêu cầu đổi; KB cập nhật theo từng story khi story merge; cỡ story được hiệu chỉnh bằng số sprint thực tế; User Guide viết theo việc của người dùng khi việc đó phát hành.

## Đầu vào
Tham số lệnh: intent, mã story, và trạng thái `started`, `merged` hoặc `released`, ví dụ `/story-status 261201-khoa-tai-khoan ST1 started`. Thiếu thì hỏi. PO là người báo, theo tin của phía phát triển; AI không tự suy trạng thái từ Jira hay repo code.

## Đọc
- Bảng Story trong `state.md`, do `/po-stories` tạo sau gate 2.4.
- Brief của story: mục `## ST<n>` trong `inception/story-breakdown/stories.md` bản đã duyệt, và bảng Danh sách story.
- `sprint_weeks` ở frontmatter `domain.md`.
- Khi `merged`, `released`: artifact AWS của intent tương ứng ở repo code, khi đường dẫn được ghi trong `domain.md` mục 2 như một nguồn sống: requirements, user story, tiêu chí chấp nhận. Không đọc thư mục ngoài repo khác với nguồn đã ghi. KB của các module mà brief chạm tới.

## Started
1. Kiểm story đạt điều kiện sẵn sàng bằng `po-tools.py dor intents/<intent> --story ST<n>`, và story ở cột Phụ thuộc đã `merged`. Chưa đạt thì nói PO lý do; PO vẫn muốn ghi thì ghi kèm lý do vào cột Ghi chú.
2. Hỏi nhãn intent AWS nếu PO chưa nói, theo `engine/standards/naming-conventions.md` mục 6.
3. Ghi bảng Story: trạng thái `started`, nhãn intent AWS, ngày bắt đầu.

Từ lúc này, thay đổi chạm story đi theo hàng "đang chạy" của `engine/commands/change-request.md`: PO trả lời trong intent AWS, không sửa brief trừ khi tách story.

## Merged
1. Cập nhật KB theo `engine/standards/domain-kb.md` mục 5 bước 2: phần story thay đổi vào file module và các file chung; rule mới `BR<n>` của story nhận thêm mã `BR-<MODULE>-NN`, dòng rule ghi kèm mã đầy đủ `BR-<tính năng>-<n>`, nguồn là mã story đầy đủ và bản danh sách story. Story làm khác brief, theo artifact AWS hoặc theo PO: ghi theo cái đã làm, nói PO một dòng.
2. Tính năng chưa hiện cho người dùng: trạng thái Hidden.
3. Ghi bảng Story: trạng thái `merged`, ngày merge, số sprint thực tế, số câu AWS hỏi lại PO trong intent.
   - Số sprint thực tế bằng số ngày từ ngày bắt đầu tới ngày merge, chia cho 7 nhân `sprint_weeks`, làm tròn lên. Chưa có ngày bắt đầu thì hỏi PO.
   - Số câu AWS hỏi lại PO: hỏi PO, hoặc đếm câu gắn vai Product owner trong questions file của intent AWS khi đọc được. Không biết thì ghi "không rõ".
4. Hiệu chỉnh cỡ, theo `engine/standards/story-splitting.md` mục 9: số sprint thực tế lớn hơn 1, hoặc story xong trong chưa tới nửa sprint, thì hỏi PO một câu bằng hộp chọn: "ST<n> <tên> dùng <k> sprint. Ghi lại để chia story lần sau?" với hai lựa chọn Ghi lại, Không ghi. Câu hỏi nêu đặc điểm nghiệp vụ của story: số vai, số rule mới, số module, số bước và nhánh của luồng. PO chọn Ghi lại thì ghi một dòng vào `memory/project.md` dưới heading `## Cỡ story`, dạng `- <đặc điểm> thì <vượt sprint | xong sớm>: <mã story đầy đủ>, <k> sprint (learned YYYY-MM-DD · <intent> · <tên PO>)`. Đây là lời PO dặn giữ cho lần sau, theo `engine/protocol/gate-protocol.md` mục Câu hỏi bài học, nên không chờ gate. Không ghi gì khi PO chưa trả lời.
5. Story sau đang chờ story này merge: nói PO một dòng là story đó bắt đầu được.
6. Nhắc PO đồng bộ phần KB vừa đổi sang knowledge của space AWS ở repo code, theo `engine/standards/handoff-rules.md` mục Mở intent AWS, để intent của story sau đọc đúng hệ thống hiện tại.

## Released
1. Đổi trạng thái phần của story trong KB từ Hidden sang Active, nhắc PO đồng bộ sang space AWS. Chưa chạy bước Merged thì làm bước đó trước.
2. Ghi bảng Story: trạng thái `released`, ngày phát hành.
3. Xét cột Việc của người dùng trong bảng Danh sách story: việc nào có mọi story Hoàn thành hoặc Một phần đều đã `released` thì đề xuất PO chạy `/generate-user-guide` cho việc đó.
4. Mọi story của intent đã `released`: đề xuất PO đóng intent, đổi `status` ở frontmatter `state.md` thành `Done`.

## Ghi chép
- Dòng Log trong `state.md` cho mỗi lần đổi trạng thái.

## Không làm
Không sửa `stories.md` hay file brief. Quyết định PO đưa ra trong intent AWS mà chạm tới story chưa bắt đầu thì đi qua `/change-request`.
