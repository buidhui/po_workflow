---
intent: <slug>
artifact: impact-matrix
version: 0.1
status: draft
inputs: <artifact đầu vào@version, ví dụ scope-document@1.0>
---
# Impact Matrix: <Tên tính năng>

| | |
|---|---|
| Nguồn input | `scope-document.md` v<N> · `related-features-map.md` · KB và nguồn theo `domain.md` |
| Ngày | |

Bản phân tích nội bộ, chỉ ở mức nghiệp vụ. Kết quả chảy vào `stories.md` ở 2.4: mục Không được thay đổi, Business rule, Ngoài phạm vi và nhánh của Luồng nghiệp vụ trong từng Story Brief. Cách làm kỹ thuật là việc của AWS AI-DLC trong từng intent.

## 1. Summary
<Ba đến năm dòng: ảnh hưởng tới đâu, vùng nào rủi ro nhất, conflict nào phải quyết.>

| | Số lượng |
|---|---|
| Vùng bị ảnh hưởng High, Medium, Low | |
| Conflict cần PO quyết | |
| Hạng mục, rule bổ sung | |
| Coverage gap | |
| Điểm đóng cứng tenant tăng thêm | |

## 2. Current Situation, Dependency Map
| Loại | Mục | Nguồn | Ghi chú |
|---|---|---|---|
| Module, Feature | | KB `0X §Y` | |
| Dữ liệu nghiệp vụ | | KB mô hình dữ liệu · nguồn dữ liệu theo `domain.md` | |
| Business rule | | `BR-XXX-01`, `KB-XXX-01` | |
| Process | | | |
| Permission | | file phân quyền theo `domain.md` · bảng rule | |
| Hệ khác dùng hoặc gửi dữ liệu | | KB | |
| Sự kiện, mail | | file sự kiện · mail số N | đang bật hay tắt |
| Tính năng Hidden bị chạm | | index KB mục Trạng thái | |

<Từ ba vùng bị ảnh hưởng trở lên: sơ đồ phụ thuộc, `flowchart LR`, mỗi thành phần trong bảng trên một nút, mũi tên theo quan hệ phụ thuộc, nút thuộc vùng High tô màu. Theo `engine/standards/diagrams.md` mục 4.>

## 3. Desired Situation
<Từ intent-statement và scope-document: tính năng mới làm gì, process mới ra sao.>

## 4. Impact Matrix, 10 vùng
| Mức | Nghĩa |
|---|---|
| High | Đổi hành vi hiện tại, hoặc hỏng dữ liệu, luồng nếu làm sai |
| Medium | Phải sửa nhưng không đổi hành vi hiện tại |
| Low | Chỉ thêm mới, không chạm cái cũ |

| # | Vùng | Bị ảnh hưởng? | Mô tả | Severity | Nguồn |
|---|---|---|---|---|---|
| 1 | Business process | | | | |
| 2 | Module, function | | | | |
| 3 | Screen, report | | | | |
| 4 | Dữ liệu nghiệp vụ | | | | |
| 5 | Role, permission | | | | |
| 6 | Business rule | | | | |
| 7 | Notification, email | | | | file sự kiện |
| 8 | Reporting | | | | |
| 9 | Hệ khác dùng hoặc gửi dữ liệu | | | | |
| 10 | Phát hành và vận hành | | | | |
Vùng không bị ảnh hưởng vẫn ghi lý do. Vùng KB chưa phủ ghi `❓PO`.

## 5. Conflict, 4 chiều: rule, process, data, permission
| # | Chiều | Conflict | Hiện tại | Mới | Ai quyết |
|---|---|---|---|---|---|
| CF-1 | | | | | PO |

## 6. Bidirectional, hạng mục và rule còn thiếu
| # | Chiều New sang Old, Old sang New | Phát hiện | Xử lý: rule hoặc nhánh trong story, hoặc hạng mục In scope mới | Đã xử lý? |
|---|---|---|---|---|
| BI-1 | | | | |

## 7. Coverage gaps: boundary, exception, shared entity, side effect
| # | Loại | Case chưa định nghĩa | Đưa vào story ở 2.4 dưới dạng |
|---|---|---|---|
| CG-1 | | | |

## 8. Transition <!-- tuỳ chọn -->
| Loại | Nội dung |
|---|---|
| Dữ liệu cũ | dữ liệu đang có được đối xử thế nào theo rule mới |
| Chạy song song | người dùng cũ và mới, cách làm cũ và mới có cùng tồn tại không |
| Thứ tự bật | story nào bật trước, ai được thấy trước |
| Tổ chức và vận hành | đào tạo, hỗ trợ, quy trình vận hành đổi, theo BABOK 6.4 |
<Nội dung chuyển đổi đi vào brief của story liên quan, ở mục Không được thay đổi hoặc Ngoài phạm vi.>

## 9. Tenant, theo câu hỏi trong `domain.md` mục 4 phần 2.31 <!-- tuỳ chọn -->
| Câu hỏi | Trả lời | Xử lý |
|---|---|---|
| Có rule chỉ đúng cho một khách hàng không | | |
| Giá trị mới cố định cho mọi khách hàng hay mỗi khách hàng tự đặt | | |
| Danh mục mới do hệ thống hay khách hàng định nghĩa | | |

## 10. Risk
<Rủi ro ghi vào sổ `decisions.md` mục Rủi ro với mã `RK<n>`; bảng này chỉ trỏ mã.>
| RK | Rủi ro | Mức | Cách xử lý |
|---|---|---|---|

## 11. Assumptions & Open Questions
| # | Nội dung | Loại | Chặn | Owner |
|---|---|---|---|---|

## 12. Nguồn đã đọc
| Nguồn | Cụ thể |
|---|---|
| KB | |
| Nguồn dữ liệu | |
| Mail | |
| Chưa tra được | |
