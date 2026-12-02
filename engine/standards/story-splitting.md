# Nguyên tắc chia story

Áp cho stage 2.4 Story Breakdown, khi PO chia một yêu cầu thành các story. Mỗi story là một story trên Jira và một intent của AWS AI-DLC, phải xong trong một sprint, theo ADR 0005. Việc chia chỉ dựa vào nghiệp vụ; không có bước nào của Design hay Tech. Phần so sánh với AWS AI-DLC ở mục 11.

## 1. Story là gì

Story là đơn vị nghiệm thu và đơn vị phát hành.

- Mỗi story là một mục tiêu hoàn chỉnh của một vai, hoặc một nhóm mục tiêu cùng vai, cùng giá trị: người dùng làm trọn được và thấy kết quả.
- Story đi trọn từ thao tác của người dùng tới rule và dữ liệu. Kiểu chia này gọi là lát dọc.
- Làm xong story thì hệ thống ở trạng thái dùng được và phát hành được, dù các story sau chưa làm.
- Story có Story Brief tự đứng được: người đọc chỉ có brief và knowledge base của sản phẩm vẫn hiểu đủ để phân tích tiếp.
- Bên trong mỗi story, AWS AI-DLC tự chia user story, tiêu chí chấp nhận và Unit kỹ thuật. PO không chia tiếp ở đây.

## 2. Các bước chia

1. Dựng bản đồ story từ hạng mục In scope ở 1.4 và Impact Matrix ở 2.31. Hàng ngang là các bước trong hành trình người dùng; mỗi vai một làn. Mỗi ô "vai và mục tiêu hoàn chỉnh" là một story ứng viên, đặt tên theo hành vi người dùng.
2. Áp tiêu chí trần ở mục 3: ứng viên có một dấu hiệu thì tách theo các cách ở mục 5, thử theo thứ tự trong bảng.
3. Áp tiêu chí sàn ở mục 4: ứng viên có một dấu hiệu thì gộp vào story cùng vai, cùng mục tiêu.
4. Kiểm tiêu chí bắt buộc ở mục 6 cho từng story.
5. So số story với thời gian kế hoạch theo mục 7.
6. Sắp thứ tự theo phụ thuộc, giá trị và mức ưu tiên. Story Must đi trước; khi thời gian bị chốt cứng, phần cuối bỏ được mà phần đầu vẫn dùng được.

Story còn giữ một dấu hiệu trần hoặc sàn thì ghi lý do ở bảng Kiểm cỡ của `stories.md`.

## 3. Tiêu chí trần: gặp một dấu hiệu thì tách

| Mã | Tiêu chí | Dấu hiệu | Máy kiểm |
|---|---|---|---|
| T1 | Thời gian | Theo phán đoán của PO, story vượt một sprint. Dùng ngưỡng đã hiệu chỉnh ở `memory/project.md` khi có | Không |
| T2 | Năng lực | Gồm từ hai năng lực mà người dùng dùng được riêng | `po-tools.py check`, tên story có chữ "và" |
| T3 | Vai | Từ hai vai hưởng giá trị khác nhau | `po-tools.py check`, cột Vai có từ hai vai |
| T4 | Cấu hình và sử dụng | Gồm cả phần quản trị cấu hình lẫn phần người dùng cuối dùng | Không |
| T5 | Ưu tiên | Trộn hạng mục Must với Should, Could | Không |
| T6 | Mốc | Một phần có hạn riêng, như hạn theo quy định hoặc hợp đồng | Không |
| T7 | Điểm chưa quyết | Một phần còn chờ quyết định trong khi phần còn lại đã rõ. Tách để phần đã rõ chạy trước | Không |
| T8 | Module | Chạm từ ba module trở lên | Không |
| T9 | Luồng | Luồng nghiệp vụ hơn 7 bước, hoặc hơn 3 nhánh đáng kể | `po-tools.py check`, đếm bước của mục Luồng nghiệp vụ |

## 4. Tiêu chí sàn: gặp một dấu hiệu thì gộp

| Mã | Tiêu chí | Dấu hiệu | Máy kiểm |
|---|---|---|---|
| S1 | Giá trị riêng | Không nghiệm thu được độc lập: chỉ là một field, một nút, một rule, một câu thông báo | Không |
| S2 | Trạng thái dùng được | Làm xong story mà hệ thống ở trạng thái dở dang, không phát hành được | Không |
| S3 | Chi phí một intent | Phần việc nhỏ hơn nhiều so với chi phí cố định của một intent AWS: khởi tạo, đọc code, phân tích yêu cầu, chia Unit, review, các gate. Dùng ngưỡng đã hiệu chỉnh khi có | Không |
| S4 | Gắn chặt | Hai story cùng dựng một khái niệm, rule hay vòng đời trạng thái mới, nên brief của chúng không tự đứng được | Không |
| S5 | Phụ thuộc hai chiều | Story A cần story B và B cũng cần A | `po-tools.py check`, cột Phụ thuộc |

Mã T và S ở đây là mã tiêu chí, chỉ dùng trong tài liệu này và bảng Kiểm cỡ; khác với mã hạng mục In scope `S<n>` có số đi kèm.

## 5. Cách tách

| # | Cách | Khi nào dùng | Ví dụ |
|---|---|---|---|
| 1 | Theo bước trong luồng | Luồng nhiều bước, mỗi bước cho người dùng một kết quả dùng được | "Đặt hàng" thành chọn hàng vào giỏ, thanh toán, theo dõi đơn |
| 2 | Theo vai | Hai vai cùng hưởng giá trị khác nhau từ một nhu cầu | "Khoá tài khoản" thành người dùng bị khoá tạm và tự mở sau một thời gian, quản trị viên mở khoá ngay |
| 3 | Theo biến thể nghiệp vụ | Một mục tiêu có nhiều luật khác nhau, mỗi luật dùng được riêng | "Tính phí vận chuyển" thành phí cố định, phí theo cân nặng, miễn phí theo ngưỡng đơn |
| 4 | Theo biến thể dữ liệu | Nhiều loại đầu vào hoặc nguồn dữ liệu | "Nhập danh sách người dùng" thành nhập từ file, đồng bộ từ hệ thống khác |
| 5 | Theo thao tác trên một đối tượng | Quản lý một đối tượng có xem, tạo, sửa, xoá | Làm phần xem trước, sau đó tạo, sửa, xoá |
| 6 | Luồng đơn giản trước, ngoại lệ sau | Luồng chính rõ, ngoại lệ nhiều | Luồng chính thành một story; trường hợp đặc biệt thành story sau |
| 7 | Chạy được trước, chạy nhanh sau | Có yêu cầu về khối lượng lớn | "Tìm kiếm" thành tìm được kết quả, sau đó tìm nhanh trên dữ liệu lớn |
| 8 | Theo kênh | Mỗi kênh như web, ứng dụng di động dùng được riêng | "Xem lịch" thành xem trên web, xem trên ứng dụng |

Cách 3 khác với chia mỗi business rule thành một story. Chỉ tách theo biến thể khi người dùng dùng được riêng từng biến thể.

## 6. Tiêu chí bắt buộc cho mọi story

- Brief tự đứng được, đủ mười mục theo `engine/templates/stories.md`, mục không có ghi "không có".
- Phụ thuộc nếu có thì chỉ một chiều. Story dựng khái niệm, rule hay trạng thái mới mà story khác dùng phải đứng trước; story sau bắt đầu khi story trước đã merge, để AWS đọc được code thật.
- Story phục vụ ít nhất một mục tiêu và gồm ít nhất một hạng mục In scope; mọi mục tiêu và mọi hạng mục In scope có story phủ.
- Rule mới dùng cho nhiều story có một story gốc; brief của mọi story dùng rule đó trích nguyên văn.
- Story ghi nó hoàn thành việc nào của người dùng, hay chỉ làm một phần việc đó cùng story nào. Dòng này quyết định lúc viết User Guide.

## 7. Số story và thời gian kế hoạch

Số story do mục 3 tới 6 quyết. Thời gian kế hoạch, như mốc trong kế hoạch năm, chỉ dùng để kiểm, vì ngân sách thời gian không phải ước lượng công việc:

- Số sprint được cấp là thời gian kế hoạch chia cho độ dài sprint ở `domain.md`, làm tròn xuống.
- Số story nhiều hơn số sprint được cấp và không gộp được theo mục 4: trình ở gate. PO quyết cắt phạm vi, chuyển story Could sang đợt sau, hoặc xin thêm thời gian. AI không tự cắt.
- Số story ít hơn số sprint: không tách thêm cho đủ số. Phần thời gian dư là vùng đệm.
- Story chạy song song được khi không phụ thuộc nhau và team có đủ người; khi đó số sprint cần ít hơn số story. PO ghi giả định này ở bảng Kiểm cỡ.

## 8. Không chia theo

| Cách chia | Vì sao không | Cách thay thế |
|---|---|---|
| Màn hình | Một mục tiêu đi qua nhiều màn; một màn phục vụ nhiều story | Chia theo mục tiêu của vai |
| Tầng kỹ thuật như frontend, backend | Không phần nào tự giao được giá trị cho người dùng | AWS chia Unit kỹ thuật trong intent |
| Từng business rule | Story chỉ còn một câu | Rule nằm trong story chứa nó |
| Việc kỹ thuật thuần như migration, cấu hình hạ tầng | Không có vai người dùng | Phía phát triển xử lý trong intent của story liên quan |
| Người làm hoặc team | Story dùng để nghiệm thu | Phía phát triển tự phân công |
| Giải pháp giao diện, ví dụ "danh sách thả xuống có ô chọn" | Story mô tả nhu cầu | Ghi nhu cầu: "chọn nhiều danh mục để lọc" |

## 9. Story qua các mốc

| Mốc | Story | Ai quyết |
|---|---|---|
| 1.4 Scope Definition | Bản nháp, chia theo giá trị để xác định phạm vi và thứ tự ưu tiên | PO |
| 2.4 Story Breakdown | Chốt danh sách, mỗi story một brief | PO |
| Intent AWS của story | AWS Units Generation cho thấy story vượt một sprint: PO tách qua change request, mở lại 2.4 | PO |

Quy tắc mã:
- Mã story không đánh lại. Story tách ra nhận số mới; story bị gộp giữ dòng trong bảng, ô Tên ghi "gộp vào ST<n>"; story bỏ giữ dòng, ô Tên ghi "bỏ", có thể kèm lý do sau dấu phẩy như "bỏ, theo CR2". Script chỉ nhận đúng hai dạng này, nên tên story như "Bỏ theo dõi khoá học" không bị hiểu là story đã bỏ.
- Sau khi danh sách đã duyệt, mọi thay đổi đi qua change request. Brief và Story List được sinh lại.

Hiệu chỉnh cỡ: khi story merge, `/story-status` ghi số sprint thực tế vào bảng Story của `state.md`, tính từ ngày bắt đầu tới ngày merge. Story vượt một sprint hoặc xong trong chưa tới nửa sprint thì AI hỏi PO có ghi lại không, kèm đặc điểm nghiệp vụ như số vai, số rule mới, số module, số bước và nhánh; PO đồng ý thì ghi thẳng vào `memory/project.md` dưới heading `## Cỡ story`, ví dụ "story có từ 4 rule mới và 2 module trở lên thường vượt sprint". Đây là lời PO dặn giữ, nên không chờ gate. Ngưỡng này thay cho phán đoán ở T1 và S3.

## 10. Ví dụ

Yêu cầu: khoá tài khoản khi người dùng đăng nhập sai nhiều lần liên tiếp; quản trị viên mở khoá được; số lần sai và thời gian khoá cấu hình được. Kế hoạch: 1 tháng, sprint 2 tuần, nên được cấp 2 sprint.

| Story | Vai và mục tiêu | Tiêu chí đã áp |
|---|---|---|
| ST1 | Người dùng bị khoá tạm sau 5 lần sai liên tiếp, tự mở sau 30 phút; quản trị viên mở khoá ngay một tài khoản | T3 có hai vai, nhưng tách quản trị viên ra thì story của quản trị viên không có giá trị riêng (S1), nên giữ chung và ghi lý do |
| ST2 | Quản trị viên đổi số lần sai và thời gian khoá, để hợp với chính sách của tổ chức | T4: tách phần cấu hình khỏi phần sử dụng |

Rule "khoá sau số lần sai liên tiếp" là rule mới `BR1`, gốc ở ST1; brief ST2 trích nguyên văn. ST2 bắt đầu sau khi ST1 đã merge. Hai story vừa 2 sprint được cấp. Gửi email khi bị khoá là hạng mục Could: thành story thứ ba thì vượt số sprint được cấp, nên AI trình PO ở gate; PO quyết chuyển sang đợt sau, và hạng mục ghi vào Potential scope qua change request trên 1.4.

## 11. So với AWS AI-DLC

Đối chiếu với AWS AI-DLC Workflows 2.11.5, `engine/knowledge/user-story-patterns.md` và `product-guide.md`.

| Nội dung | AWS | PO-Workflow | Lý do khác |
|---|---|---|---|
| Đơn vị chia một yêu cầu lớn | Một intent, nhiều Unit kỹ thuật do agent kiến trúc chia | Nhiều story nghiệp vụ, mỗi story một intent | Story phải nghiệm thu và phát hành được riêng trong một sprint |
| User story và tiêu chí chấp nhận | Product agent viết trong intent | Không viết ở đây | Tránh trùng việc với AWS |
| Tiêu chí | INVEST | INVEST qua mục 1 và 6, cộng tiêu chí trần và sàn theo chi phí một intent | Mỗi story mang chi phí cố định của một intent AWS |
