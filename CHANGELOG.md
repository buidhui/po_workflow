# Changelog

Phiên bản của engine PO-Workflow. Số phiên bản ở file `VERSION`. Mỗi bản có dòng Tương thích với một trong ba giá trị: chỉ chép engine; chép engine và chạy migrate; phải sửa intent bằng tay. Mỗi bản có mục Nâng cấp nói rõ intent đang làm dở được xử lý như thế nào. VERSION chỉ tăng khi phát hành, kèm tag `engine-v<X.Y.Z>`; `po-tools.py selftest` kiểm VERSION khớp mục mới nhất ở đây. Repo của sản phẩm khác nhận bản mới theo 3 bước: chạy `python3 engine/scripts/po-tools.py engine-check` để biết file engine nào đã bị sửa tay; chép đè các file có trong `engine/MANIFEST.txt`; gộp `memory/team.md` theo dòng, giữ bài học của cả hai bên, không chép đè. `memory/project.md`, `domain/` và `intents/` giữ nguyên.

## [3.0.2] - 2026-12-02

Sửa kiểm lệch đầu vào của `status` và cách `approve` ghi `inputs:`, theo báo lỗi từ repo sản phẩm.

Tương thích: chỉ chép engine.

### Sửa lỗi script
- Kiểm số 9 của `status` báo artifact dựng từ bản đầu vào cũ gợi ý "ghi DEC giữ nguyên" nhưng không đọc `decisions.md`, nên cảnh báo còn mãi sau khi PO đã quyết. Nay DEC có cụm `giữ nguyên <artifact> với <đầu vào>@<bản mới>` ở cột Quyết định làm `status` thôi báo, tới khi đầu vào lên bản sau nữa; gợi ý xử lý in sẵn cụm cần ghi.
- Hai artifact sửa trong cùng một change request hay cùng gate chung: artifact sau vẫn ghi đầu vào bản cũ vì lúc sửa chưa biết số bản, nên `status` báo lệch dù nội dung đã khớp. Nay `approve` nâng `inputs:` lên bản đã duyệt của đầu vào khi đầu vào được duyệt sau lần sửa cuối của artifact đang duyệt. Đầu vào duyệt trước đó thì giữ nguyên để `status` còn báo.
- Kiểm phát hành của `selftest` lỗi khi CHANGELOG có mục chưa phát hành.
- Fixture mới `input-drift`.

### Nâng cấp
Intent đang có cảnh báo số 9 đã được PO quyết giữ nguyên: thêm một DEC mới theo cụm trên, vì DEC cũ viết tự do không được đọc. Artifact có `inputs:` cũ do duyệt cùng lượt với đầu vào: sửa `inputs:` qua change request, hoặc ghi DEC giữ nguyên.

## [3.0.1] - 2026-12-02

Sửa lỗi sau rà soát độc lập engine 3.0.0: 13 lỗi script và các chỗ tài liệu mâu thuẫn hoặc còn sót luồng cũ.

Tương thích: chỉ chép engine.

### Sửa lỗi script
- Tên story hoặc nội dung rule bắt đầu bằng chữ "Bỏ", như "Bỏ theo dõi khoá học", bị hiểu là story, rule đã bỏ. Nay chỉ ô Tên của story, ô Nội dung của rule ghi đúng "bỏ" hoặc "gộp vào ST<n>", có thể kèm lý do sau dấu phẩy, mới là bỏ.
- Đổi mã ngắn sang mã đầy đủ bỏ sót mã ở cuối câu như "BR1." và trong khoảng mã như "ST1-ST2". Mã KB, mã AWS `BR1.1` và mã đầy đủ đã có vẫn giữ nguyên.
- Bảng Danh sách story đọc từ tiêu đề cấp 1 tới hết file, nên bảng Kiểm cỡ và bảng trong brief bị đọc như danh sách story. Nay đọc theo đúng mục cấp 2; story ở bảng Kiểm cỡ mà không có trong danh sách được báo.
- Tiêu chí T2, T3, T9 ghi ở bảng Kiểm cỡ khớp nhầm vào chữ ST2, ST3, ST9.
- `check` chỉ bắt phụ thuộc vòng giữa hai story; nay bắt vòng bất kỳ độ dài.
- Phụ thuộc vào story đã bỏ hoặc không có không bị báo: nay `check` cảnh báo, `dor` chưa đạt, file brief và kế hoạch Jira bỏ story đó khỏi dòng phải merge trước.
- Nâng phiên bản danh sách story mà brief không đổi làm mọi story bị coi là đổi, ở Story List và kế hoạch Jira. Nay so phần thân brief, không so dòng tham chiếu.
- Hai hàm `code_key` trùng tên làm stage 2.4 xếp trước 2.31, gồm ở dòng Current sau khi nhận change request mở lại hai stage. Nay một hàm cho cả mã stage và mã có tiền tố.
- Mọi chữ "chặn" trong mục Câu hỏi còn mở bị coi là câu chặn. Nay chỉ câu ghi `(chặn)` hoặc "Chặn: có".
- Mã O, S trong sơ đồ của brief bị báo như mã lọt ra ngoài; số dòng của cảnh báo rule trong brief lệch một.
- Hook bỏ sót `stories --write` viết theo thứ tự tham số khác, và không chặn sửa file brief bằng lệnh shell.
- `jira-sync --record`, `--remote` crash với JSON không phải object; `doctor` không nhận `sprint_weeks: 2 tuần`; `stories --story S2` nhận nhầm là ST2; tiêu đề `## ST1` không có dấu ngăn và rule dạng danh sách số không đọc được.
- Fixture mới `stories-edge`; thêm ca hook vào `good`.

### Trạng thái story và hiệu chỉnh cỡ, theo ADR 0005 mục bổ sung ngày 2026-12-02
- Lệnh `/story-done` đổi tên thành `/story-status`, nhận ba trạng thái: `started` khi phía phát triển mở intent AWS, ghi nhãn intent và ngày bắt đầu; `merged`; `released`. `/po-stories` tạo bảng Story trong `state.md`, mỗi story một dòng, trạng thái `chưa mở`.
- `/change-request` đọc trạng thái story để chọn cách xử lý: chưa mở thì sửa brief; started thì PO trả lời trong intent AWS; đã merge thì là yêu cầu mới.
- Khi story merge, lệnh ghi số sprint thực tế và số câu AWS hỏi lại PO. Story vượt một sprint hoặc xong trong chưa tới nửa sprint thì hỏi PO có ghi lại không; PO đồng ý thì ghi ngay vào `memory/project.md` mục Cỡ story, không chờ gate. Trước đó vòng hiệu chỉnh cần gate nên không chạy được sau 2.4.

### Sửa tài liệu
- Bỏ dấu hiệu "thời gian kế hoạch nhiều sprint" khỏi profile L, vì hai story đã cần từ hai sprint nên mọi intent sẽ thành L. Thiếu dữ kiện để kết luận một story thì hỏi PO trước khi tạo intent.
- Rule mới khi story gốc merge nhận thêm mã KB, giữ kèm mã đầy đủ. `/story-done` nhắc đồng bộ KB sang space AWS. `/po-stories` ghi tính năng Planned vào KB lần đầu sinh brief.
- Khi tách story đang chạy trong AWS, phía phát triển nạp lại brief theo tag mới vào intent đang chạy.
- Template `memory.md` và Related Features Map bỏ phần còn theo luồng cũ: nhật ký đưa ra tại gate, endpoint, API, NFR.
- AI Reviewer có tiêu chí riêng cho intent statement và scope document, không dùng câu hỏi của story.
- Corner checklist được quét ở 2.31 bước 3c và ở 2.4.
- `/new-domain` hỏi nhịp sprint và repo AWS; nhãn người trả lời câu hỏi bỏ Design, Tech, QA.
- Ngoại lệ một stage một lượt cho gate chung 1.1 và 1.4 của profile M. Ví dụ chia story không tự cắt phạm vi. Hướng dẫn nâng cấp 3.0.0 làm theo được với hook.
- Các chỗ còn sót: profile S, tham chiếu mục sai, AGENTS.md về giá trị Tương thích, đọc artifact AWS ngoài repo, bỏ qua stage có điều kiện.

### Nâng cấp
- Chép engine. Intent đã qua gate 2.4 trên bản 3.0.0: thêm bảng Story vào `state.md` theo template mới, mỗi story một dòng, ghi trạng thái hiện tại bằng `/story-status`. Story đã ghi bỏ bằng câu khác "bỏ" hoặc "gộp vào ST<n>" ở ô Tên thì sửa lại ô đó qua change request. Câu hỏi còn mở còn chặn thì ghi thêm `(chặn)`.

## [3.0.0] - 2026-12-01

Đổi luồng làm việc theo ADR 0005: repo chỉ phân tích nghiệp vụ và chia một yêu cầu thành các story; mỗi story có một Story Brief, là đầu vào của một intent AWS AI-DLC chạy trong một sprint ở phía phát triển. Bỏ PRD, Design Alignment và mọi bước của Design, Tech. Kèm đối chiếu với AWS AI-DLC Workflows 2.11.5.

Tương thích: phải sửa intent bằng tay.

### Luồng mới
- Stage còn lại: 1.1 Intent Capture & Framing, 1.2 Market Research, 1.4 Scope Definition, 1.7 Approval & Handoff, 2.31 Impact Analysis chỉ phần nghiệp vụ, 2.32 Solution Options chỉ phương án nghiệp vụ, 2.4 Story Breakdown. Bỏ 2.3 Requirements Analysis, 2.42 PRD Generation, 2.43 Design Alignment cùng template `requirements.md`, `prd.md`, `decision-brief.md`, `ux-design.md`, `tech-design.md`, `test-design.md` và checklist đi kèm.
- 2.4 Story Breakdown thay 2.4 User Stories: chia story theo `engine/standards/story-splitting.md` viết lại, với tiêu chí trần T1 tới T9, tiêu chí sàn S1 tới S5, tiêu chí bắt buộc; thời gian kế hoạch chỉ dùng để kiểm số story so với số sprint được cấp. Artifact `stories.md` gồm bảng Danh sách story, bảng Kiểm cỡ, bảng Rule mới và mỗi story một Story Brief mười mục, tự đứng được, không có file tổng quan dùng chung.
- Profile còn M và L. Bỏ profile S: yêu cầu chỉ là một story thì `/new-intent` không tạo intent, PO đưa thẳng vào AWS AI-DLC. Tiêu chí chọn profile chỉ còn dấu hiệu nghiệp vụ.
- Unit đổi thành story, mã `ST<n>`, mã đầy đủ `<tính năng>-ST<n>`; rule mới mã `BR<n>`, đầy đủ `BR-<tính năng>-<n>`. Bỏ mã FR, NFR, US, AC, SCR, TR, SC. Truy vết rút còn mục tiêu O, hạng mục In scope S, story ST, cộng kiểm rule mới có story gốc đứng trước mọi story dùng nó.
- Impact Matrix còn 10 vùng nghiệp vụ, bỏ API, NFR kỹ thuật và câu tenant về bảng dữ liệu; phát hiện chảy vào brief thay vì FR.
- Lệnh mới `/story-done`: story merge thì cập nhật KB theo story, trạng thái Hidden; phát hành thì Active; xét việc của người dùng nào đã đủ để viết User Guide. KB không ghi rule của story chưa merge.
- `/generate-user-guide` viết theo việc của người dùng, khi mọi story của việc đó đã phát hành; nguồn là sản phẩm đang chạy, artifact AWS của các intent và Story Brief. `/po-evaluate` đo theo mục tiêu `O<n>` của Intent Statement.
- `/change-request` có ba điểm vào mới ở 2.4: tách story khi AWS Units Generation cho thấy story vượt sprint; quyết định trong một intent AWS chạm story chưa bắt đầu; rule, story, nội dung brief.
- `domain.md` có khoá `sprint_weeks`, dòng nhịp làm việc và AWS AI-DLC ở mục 1, nguồn sống là artifact AWS ở mục 2. `state.md` có bảng Story.
- Chuẩn viết lại: `handoff-rules.md`, `id-conventions.md`, `naming-conventions.md`, `story-splitting.md`, `domain-kb.md` mục 5, `diagrams.md`. ADR 0003, 0004 và một phần ADR 0002 được thay bằng ADR 0005.
- AI Reviewer chấm danh sách story và Story Brief thay cho requirements, user stories, PRD, Decision Brief.

### Script
- `po-tools.py check` của 2.4: bảng Danh sách story khớp các mục `## ST<n>`, brief đủ mười mục, rule mới trích đúng nguyên văn, mã O, S lọt vào brief, phụ thuộc hai chiều, dấu hiệu T2, T3, T9, thiếu dòng Kiểm cỡ, thiếu ưu tiên, thiếu việc của người dùng, frontmatter feature.
- `trace` truy vết O, S, ST, BR; `--write` ghi `inception/story-breakdown/traceability.md` và phase check Inception.
- `stories --write` sinh `stories/<tính năng>-ST<n>.md` làm đầu vào cho intent AWS, mã đầy đủ, kèm dòng bản danh sách story và người duyệt; và `stories/story-list-v<phiên bản>.csv`. Tham số `--story ST2` thay `--us`.
- `dor`, `jira-sync`, `index`, `replay`, `doctor` tính theo story. `jira-sync` bỏ nhãn `merged-into-story` và cơ chế nhận issue của US; nhãn `removed-from-prd` thành `removed-from-stories`. `index` liệt kê từng story kèm file brief. `doctor` cảnh báo khi thiếu `sprint_weeks`.
- Bỏ lệnh `sign-start` và `migrate`. Hook chặn sửa tay file brief trong `stories/`.
- Selftest bỏ qua CHANGELOG và ADR khi kiểm đường dẫn và lệnh được nhắc, vì hai loại tài liệu này ghi lịch sử.
- Fixture mới `stories-check`; viết lại `good`, `trace-chain`, `approve-items`, `jira-sync`, `gate-guards`, `missing-assumptions`, `status-drift`, `po-decisions`, `diagram-lint` theo luồng mới; bỏ mười hai fixture của luồng PRD.

### Đối chiếu AWS AI-DLC 2.11.5
- Đối chiếu với AWS AI-DLC Workflows 2.11.5, commit `30d674e`, sau lần đối chiếu ở `0488aff`. Ba file knowledge đổi chữ theo bản mới; dòng nguồn của tám file ghi bản 2.11.5. Điểm nhận và điểm chưa nhận kèm lý do ghi ở `engine/knowledge/README.md`.
- Câu hỏi bài học chỉ hỏi khi PO đã sửa AI trong stage, theo AWS 2.11.2: "Anh/chị đã yêu cầu <thay đổi>. Giữ cho lần sau không?" với ba lựa chọn Có, cho sản phẩm này; Có, cho mọi sản phẩm; Không. Không có lần sửa thì đi thẳng vào câu hỏi duyệt. Nhật ký `memory.md` không còn đưa ra cho PO chọn. PO dặn "lần sau..." thì ghi luôn, không hỏi. Sau Request Changes, hỏi về lần sửa đó trước khi trình lại gate.
- Câu KB đã trả lời gom thành câu Q1 "Những điều KB đã trả lời" để PO xác nhận một lần, theo AWS 2.11.3, thay cho việc lặng lẽ không hỏi. Mỗi dòng có đáp án, nguồn, đoạn trích. Câu KB không nói hoặc hai nguồn khác nhau vẫn hỏi riêng.
- Lựa chọn Add [stage] ở gate thành "Approve, và thêm [stage] ngay sau", theo AWS 2.11.2.
- Bỏ lựa chọn Reject Initiative ở gate 1.7, theo AWS 2.11.3. PO dừng hẳn intent bằng lời ở bất cứ lúc nào: AI hỏi lại một câu, ghi DEC kèm lý do, `state.md` chuyển Archived.

### Nâng cấp
- Intent đang chạy theo luồng PRD không chuyển tự động. Intent đã qua 2.42 hoặc 2.43: làm xong trên bản engine cũ, hoặc coi như đã bàn giao và chỉ dùng tiếp `/generate-user-guide` bằng tay. Intent chưa tới 2.4: PO tự sửa `state.md` trong trình soạn thảo, vì hook không cho AI xoá dòng stage, bỏ dòng 2.3, 2.42, 2.43, đổi dòng `2.4 user-stories` thành `2.4 story-breakdown`, bỏ cột Unit, thêm cột Story ở `scope-document.md` qua change request nếu 1.4 đã duyệt; `requirements.md` đã duyệt giữ làm nguồn tuỳ chọn cho 2.4. Intent đã duyệt 2.4 User Stories mà chưa tới 2.42: PO mở lại 2.4 bằng tay như trên, đổi slug, AI viết `stories.md` từ `stories.md` cũ, gom các user story theo Unit thành story. Intent profile S cũ: nếu chưa tới 2.42 thì đưa yêu cầu thẳng vào AWS AI-DLC và đóng intent.
- `domain.md` thêm khoá `sprint_weeks` và dòng nhịp làm việc, AWS AI-DLC ở mục 1; `doctor` cảnh báo cho tới khi có.
- Đưa knowledge base của sản phẩm vào knowledge của space AWS ở repo code, và thống nhất với phía phát triển cách mở intent theo `engine/standards/handoff-rules.md`.
- `memory/team.md` còn bài học về PRD: người giữ engine quyết giữ, sửa hay bỏ.
- Đối chiếu AWS 2.11.5 không đổi định dạng file của intent. Questions file đã viết giữ nguyên; câu Q1 về KB chỉ áp cho questions file tạo sau bản này. Intent đang ở gate 1.7 trình lại gate với hai lựa chọn Approve, Request Changes.

## [2.1.0] - 2026-10-19

Đối chiếu lại toàn bộ với AWS AI-DLC Workflows v2.11, commit `0488aff`, theo chín nhóm tiêu chí, sau đó theo ba mảng chưa xét: cách AWS giữ chất lượng repo, cơ chế hook và guard, kiến thức vai Product Lead.

Tương thích: chép engine và chạy migrate.

### Cấu trúc
- Tách hai repo. `po-workflow` chỉ chứa engine và tài liệu chung, `domain/` và `intents/` để trống, lịch sử git mới để không mang dữ liệu sản phẩm. Mỗi sản phẩm một repo clone từ `po-workflow`, lấy bản engine mới bằng `git pull engine main`; DOMAIN-SETUP mục 2.
- `po-tools.py doctor` trên repo chưa có `domain/domain.md` báo một dòng Domain pack và bỏ các kiểm phụ thuộc domain, thay vì báo lỗi.
- Engine chuyển ra khỏi `.claude/`: `engine/stages/` cho mười stage, `engine/commands/` cho lệnh tiện ích, cùng `engine/protocol/`, `engine/templates/`, `engine/verification/`, `engine/agents/`, `engine/knowledge/`, `engine/scripts/`.
- Domain pack ở `domain/`, intent ở `intents/`, bộ nhớ ở `memory/`, ngoài mọi thư mục công cụ, theo cách AWS đặt dữ liệu của team ở `aidlc/spaces/`.
- `.claude/` chỉ còn phần cấu hình riêng cho Claude Code: mỗi lệnh tiện ích và AI Reviewer là một lối tắt trỏ tới file trong `engine/`. Bỏ mười lệnh riêng của stage như `/requirements-analysis`: `/po` là lối vào duy nhất, như `/aidlc` của AWS; chạy một stage cụ thể bằng "nhảy tới 2.3".
- `CLAUDE.md` thành `AGENTS.md`, hướng dẫn chung cho mọi công cụ AI; `CLAUDE.md` chỉ còn dòng `@AGENTS.md`.
- Dòng mô tả sản phẩm đang cài rút khỏi `AGENTS.md`; tên sản phẩm chỉ còn trong `domain/`.

### Sửa lỗi
- `approve` nhận lời duyệt khi chữ chỉ nằm trong một từ khác hoặc đứng sau từ phủ định: "Chưa duyệt đâu" được tính là "duyệt", "token" được tính là "ok". Nay khớp nguyên từ và bỏ lượt có "chưa", "không", "đừng", "khoan" trong ba từ ngay trước.
- Story List so với bản CSV trước chọn sai file khi phiên bản lên hai chữ số, vì sắp theo chữ. Nay sắp theo phiên bản; in thêm story có ở bản trước mà không còn trong PRD.
- `po-tools.py stories` và `dor` coi câu hỏi mở là câu chặn khi nội dung có chữ "chặn", kể cả khi cột Chặn ghi "Không chặn". Nay cột Chặn bắt đầu bằng "Không" thì câu đó không chặn.
- Story List để trống cột Unit khi ô đầu của bảng Units ghi kèm tên Unit, như "U1 — Khung nhóm". Nay đọc được.
- `po-tools.py trace` báo "Đạt" khi mã FR, US viết trong dấu backtick vì không đọc ra mã nào. Nay nhận mã có backtick, báo lỗi khi không đọc ra mã nào, bắt Deferred và N/A phải có lý do, và cho FR cha đạt khi mọi FR con đạt.
- Câu hỏi bài học được hỏi trước thông điệp hoàn thành. Nay hỏi sau, thành một lượt riêng.
- Dựng domain mới làm mất bài học dùng chung vì `team.md` bị xoá trắng. Nay tách `memory/team.md` dùng chung và `memory/project.md` riêng sản phẩm.
- Checklist cuối của DOMAIN-SETUP không thể đạt vì `CLAUDE.md` còn tên sản phẩm. Nay kiểm bằng `po-tools.py doctor`.
- Kho knowledge vai PO ghi nguồn v2.10 nhưng nội dung là bản 2.11. Nay ghi commit đối chiếu.
- Profile M không có phase check Ideation. Nay chạy ở gate chung của 1.1 và 1.4.
- Reviewer lần sau chấm lại finding PO đã chấp nhận rủi ro. Nay reviewer nhận sổ finding, không nhận file review cũ.
- README ghi bốn stage thêm là plugin "không sửa stage gốc" trong khi 2.4 có sửa. Nay mỗi stage có hàng "Lệch so với AWS"; chữ plugin chỉ là nhãn.
- Câu "Unit của Dev được tách, gộp từ hạng mục ở 1.4" sai so với AWS: stage 2.7 không đọc intent backlog. Đã sửa ở README, GLOSSARY, USER-GUIDE.
- Bảng nguồn và ngày đối chiếu có ở cả `domain.md` mục 2 và `domain/00-index.md`, và đã lệch nhau: Swagger ghi 05/10 ở một nơi, 23/09 ở nơi kia. Nay chỉ còn ở `domain.md`; `/new-domain` và DOMAIN-SETUP không tạo bảng thứ hai.
- USER-GUIDE ghi `/compact` không mất dữ liệu, trong khi câu trả lời chưa ghi file thì mất. Nay có quy tắc ghi file trước khi hết lượt.

### Thêm
- `po-tools.py`: `check` kiểm phần máy kiểm được, `approve` làm trọn ghi chép sau gate, `next` chọn stage kế, `doctor` kiểm môi trường, `index` sinh bảng chỉ mục PRD cho Dev, `replay` tóm lược diễn biến của intent, `manifest` và `engine-check` cho nâng cấp, `selftest` chạy bộ intent mẫu trong `engine/tests/`. `status` thêm kiểm tra artifact lệch đầu vào và nguồn KB quá 30 ngày.
- Lệnh `/po-replay`.
- Bước xác nhận giả định ở 1.1 và 2.3.
- Câu hỏi gắn nhãn người trả lời; tối đa bốn lựa chọn để vừa hộp chọn; uỷ quyền chỉ trong stage đang chạy.
- Định nghĩa depth, mục tuỳ chọn đánh dấu trong template, frontmatter `inputs:` ghi version đầu vào.
- Quy tắc phiên bản: nháp 0.x, lần duyệt đầu 1.0, duyệt lại tăng số phụ. Gắn git tag cho bản PRD và Decision Brief đã duyệt.
- Mẫu yêu cầu `engine/templates/request.md` cho `inputs/`.
- Bài học ghi kèm ngày, intent, stage, người duyệt; bài học kiểm được thì đề xuất thêm vào checklist. Bài học có hiệu lực từ stage kế tiếp, theo AWS.
- Cột Người quyết ghi tên thật từ `git config user.name`, kèm giờ.
- `.claude/settings.json`: chặn sửa file trong `archive/`, cho phép chạy `po-tools.py` không hỏi, in trạng thái intent khi mở phiên.
- Workflow GitHub quét lộ thông tin nhạy cảm bằng gitleaks.
- Cột phiên bản nguồn trong `domain.md` mục 2; mã sản phẩm `code` và danh sách `names` trong frontmatter.
- AI Reviewer có giới hạn 60 lượt và ngân sách lượt; review không hoàn tất thì gọi lại một lần.
- Quy tắc nói với PO: bảng từ không nói và cách nói thay, cách báo khi script từ chối.
- Kiểm cú pháp sơ đồ Mermaid theo `engine/standards/diagrams.md` mục 6, đáp ứng yêu cầu kiểm cú pháp và kiểm nút đã khai báo của AWS (`stage-protocol.md` mục 10). Mỗi quy tắc là một lỗi đã thử trên Mermaid 11.12; danh sách ban đầu lấy từ repo `spillwavesolutions/design-doc-mermaid` (MIT), bỏ các lỗi không còn xảy ra trên Mermaid 11. `check` kiểm mọi khối Mermaid của artifact, `doctor` kiểm knowledge base, `selftest` kiểm sơ đồ mẫu của engine. Mục 5 thêm ba quy tắc: `fill` phải đi kèm `color`, tối đa 20 nút, chỉ dùng năm loại sơ đồ, không dùng `%%{init}%%` và `click`. Fixture mới `diagram-lint`.

### Bàn giao liên team
- Đối chiếu sát BABOK v3. Business rule viết theo 10.9: câu khẳng định về nghiệp vụ, có loại định nghĩa hay hành vi và mức áp dụng; rule dùng chung mã `BR0.<n>`, trace và Story List xử lý được; EARS chuyển sang yêu cầu chức năng ở `requirements.md`. Tiêu chí thành công có giá trị hiện tại, mục tiêu, thời điểm đo, người đo (6.2, 10.28). PRD có bảng Quyền theo vai (10.39), Quy tắc tính toán, yêu cầu chuyển đổi mã `TR<n>` (2.3). FR có cột Phục vụ trỏ về mục tiêu (5.1, 7.3); checklist 2.3 có khối chất lượng theo 7.2; `check` gợi ý từ khó kiểm chứng. Stakeholder map có mức ảnh hưởng, thái độ, người quyết cuối (3.2). Solution Options luôn có phương án giữ nguyên và ma trận có trọng số (7.5, 7.6, 10.16). `decisions.md` có bảng Change requests và sổ rủi ro mã `RK<n>` (5.4, 5.5, 6.3); change request được đánh giá và PO quyết Nhận, Hoãn hoặc Bác trước khi sửa. Lệnh `/po-evaluate` và template đánh giá giải pháp sau phát hành (chương 8). GLOSSARY thêm phân loại yêu cầu, kiểm chứng và xác nhận, loại business rule, tiêu chí chấp nhận và tiêu chí đánh giá, quan hệ truy vết. Chép `functional-design-guide.md` của AWS vào `engine/knowledge/`.
- Chuẩn sơ đồ `engine/standards/diagrams.md`: bảng là nguồn, sơ đồ là bản dẫn xuất, theo AWS. PRD bắt buộc sơ đồ trạng thái khi có đối tượng đổi trạng thái, bảng chuyển trạng thái thêm cột Hệ quả; sơ đồ phụ thuộc Unit, sơ đồ luồng có điều kiện; template scope, related-features-map, impact-matrix, solution-options, stories, ux-design, tech-design, test-design có hướng dẫn sơ đồ. `po-tools.py check` so bảng với sơ đồ trạng thái, báo trạng thái không tới được hoặc cụt, cảnh báo `stateDiagram` và `<br/>` trong nhãn mũi tên vì Lark dựng sai.
- Template PRD chuẩn `engine/templates/prd.md` thay template PRD theo sản phẩm ở `domain/templates/prd.md`. Cơ sở và nguồn ở ADR 0004: thành phần lấy từ artifact của AWS AI-DLC, ISO/IEC/IEEE 29148, mẫu câu EARS, template spec của GitHub Spec Kit, bốn loại yêu cầu của BABOK. PRD có 11 mục; thêm Tiêu chí thành công có mã `SC<n>`, Yêu cầu phi chức năng, Chuyển đổi và triển khai, Giả định; mỗi US thêm Trường hợp ngoại lệ lấy từ coverage gap của Impact Matrix, thay quy tắc để trống mục Conner case. Bỏ trạng thái tài liệu khỏi thân PRD. Mã `US`, `AC`, `BR` không đổi. Domain có `domain/templates/prd.md` thì file đó ghi đè, theo thứ tự ghi đè template của AWS.
- Chuẩn chung với Design, Tech, QA trong `engine/standards/`: nguyên tắc chia story, quy ước mã, quy tắc bàn giao, ADR 0002 chọn giao việc theo story trên Jira. ADR 0001 chọn file story trong repo được thay bằng ADR 0002 trong cùng bản này.
- Bỏ stage 2.41 HLD Brief. Các team không thiết kế được từ một bản định hướng ngắn; họ cần PRD chi tiết. Thêm stage 2.43 Design Alignment sau PRD, ở profile M và L: Design PIC, Tech PIC, QA PIC viết `ux-design.md`, `tech-design.md`, `test-design.md` từ PRD đã duyệt, mỗi team một file; AI của PO không sửa ba file này. AI đối chiếu ba file với PRD và viết Decision Brief, chỉ gồm điểm cần quyết; họp trên Decision Brief, ba PIC ký. Story List chỉ sinh sau gate này. Quyết định và so sánh với AWS ở ADR 0003.
- Checkpoint là buổi họp trên Decision Brief ở 2.43. Tech PIC ghi story quá lớn trong `tech-design.md`.
- `tech-design.md` phủ cả Backend và Frontend: thành phần bị chạm theo phía, hợp đồng API giữa hai phía theo 2.8 Contract Design của AWS, phần Backend gồm dữ liệu và xử lý nghiệp vụ, phần Frontend gồm màn và component theo `frontend-components` ở 3.1 của AWS, trạng thái phía client, validate, hiệu năng, accessibility; bảng đáp ứng BR, NFR, TR và bảng Unit of work có cột phía. `po-tools.py check` của 2.43 báo màn `SCR` của ux-design chưa có ở phần Frontend của tech-design.
- Mã tính năng `<mã sản phẩm>-F<NNN>` cấp khi tạo intent; mã sản phẩm được xác định khi dựng domain pack.
- Quy ước đặt tên và liên kết giữa các team `engine/standards/naming-conventions.md`, dựa trên ISO/IEC/IEEE 29148 mục 5.2.8.2, BABOK 3.4, AWS AI-DLC, Spec Kit, Conventional Commits, Conventional Branch, tài liệu Jira, Cucumber, Playwright, JUnit, pytest, OpenAPI 3.1.1, MADR: biểu thức chính quy cho mọi mã đầy đủ; khoá frontmatter dùng chung, thêm `implements`; frame Figma bắt đầu bằng mã màn; nhánh `<loại>/<key Jira>-<mô tả>`; trailer `Refs`, `Feature`, `Story`, `Implements`; tag test bằng mã AC; `x-requirements` trong OpenAPI; file truy vết theo khuôn `traceability.json` của AWS; cách agent liệt kê chỗ phải sửa khi PRD đổi; quy tắc ghi mã đầy đủ trong ngoặc cạnh mã riêng của AI-DLC, Spec Kit, Kiro, OpenSpec, vì các công cụ đó không đọc được mã đầy đủ. Mã test case đổi sang ba chữ số `TC-<tính năng>-<NNN>`. Story List đổi thêm `NFR<n>`, `TR<n>` sang mã đầy đủ.
- PRD có khối tiêu chí chấp nhận mã `AC<US>.<n>` ở đầu mục Acceptance criteria. Mỗi AC kiểm được và ghi BR mà nó kiểm; mọi BR có AC; validate của một màn gom thành một AC. Checklist 2.42 chặn khi BR chưa có AC.
- Story List: sau khi PRD được duyệt, và với profile M, L sau gate 2.43, `/po-stories` sinh `intents/<intent>/stories/story-list-prd-v<phiên bản>.csv` theo mẫu import CSV của Jira, mỗi US trong PRD một dòng, 12 cột: Project key, Project name, Project type, Issue Type, Summary, Priority, Description, Epic Link, 3 cột Labels, Comment. Priority đổi từ dòng Ưu tiên của US: Must thành Highest, Should thành High, Could thành Medium. Description theo cú pháp Jira với mã đầy đủ; Comment ghi nguồn PRD, kết quả điều kiện sẵn sàng và câu hỏi còn mở. Script so với bản CSV trước và in story đổi, story mới.
- Dự án Jira khai ở bước dựng domain: `/new-domain` hỏi, DOMAIN-SETUP mục 5 hướng dẫn, frontmatter `domain.md` có `jira_project_key`, `jira_project_name`, `jira_project_type`, `doctor` cảnh báo khi thiếu. Dòng Jira Epic của `intent.md` nhận `U<n>: <mã Epic>` để gán Epic theo Unit.
- Nguyên tắc chia story ở `engine/standards/story-splitting.md`: định nghĩa story, tiêu chí INVEST và nơi kiểm, các bước chia ở 2.4, dấu hiệu quá lớn, 8 cách tách, dấu hiệu quá nhỏ, các cách không chia, ví dụ, so sánh với AWS. Stage 2.4 và checklist 2.4 dùng nguyên tắc này.
- `po-tools.py`: `feature-id` cấp mã tính năng; `stories` sinh Story List; `dor` kiểm điều kiện sẵn sàng trên PRD, gồm PRD đã duyệt, US có AC, mọi BR có AC, không còn `❓PO` và câu chặn; `trace` kiểm thêm lớp BR sang AC; `index` dùng mã tính năng và đếm story đạt điều kiện sẵn sàng; `check` cảnh báo nhóm Cỡ story khi tên US có chữ "và" ở 2.4 hoặc US có hơn 6 AC ở 2.42.
- Design PIC đặt mã màn `SCR` ở bảng Danh sách màn của `ux-design.md`; Story List lấy mã màn từ bảng này.
- Điều kiện sẵn sàng thêm ba mục: với profile M, L thì 2.43 đã duyệt; US có bảng giao diện phải có màn trong `ux-design.md`; US nêu ở Pre-Condition phải đạt trước. Ghi rõ đây là bản hẹp phía PO của Definition of Ready của AWS.
- PRD theo AWS requirements-guide và Product Lead: mỗi US có ít nhất một AC cho nhánh lỗi hoặc bị từ chối, ngưỡng số có AC ở giá trị biên; mỗi US có dòng Ưu tiên; BR có điều kiện ghi khi nào áp và nếu vi phạm thì sao; mục tuỳ chọn Vòng đời trạng thái. `check` cảnh báo US thiếu Ưu tiên, chưa thấy AC nhánh lỗi; `check` của 2.43 cảnh báo US có giao diện chưa có màn trong `ux-design.md`.
- QA PIC góp ý tính kiểm thử được của tiêu chí chấp nhận trong `test-design.md` ở 2.43; Decision Brief đưa ra họp. AWS cho quality agent kiểm việc này ở 2.4.
- `po-tools.py check` của 2.43 đối chiếu ba file thiết kế với PRD: file có chưa, dựng từ bản PRD nào, còn chữ mẫu không, US có giao diện đã có màn chưa, AC đã có trong kế hoạch test chưa, US đã có trong tech-design chưa; Decision Brief không quá 1.500 từ, ba PIC đã ký chưa. `status` báo khi file thiết kế dựng từ bản PRD cũ.
- Dev chưa xác định có dùng AWS AI-DLC hay không: `id-conventions.md` ghi phía Dev luôn dùng mã đầy đủ, vì `BR1.1` của PRD trùng dạng với mã AI-DLC sinh ở 3.1.
- Fixture mới: `story-list` cho Story List và điều kiện sẵn sàng, `split-signals` cho dấu hiệu story quá lớn.
- Đẩy story lên Jira qua MCP, bên cạnh import CSV, theo ADR 0002 mục bổ sung. Lệnh `po-tools.py jira-sync` lập kế hoạch: so PRD với `stories/jira-map.json`, xếp mỗi story vào tạo, cập nhật, giữ nguyên, hoặc gắn nhãn `removed-from-prd`; story chưa đạt điều kiện sẵn sàng mang nhãn `not-ready` và comment ghi lý do; story nêu ở Tiền điều kiện thành liên kết "is blocked by". `--remote` so bản trên Jira với bản đẩy lần trước để báo issue bị sửa tay; `--record` ghi kết quả vào `jira-map.json` và một DEC, chỉ khi lời đồng ý của PO có trong 3 lượt gần nhất. AI gọi công cụ của MCP; script không gọi Jira, engine không phụ thuộc MCP. Hook chặn sửa tay `jira-map.json`, `jira-plan.json`. Bảng của `stories` và `intents/INDEX.md` có thêm mã issue, số story trên Jira. `domain.md` có thêm `jira_story_type`, `jira_epic_mode`; `doctor` kiểm giá trị. Fixture mới `jira-sync`.
- Mỗi Unit là một story trên Jira, theo ADR 0002 mục bổ sung ngày 2026-10-29. Unit lập ở 1.4 là bản nháp; 2.4 gắn US vào Unit; 2.43 Tech PIC xác nhận mỗi Unit độc lập và vừa một sprint ở `tech-design.md` mục 7, thay bảng Unit of work. Thay đổi Unit trong buổi họp đi change request trên PRD mục 5 trước Alignment gate; bảng Units ở PRD là bản chốt, có thêm cột Tên và Ưu tiên. Story mang mã `<tính năng>-U<n>`, tên và ưu tiên của Unit, nhãn mã từng US, Description gồm khối của từng US; đạt điều kiện sẵn sàng khi mọi US đạt; Unit ở cột Phụ thuộc thành liên kết "is blocked by". PRD không có mục Units thì cả PRD là một story. `stories`, `dor`, `jira-sync`, `index`, `status` tính theo Unit; `--us` và `--story` nhận mã US hoặc Unit. `check` của 2.42 báo bảng Units không khớp các khối US; `check` của 2.43 báo Unit chưa được Tech PIC xác nhận cỡ hoặc không vừa một sprint. Intent đã đẩy theo từng US: issue của US đầu tiên trong Unit trở thành story của Unit, issue của các US còn lại và story của Unit đã gộp mang nhãn mới `merged-into-story`. Câu JQL chống trùng loại các issue đã có trong `jira-map.json`. Fixture mới `story-unit`, `story-unit-bad`; fixture `story-list`, `jira-sync`, `alignment`, `good`, `prd-standard` cập nhật theo story theo Unit.
- Thuật ngữ: PIC duyệt Decision Brief, thay cho ký. Mục Ký của Decision Brief đổi thành Duyệt; script nhận cả hai tên mục, nên Decision Brief đã viết không phải sửa. Câu thông báo của `check` và `sign-start` dùng lượt duyệt, gửi duyệt; tên lệnh `sign-start` giữ nguyên. ADR giữ nguyên văn bản lúc quyết định.
- Truy vết đầy đủ trong phạm vi PO, theo BABOK 5.1: mục tiêu `O` → hạng mục In scope `S` → Unit `U` → FR → US → BR → AC → kế hoạch kiểm thử. Bảng In scope của `scope-document` có mã `S<n>` và cột Unit; cột Mục đích của bảng Units đổi thành Phục vụ, ghi `O<n>`; cột Phục vụ của FR ghi `U<n>`, FR con theo FR cha. `trace` ghi thêm vào `traceability.md` bảng chuỗi theo user story, mục tiêu sang Unit và tiêu chí thành công, hạng mục In scope sang Unit, Unit sang FR, AC sang kế hoạch kiểm thử; báo GAP và ORPHAN ở từng mắt xích, Unit Won't không cần FR; FR và US khác Unit chỉ ghi lưu ý. Phase check Inception thêm dòng 10, 11 do script điền. `check` của 1.4 và 2.3 báo phần thiếu sớm. GAP và ORPHAN mang mã `O`, `S`, `U`, `SC` được approve ở 2.4, 2.42 xét riêng từng mục. Intent có bảng In scope chưa có mã `S<n>` chỉ nhận ghi chú, không bị chặn. Fixture mới `trace-chain`.

### Có người thật tại gate
Theo AWS: mọi scope của AWS nới lỏng các guard khác nhưng vẫn giữ bước kiểm có người thật ở gate.
- Hook `engine/scripts/po-hook.py` đăng ký trong `.claude/settings.json`. Mỗi lượt PO gõ và mỗi lựa chọn trong hộp chọn ghi vào `.po/turns.jsonl`, không commit.
- `approve` chỉ ghi khi `--words` có nguyên văn trong một lượt PO ghi sau lần sửa artifact cuối. Với công cụ không có hook, PO tự chạy lệnh trong terminal và không cần sổ.
- `approve` từ chối khi kiểm máy còn cảnh báo, trừ khi PO chấp nhận qua `--accept-warnings`; từ chối khi stage có reviewer mà artifact đổi sau review, trừ khi PO chấp nhận qua `--accept-review-gap`. Lời chấp nhận cũng phải có trong sổ và vào DEC.
- Lệnh mới `review-start` ghi dấu artifact vào `reviews/review-<slug>-<NN>.digest` trước khi gọi reviewer, như AWS gắn biên nhận review với đúng bản đã review.
- Hook chặn trước khi sửa: AI tự đánh `[x]` trong `state.md`; sửa phần thân artifact đã duyệt khi không có change request mở, cho phép đổi khoá `lark`; sửa hoặc xoá dòng DEC cũ; AI Reviewer ghi ngoài `reviews/`; phiên chính sửa file review hoặc digest; lệnh shell đụng sổ lượt người, sửa `state.md`, `decisions.md`, `archive/`; subagent chạy lệnh ghi của `po-tools.py`. Hook gặp lỗi bất ngờ thì không chặn, như AWS.
- AI Reviewer nhận đủ tiêu chí của Product Lead của AWS: năm câu hỏi chung, khối Intent và Scope, INVEST đủ sáu chữ, AC nhánh lỗi và giá trị biên, năm tiêu chí thiết kế. Finding chỉ dựa trên sở thích chủ quan được xếp tối đa ở mức Minor; READY khi tối đa hai Major đã có cách xử lý. File review có dòng Verdict Dictated và cột Severity ở Prior findings.
- Quy tắc gate "duyệt kèm chỉ thị" đổi: sửa trước, hỏi lại một câu, ghi Approve khi PO trả lời. Lời duyệt phải đến sau lần sửa cuối.
- `doctor` báo khi hook ghi lượt PO chưa chạy lần nào.
- Quyết định của PO ngoài gate là chuyển trạng thái do engine làm, như ENGINE_OWNED_STATE_TRANSITIONS của AWS. Lệnh mới `skip`, `profile`, `switch`, `cr`, `reopen` đòi lời PO trong 3 lượt gần nhất và ghi DEC: bỏ qua stage, đổi profile, bật tắt reviewer và nghi thức khác, Nhận, Hoãn, Bác, Đóng change request kèm mở lại stage đã duyệt, mở lại gate ghi nhầm Approve. Stage có Execution conditional mà điều kiện không xảy ra thì AI chạy `skip` không cần lời PO. Hook chặn sửa tay các phần này của `state.md` và trạng thái CR trong `decisions.md`; artifact của stage đã duyệt chỉ sửa được sau khi lệnh `cr` mở lại stage, không còn mở khoá theo dòng CR mà AI tự thêm.
- `approve` không cho qua bằng một lời chấp nhận chung: câu chặn chưa trả lời trong questions file; GAP, ORPHAN của trace ở 2.4 và 2.42; mã có ở bản duyệt trước mà bản này không còn. PO quyết riêng từng mục qua `--accept-items` và `--item-words`, lời PO phải nêu từng mã. Theo AWS: không đi tiếp khi câu hỏi chưa trả lời đủ; sensor chặn chỉ qua bằng Fix hoặc Override có ghi lại.
- Kiểm mã ổn định theo BABOK 3.4, ISO/IEC/IEEE 29148 mục 5.2.8.2 và permanent traceability keys của AWS: `check` so mã với bản duyệt gần nhất trong `archive/`, báo mã biến mất và US giữ mã mà đổi tên hẳn. Chạy thử trên lịch sử thật của một PRD phát hiện 5 mã bị xoá mà không ghi 'bỏ'.
- Chữ ký 2.43 gắn với bản đã gửi: lệnh `sign-start` ghi dấu bản Decision Brief gửi PIC; bảng Ký thêm cột Bản; chữ ký chỉ tính khi đúng tên PIC ở `intent.md`, đúng bản đã gửi, và Decision Brief không đổi sau đó, như receipt của `aidlc-review-freeze`.
- `doctor` và câu từ chối của approve nói rõ nguyên nhân hay gặp khi không có sổ lượt người: Claude Code mở ở thư mục cha hoặc thêm repo như thư mục phụ thì hook của repo không chạy.
- `engine/MANIFEST.txt` gồm `.claude/settings.json`, nơi đăng ký hook.
- Làm rõ yêu cầu theo AWS AI-DLC: người trả lời được coi là có đủ thông tin, AI phải đặt đủ câu hỏi. Questions file có bảng Độ phủ, mỗi chủ đề trong mục Ask của stage có nguồn đã trả lời hoặc câu hỏi; số câu theo depth; mỗi câu có lựa chọn Chưa xác định. Phân tích câu trả lời bắt buộc ở mọi depth: câu trống, từ mơ hồ, câu trả lời lệch, mâu thuẫn về phạm vi, rủi ro, mốc. Không sinh artifact khi còn câu chưa trả lời, kể cả câu không chặn. 1.1 thêm chủ đề người ảnh hưởng tới quyết định và nhịp báo cáo theo AWS. `po-tools.py check` báo câu chưa trả lời, thiếu bảng Độ phủ, chủ đề không có nguồn lẫn câu hỏi.
- Tài liệu engine bỏ chữ "chốt", chỉ giữ thuật ngữ "bản chốt"; mục 5 của Initiative Brief đổi tên thành Quyết định đã đưa ra.
- Thuật ngữ "điều kiện giao Dev" đổi thành "điều kiện sẵn sàng" (Definition of Ready) trong tài liệu, template và câu báo của script.
- README, USER-GUIDE, DOMAIN-SETUP viết lại theo văn viết, khớp với engine hiện tại: quyết định ngoài gate, quyết từng mục khi duyệt, chữ ký gắn bản, quy ước nhánh và commit, cách mở Claude Code đúng thư mục gốc; DOMAIN-SETUP mục 2 dùng repo engine trên GitHub.

### Kiểm thử và phát hành
Theo cách AWS giữ chất lượng repo, ở quy mô một người giữ engine.
- Fixture tự chứa: mỗi fixture chạy trên gốc dữ liệu tạm gồm domain mẫu `engine/tests/root/`, ngày cố định. Script nhận biến `PO_TOOLS_ROOT` và `PO_TOOLS_TODAY`. Repo sản phẩm khác chạy selftest không phụ thuộc domain của mình; `engine/tests/` vào MANIFEST.
- Selftest báo lỗi khi một lệnh của `po-tools.py` chưa có ca kiểm, trừ danh sách miễn có lý do; khi `expected.txt` có dòng không nhận ra hoặc ca không có điều kiện; khi tài liệu nhắc lệnh `po-tools.py` không có hoặc đường dẫn `engine/...` không có; khi README mục 3.2 thiếu stage; khi VERSION lệch CHANGELOG hoặc MANIFEST, hoặc bản từ 2.1.0 thiếu mục Nâng cấp, dòng Tương thích.
- Ca kiểm tăng từ 35 lên 77: chuỗi duyệt thật, `archive`, `trace --write`, `index`, `doctor`, `status` với bảy loại lệch, `check` với giới hạn từ và luật PRD, `review-start`, và 15 ca hook. Fixture `good` sửa cho nhất quán khi chạy `status`.
- `engine-check --strict` coi file engine mới chưa ghi manifest là lỗi.
- GitHub Actions `engine.yml` chạy `selftest` trên Python 3.9 và bản mới nhất, cùng `engine-check --strict`, ở mỗi lần push.
- AGENTS.md có mục Sửa engine: thứ tự sửa, bảng selftest bắt được gì, quy tắc phát hành. CHANGELOG có dòng Tương thích.

### Tài liệu
- README.md viết lại, trung lập sản phẩm. Thêm mục 6 Đầu ra chuẩn cho các phase sau: mỗi team nhận gì, checkpoint và bàn giao cho Dev, nguyên tắc chia story, mã chung, cách viết tiêu chí chấp nhận, Story List, điều kiện sẵn sàng, tag và chỉ mục, thay đổi sau bàn giao. Thêm mục 9 Mức độ sẵn sàng áp dụng theo 2 trục: phạm vi sử dụng, từ cá nhân tới nhân rộng; và giao tiếp, từ người với người tới máy với máy. Kèm hiện trạng, việc cần làm để lên mức kế và chỉ số cần thu.
- USER-GUIDE.md viết lại theo người đọc: thêm mục cho Design PIC, Tech PIC, QA PIC, mục cho Dev, bảng lệnh của script; mục domain pack không còn dữ kiện của sản phẩm đang cài.
- AGENTS.md, DOMAIN-SETUP.md, GLOSSARY.md viết lại bằng văn viết, bỏ in đậm. DOMAIN-SETUP.md thêm mục Chuẩn bàn giao cho các team. GLOSSARY.md thêm checkpoint, điều kiện sẵn sàng, Story List, nguyên tắc chia story, tiêu chí chấp nhận, tag bản duyệt, phiên bản artifact, mức độ sẵn sàng áp dụng.
- Sửa chữ PU còn sót thành Unit trong template `scope-document`, `stories` và 2 checklist.
- Mã ví dụ trong `id-conventions.md`, README, GLOSSARY, USER-GUIDE và `/new-domain` đổi từ `LMS-F012` sang `APP-F012`, để engine không gắn với sản phẩm đang cài.
- README mục 2 thêm phần Nghiệp vụ và năng lực của PO theo BABOK v3 và Scrum Guide 2020: 6 nhóm nghiệp vụ đối chiếu với stage, kể cả nhóm chưa đáp ứng; 6 năng lực nền; 4 trách nhiệm của PO với backlog; kỹ thuật ngành AI dùng từ `engine/knowledge/`. Câu tóm tắt quy trình ở README và USER-GUIDE thêm bước đề xuất và chọn phương án giải pháp.
- README mục 1 thêm phần Giá trị của quy trình: mỗi giá trị gắn với cơ chế tạo ra nó và bằng chứng hiện có; thêm bảng so sánh với việc dùng trực tiếp AI hội thoại để soạn PRD.
- README.md viết lại thành tài liệu giới thiệu quy trình hiện có, văn phong trang trọng, trung lập sản phẩm. Bỏ lịch sử hình thành, số liệu áp dụng, quy tắc rút từ sự cố, bảng đối chiếu AWS và phần mức độ sẵn sàng; các nguồn phương pháp (AWS AI-DLC, BABOK v3, Scrum Guide và các chuẩn khác) gom vào một mục Cơ sở phương pháp. Thêm bảng vai trò, bảng phạm vi áp dụng, ba mức finding. GLOSSARY bỏ dẫn chiếu tới phần đánh giá đã bỏ.
- Vai "Người tài trợ" đổi tên thành "Người phê duyệt" trong README, stage 1.1, template `intent.md` và `intent-statement.md`. Intent đã tạo giữ nguyên dòng cũ.

### Đổi tên
- Proto-Unit thành Unit, mã `PU1` thành `U1`, mục PRD Proto-Units thành Units, theo quyết định ngày 19/10/2026. GLOSSARY ghi khác biệt với Unit of work của AWS ở 2.7.
- Agent `product-lead` thành `ai-reviewer`, gọi là AI Reviewer.
- Lead các team thành Design PIC, Tech PIC, QA PIC. Hàng "Lead" trong bảng metadata giữ nghĩa agent dẫn stage của AWS.

### Nâng cấp
- PRD đã duyệt theo template công ty giữ nguyên; script nhận ra PRD cũ qua mục Specific Requirement và không kiểm tên mục của template chuẩn. Chuyển sang template chuẩn qua change request.
- Intent đang làm dở chuyển cùng thư mục, nội dung không đổi. Đường dẫn `.claude/...` còn trong artifact và archive của intent cũ là lịch sử: `.claude/knowledge/domain/` nay là `domain/`, `.claude/intents/` nay là `intents/`.
- Intent có stage 2.41 HLD Brief: `po-tools.py migrate` bỏ dòng 2.41, thêm 2.43 sau 2.42 với profile M, L, chuyển bản HLD Brief đang làm dở vào `archive/hld-brief/` và đưa mục Current sang 2.43. Intent đã có Epic trên Jira và PRD đã duyệt thì 2.43 ghi bỏ qua, vì đã bàn giao cho Dev trước khi có stage này.
- Review đã có giữ nguyên. Lần review sau của một stage: AI dựng sổ finding `reviews/findings-<slug>.md` từ các file review cũ và quyết định trong `decisions.md`, sau đó mới gọi reviewer.
- Intent đã duyệt ở 0.x giữ nhánh 0.x và tăng số phụ ở lần duyệt sau; quy tắc 1.0 áp cho artifact chưa duyệt lần nào.
- PRD đã duyệt trước bản này chưa có khối AC, nên `trace` báo mỗi US "chưa có AC". Thêm AC qua change request khi PRD đó còn được bàn giao tiếp; PRD đã xong thì giữ nguyên.
- Dữ liệu cũ chuyển bằng `po-tools.py migrate intents/<intent> --write`: đổi đường dẫn và thuật ngữ trong file đang dùng, cấp mã tính năng, chuyển file câu hỏi luồng v1 sang dạng `## Q<n>` nếu stage chưa duyệt, chụp lại bản duyệt kèm một DEC. Không sửa `archive/`, `reviews/`, `verification/`; `decisions.md` chỉ thêm một dòng DEC. Ở `memory.md` chỉ đổi dòng mô tả đầu file. Ở `state.md` chỉ đổi dòng stage chưa duyệt, mục Current và mục Versions, cộng một dòng Log; Log và dòng stage đã duyệt giữ nguyên vì là lịch sử. Mỗi intent đã chuyển có một dòng DEC migrate trong `decisions.md` của chính nó.
- Hook ghi lượt PO chạy từ lượt đầu tiên sau khi kéo bản này, ở phiên Claude Code mở tại gốc repo. Trước đó approve từ chối; PO có thể tự chạy approve trong terminal.
- Review cũ không có file digest. Lần duyệt kế tiếp của stage có reviewer: chạy `review-start` và review lại, hoặc PO quyết định duyệt mà không review lại, qua `--accept-review-gap`.
- PRD viết trước bản này chưa có dòng Ưu tiên và AC nhánh lỗi. `check` cảnh báo và approve đòi PO chấp nhận hoặc sửa; Story List để trống cột Priority. Story List cũ 11 cột vẫn so được với bản mới.
- Template PRD của công ty thêm dòng Ưu tiên, mẫu BR có điều kiện, mục tuỳ chọn Vòng đời trạng thái, cột Màn hình ghi tên màn với mã màn đặt ở `ux-design.md`; cần chủ template xác nhận như khối AC.
- Khối AC và hàng Mã tính năng là phần thêm vào template PRD của công ty, chưa đổi tên mục nào; cần chủ template xác nhận trước khi áp cho mọi PRD.
- Story List tính theo Unit. PRD đã duyệt có bảng Units chưa có cột Tên, Ưu tiên: Summary nối tên các US, Priority lấy mức cao nhất trong dòng Ưu tiên của các US. PRD có US chưa thuộc Unit nào hoặc US nằm trong hai Unit: `stories`, `dor`, `jira-sync` dừng; sửa bảng Units qua change request trên PRD mục 5. PRD không có mục Units: cả PRD là một story.
- Intent đã đẩy story lên Jira theo từng US: lần `jira-sync` kế tiếp chuyển issue của US đầu tiên trong mỗi Unit thành story của Unit và gắn nhãn `merged-into-story` cho issue của các US còn lại; PO xem bảng kế hoạch trước khi đồng ý đẩy. Intent dùng CSV: bản CSV mới in danh sách story cũ theo US đã nằm trong story của Unit nào, để PO đóng story cũ trên Jira.
- `tech-design.md` đang viết theo bảng Unit of work: Tech PIC chuyển sang bảng Cỡ Unit và kế hoạch thực hiện ở mục 7; `check` của 2.43 báo Unit chưa có dòng.
- Có thay đổi chưa commit ở repo cũ thì commit trước khi gộp nhánh này; git nhận ra file đã dời và áp thay đổi vào đúng vị trí mới.

## [2.0.0] - 2026-10-09

Luồng chuẩn hoá theo AWS AI-DLC: hai phase Ideation và Inception, mười stage, profile S, M, L, bảy bước mỗi stage, gate, review độc lập, domain pack tách khỏi engine. Các intent của luồng cũ chuyển bằng tay. Luồng cũ giữ ở tag `pre-aidlc`.

Tương thích: phải sửa intent bằng tay.
