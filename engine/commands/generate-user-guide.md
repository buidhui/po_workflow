# /generate-user-guide

Mắt xích cuối: yêu cầu, danh sách story, các intent AWS AI-DLC làm xong, User Guide. Mô tả cái đang chạy, không mô tả cái sắp có. Theo ADR 0005, User Guide viết theo việc của người dùng, khi việc đó đã phát hành trọn vẹn, không viết theo story và không đợi mọi story của yêu cầu xong.

Xác định intent và việc của người dùng từ tham số lệnh; thiếu thì hỏi. Việc của người dùng lấy từ cột Việc của người dùng trong bảng Danh sách story của `inception/story-breakdown/stories.md`. Mọi story Hoàn thành hoặc Một phần của việc đó phải đã phát hành, ghi ở bảng Story trong `state.md` qua `/story-status`; chưa thì dừng và nói story nào còn thiếu.

## Nguồn
Theo thứ tự tin cậy:
1. Sản phẩm đang chạy: thao tác thật, câu thông báo thật, chụp qua Playwright khi có.
2. Artifact AWS của các intent liên quan ở repo code, khi đường dẫn được ghi trong `domain.md` mục 2 như một nguồn sống: user story, tiêu chí chấp nhận, mockup. Đây là nơi có luồng chi tiết, validate, thông báo.
3. Story Brief: mục đích, business rule, điều kiện nghiệm thu.
4. KB cho cách các module liên quan đang được mô tả; template `engine/templates/user-guide.md`; `domain.md` mục 4 phần User Guide cho nơi lưu tài liệu người dùng và các đối tượng người dùng.

Nguồn lệch nhau thì theo sản phẩm đang chạy, và báo PO chỗ lệch với brief.

## Nơi User Guide sống
Bản chính thức nằm trong intent, ở `user-guide/`. Nơi lưu tài liệu người dùng của sản phẩm và các đối tượng người dùng ghi ở `domain.md` mục 4 phần User Guide; chép sang đó và đổi sang cú pháp của công cụ tài liệu là việc của repo sản phẩm. Tính năng chạm nhiều đối tượng thì mỗi đối tượng một bài riêng, hậu tố theo đối tượng; người dùng cuối và người vận hành cần thông tin khác nhau.

## Cấu trúc bài viết
Theo template `engine/templates/user-guide.md`, Markdown thuần, không gắn với công cụ tài liệu nào: 1. Thông tin chung gồm Dành cho, Đường dẫn, Module chính, Module liên quan, điều kiện trước khi bắt đầu · 2. Các bước thực hiện, một hành động mỗi bước · 3. Lưu ý và quy tắc nghiệp vụ · 4. Lỗi thường gặp và cách xử lý. Module liên quan bắt buộc: thiếu nó thì KB không dựng được quan hệ chéo và Impact Analysis bỏ sót đúng vùng dày quan hệ nhất. Mỗi bài trả lời một việc người dùng cần làm, theo cách viết hướng dẫn tác vụ của ISO/IEC/IEEE 26514.

## Chuyển nguồn sang User Guide
| Nguồn | User Guide |
|---|---|
| Luồng nghiệp vụ của brief, chi tiết theo user story của AWS và thao tác thật | Mục 2, các bước thực hiện |
| Điều kiện trước khi dùng: quyền, dữ liệu cần có | Mục 1, điều kiện trước khi bắt đầu |
| Business rule của brief | Mục 3, lưu ý và quy tắc nghiệp vụ |
| Validate, thông báo lỗi trong tiêu chí chấp nhận của AWS và trên sản phẩm | Mục 4, lỗi thường gặp |
| Kết quả trong tiêu chí chấp nhận của AWS và điều kiện nghiệm thu của brief | Mục 2, kết quả của từng thao tác |
| Ngoài phạm vi | Không đưa vào |
| Nhánh của luồng | Mục 4 nếu là tình huống người dùng gặp thật |
| Chuyển đổi trong Impact Matrix: mốc dữ liệu, thứ tự bật | Mục 3 nếu người dùng cần biết, ví dụ báo cáo chỉ có dữ liệu từ ngày bật |

Đổi giọng: brief và artifact AWS viết cho người làm, User Guide viết cho người dùng cuối; ví dụ đổi giọng của domain ở `domain.md` mục 4 phần User Guide. Bỏ hết tên bảng, tên field kỹ thuật, endpoint, mã rule, mã story.

## Ảnh màn hình
Có Playwright MCP: chạy headless, viewport 1920×1080, đăng nhập bằng tài khoản test PO cung cấp, chụp theo từng bước của mục 2, lưu về `user-guide/screenshots/` trong intent với tên `NN-<role>-<mô-tả-ngắn>.png`, kiểm ảnh đạt khoảng 1920px và layout giống desktop thật. Ảnh trong thư mục tạm của Playwright không phải output. Không có Playwright hoặc PO gõ `skip-screenshot`: chèn `<!-- ẢNH: mô tả cảnh cần chụp -->` và liệt kê ảnh còn thiếu vào `user-guide/pending-screenshots.md`.

## Output
`user-guide/<việc của người dùng>-<role>.md` trong intent. Việc đã có bài, do story sau làm thêm, thì cập nhật bài đó thay vì viết bài mới. Tự kiểm theo `engine/verification/generate-user-guide.md`.

## Sau khi viết xong
1. Trình PO review. Duyệt xong hỏi có đưa vào repo tài liệu tương ứng không.
2. Ghi dòng Log vào `state.md` của intent. KB không cập nhật ở bước này; KB đã cập nhật theo từng story qua `/story-status`. Thấy KB lệch sản phẩm thật khi viết thì sửa KB theo `engine/standards/domain-kb.md` mục 5 bước 4.
