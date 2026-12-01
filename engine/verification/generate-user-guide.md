# Checklist: Generate User Guide

## Tiền điều kiện
- [ ] **[BLOCK]** `stories.md` của intent đã duyệt; việc của người dùng có trong cột Việc của người dùng
- [ ] **[BLOCK]** Mọi story của việc đó đã phát hành theo bảng Story trong `state.md`; User Guide mô tả cái đang chạy

## Phân bài
- [ ] Mỗi đối tượng người dùng một bài riêng, hậu tố theo đối tượng, không gộp
- [ ] Đối tượng khớp `domain.md` mục 4 phần User Guide

## Cấu trúc
- [ ] Đủ bốn mục theo `engine/templates/user-guide.md`: Thông tin chung · Các bước thực hiện · Lưu ý và quy tắc nghiệp vụ · Lỗi thường gặp
- [ ] **[BLOCK]** Có Module chính và Module liên quan
- [ ] Có điều kiện trước khi bắt đầu: quyền, dữ liệu cần có trước
- [ ] Mỗi bước một hành động; mỗi thao tác có dòng kết quả

## Giọng văn và nội dung
- [ ] **[BLOCK]** Không còn tên bảng, field kỹ thuật, endpoint, mã rule, mã story
- [ ] Business rule khớp brief và sản phẩm thật, đã dịch sang ngôn ngữ người dùng cuối; chỗ lệch đã báo PO
- [ ] Ngoài phạm vi của brief không đưa vào
- [ ] Mục 4 có lỗi thật, lấy từ sản phẩm đang chạy hoặc tiêu chí chấp nhận của AWS

## Ảnh
- [ ] Viewport 1920×1080, headless; tên file `NN-<role>-<mô-tả>.png`
- [ ] Ảnh đã copy về `user-guide/screenshots/` trong intent, không để trong thư mục tạm
- [ ] Không chụp được thì có `<!-- ẢNH: … -->` và `pending-screenshots.md`

## Sau khi viết
- [ ] Đã trình PO review
- [ ] Việc đã có bài thì bài cũ được cập nhật, không có hai bài cho một việc
- [ ] `state.md` có dòng Log
