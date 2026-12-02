# Workflow Profiles

Profile quyết định stage nào chạy, nghi thức nào bật, Depth bao nhiêu. Tương đương "scope" trong engine AWS, phía người dùng AWS gọi là workflow profile. Không dùng chữ Scope vì đã dùng cho phạm vi tính năng.

Repo này chỉ chạy khi một yêu cầu phải chia thành từ hai story trở lên. Yêu cầu chỉ là một story thì không tạo intent ở đây: PO đưa thẳng vào AWS AI-DLC, theo ADR 0005.

## Đi thẳng vào AWS AI-DLC

Đúng tất cả các dấu hiệu nghiệp vụ dưới đây thì yêu cầu là một story:
- một vai và một mục tiêu, hoặc vài mục tiêu cùng vai, cùng giá trị;
- chạm một module;
- không đổi rule mà tính năng khác đang dùng;
- không chạm tính năng Hidden;
- theo phán đoán của PO và ngưỡng đã hiệu chỉnh ở `memory/project.md`, vừa một sprint;
- không có tiêu chí trần nào ở `engine/standards/story-splitting.md` mục 3.

Khi đó `/new-intent` không tạo intent. AI nói một dòng: yêu cầu này là một story, đưa thẳng vào AWS AI-DLC bằng plan bỏ Ideation như `classic`; KB của sản phẩm đã có trong knowledge của space AWS thì AWS tự đọc. Thiếu dữ kiện cho một dấu hiệu thì không coi là một story: hỏi PO dấu hiệu đó; PO cũng không biết thì tạo intent và chọn M.

## Hai profile

| Profile | Độ lớn và độ phức tạp | Stage | Depth | Summary confirmation | Reviewer | Learnings | Gate |
|---|---|---|---|---|---|---|---|
| **M** | Từ hai story; chạm tối đa 2 module; không đổi rule đang được tính năng khác dùng; đã rõ hướng giải | 1.1 và 1.4 duyệt chung, 2.31, 2.4 | Standard | Bật | 2.4 | Bật | 3 |
| **L** | Một trong số: từ 3 module · đổi rule đang được tính năng khác dùng · chạm Hidden · nhiều hướng giải · không hoàn tác được về nghiệp vụ | 1.1, 1.2 nếu PO yêu cầu, 1.4, 1.7, 2.31, 2.32 nếu có nhiều hướng, 2.4 | Standard, Comprehensive khi PO yêu cầu | Bật | 1.1, 2.4 | Bật | 5 đến 7 |

Mọi dấu hiệu đều là dấu hiệu nghiệp vụ mà PO tự nhận ra được; không dùng tiêu chí kỹ thuật như data model hay migration. Số story và thời gian kế hoạch không phải dấu hiệu chọn profile: từ hai story đã là M; thời gian kế hoạch chỉ dùng ở 2.4 để kiểm số story. Depth nói mức chi tiết của artifact, không nói số câu hỏi. Số câu hỏi do logic câu chặn quyết định.

## Depth
Theo định nghĩa của AWS AI-DLC, `docs/guide/05-scopes-and-depth.md`. Template đánh dấu mục tuỳ chọn bằng `<!-- tuỳ chọn -->` ở cuối dòng heading; mục không có dấu là bắt buộc.

| Depth | Artifact | Mục bắt buộc | Mục tuỳ chọn |
|---|---|---|---|
| Minimal | Một đến hai trang | Viết ngắn, chỉ điều đã quyết | Bỏ hẳn |
| Standard | Đủ để người đọc không phải hỏi lại | Viết đủ | Viết khi có nội dung thật |
| Comprehensive | Đầy đủ, kèm phân tích và phương án | Viết đủ | Viết hết, mục không áp dụng ghi lý do |

Depth đổi được ở mọi gate. Đổi thì ghi vào `state.md` và một dòng DEC; áp từ stage kế tiếp. Story Brief luôn đủ mười mục ở mọi depth, vì brief đi thẳng vào AWS.

## Danh sách stage
| Mã | Stage | Nguồn | Điều kiện |
|---|---|---|---|
| 1.1 | Intent Capture & Framing | AWS | Luôn chạy |
| 1.2 | Market Research | AWS | Khi PO yêu cầu so với sản phẩm khác |
| 1.4 | Scope Definition | AWS | Luôn chạy |
| 1.7 | Approval & Handoff, Initiative Brief | AWS | Luôn chạy ở L |
| 2.31 | Impact Analysis | PO-Workflow thêm | Luôn chạy |
| 2.32 | Solution Options | PO-Workflow thêm | Khi có từ hai hướng giải, hoặc PO chưa có hướng |
| 2.4 | Story Breakdown | AWS, đổi mục đích | Luôn chạy |

Stage AWS ngoài phạm vi repo: 1.3, 1.5, 1.6, toàn bộ Inception còn lại, Construction, Operation. Chúng chạy trong intent AWS của từng story, trừ phần Ideation mà plan `classic` bỏ.

## Quy tắc
1. `/new-intent` quét nhanh KB theo `domain.md`, xét mục Đi thẳng vào AWS AI-DLC trước, sau đó mới chọn M hoặc L. Echo một dòng trước khi chạy: *"Profile M: 4 stage, 3 gate, Depth Standard, reviewer ở 2.4, summary confirmation bật. Đồng ý không?"* PO có quyền đổi.
2. Nghi ngờ giữa hai profile thì chọn profile lớn hơn.
3. Phát hiện giữa chừng dấu hiệu vượt profile: nói ngay, tại gate gần nhất đưa lựa chọn Approve, và thêm [stage] ngay sau. Thêm một stage thì chuyển dòng đó về `[ ]`, kèm lý do và một dòng DEC. Đổi hẳn profile thì PO quyết và AI chạy `po-tools.py profile`: stage của profile mới chưa có được thêm `[ ]`, stage ngoài profile chưa làm thành `[S]`.
4. Phát hiện giữa chừng yêu cầu thực ra chỉ là một story: nói ngay; PO quyết dừng intent và đưa thẳng vào AWS, theo `gate-protocol.md` mục Quyết định của PO ngoài gate.
5. PO muốn tắt một nghi thức cho intent này ("intent này không cần reviewer"): chạy `po-tools.py switch <intent> reviewer off --words "<lời PO>"`. Lệnh sửa dòng Switches của `state.md` và ghi DEC nguyên văn. Áp cho intent này, intent sau về mặc định.
6. Phase check Ideation: profile L chạy ở 1.7; profile M không có 1.7 nên chạy ở gate chung của 1.1 và 1.4.
7. Phase check Inception: chạy ở gate 2.4, qua `po-tools.py trace --write`.
