# /story-done

Ghi nhận một story đã merge hoặc đã phát hành tới người dùng: cập nhật KB theo story đó, ghi trạng thái story, và xét việc nào của người dùng đã phát hành trọn vẹn để viết User Guide. Theo ADR 0005: KB cập nhật theo từng story khi story merge; User Guide viết theo việc của người dùng khi việc đó phát hành.

## Đầu vào
Tham số lệnh: intent, mã story, và trạng thái `merged` hoặc `released`, ví dụ `/story-done 261201-khoa-tai-khoan ST1 merged`. Thiếu thì hỏi. PO là người báo; AI không tự suy trạng thái từ Jira hay repo code.

## Đọc
- Brief của story: mục `## ST<n>` trong `inception/story-breakdown/stories.md` bản đã duyệt, và bảng Danh sách story.
- Artifact AWS của intent tương ứng ở repo code, khi đường dẫn được ghi trong `domain.md` mục 2 như một nguồn sống: requirements, user story, tiêu chí chấp nhận. Không đọc thư mục ngoài repo khác với nguồn đã ghi.
- KB của các module mà brief chạm tới.

## Merged
1. Cập nhật KB theo `engine/standards/domain-kb.md` mục 5 bước 2: phần story thay đổi vào file module và các file chung; rule mới `BR<n>` của story nhận mã `BR-<MODULE>-NN`, ghi nguồn là mã story đầy đủ và bản danh sách story. Story làm khác brief, theo artifact AWS hoặc theo PO: ghi theo cái đã làm, nói PO một dòng.
2. Tính năng chưa hiện cho người dùng: trạng thái Hidden.
3. Story sau đang chờ story này merge: nói PO một dòng là story đó bắt đầu được.

## Released
1. Đổi trạng thái phần của story trong KB từ Hidden sang Active. Chưa chạy bước Merged thì làm bước đó trước.
2. Xét cột Việc của người dùng trong bảng Danh sách story: việc nào có mọi story Hoàn thành hoặc Một phần đều đã phát hành thì đề xuất PO chạy `/generate-user-guide` cho việc đó.

## Ghi chép
- Bảng Story trong `state.md`: trạng thái `merged` hoặc `released`, ngày, mã issue Jira nếu có.
- Dòng Log trong `state.md`.
- Story xong khác thời gian dự kiến, như vượt sprint hoặc xong quá sớm: hỏi PO một câu có ghi lại không, theo `engine/standards/story-splitting.md` mục 9 phần hiệu chỉnh cỡ. Ghi qua vòng học, không sửa tay `memory/project.md` giữa chừng.

## Không làm
Không sửa `stories.md` hay file brief. Quyết định PO đưa ra trong intent AWS mà chạm tới story chưa bắt đầu thì đi qua `/change-request`.
