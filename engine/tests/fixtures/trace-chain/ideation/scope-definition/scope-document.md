---
intent: trace-chain
artifact: scope-document
version: 1.0
status: approved
---
# Scope: Chứng chỉ PDF

## In scope
| Mã | Hạng mục | Unit | Vì sao | Nguồn |
|---|---|---|---|---|
| S1 | Tải chứng chỉ PDF | U1 | Nhu cầu chính | [Q1] |
| S2 | Xem lại chứng chỉ đã cấp | U2 | Học viên cần tra lại | [Q1] |
| S3 | Chia sẻ đường dẫn chứng chỉ | | Nhà tuyển dụng cần kiểm tra | [Q2] |
| S4 | Gửi chứng chỉ qua email | U9 | Học viên yêu cầu | [Q2] |

## Intent backlog, Units
| Unit | Tên | Phục vụ | Portal | MoSCoW | Phụ thuộc | Trùng tính năng có sẵn? | Nguồn |
|---|---|---|---|---|---|---|---|
| U1 | Tải chứng chỉ | O1 | Học viên | Must | - | không | [Q1] |
| U2 | Xem và chia sẻ | O1, O2 | Học viên | Should | U1 | không | [Q2] |
| U3 | Nhật ký cấp chứng chỉ | | Quản trị | Won't | - | không | [Q2] |
| U4 | Đối soát chứng chỉ | O9 | Quản trị | Could | - | không | [Q3] |
