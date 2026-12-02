# Checklist: 2.4 Story Breakdown

## Chia story
- [ ] **[BLOCK]** Mỗi story là lát cắt dọc nghiệp vụ, nghiệm thu được và phát hành được riêng, theo `engine/standards/story-splitting.md` mục 1
- [ ] **[BLOCK]** Không story nào chia theo màn hình, tầng kỹ thuật, từng business rule, hoặc là việc kỹ thuật thuần, theo mục 8
- [ ] **[BLOCK]** Đã áp tiêu chí trần T1 tới T9 và tiêu chí sàn S1 tới S5; dấu hiệu còn giữ có lý do ở bảng Kiểm cỡ
- [ ] **[BLOCK]** Phụ thuộc một chiều. Story dựng khái niệm, rule, dữ liệu mà story khác dùng đứng trước
- [ ] Số story so với số sprint được cấp: nhiều hơn thì đã có phương án để PO quyết; không tách thêm chỉ để đủ số sprint
- [ ] Mọi vai thuộc danh sách vai của `domain.md` mục 1, hoặc được khai báo là vai mới
- [ ] Từ ba story có sơ đồ phụ thuộc, khớp cột Phụ thuộc
- [ ] Story đổi so với 1.4 có lý do. Mã story không đánh lại
- [ ] Mỗi story ghi việc của người dùng mà nó hoàn thành hay làm một phần

## Story Brief
- [ ] **[BLOCK]** Mỗi brief đủ mười mục, mục không có ghi "không có"; `po-tools.py check` không còn cảnh báo
- [ ] **[BLOCK]** Brief tự đứng được: người chỉ có brief và KB hiểu story phục vụ mục tiêu gì, phần nào do story khác làm, phải đợi story nào
- [ ] **[BLOCK]** Mọi quyết định nghiệp vụ AWS cần để làm story đã chốt; Câu hỏi còn mở chỉ còn câu không chặn
- [ ] **[BLOCK]** Rule mới trích đúng nguyên văn ở mục 3; rule KB trích nguyên văn kèm mã
- [ ] Mục Không được thay đổi khớp Impact Matrix, kể cả tính năng Hidden
- [ ] Điều kiện nghiệm thu là kết quả nghiệp vụ quan sát được
- [ ] Góc trong `domain/corner-checklist.md` chạm tới story đã có trong brief: rule, nhánh, hoặc ngoài phạm vi
- [ ] Không có user story con, tiêu chí Given/When/Then, field, validate, mô tả giao diện, cách làm kỹ thuật
- [ ] Không mã `O<n>`, `S<n>` trong brief; mã khác kèm nội dung; không viết tắt, không thẻ nguồn

## Truy vết
- [ ] **[BLOCK]** `po-tools.py trace` không còn GAP, ORPHAN: mọi mục tiêu và hạng mục In scope có story; mọi story truy về mục tiêu, hạng mục có thật
- [ ] Conflict trong Impact Matrix đều có DEC
- [ ] Reviewer ai-reviewer đã chạy

## Câu hỏi
- [ ] **[BLOCK]** Bảng Độ phủ của questions file có mọi chủ đề trong mục Ask; mỗi dòng có nguồn đã trả lời hoặc câu hỏi
- [ ] **[BLOCK]** Mọi câu đã có câu trả lời; câu trả lời mơ hồ, mâu thuẫn đã được hỏi tiếp
