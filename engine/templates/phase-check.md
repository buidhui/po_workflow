---
intent: <slug>
phase: <ideation | inception>
date: <YYYY-MM-DD>
result: <Đạt | Không đạt>
---
# Phase check: <IDEATION | INCEPTION> · <slug>

Kiểm ranh giới phase trước khi mở gate cuối của phase. Giữ bảng của phase đang kiểm, xoá bảng kia. Không đạt thì sửa stage tương ứng trước, không mở gate.

## Ideation sang Inception, kiểm ở 1.7; profile M kiểm ở gate chung của 1.1 và 1.4
| # | Điều kiện | Kết quả | Chi tiết |
|---|---|---|---|
| 1 | Mọi objective trong intent-statement có ít nhất một hạng mục In scope phục vụ | Đạt / Không đạt | |
| 2 | Mọi story nháp truy về một objective qua cột Phục vụ; mọi hạng mục In scope có mã S<n> và thuộc một story nháp. `po-tools.py check` của 1.4 báo phần thiếu | | |
| 3 | Out of scope không mâu thuẫn In scope | | |
| 4 | Câu hỏi mở có cờ Chặn đã đóng, hoặc chuyển thành assumption có lý do | | |
| 5 | Mọi khối khẳng định có thẻ nguồn | | |

## Inception, kiểm ở gate 2.4
Chạy `python3 engine/scripts/po-tools.py trace <intent-dir> --write`: script điền dòng 1 đến 4; AI kiểm dòng 5 đến 7.
| # | Điều kiện | Kết quả | Chi tiết |
|---|---|---|---|
| 1 | Mọi mục tiêu có story phục vụ | | |
| 2 | Mọi hạng mục In scope có story | | |
| 3 | Mọi story truy về mục tiêu và hạng mục In scope có thật | | |
| 4 | Rule mới có story gốc đứng trước mọi story dùng nó, và được trích giống nhau | | |
| 5 | Conflict trong Impact Matrix đều có DEC | | |
| 6 | Câu hỏi có cờ Chặn đã đóng; brief không còn `❓PO` | | |
| 7 | Số story so với số sprint được cấp đã trình PO khi vượt | | |

## Kết luận
<Đạt: mở gate. Không đạt: liệt kê stage phải sửa và vì sao.>
