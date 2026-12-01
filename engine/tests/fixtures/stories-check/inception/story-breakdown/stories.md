---
intent: stories-check
artifact: stories
version: 0.1
status: draft
---
# Danh sách story: Khoá tài khoản

## 1. Danh sách story
| Story | Tên | Vai | Phục vụ | In scope | Ưu tiên | Phụ thuộc | Việc của người dùng |
|---|---|---|---|---|---|---|---|
| ST1 | Khoá tạm và mở khoá tài khoản | Người dùng, quản trị viên | O1 | S1 | | không | Hoàn thành: Đăng nhập an toàn |
| ST2 | Đổi số lần sai cho phép | Quản trị viên | O1 | S2 | Should | ST5 | |
| ST3 | Gửi email khi bị khoá | Người dùng | O1 | S3 | Could | ST1 | Hoàn thành: Biết tài khoản bị khoá |
| ST5 | Xem lịch sử khoá | Quản trị viên | O1 | S2 | Could | ST2 | Một phần: Đăng nhập an toàn, cùng ST1 |

## 2. Kiểm cỡ
| Story | Dấu hiệu trần còn giữ | Dấu hiệu sàn còn giữ |
|---|---|---|
| ST1 | không có | không có |
| ST5 | không có | không có |

## 3. Rule mới
| Rule | Nội dung | Story gốc | Story dùng |
|---|---|---|---|
| BR1 | Tài khoản bị khoá tạm sau 5 lần đăng nhập sai liên tiếp. | ST1 | ST1, ST2 |
| BR2 | Quản trị viên mở khoá được mọi tài khoản. | ST1 | ST1 |

## ST1. Khoá tạm và mở khoá tài khoản

### Bối cảnh
Tài khoản hiện không bị khoá dù nhập sai nhiều lần.

### Vai và mục tiêu
Người dùng được bảo vệ khỏi đoán mật khẩu.

### Vị trí trong yêu cầu
- Yêu cầu: Khoá tài khoản khi đăng nhập sai nhiều lần.

### Trong phạm vi
- Khoá tạm sau nhiều lần sai.

### Ngoài phạm vi
- Gửi email.

### Luồng nghiệp vụ
1. Người dùng đăng nhập sai.
2. Hệ thống đếm số lần sai.
3. Đủ số lần thì hệ thống khoá tạm.

### Business rule
- BR1: Tài khoản bị khoá tạm sau 5 lần đăng nhập sai liên tiếp.

### Điều kiện nghiệm thu
- Sai 5 lần liên tiếp thì không đăng nhập được trong 30 phút.

### Câu hỏi còn mở

## ST2. Đổi số lần sai cho phép

### Bối cảnh
Mỗi tổ chức có chính sách khác nhau.

### Vai và mục tiêu
Quản trị viên đổi số lần sai cho phép.

### Vị trí trong yêu cầu
- Mục tiêu story phục vụ: O1.

### Trong phạm vi
- Đổi số lần sai.

### Ngoài phạm vi
- không có

### Luồng nghiệp vụ
1. Quản trị viên mở cài đặt.
2. Quản trị viên chọn mục bảo mật.
3. Quản trị viên chọn mục đăng nhập.
4. Quản trị viên nhập số lần sai.
5. Hệ thống kiểm giá trị.
6. Quản trị viên lưu.
7. Hệ thống ghi nhật ký.
8. Hệ thống báo đã lưu.

### Business rule
- BR1 (từ ST1): Tài khoản bị khoá sau 5 lần sai.

### Không được thay đổi
- không có

### Điều kiện nghiệm thu
- Số mới áp từ lần đăng nhập kế tiếp.

### Câu hỏi còn mở
- không có

## ST4. Mở khoá qua email

### Bối cảnh
không có

## ST5. Xem lịch sử khoá

### Bối cảnh
Quản trị viên cần biết tài khoản nào bị khoá.

### Vai và mục tiêu
Quản trị viên xem lịch sử khoá.

### Vị trí trong yêu cầu
- Phần do story khác làm: ST1 khoá tài khoản.

### Trong phạm vi
- Xem danh sách lần khoá.

### Ngoài phạm vi
- không có

### Luồng nghiệp vụ
1. Quản trị viên mở lịch sử.

### Business rule
- không có

### Không được thay đổi
- không có

### Điều kiện nghiệm thu
- Thấy lần khoá gần nhất.

### Câu hỏi còn mở
- không có

## Lịch sử phiên bản
| Phiên bản | Ngày | Thay đổi | Người duyệt |
|---|---|---|---|
