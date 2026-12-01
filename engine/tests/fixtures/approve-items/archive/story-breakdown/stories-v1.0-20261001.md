---
intent: approve-items
feature: LMS-F913
artifact: stories
version: 1.0
status: approved
---
# Danh sách story: Báo cáo doanh thu

## 1. Danh sách story
| Story | Tên | Vai | Phục vụ | In scope | Ưu tiên | Phụ thuộc | Việc của người dùng |
|---|---|---|---|---|---|---|---|
| ST1 | Đổi mật khẩu khi đã đăng nhập | Kế toán | O1 | S1 | Must | không | Hoàn thành: Xem doanh thu |
| ST2 | Xuất báo cáo theo quý | Kế toán | O1 | S2 | Should | ST1 | Hoàn thành: Xuất báo cáo |
| ST3 | Gửi báo cáo qua email | Kế toán | O1 | S3 | Could | ST2 | Hoàn thành: Nhận báo cáo |

## 3. Rule mới
| Rule | Nội dung | Story gốc | Story dùng |
|---|---|---|---|
| BR1 | Doanh thu tính theo ngày ghi nhận hoá đơn. | ST1 | ST1, ST2 |
| BR2 | Báo cáo gửi email lúc 8 giờ sáng ngày đầu tháng. | ST3 | ST3 |

## ST1. Đổi mật khẩu khi đã đăng nhập

## ST2. Xuất báo cáo theo quý

## ST3. Gửi báo cáo qua email
