# /po-evaluate

Đánh giá giải pháp sau khi phát hành, theo BABOK v3 chương 8 Solution Evaluation: đo kết quả (8.1), phân tích số đo (8.2), tìm hạn chế của giải pháp (8.3) và của tổ chức (8.4), đề xuất hành động để tăng giá trị (8.5). AWS AI-DLC không có bước này trong Ideation và Inception; phần gần nhất nằm ở phase Operation. Lệnh này khép vòng: mục tiêu `O<n>` và chỉ số đặt ở 1.1 trong Intent Statement được đo lại sau phát hành.

Xác định intent: ưu tiên tham số lệnh; không có thì hỏi. Tính năng chưa phát hành thì dừng.

## 1. Khi nào chạy
Theo cột Thời điểm đo của từng mục tiêu trong bảng Objectives and success metrics của Intent Statement, hoặc khi PO yêu cầu. Mục tiêu cần mọi story phục vụ nó đã phát hành, theo bảng Story trong `state.md`. Một intent có thể đánh giá nhiều lần; mỗi lần một file.

## 2. Đọc
Intent Statement bản đã duyệt mới nhất: mục tiêu `O<n>`, chỉ số, giá trị hiện tại, giá trị mục tiêu, nguồn số; `stories.md`: story phục vụ từng mục tiêu; Impact Matrix mục Chuyển đổi; User Guide của intent; `decisions.md` mục Rủi ro; trạng thái tính năng trong `domain/00-index.md`.

## 3. Hỏi số liệu
Với mỗi mục tiêu `O<n>`, hỏi người đo theo cột Nguồn số: giá trị thực tế, nguồn số liệu, ngày đo. AI không tự đặt số và không suy số từ dữ liệu không ai xác nhận. Chưa đo được thì ghi "chưa đo được" kèm lý do.

## 4. Phân tích
- So giá trị thực tế với giá trị hiện tại trước phát hành và giá trị mục tiêu: Đạt, Chưa đạt, Chưa đo được.
- Tiêu chí Chưa đạt: tìm nguyên nhân thuộc giải pháp, như lỗi, thiếu chức năng, story làm khác brief, theo 8.3; hoặc thuộc tổ chức, như quy trình chưa đổi, người dùng chưa được đào tạo, chính sách, theo 8.4. Mỗi nguyên nhân có bằng chứng.
- Rủi ro trong sổ rủi ro đã xảy ra hay chưa; cập nhật trạng thái.

## 5. Khuyến nghị và quyết định
Mỗi khuyến nghị thuộc một loại: giữ nguyên; cải tiến bằng intent mới, ghi ở mục Intent liên quan của `intent.md`; điều chỉnh vận hành hoặc đào tạo; quay lui hoặc dừng tính năng. PO quyết; ghi DEC nguyên văn. Quyết định dừng tính năng thì đổi trạng thái trong `domain/00-index.md` sang Deprecated.

## Output
`evaluation/solution-evaluation-<YYMMDD>.md` trong intent, theo `engine/templates/solution-evaluation.md`. Dòng Log trong `state.md`. Tự kiểm theo `engine/verification/po-evaluate.md`.
