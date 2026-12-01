---
intent: trace-chain
feature: LMS-F903
artifact: stories
version: 0.1
status: draft
---
# Danh sách story: Chứng chỉ PDF

## 1. Danh sách story
| Story | Tên | Vai | Phục vụ | In scope | Ưu tiên | Phụ thuộc | Việc của người dùng |
|---|---|---|---|---|---|---|---|
| ST1 | Tải chứng chỉ PDF | Học viên | O1 | S1 | Must | không | Hoàn thành: Lấy chứng chỉ |
| ST2 | Xem lại chứng chỉ đã cấp | Học viên | O1, O2 | S2 | Should | ST1 | Hoàn thành: Xem chứng chỉ |
| ST3 | gộp vào ST2 | Học viên | O1 | S2 | Should | | |
| ST4 | Đối soát chứng chỉ | Quản trị viên | O9 | S9 | Could | | Hoàn thành: Đối soát |
| ST5 | Gửi chứng chỉ qua email | Học viên | | | Could | ST8 | Hoàn thành: Nhận chứng chỉ qua email |

## 3. Rule mới
| Rule | Nội dung | Story gốc | Story dùng |
|---|---|---|---|
| BR1 | Chứng chỉ chỉ cấp khi học viên hoàn thành mọi bài bắt buộc. | ST1 | ST1, ST2 |
| BR2 | Đường dẫn chứng chỉ hết hạn sau 30 ngày. | ST2 | ST4 |
| BR3 | Chứng chỉ ghi họ tên theo hồ sơ học viên. | | ST1 |
| BR4 | bỏ | ST1 | |
