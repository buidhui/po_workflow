---
intent: good
feature: LMS-F901
artifact: stories
version: 0.2
status: draft
inputs: scope-document@1.0
---
# Danh sách story: Nhắc lịch học

## 1. Danh sách story
| Story | Tên | Vai | Phục vụ | In scope | Ưu tiên | Phụ thuộc | Việc của người dùng |
|---|---|---|---|---|---|---|---|
| ST1 | Nhận nhắc trước buổi học | Học viên | O1 | S1 | Must | không | Hoàn thành: Nhận nhắc lịch học |
| ST2 | Tắt nhắc lịch học | Học viên | O1 | S2 | Should | ST1 | Hoàn thành: Tắt nhắc lịch học |

Thứ tự: ST1 trước, vì ST2 tắt chính loại nhắc mà ST1 tạo ra.
Thay đổi so với 1.4: không có.

## 2. Kiểm cỡ
Thời gian kế hoạch: 1 tháng · Độ dài sprint: 2 tuần · Số sprint được cấp: 2 · Số story: 2

| Story | Dấu hiệu trần còn giữ | Dấu hiệu sàn còn giữ |
|---|---|---|
| ST1 | không có | không có |
| ST2 | không có | không có |

## 3. Rule mới
| Rule | Nội dung | Story gốc | Story dùng |
|---|---|---|---|
| BR1 | Nhắc lịch học gửi 24 giờ trước giờ bắt đầu buổi học. | ST1 | ST1, ST2 |

## ST1. Nhận nhắc trước buổi học

### Bối cảnh
Học viên hiện chỉ thấy lịch học khi mở ứng dụng, nên hay quên buổi học.

### Vai và mục tiêu
Học viên nhận nhắc trước mỗi buổi học, để không bỏ lỡ buổi học.

### Vị trí trong yêu cầu
- Yêu cầu: Nhắc lịch học, giảm số buổi học viên vắng mặt vì quên lịch.
- Mục tiêu story phục vụ: giảm số buổi vắng mặt vì quên lịch.
- Phần do story khác làm: ST2 cho học viên tắt nhắc.
- Bắt đầu sau: không có.
- Đã có từ story trước: không có.

### Trong phạm vi
- Học viên nhận thông báo nhắc trước mỗi buổi học có trong lịch của mình.

### Ngoài phạm vi
- Tắt nhắc, thuộc ST2.
- Nhắc qua tin nhắn điện thoại.

### Luồng nghiệp vụ
1. Hệ thống xác định các buổi học sắp diễn ra của học viên.
2. Đến thời điểm nhắc, hệ thống gửi thông báo nhắc cho học viên.
3. Học viên mở thông báo và thấy thông tin buổi học.
- Nhánh: buổi học bị huỷ thì không gửi nhắc.

### Business rule
- BR1: Nhắc lịch học gửi 24 giờ trước giờ bắt đầu buổi học.

### Không được thay đổi
- Cách hiển thị lịch học hiện có.

### Điều kiện nghiệm thu
- Học viên có buổi học ngày mai nhận được một thông báo nhắc trước buổi học 24 giờ.

### Câu hỏi còn mở
- không có

## ST2. Tắt nhắc lịch học

### Bối cảnh
Sau khi có nhắc lịch học, một số học viên không muốn nhận nhắc.

### Vai và mục tiêu
Học viên tắt nhắc lịch học, để không nhận thông báo mình không cần.

### Vị trí trong yêu cầu
- Yêu cầu: Nhắc lịch học, giảm số buổi học viên vắng mặt vì quên lịch.
- Mục tiêu story phục vụ: giảm số buổi vắng mặt mà không làm phiền học viên không cần nhắc.
- Phần do story khác làm: ST1 gửi nhắc.
- Bắt đầu sau: ST1 đã merge.
- Đã có từ story trước: nhắc lịch học theo ST1.

### Trong phạm vi
- Học viên tắt nhắc lịch học của mình, bật lại khi cần.

### Ngoài phạm vi
- Tắt nhắc theo từng khoá học.

### Luồng nghiệp vụ
1. Học viên mở phần cài đặt thông báo.
2. Học viên tắt nhắc lịch học.
3. Hệ thống ngừng gửi nhắc cho học viên đó.
- Nhánh: học viên bật lại thì nhắc gửi từ buổi học kế tiếp.

### Business rule
- BR1 (từ ST1): Nhắc lịch học gửi 24 giờ trước giờ bắt đầu buổi học.

### Không được thay đổi
- Thông báo khác của hệ thống vẫn gửi khi học viên tắt nhắc lịch học.

### Điều kiện nghiệm thu
- Học viên đã tắt nhắc không nhận thông báo nhắc cho buổi học ngày mai.

### Câu hỏi còn mở
- không có

## Lịch sử phiên bản
| Phiên bản | Ngày | Thay đổi | Người duyệt |
|---|---|---|---|
| 0.2 | 2026-10-02 | Bản nháp sau câu hỏi | chưa duyệt |
