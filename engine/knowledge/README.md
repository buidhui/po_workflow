# Knowledge pack vai PO

Kiến thức chung cho vai Product, không phụ thuộc sản phẩm, chép từ AWS AI-DLC Workflows (`core/knowledge/aidlc-product-agent/`, giấy phép MIT-0).

## Bản AWS đang bám

| | |
|---|---|
| Repo | https://github.com/awslabs/aidlc-workflows |
| Commit đối chiếu lần cuối | `30d674e`, bản phát hành 2.11.5 ngày 25/11/2026; đối chiếu ngày 01/12/2026. Lần trước: `0488aff`, sau bản 2.11.0 |
| Kết quả đối chiếu | 8 file dưới đây trùng nội dung bản đó, chỉ khác dòng ghi nguồn. Từ 2.11.0 tới 2.11.5 chỉ ba file đổi chữ: mã ví dụ viết gọn `FR1`, `U7`, `US1.4`; mục Workflow Planning Structure đổi tên thành Delivery Planning Structure |
| Thay đổi protocol đã nhận ở lần này | Câu hỏi bài học chỉ hỏi khi PO đã sửa AI (2.11.2); câu hỏi tài liệu đã trả lời gom thành Q1 để xác nhận, ở đây là KB (2.11.3); thêm stage đã bỏ đi cùng lời duyệt (2.11.2); bỏ Reject Initiative ở 1.7, PO dừng intent bằng lời (2.11.3) |
| Chưa nhận, có lý do | Duyệt kèm yêu cầu sửa được ghi một lần sau khi sửa (2.11.5): ở đây vẫn hỏi lại vì `approve` chỉ nhận lời duyệt đến sau lần sửa artifact cuối. Danh sách từ mơ hồ bỏ "probably", "maybe": ở đây giữ "chắc là", "có thể". Danh sách mã `traceability.json` ở 2.3: ở đây `po-tools.py trace` đọc mã thẳng từ artifact |
| Lần đối chiếu sau | Khi AWS ra bản mới: so từng file ở đây, sau đó so dòng "Lệch so với AWS" trong bảng đầu mỗi file `engine/stages/` với stage cùng số của AWS |

Protocol stage, gate và review của quy trình cũng bám bản này. Knowledge base của sản phẩm nằm riêng ở `domain/` tại gốc repo. File stage trong `engine/stages/` ghi file nào cần đọc.

| File | Nội dung | Stage đọc | Tình trạng |
|---|---|---|---|
| `corner-checklist-aws.md` | Góc thường bị sót, quét từng thành phần qua danh sách cố định. Bản gốc chung; mỗi domain viết lại thành `domain/corner-checklist.md` | 2.3, 2.42 qua bản của domain | Nguyên văn AWS |
| `requirements-guide.md` | FR, NFR, constraint, assumption; mẫu acceptance criteria; completeness checklist; ma trận truy vết | 2.3 | Nguyên văn AWS |
| `requirements-elicitation.md` | Phỏng vấn, workshop, quan sát, phân tích tài liệu, prototype; validation checklist | 1.1, 2.3 | Nguyên văn AWS |
| `user-story-patterns.md` | INVEST, cách tách story, Given/When/Then, anti-pattern, Definition of Ready | 2.4, 2.42 | Nguyên văn AWS |
| `prioritization-frameworks.md` | MoSCoW, WSJF, RICE, Kano; xử lý hoà và bất đồng | 1.4, 2.4 | Nguyên văn AWS |
| `product-guide.md` | Persona, MVP, story mapping, workflow planning | 1.1, 1.4, 2.4 | Nguyên văn AWS |
| `market-research-methods.md` | Competitive analysis, SWOT, build vs buy, market sizing | 1.2 | Nguyên văn AWS |
| `functional-design-guide.md` | Business rule, quy tắc tính toán, phân quyền, luồng, máy trạng thái | 2.42 | Nguyên văn AWS; PO chỉ dùng phần nghiệp vụ |

File chép nguyên văn giữ tiếng Anh, có dòng nguồn ở đầu. Cập nhật từ AWS: `git clone --depth 1 https://github.com/awslabs/aidlc-workflows`, so với bản trong repo, giữ dòng nguồn. `functional-design-guide.md` chép để PRD theo đúng cách AWS đặc tả business rule, quy tắc tính toán, phân quyền và máy trạng thái; phần thiết kế thực thể trong file là việc của Tech PIC.
