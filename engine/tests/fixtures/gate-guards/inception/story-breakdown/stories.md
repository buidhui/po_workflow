---
intent: gate-guards
feature: LMS-F905
artifact: stories
version: 0.3
status: draft
---
# Danh sách story: Chặn duyệt và hook

## 1. Danh sách story
| Story | Tên | Vai | Phục vụ | In scope | Ưu tiên | Phụ thuộc | Việc của người dùng |
|---|---|---|---|---|---|---|---|
| ST1 | Xem lịch học trong tuần | Học viên | O1 | S1 | Must | không | Hoàn thành: Xem lịch học |

## 2. Kiểm cỡ
| Story | Dấu hiệu trần còn giữ | Dấu hiệu sàn còn giữ |
|---|---|---|

## 3. Rule mới
không có

## ST1. Xem lịch học trong tuần

### Bối cảnh
Học viên chỉ xem được lịch học trên máy tính.

### Vai và mục tiêu
Học viên xem lịch học trên điện thoại, để biết buổi học sắp tới.

### Vị trí trong yêu cầu
- Yêu cầu: Lịch học trên điện thoại.
- Phần do story khác làm: không có.

### Trong phạm vi
- Xem các buổi học của tuần này.

### Ngoài phạm vi
- Đặt lịch học.

### Luồng nghiệp vụ
1. Học viên mở lịch học.
2. Hệ thống hiện các buổi của tuần này.

### Business rule
- không có

### Không được thay đổi
- Lịch học trên máy tính.

### Điều kiện nghiệm thu
- Học viên thấy đủ các buổi học của tuần này trên điện thoại.

## Lịch sử phiên bản
| Phiên bản | Ngày | Thay đổi | Người duyệt |
|---|---|---|---|
