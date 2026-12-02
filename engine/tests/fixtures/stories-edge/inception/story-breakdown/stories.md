---
intent: stories-edge
feature: LMS-F930
artifact: stories
version: 1.0
status: approved
---
# Danh sách story: Theo dõi khoá học

## 1. Danh sách story
| Story | Tên | Vai | Phục vụ | In scope | Ưu tiên | Phụ thuộc | Việc của người dùng |
|---|---|---|---|---|---|---|---|
| ST1 | Bỏ theo dõi khoá học | Học viên | O1 | S1 | Must | không | Hoàn thành: Bỏ theo dõi khoá học |
| ST2 | Nhận và xem nhắc khoá học | Học viên, giảng viên | O1 | S2 | Should | ST4 | Hoàn thành: Nhận nhắc |
| ST3 | bỏ, gộp vào ST2 | Học viên | O1 | S2 | Should | | |
| ST4 | Đặt giờ nhắc | Học viên | O1 | S2 | Should | ST5 | Hoàn thành: Đặt giờ nhắc |
| ST5 | Xem lịch sử nhắc | Học viên | O1 | S2 | Could | ST2, ST3 | Hoàn thành: Xem lịch sử |

## 2. Kiểm cỡ
| Story | Dấu hiệu trần còn giữ | Dấu hiệu sàn còn giữ |
|---|---|---|
| ST1 | không có | không có |
| ST2 | S2 không giữ vì ST2 và ST3 khác vai | không có |
| ST4 | không có | không có |
| ST5 | không có | không có |
| ST9 | không có | không có |

## 3. Rule mới
| Rule | Nội dung | Story gốc | Story dùng |
|---|---|---|---|
| BR1 | Bỏ qua buổi học đã huỷ khi gửi nhắc. | ST1 | ST1 |

## ST1. Bỏ theo dõi khoá học

### Bối cảnh
Học viên không tắt được thông báo của khoá học đã học xong. Giữ nguyên quy tắc ở BR1. Xem thêm ST1-ST2.

### Vai và mục tiêu
Học viên bỏ theo dõi khoá học, để không nhận thông báo không cần.

### Vị trí trong yêu cầu
- Yêu cầu: Theo dõi khoá học.

### Trong phạm vi
- Bỏ theo dõi một khoá học.

### Ngoài phạm vi
- không có

### Luồng nghiệp vụ
1. Học viên mở khoá học.
2. Học viên bỏ theo dõi.

```mermaid
flowchart LR
    S1["Mở khoá học"] --> S2["Bỏ theo dõi"]
```

### Business rule
- BR1: Bỏ qua buổi học đã huỷ khi gửi nhắc.

### Không được thay đổi
- không có

### Điều kiện nghiệm thu
- Học viên đã bỏ theo dõi không nhận thông báo của khoá học đó.

### Câu hỏi còn mở
- Học viên bị chặn tài khoản có nhận thông báo không

## ST2. Nhận và xem nhắc khoá học

### Bối cảnh
Học viên hay quên buổi học.

### Vai và mục tiêu
Học viên nhận nhắc khoá học.

### Vị trí trong yêu cầu
- Yêu cầu: Theo dõi khoá học.

### Trong phạm vi
- Nhận nhắc.

### Ngoài phạm vi
- không có

### Luồng nghiệp vụ
1. Hệ thống gửi nhắc.

### Business rule
- không có

### Không được thay đổi
- không có

### Điều kiện nghiệm thu
- Học viên nhận nhắc.

### Câu hỏi còn mở
- không có

## ST4. Đặt giờ nhắc

### Bối cảnh
Học viên muốn chọn giờ nhắc.

### Vai và mục tiêu
Học viên đặt giờ nhắc.

### Vị trí trong yêu cầu
- Yêu cầu: Theo dõi khoá học.

### Trong phạm vi
- Đặt giờ nhắc.

### Ngoài phạm vi
- không có

### Luồng nghiệp vụ
1. Học viên chọn giờ.

### Business rule
- không có

### Không được thay đổi
- không có

### Điều kiện nghiệm thu
- Nhắc gửi đúng giờ đã chọn.

### Câu hỏi còn mở
- Có nhắc qua tin nhắn điện thoại không (chặn)

## ST5. Xem lịch sử nhắc

### Bối cảnh
Học viên muốn xem lại nhắc đã nhận.

### Vai và mục tiêu
Học viên xem lịch sử nhắc.

### Vị trí trong yêu cầu
- Yêu cầu: Theo dõi khoá học.

### Trong phạm vi
- Xem lịch sử.

### Ngoài phạm vi
- không có

### Luồng nghiệp vụ
1. Học viên mở lịch sử.

### Business rule
- không có

### Không được thay đổi
- không có

### Điều kiện nghiệm thu
- Thấy nhắc gần nhất.

### Câu hỏi còn mở
- không có

## Lịch sử phiên bản
| Phiên bản | Ngày | Thay đổi | Người duyệt |
|---|---|---|---|
| 1.0 | 2026-10-12 | Bản duyệt đầu | Người thử |
