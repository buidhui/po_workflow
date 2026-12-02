# 2.31 Impact Analysis

| | |
|---|---|
| Stage | 2.31 Impact Analysis |
| Slug | impact-analysis |
| Thư mục | `inception/impact-analysis` |
| Artifact chính | `impact-matrix.md` |
| Phase | inception |
| Plugin | `po-workflow` |
| Lệch so với AWS | Stage thêm của PO-Workflow, không có trong AWS. Đánh số thập phân để chen giữa stage gốc; cơ chế plugin của AWS chỉ cho đánh số sau stage cuối của phase. Chỉ ở mức nghiệp vụ; Reverse Engineering của AWS đọc code trong từng intent nhưng không biết vùng nào không được đổi |
| Execution | always ở M và L |
| Lead | product |
| Produces | `inception/impact-analysis/related-features-map.md` · `impact-matrix.md` · `impact-analysis-questions.md` |
| Consumes | `scope-document.md`, `intent-statement.md` (bắt buộc) · KB và nguồn sống theo `domain.md` mục 2, 3 và mục 4 phần 2.31 |
| Requires | scope-definition |
| Profiles | M, L |
| Reviewer | none |
| Summary confirmation | required, dưới dạng PO xác nhận Related Features Map |
| Template | `engine/templates/related-features-map.md` · `engine/templates/impact-matrix.md` |
| Checklist | `engine/verification/impact-analysis.md` |

Chạy theo `engine/protocol/stage-protocol.md`.

## Mục đích
Biết tính năng mới chạm gì trên nghiệp vụ đang chạy trước khi chia story. Năm việc: phát hiện conflict với rule hiện có; tìm hạng mục và rule còn thiếu do tác động qua lại; phủ đủ case; chuyển đổi để phát hành an toàn; kiểm chiều khách hàng. Kết quả là nguồn của mục Không được thay đổi trong từng Story Brief. Chỉ ở mức nghiệp vụ: không phân tích API, bảng dữ liệu hay cách làm; phần đó AWS AI-DLC làm trong từng intent.

## Bước A, Related Features Map, thay cho bước Ask
Chủ động quét scope-document, KB và các nguồn theo `domain.md`, dựng bảng: Hệ · Tính năng, Module, dữ liệu nghiệp vụ · New hay Existing · Nguồn · Ghi chú. Bao quát module, màn, dữ liệu nghiệp vụ, role, rule hiện tại, mail event, báo cáo, tính năng Hidden. Chưa chắc thì `❓PO`.
Bảng này là Consolidated Summary của stage. Trình bảng, hỏi PO: đủ chưa, sót gì, dòng nào không liên quan, `❓PO` nào trả lời được. Chỉ sang bước B khi PO xác nhận. Nhận ra dễ hơn nhớ ra: PO soát một bản nháp thay vì kể từ đầu.
KB mỏng ở vùng này thì hỏi PO seed danh sách hệ liên quan trước, AI mở rộng sau. Câu hỏi khác chỉ khi cần giả định về hệ cũ hay dữ liệu cũ.

## Bước B, Impact Matrix
Theo đúng thứ tự:
1. Current Situation: đọc để tìm dependency, chưa cần hiểu hết feature. Module, dữ liệu nghiệp vụ, rule, process, permission, hệ khác dùng dữ liệu, mail event, Hidden. Từ ba vùng bị ảnh hưởng trở lên thì vẽ sơ đồ phụ thuộc từ bảng, tô màu vùng High, theo `engine/standards/diagrams.md` mục 4. Entity có vòng đời trạng thái bị chạm thì dẫn sơ đồ trạng thái trong KB nếu có.
2. Desired Situation: từ intent-statement và scope-document.
3. Impact Matrix 10 vùng: business process, module, màn hình và báo cáo người dùng thấy, dữ liệu nghiệp vụ, role, business rule, notification và email, reporting, hệ khác dùng hoặc gửi dữ liệu, phát hành và vận hành. Mỗi dòng có severity và nguồn. Vùng không ảnh hưởng vẫn ghi lý do. Vùng KB chưa phủ ghi `❓PO`.
   - 3a Conflict bốn chiều: rule, process, data, permission. Phát hiện thì escalate cho PO quyết, không tự resolve.
   - 3b Bidirectional: New sang Old và Old sang New, chiều sau hay bị bỏ.
   - 3c Coverage: boundary, exception, shared entity, side effect. Shared entity dễ vỡ của hệ lấy từ `domain.md` mục 4 phần 2.31. Quét từng thành phần bị chạm qua `domain/corner-checklist.md`; mỗi góc là rule, giả định có lý do, hoặc ngoài phạm vi.
4. Chuyển đổi: dữ liệu cũ, chạy song song, thứ tự bật, tổ chức và vận hành.
5. Khách hàng: các câu kiểm chiều tenant ghi trong `domain.md` mục 4 phần 2.31, ở mức nghiệp vụ.
Rule, nhánh, case phát sinh: ghi trong impact-matrix, đi vào brief của story liên quan ở 2.4. Hạng mục làm đổi phạm vi: PO quyết ở gate; nhận thì thêm hạng mục In scope vào `scope-document.md` qua `/change-request`, ghi DEC.
Phụ lục nguồn đã đọc, kể cả "chưa tra được", bắt buộc.

## Gate
Trình: tóm tắt theo severity; conflict cần PO quyết, mỗi conflict một DEC; hạng mục và rule bổ sung; coverage gap; chuyển đổi; điểm chỉ đúng cho một khách hàng; risk; OQ; phụ lục nguồn.
Stage kế: 2.32 khi có từ hai hướng giải hoặc PO chưa có hướng. Không thì ghi 2.32 `[S]` kèm lý do và sang 2.4.
