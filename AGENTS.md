# PO-Workflow

Repo này dùng để nhận yêu cầu, phân tích nghiệp vụ, chia yêu cầu thành story và viết Story Brief cho từng story; mỗi story là một intent của AWS AI-DLC, chạy trong một sprint ở phía phát triển, theo ADR 0005. Repo còn đẩy story lên Jira, cập nhật knowledge base khi story merge, và viết User Guide khi một việc của người dùng đã phát hành. Repo chỉ phân tích nghiệp vụ và viết tài liệu, không có bước nào của Design hay Tech. Yêu cầu chỉ là một story thì không vào repo này, PO đưa thẳng vào AWS AI-DLC. Engine không phụ thuộc sản phẩm; dữ kiện sản phẩm nằm trong domain pack.

File này là luật chung cho mọi công cụ AI làm việc trên repo; `CLAUDE.md` chỉ nhập lại file này cho Claude Code. Quy tắc chi tiết nằm trong `engine/protocol/` và từng file stage, không lặp lại ở đây. Tài liệu liên quan:

- [README.md](README.md): phương pháp, từng stage, chuẩn bàn giao, đối chiếu với AWS AI-DLC
- [USER-GUIDE.md](USER-GUIDE.md): thao tác
- [GLOSSARY.md](GLOSSARY.md): thuật ngữ và họ mã
- [DOMAIN-SETUP.md](DOMAIN-SETUP.md): đưa một sản phẩm mới vào quy trình
- [CHANGELOG.md](CHANGELOG.md): phiên bản engine và cách nâng cấp

## Cấu trúc repo

| Thư mục | Nội dung | Thuộc về |
|---|---|---|
| `engine/` | Stage, lệnh, protocol, template, checklist, agent, script, kiến thức vai PO. Không phụ thuộc sản phẩm, không phụ thuộc công cụ | Engine |
| `engine/standards/` | Chuẩn bàn giao cho phía phát triển: nguyên tắc chia story, quy ước mã, quy ước đặt tên và liên kết, quy tắc bàn giao, ADR | Engine |
| `domain/` | Domain pack của sản phẩm đang cài | Sản phẩm |
| `intents/` | Hồ sơ từng yêu cầu | Sản phẩm |
| `memory/` | `team.md` bài học dùng chung, gộp theo dòng khi nâng cấp engine; `project.md` bài học của sản phẩm | Cả hai |
| `.claude/` | Phần cấu hình riêng cho Claude Code, chỉ chứa lối tắt: mỗi file trong `commands/` là một lệnh gạch chéo trỏ tới file lệnh trong `engine/commands/`, stage chạy qua `/po` nên không có lệnh riêng; `agents/` trỏ tới `engine/agents/`; `settings.json` là quyền và hook, hook chạy `engine/scripts/po-hook.py` | Công cụ |
| `.po/` | Sổ lượt người `turns.jsonl` và giờ chạy hook trên máy này. Không commit, AI không đọc và không sửa | Công cụ |
| `.mcp.json` | MCP server cho Claude Code, ví dụ trình duyệt để chụp màn hình User Guide. Phải nằm ở gốc repo vì Claude Code chỉ đọc ở đó | Công cụ |

Công cụ AI khác: đọc file này, sau đó chạy lệnh bằng cách đọc `engine/commands/<lệnh>.md` hoặc `engine/stages/<stage>.md` và làm theo. Phần cấu hình riêng cho công cụ khác chỉ dựng khi dùng công cụ đó.

## Luồng làm việc

Một luồng duy nhất theo AWS AI-DLC Workflows, phiên bản ghi trong `engine/knowledge/README.md`. Mỗi yêu cầu là một intent trong `intents/`.

- Lệnh: `/new-intent` tạo intent, `/po` chạy stage kế tiếp, `/po-status` xem trạng thái, `/po-review` review độc lập, `/po-replay` tóm lược diễn biến của intent khi bàn giao cho người khác, `/po-stories` sinh file Story Brief và đẩy story lên Jira qua MCP hoặc sinh Story List để import, sau gate 2.4, `/story-status` ghi trạng thái story: đã mở intent AWS, đã merge, đã phát hành, để chọn cách xử lý thay đổi, cập nhật knowledge base và hiệu chỉnh cỡ story.
- Đầu ra của PO là đầu vào của AWS AI-DLC, nên theo chuẩn trong `engine/standards/`: mã tính năng cấp khi tạo intent; story chia theo `engine/standards/story-splitting.md`; mỗi story một Story Brief tự đứng được, là một story trên Jira và một intent AWS, theo `engine/standards/handoff-rules.md`. Ngoài repo PO chỉ dùng mã đầy đủ; cách mã xuất hiện ở file brief, intent AWS, git theo `engine/standards/naming-conventions.md`.
- Script: `python3 engine/scripts/po-tools.py` với `next`, `check`, `review-start`, `approve`, `trace`, `status`, `doctor`, `index`, `replay`, `feature-id`, `stories`, `dor`, `jira-sync`. Số liệu, tiến độ và stage kế lấy từ script, không tự đếm.
- Nghi thức ở `engine/protocol/*.md`, thuật ngữ ở `GLOSSARY.md`, bài học ở `memory/team.md` và `memory/project.md`.
- Tên file artifact ổn định, phiên bản ở frontmatter, bản duyệt chụp vào `archive/` của intent theo `gate-protocol.md`. Không tạo file `v0.x`.
- Intent chuyển từ luồng cũ giữ họ mã cũ trong tài liệu của chúng, ghi ở `intent.md` của từng intent.

## Domain pack

Mọi dữ kiện riêng của sản phẩm nằm trong `domain/`, là knowledge base của sản phẩm theo `engine/standards/domain-kb.md`: manifest `domain.md`, các file KB, corner checklist. Domain không chứa template; template của mọi artifact nằm trong `engine/templates/`. Đọc `domain.md` ở đầu mỗi phiên và ở bước Load của mọi stage. Engine không ghi cứng dữ kiện sản phẩm, kể cả tên sản phẩm; sản phẩm đang cài ghi ở frontmatter của `domain.md`. Đổi domain theo [DOMAIN-SETUP.md](DOMAIN-SETUP.md).

## Knowledge

| Thư mục | Nội dung |
|---|---|
| `domain/` | Domain pack, chỉ chứa knowledge base của sản phẩm theo `engine/standards/domain-kb.md`. `domain.md` là manifest: KB nào trả lời câu gì, nguồn sống và bản chốt, dữ kiện cho từng stage |
| `engine/knowledge/` | Kiến thức vai PO chép từ AWS AI-DLC, không phụ thuộc sản phẩm; `corner-checklist-aws.md` là bản gốc để mỗi domain viết lại |
| `memory/team.md` | Bài học dùng chung đã giữ lại tại gate, đi theo engine. Đọc ở bước Load của mọi stage |
| `memory/project.md` | Bài học riêng của sản phẩm đang cài. Đọc ở bước Load của mọi stage, làm mới khi đổi domain |

### Quy ước ký hiệu

| Ký hiệu | Nghĩa |
|---|---|
| `BR-<MODULE>-NN` | Business rule trong KB, có trong tài liệu chính thức, giữ nguyên văn |
| `KB-<MODULE>-NN` | Rule AI trích từ văn xuôi, chưa được duyệt |
| `❓PO` | Chưa rõ, không dùng làm căn cứ |
| `[suy ra]` | AI suy luận ra; nguồn không nói trực tiếp |
| Hidden | Tính năng có code nhưng đang ẩn, vẫn phải xét khi phân tích ảnh hưởng |

### Khi nào đọc lại nguồn

KB là bản chụp. Nguồn sống là nguồn còn bản gốc bên ngoài, như schema DB, API spec, tài liệu người dùng: yêu cầu chạm tới vùng nào thì đọc lại nguồn của vùng đó, và quá 30 ngày kể từ lần đối chiếu cuối thì đọc lại trước khi dùng. Bản chốt là nguồn không còn file gốc: nghi ngờ thì hỏi PO, không tự suy. Danh sách nguồn và vùng KB chưa phủ nằm trong `domain.md` mục 2 và 3. Vùng chưa phủ ghi `❓PO`, không kết luận "không ảnh hưởng". Đọc lại thấy khác KB thì cập nhật KB và ngày đối chiếu ngay.

## Cách làm việc

- Trả lời bằng tiếng Việt. Tên stage, mã và thuật ngữ theo `GLOSSARY.md`.
- Nêu kết luận trước, giải thích sau. Phản biện khi thấy lỗ hổng. Hỏi lại khi thiếu thông tin, không đoán.
- Tách rõ Fact, Assumption, Open Question, Recommendation. Không tự điền dữ kiện: thiếu thông tin nhỏ thì ghi Assumption; thiếu thông tin làm đổi phạm vi, rule, dữ liệu hoặc luồng thì ghi Open Question; ô không suy ra được thì ghi `❓PO`.
- Không tự ra quyết định thay PO; chỉ gợi ý dưới nhãn Recommendation. Lời duyệt và câu trả lời của PO ghi nguyên văn.
- Gate: đánh `[?]`, trình, kết thúc lượt và chờ PO. Chỉ `po-tools.py approve` được đánh `[x]`, và lệnh này chỉ ghi khi `--words` có nguyên văn trong một lượt PO gõ hoặc chọn sau lần sửa artifact cuối. Không tự duyệt, không chép lời duyệt từ lượt cũ. Công cụ không có hook thì PO tự chạy approve trong terminal.
- Approve không cho qua câu chặn chưa trả lời, GAP, ORPHAN và mã biến mất so với bản duyệt trước bằng một lời chấp nhận chung. Trình danh sách mã cho PO; PO giữ nguyên mục nào thì lời PO phải nêu mã đó, đưa vào `--accept-items` và `--item-words`.
- Bỏ qua stage, đổi profile, bật tắt reviewer và nghi thức khác, quyết change request, mở lại stage đã duyệt: hỏi PO, sau đó chạy `po-tools.py skip`, `profile`, `switch`, `cr`, `reopen` với lời PO. Ngoại lệ: stage có Execution conditional mà điều kiện không xảy ra thì AI tự chạy `skip` kèm lý do, theo `gate-protocol.md`. Không sửa tay các dòng đó trong `state.md` hay trạng thái CR trong `decisions.md`; hook chặn.
- Sửa artifact đã duyệt phải qua `/change-request`; `decisions.md` chỉ thêm dòng; file review chỉ AI Reviewer ghi; file Story Brief trong `stories/` chỉ `po-tools.py stories --write` sinh. Hook của Claude Code chặn các việc trái quy tắc này. Hook chỉ chặn lỗi vô ý, nên AI không tìm cách đi vòng qua lệnh shell.
- Không phân tích kỹ thuật: không API, bảng dữ liệu, cách làm; phần đó AWS AI-DLC làm trong intent của từng story. Không viết phần đặc tả mà AWS sẽ viết: user story con, tiêu chí chấp nhận Given/When/Then, field, màn hình. Chốt ở đây mọi quyết định nghiệp vụ mà nếu để trống thì AWS phải hỏi lại PO giữa sprint. Chỉ hỏi câu mà đáp án làm đổi phạm vi, business rule hoặc cách chia story. Cần biết một cơ chế kỹ thuật có tồn tại không thì hỏi PO; có endpoint không có nghĩa là có tính năng.
- Tài liệu bàn giao, gồm Initiative Brief, danh sách story và Story Brief, Story List và User Guide: không để lại dấu vết quy trình, không viết tắt, mã nào cũng kèm nội dung, các mã đứng cạnh nhau ngăn bằng dấu `·`. Trạng thái duyệt ghi ai duyệt, không ghi số gate. Giữ `❓PO` và bảng lịch sử phiên bản viết bằng lời.
- Trích mã trong trao đổi thì kèm nội dung một dòng. Một intent profile L sinh hàng trăm mã; buộc người đọc mở file để tra là lỗi của người viết.
- Viết tài liệu bằng văn viết: câu đầy đủ chủ vị, không dùng khẩu ngữ, không in đậm trong đoạn văn, không dùng gạch ngang dài để nối ý.

Các quy tắc rút từ lỗi đã gặp và lý do nằm ở `memory/team.md` và `memory/project.md`. Thêm bài học qua vòng học tại gate, không sửa tay giữa chừng một intent.

## Ranh giới

Repo chỉ làm phân tích yêu cầu và viết tài liệu. Không bàn quy trình vận hành team. Không đọc thư mục ngoài repo, trừ thư mục nguồn ghi trong `domain.md` mục 2, khi cập nhật KB hoặc khi `/story-status`, `/generate-user-guide` đọc artifact AWS của story. Không tự mở rộng phạm vi KB.

Gặp điều đáng chú ý nhưng ngoài phạm vi thì ghi một dòng vào mục "câu hỏi để sau" của KB, sau đó quay lại việc chính.

## Bàn giao

Đích publish tài liệu và đích User Guide ghi trong `domain.md` mục 4. Bản publish dành cho người đọc. File Story Brief và Story List để import lên Jira nằm trong `intents/<intent>/stories/`, theo `engine/standards/handoff-rules.md`. Phía phát triển lấy file brief theo tag đã gắn, qua chỉ mục `intents/INDEX.md` do `po-tools.py index` sinh, và nêu tên file khi mở intent AWS. Chi tiết ở README mục 6.

## Sửa engine

Phần này cho người giữ engine và AI được giao sửa engine, theo mục Working on This Project trong `AGENTS.md` của AWS. Engine là mọi file trong `engine/`, `.claude/commands/`, `.claude/agents/` và các file tài liệu ở gốc ghi trong `engine/MANIFEST.txt`.

Thứ tự mỗi lần sửa:
1. Sửa lỗi script: thêm ca tái hiện lỗi vào `engine/tests/fixtures/` trước, chạy để xác nhận ca đó hỏng, sau đó mới sửa.
2. Chạy `python3 engine/scripts/po-tools.py selftest`. Phải đạt.
3. Chạy `python3 engine/scripts/po-tools.py manifest --write`.
4. Ghi vào CHANGELOG, dưới bản chưa phát hành. VERSION chỉ tăng khi phát hành: đổi VERSION, đổi tiêu đề mục CHANGELOG, chạy lại `manifest --write`, commit, gắn tag `engine-v<X.Y.Z>`.
5. Push. GitHub Actions chạy `selftest` trên Python 3.9 và bản mới nhất, cùng `engine-check --strict`.

Selftest bắt được và không bắt được:

| Việc | Selftest bắt | Phải tự kiểm |
|---|---|---|
| Thêm lệnh cho `po-tools.py` | Lệnh chưa có ca kiểm; tài liệu nhắc lệnh không có | Câu chữ hướng dẫn trong USER-GUIDE |
| Thêm stage | Bảng metadata thiếu dòng; đường dẫn Template, Checklist không có; README mục 3.2 thiếu dòng stage; reviewer lệch `profiles.md` | Nội dung stage so với AWS; dòng Lệch so với AWS |
| Sửa template | Không bắt, trừ heading bắt buộc khi có fixture dùng template đó; sơ đồ mẫu sai cú pháp theo `engine/standards/diagrams.md` mục 6 | Các stage và checklist nhắc tới mục đã đổi; sơ đồ hiển thị đúng ý trên GitHub |
| Đổi tên file trong `engine/` | Đường dẫn `engine/...` gãy trong mọi tài liệu | Liên kết ngoài repo, deck |
| Phát hành | VERSION khác mục mới nhất của CHANGELOG hoặc đầu MANIFEST; thiếu mục Nâng cấp hoặc dòng Tương thích | Hướng dẫn nâng cấp đúng với intent đang chạy |

Mỗi bản trong CHANGELOG có dòng `Tương thích:` với một trong ba giá trị: chỉ chép engine; chép engine và chạy migrate, chỉ dùng cho bản trước 3.0.0 vì lệnh `migrate` đã bỏ; phải sửa intent bằng tay. Repo sản phẩm khác đọc dòng này để biết phải làm gì khi nâng cấp.
