---
intent: <slug>
feature: <SP-FNNN>
artifact: stories
version: 0.1
status: draft
inputs: <artifact đầu vào@version, ví dụ scope-document@1.0, impact-matrix@1.0>
---
# Danh sách story: <Tên tính năng>

<Tài liệu bàn giao: không thẻ nguồn, không viết tắt, mã nào cũng kèm nội dung. Mỗi mục `## ST<n>` là Story Brief của một story, được `po-tools.py stories --write` tách thành file riêng làm đầu vào cho một intent AWS AI-DLC. Brief phải tự đứng được: người đọc chỉ có brief và knowledge base của sản phẩm. Theo `engine/standards/story-splitting.md` và ADR 0005.>

## 1. Danh sách story
| Story | Tên | Vai | Phục vụ | In scope | Ưu tiên | Phụ thuộc | Việc của người dùng |
|---|---|---|---|---|---|---|---|
| ST1 | <tên theo hành vi người dùng> | <vai> | O1 | S1, S2 | Must | không | Hoàn thành: <tên việc> |
| ST2 | | | O1 | S3 | Should | ST1 | Một phần: <tên việc>, cùng ST3 |

Thứ tự: <ST1, ST2 theo phụ thuộc, giá trị, ưu tiên, kèm lý do>
<Story bỏ hoặc gộp giữ dòng, ô Tên ghi "bỏ" hoặc "gộp vào ST<n>", có thể kèm lý do sau dấu phẩy; không giữ mục ## của story đó. Từ ba story: sơ đồ phụ thuộc, `flowchart LR`, mũi tên từ story phải có trước tới story phụ thuộc, theo `engine/standards/diagrams.md` mục 4.>
Thay đổi so với 1.4: <tách, gộp, thêm, vì sao; hoặc "không có">

## 2. Kiểm cỡ
Thời gian kế hoạch: <ví dụ 1 tháng, hoặc "không có"> · Độ dài sprint: <theo domain.md> · Số sprint được cấp: <n> · Số story: <m>
<Số story nhiều hơn số sprint được cấp: nêu phương án cho PO quyết. Story chạy song song: ghi giả định.>

| Story | Dấu hiệu trần còn giữ | Dấu hiệu sàn còn giữ |
|---|---|---|
| ST1 | <mã T kèm lý do giữ, hoặc "không có"> | <mã S kèm lý do giữ, hoặc "không có"> |

## 3. Rule mới
| Rule | Nội dung | Story gốc | Story dùng |
|---|---|---|---|
| BR1 | <một câu khẳng định về nghiệp vụ> | ST1 | ST1, ST2 |
<Rule mới của yêu cầu này, chưa có trong KB. Rule bỏ giữ dòng, ô Nội dung ghi "bỏ", có thể kèm lý do sau dấu phẩy. Brief của mọi story dùng rule trích đúng nội dung ở cột Nội dung. Không có rule mới thì ghi "không có".>

## ST1. <Tên story>

### Bối cảnh
<Hệ thống hiện làm gì ở vùng này, theo KB. Người dùng đang gặp khó khăn gì.>

### Vai và mục tiêu
<Vai nào, muốn làm gì, để được gì.>

### Vị trí trong yêu cầu
- Yêu cầu: <tên yêu cầu, một câu về vấn đề cần giải>
- Mục tiêu story phục vụ: <nội dung mục tiêu, viết bằng lời>
- Phần do story khác làm: <ST2 nội dung, hoặc "không có">
- Bắt đầu sau: <ST1 đã merge, hoặc "không có">
- Đã có từ story trước: <khái niệm, rule, dữ liệu đã có, hoặc "không có">

### Trong phạm vi
- <năng lực người dùng có được sau story này>

### Ngoài phạm vi
- <điều không làm trong story này, kể cả phần thuộc story khác>

### Luồng nghiệp vụ
1. <người dùng làm gì, hệ thống đáp gì; ba đến bảy bước ở mức hành vi>
- Nhánh: <ngoại lệ làm đổi luồng, hoặc "không có">

### Business rule
- BR1: <nội dung, giống hệt cột Nội dung ở mục 3>
- BR-<MODULE>-NN (KB): "<trích nguyên văn rule đang có>"

### Không được thay đổi
- <rule, tính năng, dữ liệu hiện có không được đổi, kể cả tính năng Hidden; theo Impact Matrix>

### Điều kiện nghiệm thu
- <kết quả nghiệp vụ quan sát được khi story xong; không viết Given/When/Then, không field, không màn hình>

### Câu hỏi còn mở
- <câu không chặn, AWS hỏi tiếp trong intent; hoặc "không có". Câu còn chặn thì ghi `(chặn)` ở cuối: story chưa đạt điều kiện sẵn sàng, phải trả lời trước gate>

## Lịch sử phiên bản
| Phiên bản | Ngày | Thay đổi | Người duyệt |
|---|---|---|---|
