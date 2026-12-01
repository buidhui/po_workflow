---
intent: trace-chain
artifact: scope-document
version: 1.0
status: approved
---
# Scope: Chứng chỉ PDF

## In scope
| Mã | Hạng mục | Story | Vì sao | Nguồn |
|---|---|---|---|---|
| S1 | Tải chứng chỉ PDF | ST1 | Nhu cầu chính | [Q1] |
| S2 | Xem lại chứng chỉ đã cấp | ST2 | Học viên cần tra lại | [Q1] |
| S3 | Chia sẻ đường dẫn chứng chỉ | | Nhà tuyển dụng cần kiểm tra | [Q2] |
| S4 | Gửi chứng chỉ qua email | ST9 | Học viên yêu cầu | [Q2] |

## Intent backlog, story nháp
| Story | Tên | Phục vụ | Portal | MoSCoW | Phụ thuộc | Trùng tính năng có sẵn? | Nguồn |
|---|---|---|---|---|---|---|---|
| ST1 | Tải chứng chỉ | O1 | Học viên | Must | - | không | [Q1] |
| ST2 | Xem lại chứng chỉ | O1, O2 | Học viên | Should | ST1 | không | [Q2] |
| ST3 | Nhật ký cấp chứng chỉ | | Quản trị | Won't | - | không | [Q2] |
| ST4 | Đối soát chứng chỉ | O9 | Quản trị | Could | - | không | [Q3] |
