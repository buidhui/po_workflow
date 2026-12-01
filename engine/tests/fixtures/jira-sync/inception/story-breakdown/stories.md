---
intent: jira-sync
feature: LMS-F903
artifact: stories
version: 1.0
status: approved
approved_at: 2026-10-12T10:00
inputs: scope-document@1.0
---
# Danh sách story: Chứng chỉ PDF

## 1. Danh sách story
| Story | Tên | Vai | Phục vụ | In scope | Ưu tiên | Phụ thuộc | Việc của người dùng |
|---|---|---|---|---|---|---|---|
| ST1 | Tải chứng chỉ PDF | Học viên | O1 | S1 | Must | không | Hoàn thành: Lấy chứng chỉ |
| ST2 | Chia sẻ đường dẫn chứng chỉ | Học viên | O2 | S2 | Should | ST1 | Hoàn thành: Chia sẻ chứng chỉ |

## 2. Kiểm cỡ
| Story | Dấu hiệu trần còn giữ | Dấu hiệu sàn còn giữ |
|---|---|---|
| ST1 | không có | không có |
| ST2 | không có | không có |

## 3. Rule mới
| Rule | Nội dung | Story gốc | Story dùng |
|---|---|---|---|
| BR1 | Chứng chỉ chỉ cấp khi học viên hoàn thành mọi bài bắt buộc. | ST1 | ST1, ST2 |

## ST1. Tải chứng chỉ PDF

### Bối cảnh
Học viên hiện phải nhờ hỗ trợ để lấy chứng chỉ.

### Vai và mục tiêu
Học viên tự tải chứng chỉ dạng PDF, để không phải chờ hỗ trợ.

### Vị trí trong yêu cầu
- Yêu cầu: Chứng chỉ PDF.
- Phần do story khác làm: ST2 chia sẻ đường dẫn.

### Trong phạm vi
- Tải chứng chỉ dạng PDF.

### Ngoài phạm vi
- Chia sẻ đường dẫn, thuộc ST2.

### Luồng nghiệp vụ
1. Học viên mở khoá học đã hoàn thành.
2. Học viên tải chứng chỉ.

### Business rule
- BR1: Chứng chỉ chỉ cấp khi học viên hoàn thành mọi bài bắt buộc.

### Không được thay đổi
- Cách tính hoàn thành khoá học hiện có.

### Điều kiện nghiệm thu
- Học viên hoàn thành khoá học tải được một tệp PDF có tên mình.

### Câu hỏi còn mở
- không có

## ST2. Chia sẻ đường dẫn chứng chỉ

### Bối cảnh
Nhà tuyển dụng cần kiểm tra chứng chỉ của học viên.

### Vai và mục tiêu
Học viên chia sẻ đường dẫn chứng chỉ, để nhà tuyển dụng tự kiểm tra.

### Vị trí trong yêu cầu
- Yêu cầu: Chứng chỉ PDF.
- Bắt đầu sau: ST1 đã merge.

### Trong phạm vi
- Tạo đường dẫn công khai tới chứng chỉ.

### Ngoài phạm vi
- Thu hồi đường dẫn.

### Luồng nghiệp vụ
1. Học viên mở chứng chỉ.
2. Học viên lấy đường dẫn chia sẻ.

### Business rule
- BR1 (từ ST1): Chứng chỉ chỉ cấp khi học viên hoàn thành mọi bài bắt buộc.

### Không được thay đổi
- không có

### Điều kiện nghiệm thu
- Người không đăng nhập mở đường dẫn thấy chứng chỉ.

### Câu hỏi còn mở
- Đường dẫn có hết hạn không ❓PO

## Lịch sử phiên bản
| Phiên bản | Ngày | Thay đổi | Người duyệt |
|---|---|---|---|
| 1.0 | 2026-10-12 | Bản duyệt đầu | Người thử |
