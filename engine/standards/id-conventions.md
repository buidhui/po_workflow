# Quy ước mã

Mã PO cấp đi từ danh sách story sang story trên Jira và intent AWS AI-DLC của từng story, nên phải duy nhất trong toàn công ty và không bao giờ đánh lại. Bên trong mỗi intent, AWS tự đánh mã của nó cho yêu cầu, user story, tiêu chí chấp nhận, Unit; repo này không cấp các mã đó, theo ADR 0005. Cách mã xuất hiện ở tên file, nhánh, commit và artifact AWS ở `naming-conventions.md`.

## Mã sản phẩm

`<SP>` là mã sản phẩm, đặt khi dựng domain pack và ghi ở khoá `code` trong frontmatter của `domain/domain.md`. Không ghi cứng trong engine. Domain đang cài dùng mã ghi trong file đó.

## Bảng mã

| Đối tượng | Mẫu | Ví dụ | Ai cấp | Ở đâu |
|---|---|---|---|---|
| Tính năng | `<SP>-F<NNN>` | `APP-F012` | PO, khi tạo intent, bằng `po-tools.py feature-id` | `intent.md`, `stories.md`, nhãn của mọi story trên Jira |
| Story | `<tính năng>-ST<n>` | `APP-F012-ST1` | PO, nháp ở 1.4, chốt ở 2.4 | Mã và nhãn của story trên Jira; tên file brief; intent AWS của story |
| Rule mới của yêu cầu | `BR-<tính năng>-<n>` | `BR-APP-F012-1` | PO, ở 2.4 | Brief của mọi story dùng rule; KB sau khi story gốc merge, khi đó nhận thêm mã `BR-<MODULE>-NN` |
| Rule đã có trong hệ thống | `BR-<MODULE>-NN` | `BR-AUTH-03` | Người giữ KB, theo `domain-kb.md` | KB; brief trích nguyên văn kèm mã |
| Nhánh code | `<loại>/<key Jira>-<mô tả>` | `feat/APP-123-khoa-tai-khoan` | Phía phát triển | Git, theo `naming-conventions.md` |

## Mã ngắn trong tài liệu của intent

Artifact của intent dùng mã ngắn cho dễ đọc. Đầu `stories.md` ghi mã tính năng. Quy đổi là cơ học:

| Mã ngắn trong tài liệu của `APP-F012` | Mã đầy đủ |
|---|---|
| `ST1` | `APP-F012-ST1` |
| `BR1` | `BR-APP-F012-1` |

`po-tools.py stories --write` đổi mã khi sinh file brief, Story List và kế hoạch Jira. Không đổi tay. Từ file brief trở đi, mọi bên chỉ dùng mã đầy đủ.

Mã nội bộ của PO không đi ra ngoài: `O<n>` mục tiêu, `S<n>` hạng mục In scope, `OQ<n>`, `DEC<n>`, `RK<n>`, `CR<n>`, `Q<n>`. Brief viết nội dung của mục tiêu và phạm vi bằng lời, không dùng các mã này.

## Luật không đánh lại

- Mã đã cấp không đổi, không dùng lại, kể cả khi mục bị xoá. Bỏ một story thì giữ dòng ở bảng Danh sách story, ô Tên ghi 'bỏ', kèm CR. `po-tools.py check` và `approve` so mã với bản duyệt gần nhất trong `archive/`: mã của bản trước không còn trong bản mới thì approve chặn, trừ khi PO quyết riêng từng mã; story giữ mã mà đổi tên hẳn thì check cảnh báo có thể đã dùng lại mã.
- Tách một story: story cũ giữ mã; phần tách ra nhận số mới. Story đang chạy trong AWS khi bị tách thì intent đang chạy giữ mã cũ.
- Gộp hai story: story còn lại giữ mã; story bị gộp giữ dòng, ô Tên ghi "gộp vào ST<n>".
- Rule mới bỏ thì giữ dòng ở mục Rule mới, ô Nội dung ghi 'bỏ'.
- Cấp số tính năng: script lấy số lớn nhất đã có cộng một. Hai PO cấp cùng lúc trên hai nhánh có thể trùng số; `po-tools.py status` và `doctor` báo trùng ngay sau khi gộp nhánh, PO đến sau đổi số trước khi bàn giao.

## Mã trong tài liệu của PO, theo loại yêu cầu của BABOK 2.3

| Loại | Mã ngắn | Ở đâu | Đi ra ngoài PO? |
|---|---|---|---|
| Nghiệp vụ | `O<n>` mục tiêu | intent-statement | Không; brief viết nội dung |
| Phạm vi | `S<n>` hạng mục In scope | scope-document | Không |
| Phạm vi, đơn vị giao | `ST<n>` story | scope-document nháp, stories | Có, mã đầy đủ |
| Rule nghiệp vụ mới | `BR<n>` | stories mục Rule mới và brief | Có, mã đầy đủ |
| Rủi ro | `RK<n>` | `decisions.md` mục Rủi ro | Không |

Yêu cầu của các bên, yêu cầu chức năng, phi chức năng và tiêu chí chấp nhận do AWS viết trong từng intent.

## Truy vết

```
O (mục tiêu) → S (hạng mục In scope) → ST (story) → intent AWS của story
                                       BR (rule mới) → các story dùng rule
```

Trong repo này `po-tools.py trace` kiểm chuỗi trên. Từ intent AWS trở đi, truy vết theo mã đầy đủ của story: nhãn intent AWS chứa mã story, AWS đánh mã yêu cầu và tiêu chí chấp nhận của nó, theo `naming-conventions.md` mục 6.

## Khi team dùng AWS AI-DLC hoặc công cụ spec khác

AI-DLC, Spec Kit, Kiro, OpenSpec đánh mã riêng trong từng intent hoặc spec, ví dụ `BR1.1` trong `rules.md` của AI-DLC, cùng dạng với mã ngắn `BR1` ở đây nhưng khác nghĩa. Dòng nào có mã riêng của công cụ mà bắt nguồn từ rule mới của PO thì ghi mã đầy đủ trong ngoặc ngay sau, như `BR1.1 (BR-APP-F012-1)`.
