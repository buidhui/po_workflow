# Checklist: 2.31 Impact Analysis

## Related Features Map
- [ ] **[BLOCK]** PO đã xác nhận bản đồ: đủ, sót, không liên quan. `❓PO` đã xử lý, không trôi vào matrix
- [ ] Field, màn Existing được nhận diện ở stage này, không bị coi là mới ở stage sau

## Nguồn
- [ ] KB theo bản đồ trong `domain.md` đã tra: module bị chạm, dữ liệu nghiệp vụ, sự kiện, định hướng
- [ ] **[BLOCK]** Chạm dữ liệu nghiệp vụ: nguồn sống theo `domain.md` mục 2 đã đọc lại khi quá 30 ngày, không dựa bản chép
- [ ] Không có phân tích kỹ thuật: API, bảng, cách làm

## Framework
- [ ] **[BLOCK]** Đủ 5 bước đúng thứ tự
- [ ] **[BLOCK]** Đủ 10 vùng. Vùng không ảnh hưởng có lý do
- [ ] Hidden được xét
- [ ] Từ ba vùng bị ảnh hưởng có sơ đồ phụ thuộc vẽ từ bảng Current Situation, vùng High được đánh dấu
- [ ] Conflict 4 chiều, **[BLOCK]** được escalate, không tự resolve
- [ ] Bidirectional có cả chiều Old sang New
- [ ] Coverage đủ boundary, exception, shared entity, side effect. Shared entity dễ vỡ trong `domain.md` mục 4 phần 2.31 đã kiểm; `domain/corner-checklist.md` đã quét
- [ ] Chuyển đổi đủ dữ liệu cũ, chạy song song, thứ tự bật, tổ chức và vận hành
- [ ] Chiều khách hàng đủ các câu ở `domain.md` mục 4 phần 2.31

## Giao
- [ ] Mỗi dòng matrix có severity và nguồn
- [ ] Rule, nhánh, case phát sinh có hướng xử lý ở 2.4; hạng mục làm đổi phạm vi đã trình PO
- [ ] **[BLOCK]** Phụ lục nguồn đã đọc, kể cả chưa tra được
