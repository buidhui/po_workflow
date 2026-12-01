---
intent: approve-items
feature: LMS-F913
artifact: stories
version: 1.1
status: draft
---
# Danh sách story: Báo cáo doanh thu

## 1. Danh sách story
| Story | Tên | Vai | Phục vụ | In scope | Ưu tiên | Phụ thuộc | Việc của người dùng |
|---|---|---|---|---|---|---|---|
| ST1 | Xuất báo cáo doanh thu theo tháng | Kế toán | O1 | S1 | Must | không | Hoàn thành: Xem doanh thu |
| ST2 | Xuất báo cáo theo quý | Kế toán | O1 | S2 | Should | ST1 | Hoàn thành: Xuất báo cáo |

## 2. Kiểm cỡ
| Story | Dấu hiệu trần còn giữ | Dấu hiệu sàn còn giữ |
|---|---|---|
| ST1 | không có | không có |
| ST2 | không có | không có |

## 3. Rule mới
| Rule | Nội dung | Story gốc | Story dùng |
|---|---|---|---|
| BR1 | Doanh thu tính theo ngày ghi nhận hoá đơn. | ST1 | ST1, ST2 |

## ST1. Xuất báo cáo doanh thu theo tháng

### Bối cảnh
Kế toán tự cộng doanh thu bằng bảng tính.

### Vai và mục tiêu
Kế toán xuất báo cáo doanh thu theo tháng, để không phải cộng tay.

### Vị trí trong yêu cầu
- Yêu cầu: Báo cáo doanh thu.

### Trong phạm vi
- Báo cáo theo tháng.

### Ngoài phạm vi
- Báo cáo theo quý, thuộc ST2.

### Luồng nghiệp vụ
1. Kế toán chọn tháng.
2. Hệ thống xuất báo cáo.

### Business rule
- BR1: Doanh thu tính theo ngày ghi nhận hoá đơn.

### Không được thay đổi
- Sổ hoá đơn hiện có.

### Điều kiện nghiệm thu
- Tổng doanh thu của tháng khớp sổ hoá đơn.

### Câu hỏi còn mở
- không có

## ST2. Xuất báo cáo theo quý

### Bối cảnh
Ban giám đốc cần số liệu theo quý.

### Vai và mục tiêu
Kế toán xuất báo cáo theo quý, để gửi ban giám đốc.

### Vị trí trong yêu cầu
- Yêu cầu: Báo cáo doanh thu.
- Bắt đầu sau: ST1 đã merge.

### Trong phạm vi
- Báo cáo theo quý.

### Ngoài phạm vi
- không có

### Luồng nghiệp vụ
1. Kế toán chọn quý.
2. Hệ thống xuất báo cáo.

### Business rule
- BR1 (từ ST1): Doanh thu tính theo ngày ghi nhận hoá đơn.

### Không được thay đổi
- không có

### Điều kiện nghiệm thu
- Tổng của quý bằng tổng ba tháng.

### Câu hỏi còn mở
- không có

## Lịch sử phiên bản
| Phiên bản | Ngày | Thay đổi | Người duyệt |
|---|---|---|---|
| 1.1 | 2026-10-05 | CR1 | chưa duyệt |
