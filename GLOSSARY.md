# Glossary

Thuật ngữ và họ mã của PO-Workflow, theo AWS AI-DLC Workflows 2.11, file `docs/guide/glossary.md` của repo `awslabs/aidlc-workflows`. Phần do PO-Workflow thêm ngoài AWS gắn nhãn `po-workflow`; đây là nhãn, PO-Workflow không đóng gói theo cơ chế plugin của AWS. Từ engine 3.0.0, repo chỉ phân tích nghiệp vụ và chia yêu cầu thành story; mỗi story là một intent của AWS AI-DLC, theo ADR 0005. Intent tạo trước bản này giữ họ mã cũ trong tài liệu của chúng.

## Khung
| Thuật ngữ | Nghĩa trong PO-Workflow | Nguồn |
|---|---|---|
| AI-DLC | AI-Driven Development Life Cycle, phương pháp của AWS. PO-Workflow làm phase Ideation và phần phân tích nghiệp vụ trước khi chia story; phần còn lại chạy trong intent AWS của từng story | AWS |
| Space | Toàn bộ repo, một team. Mỗi domain một space, xem DOMAIN-SETUP.md | AWS |
| Intent | Một yêu cầu đi trọn vòng phân tích, có thư mục riêng. Mỗi story của intent lại là một intent AWS ở repo code | AWS. Thay "project" |
| Phase | Ideation, Inception. Construction và Operation ngoài phạm vi | AWS |
| Stage | Một bước có artifact và approval gate riêng, đánh số theo AWS: `1.1`, `2.4`. Stage do PO-Workflow thêm mang số thập phân `2.31`, `2.32`, là quy ước riêng để chèn vào giữa các stage gốc | AWS, số thập phân là của PO-Workflow |
| Plugin stage | Stage do PO-Workflow thêm: 2.31, 2.32. Ghi `po-workflow` ở hàng Plugin trong bảng metadata | Chỉ là nhãn. PO-Workflow còn đổi mục đích stage gốc 2.4, ghi ở hàng Lệch so với AWS |
| Workflow profile | `M`, `L`. Tập stage, công tắc nghi thức, depth. Yêu cầu chỉ là một story thì không tạo intent, đưa thẳng vào AWS | AWS gọi là scope trong engine. Không dùng chữ Scope vì đã dùng cho phạm vi tính năng |
| Depth | Minimal, Standard, Comprehensive. Mức chi tiết artifact | AWS |
| Approval gate | Điểm duyệt cuối mỗi stage | AWS. Thay "Gate 1 đến 4" và "điểm dừng" |
| Summary confirmation | Xác nhận tóm tắt câu trả lời trước khi sinh artifact | AWS |
| Questions file | `<stage>-questions.md`, nguồn sự thật của câu trả lời | AWS |
| Answer mode | Guide me, Edit file, Chat | AWS |
| Record dir | `intents/<slug>/` | AWS |
| State file | `state.md`, gồm bảng Story ghi trạng thái từng story sau gate 2.4: chưa mở, started, merged, released, kèm số sprint thực tế | AWS |
| Decision Log | `decisions.md` | AWS |
| Memory | `memory.md` của intent; `memory/team.md` bài học dùng chung, đi theo quy trình; `memory/project.md` bài học của sản phẩm đang cài, gồm ngưỡng cỡ story đã hiệu chỉnh | AWS, cùng cách chia team và project |
| Learnings | Vòng học tại gate: chỉ hỏi khi PO đã sửa AI trong stage, PO chọn giữ cho sản phẩm này, cho mọi sản phẩm, hoặc không giữ | AWS |
| Knowledge | Knowledge base của sản phẩm ở `domain/` và kiến thức vai PO ở `engine/knowledge/` | AWS |
| Engine | Phần quy trình dùng chung cho mọi sản phẩm: protocol, lệnh, template chung, checklist, agent, script, chuẩn bàn giao | PO-Workflow |
| Knowledge base của sản phẩm, domain pack | Tri thức về một sản phẩm trong `domain/`: manifest `domain.md`, các file KB, corner checklist, theo `engine/standards/domain-kb.md`. Mô tả hệ thống như nó đang có; cập nhật theo từng story khi story merge. Đưa vào knowledge của space AWS để mọi intent cùng đọc | PO-Workflow; BABOK 9.3 Business Knowledge |
| Live source · Pinned record · Last verified | Nguồn sống, bản chốt, ngày đối chiếu của KB | Repo |
| AI Reviewer | Agent `ai-reviewer` review độc lập, không thấy hội thoại, kết luận READY hoặc NOT-READY | AWS gọi vai này là Product Lead |
| Sổ finding | `reviews/findings-<slug>.md`, danh sách finding của một stage và quyết định của PO; finding đã quyết không bị chấm lại | AWS, engine giữ danh sách finding |
| Mã tính năng | `<mã sản phẩm>-F<NNN>`, ví dụ `APP-F012`. Cấp khi tạo intent, đi theo tính năng tới danh sách story, story trên Jira và intent AWS của từng story | `engine/standards/id-conventions.md` |
| Story | Lát cắt dọc nghiệp vụ, nghiệm thu và phát hành được riêng, xong trong một sprint. Mỗi story là một story trên Jira và một intent AWS AI-DLC. Mã ngắn `ST<n>`, mã đầy đủ `<tính năng>-ST<n>`, ví dụ `APP-F012-ST1`. Bản nháp lập ở 1.4, chốt ở 2.4 | ADR 0005, `engine/standards/story-splitting.md` |
| Story Brief | Mô tả một story, mười mục: bối cảnh, vai và mục tiêu, vị trí trong yêu cầu, trong phạm vi, ngoài phạm vi, luồng nghiệp vụ, business rule, không được thay đổi, điều kiện nghiệm thu, câu hỏi còn mở. Tự đứng được; là đầu vào của intent AWS. Viết ở mục `## ST<n>` của `stories.md`, tách ra `stories/<mã story>.md` bằng `po-tools.py stories --write` | ADR 0005; mục đầu vào cho codebase có sẵn trong vision document guide của AWS |
| Rule mới | Business rule do yêu cầu này đặt ra, chưa có trong KB. Mã `BR<n>`, đầy đủ `BR-<tính năng>-<n>`; có một story gốc; brief của mọi story dùng rule trích nguyên văn. Vào KB khi story gốc merge | ADR 0005 |
| Tiêu chí trần, tiêu chí sàn | Dấu hiệu story quá lớn T1 tới T9 và quá nhỏ S1 tới S5 ở `engine/standards/story-splitting.md`. Mã T, S này là mã tiêu chí, khác mã hạng mục In scope `S<n>` | PO-Workflow |
| Thời gian kế hoạch | Ngân sách thời gian của yêu cầu, như mốc trong kế hoạch năm. Chỉ dùng để kiểm số story so với số sprint được cấp, không dùng để suy ra số story | ADR 0005 |
| Điều kiện nghiệm thu | Kết quả nghiệp vụ quan sát được khi story xong, ghi trong brief để PO nghiệm thu. Không viết Given/When/Then; tiêu chí chấp nhận chi tiết do AWS viết trong intent | ADR 0005 |
| Việc của người dùng | Việc người dùng làm trọn được, như "Tắt nhắc lịch học". Mỗi story ghi nó hoàn thành việc nào hay chỉ làm một phần. User Guide viết theo việc, khi mọi story của việc đó đã phát hành | ADR 0005; ISO/IEC/IEEE 26514 |
| Story trên Jira | Issue loại Story, một issue cho một story của danh sách, Description là Story Brief | `engine/standards/handoff-rules.md`, ADR 0002 |
| Mã đầy đủ | Mã có mã tính năng, như `APP-F012-ST1`, duy nhất trong toàn công ty. Dùng ở mọi nơi ngoài repo PO: file brief, Jira, intent AWS, nhánh, commit | `engine/standards/naming-conventions.md` mục 3 |
| Trailer của commit | Dòng `Khoá: giá trị` ở cuối thông điệp commit, như `Story: APP-F012-ST1` | Conventional Commits 1.0.0; `git interpret-trailers` |
| Story List | `intents/<intent>/stories/story-list-v<phiên bản>.csv`, mỗi story một dòng theo mẫu import CSV của Jira. Sinh bằng `/po-stories` sau gate 2.4; có Jira MCP thì đẩy thẳng lên Jira thay cho import | `engine/standards/handoff-rules.md` |
| `jira-map.json` | `intents/<intent>/stories/jira-map.json`: mã story ứng với mã issue Jira, bản danh sách story đã đẩy, nội dung đã đẩy. Do `po-tools.py jira-sync --record` ghi, không sửa tay | ADR 0002, mục bổ sung |
| `not-ready`, `removed-from-stories` | Hai nhãn Jira do lệnh `jira-sync` gắn: story chưa đạt điều kiện sẵn sàng; story không còn trong danh sách. Issue không bị xoá | `engine/standards/handoff-rules.md` |
| Điều kiện sẵn sàng, DoR | Điều kiện để mở intent AWS cho một story: `stories.md` đã duyệt, brief đủ mười mục, không còn `❓PO` và câu hỏi chặn, rule mới trích đúng, story phụ thuộc đã đạt. Kiểm bằng `po-tools.py dor` | Bản hẹp phía PO của Definition of Ready của AWS |
| Nguyên tắc chia story | Định nghĩa story, tiêu chí trần, sàn, bắt buộc, cách tách, cách không chia, ở `engine/standards/story-splitting.md` | PO-Workflow, theo AWS user-story-patterns |
| Plan `classic` | Plan của AWS AI-DLC bỏ phase Ideation, chạy Inception và Construction. Phía phát triển dùng plan này hoặc plan khác bỏ Ideation khi mở intent cho một story, vì Ideation đã làm ở repo PO | AWS `core/scopes/aidlc-classic.md` |
| Sơ đồ trạng thái | Sơ đồ vòng đời của một đối tượng đổi trạng thái, vẽ bằng `stateDiagram-v2` từ bảng chuyển trạng thái. Quy ước ở `engine/standards/diagrams.md` | AWS: máy trạng thái trong functional design |
| Phân loại yêu cầu | Bốn loại theo BABOK 2.3. Ở repo PO: yêu cầu nghiệp vụ là mục tiêu `O`; phạm vi là hạng mục In scope `S` và story `ST`; rule nghiệp vụ mới `BR`. Yêu cầu của các bên, yêu cầu giải pháp và yêu cầu chuyển đổi chi tiết do AWS viết trong intent của từng story | BABOK v3 2.3 |
| Kiểm chứng và xác nhận | Kiểm chứng (verify) là xét yêu cầu có đạt chất lượng không. Xác nhận (validate) là xét yêu cầu có phục vụ mục tiêu nghiệp vụ không, qua cột Phục vụ và truy vết về `O` | BABOK v3 7.2, 7.3 |
| Business rule, loại | Định nghĩa: ràng buộc dữ liệu, cách phân loại, cách tính. Hành vi: điều được phép, bắt buộc, bị cấm. Rule viết độc lập với cách hệ thống thực hiện | BABOK v3 10.9 |
| Quan hệ truy vết | Dẫn xuất: story dẫn xuất từ hạng mục In scope và mục tiêu. Phụ thuộc: story cần story khác merge trước | BABOK v3 5.1 |
| Sổ rủi ro, RK | Mục Rủi ro trong `decisions.md`, mỗi rủi ro một mã `RK<n>` với khả năng, tác động, cách xử lý, owner, trạng thái; artifact khác chỉ trỏ mã | BABOK v3 6.3, 10.38 |
| Đánh giá giải pháp | Đo lại chỉ số của từng mục tiêu `O<n>` sau phát hành, tìm hạn chế, đề xuất hành động, bằng lệnh `/po-evaluate` | BABOK v3 chương 8 |
| Phía phát triển | Người mở và chạy intent AWS cho từng story: thiết kế, đặc tả, xây, kiểm thử. Ghi đầu mối ở `intent.md`. Báo PO khi story merge, phát hành hoặc vượt sprint | ADR 0005 |
| Verification checklist | Checklist tự kiểm của stage cho phần cần phán đoán, mục blocking | PO-Workflow. Compartment `## Sensors` của AWS là phần kiểm tự động, ứng với Kiểm bằng máy |
| Kiểm bằng máy | `po-tools.py check` và `trace`: phần kiểm được bằng script, chạy trước checklist | Tương đương sensor của AWS |
| Sổ lượt người | `.po/turns.jsonl`, hook ghi mỗi lượt PO gõ hoặc chọn; `approve` chỉ ghi duyệt khi lời PO có trong sổ. Không commit, AI không sửa được | AWS gọi là HUMAN_TURN |
| Hook | `engine/scripts/po-hook.py`, chạy khi PO gửi câu, khi PO chọn trong hộp chọn, và trước mỗi lần AI sửa file hoặc chạy lệnh shell. Ghi sổ lượt người và chặn sửa trái quy trình, gồm sửa tay file brief | AWS core/hooks |
| Quyết định ngoài gate | Bỏ qua stage, đổi profile, bật tắt nghi thức, quyết change request, mở lại stage đã duyệt. Chỉ ghi được bằng lệnh `skip`, `profile`, `switch`, `cr`, `reopen` của `po-tools.py` với lời PO; hook chặn sửa tay. Dừng hẳn intent: PO nói bằng lời, AI ghi DEC và chuyển Archived | AWS ENGINE_OWNED_STATE_TRANSITIONS |
| Quyết từng mục | Ở gate, câu chặn chưa trả lời, GAP, ORPHAN, mã biến mất chỉ qua khi PO quyết riêng từng mã; lời PO phải nêu mã đó | AWS: sensor chặn có Fix hoặc Override ghi lại |
| Review digest | `reviews/review-<slug>-<NN>.digest`, dấu của artifact lúc gọi reviewer, ghi bằng `po-tools.py review-start`. `approve` so dấu này để biết review còn ứng với bản hiện tại | AWS gắn biên nhận review với đúng bản đã review |
| Bản chỉ mục cho phía phát triển | `intents/INDEX.md` do `po-tools.py index` sinh: mỗi story một dòng, story phải merge trước, điều kiện sẵn sàng, mã issue, file brief, tag | PO-Workflow |
| Tag bản duyệt | `<intent>/stories-v<X.Y>`, gắn mỗi lần danh sách story được duyệt; phía phát triển lấy brief theo tag | PO-Workflow |
| Phiên bản artifact | 0.x là bản nháp; lần duyệt đầu là 1.0; mỗi lần duyệt lại sau change request tăng số phụ | PO-Workflow |
| Archive | Bản chụp tại gate và trước CR, không sửa | AWS |
| Initiative Brief | Tài liệu một trang xác định hướng đi, stage 1.7 | AWS. Thay BRD |
| Mob, Mob Elaboration | Không dùng làm tên stage hoặc artifact. Ở AWS, mob là chế độ nhiều agent ở stage User Stories, mặc định tắt | AWS |
| Unit | Chữ của AWS cho phần việc kỹ thuật trong một intent, do agent kiến trúc chia theo loại `service`, `ui`, `library`. PO-Workflow không dùng; đơn vị của PO là story. Trước engine 3.0.0, Unit `U<n>` là tên cũ của story trên Jira | AWS `units-generation.md` |
| Impact Analysis · Solution Options · Hidden · KB · CR · BR | Giữ nguyên | |

## Stage
| Mã | Stage | Artifact chính | Thay cho |
|---|---|---|---|
| 1.1 | Intent Capture & Framing | intent-statement.md | Bước 1 đến 3 phần vấn đề, BRD mục 1 đến 4 |
| 1.2 | Market Research | competitive-analysis.md | Nghiên cứu sản phẩm cùng loại |
| 1.4 | Scope Definition | scope-document.md, có intent backlog gồm các story nháp | BRD mục 5 đến 7 |
| 1.7 | Approval & Handoff | initiative-brief.md | BRD, Gate 1 |
| 2.31 | Impact Analysis | related-features-map.md, impact-matrix.md | Bước 5 và 6, Gate 2 |
| 2.32 | Solution Options | solution-options.md | Bước 7 và 8, Gate 3 |
| 2.4 | Story Breakdown | stories.md, traceability.md | 2.3 Requirements Analysis, 2.4 User Stories, 2.42 PRD, 2.43 Design Alignment của engine trước 3.0.0 |

Tiện ích:

- `/new-intent`: xét yêu cầu có đi thẳng vào AWS không; tạo intent, chọn profile
- `/po`: chạy stage kế tiếp hoặc tiếp tục
- `/po-status`: trạng thái mọi intent, kiểm lệch
- `/po-review`: review độc lập bằng AI Reviewer
- `/po-replay`: tóm lược diễn biến của một intent khi bàn giao giữa các PO
- `/po-stories`: sau gate 2.4, sinh file Story Brief, kiểm điều kiện sẵn sàng, đẩy story lên Jira qua MCP hoặc sinh Story List để import
- `/story-status`: ghi trạng thái một story, `started` khi mở intent AWS, `merged`, `released`; cập nhật KB theo story, ghi số sprint thực tế để hiệu chỉnh cỡ, xét việc của người dùng nào đã đủ để viết User Guide
- `/change-request`: đổi yêu cầu sau khi đã duyệt, gồm tách story vượt sprint
- `/generate-user-guide`: viết User Guide cho một việc của người dùng khi mọi story của việc đó đã phát hành
- `/po-evaluate`: đánh giá sau phát hành theo mục tiêu của Intent Statement
- `/new-domain`: dựng khung knowledge base cho sản phẩm mới
- Script `engine/scripts/po-tools.py`: `next` stage kế tiếp; `check` kiểm bằng máy; `approve` ghi chép sau khi duyệt, chỉ khi lời PO có trong sổ lượt người; `review-start` ghi dấu artifact trước khi gọi reviewer; `trace` truy vết mục tiêu, hạng mục In scope, story, rule mới; `archive` chụp bản duyệt; `status` kiểm lệch giữa state và file; `feature-id` cấp mã tính năng; `stories` sinh file brief và Story List; `jira-sync` lập kế hoạch đẩy story qua Jira MCP và ghi kết quả; `dor` kiểm điều kiện sẵn sàng; `index` sinh chỉ mục; `replay` tóm lược diễn biến của intent; `doctor` kiểm môi trường

## Họ mã
| Họ | Dạng | Phạm vi | Ví dụ | Thay cho |
|---|---|---|---|---|
| Objective | `O1` | intent, nội bộ | O3 | giữ |
| Hạng mục In scope | `S1` | intent, bảng In scope của scope-document, nội bộ | S2 | giữ |
| Story | `ST1` | intent; mã đầy đủ `<tính năng>-ST<n>` đi ra ngoài | ST2 | Unit `U1` và user story `US1` trước engine 3.0.0 |
| Rule mới | `BR1` | intent; mã đầy đủ `BR-<tính năng>-<n>` đi ra ngoài | BR3 | `BR1.1` theo US trước engine 3.0.0 |
| Câu hỏi | `Q1` | một questions file. Stage khác trích `[1.4 Q4]` | Q4 | OQ, F, BA |
| Câu hỏi mở còn treo | `OQ1` | intent, nằm trong Assumptions & Open Questions | OQ2 | OQ-B, OQ-C |
| Quyết định | `DEC1` | intent | DEC7 | mới |
| Change request | `CR1` | intent | CR2 | CR-001 |
| Finding review | `R-01` | một stage | R-03 | mới |
| Trong Impact Matrix | `CF`, `BI`, `CG` | một artifact | CF-2 | giữ |
| Tiêu chí cỡ story | `T1` tới `T9`, `S1` tới `S5` | `engine/standards/story-splitting.md`, bảng Kiểm cỡ | T3 | mới |
| KB | `BR-<MODULE>-NN`, `KB-<MODULE>-NN` | KB | | giữ |

Quy tắc: mã đã cấp không đánh lại. Trích mã thì kèm nội dung. Mã đứng liền nhau có dấu `·` ở giữa.

Ngoài repo PO, trên file brief, Jira, intent AWS và nhánh code, mọi bên dùng mã đầy đủ có mã tính năng, theo `engine/standards/id-conventions.md`:

| Họ | Mã đầy đủ | Ví dụ | Ai cấp |
|---|---|---|---|
| Tính năng | `<SP>-F<NNN>` | `APP-F012` | PO, khi tạo intent |
| Story | `<tính năng>-ST<n>` | `APP-F012-ST1` | Script đổi từ `ST1` |
| Rule mới | `BR-<tính năng>-<n>` | `BR-APP-F012-1` | Script đổi từ `BR1` |

## Ký hiệu
| Ký hiệu | Nghĩa |
|---|---|
| `[ ]` `[-]` `[?]` `[R]` `[x]` `[S]` | Stage chưa làm, đang làm, chờ duyệt, đang sửa, đã duyệt, bỏ qua |
| `❓PO` | Ô không suy được, cần người điền. Không dùng làm dữ kiện |
| `[suy ra]` | AI suy luận ra; nguồn không nói trực tiếp |
| `[đề xuất]` | Đáp án AI đề xuất trong câu hỏi |
| `[uỷ quyền]` | PO để AI chọn |
| `[desc]` `[Q3]` `[KB-04 §3]` `[DEC5]` `[assumption]` | Thẻ nguồn trong artifact nội bộ |

## Cách dùng sai thường gặp
- "Scope" chỉ phạm vi tính năng In, Out, Potential. Cỡ yêu cầu là "profile".
- "Story" trong PO-Workflow là story nghiệp vụ, một intent AWS, một sprint. "User story" của AWS là phần đặc tả bên trong intent đó, do AWS viết. Không chia user story ở repo PO.
- "Unit" của AWS là phần việc kỹ thuật trong intent, không phải story. Không dùng chữ Unit cho story.
- Thời gian kế hoạch không phải ước lượng công việc. Không tách story chỉ để đủ số sprint.
- Brief không dùng mã `O<n>`, `S<n>`; viết nội dung bằng lời.
- "Extension" là chữ trong nguyên lý 8 của spec 2.0. Tên cơ chế là "plugin"; stage do PO-Workflow thêm là "plugin stage".
- "Sensor" là kiểm tự động của AWS; trong repo này là `po-tools.py check` và `trace`. Checklist tự kiểm gọi là "verification checklist".
- "Lead" trong bảng metadata là agent dẫn stage theo AWS.
- "Gate 1" đến "Gate 4" là tên cũ. Gọi theo stage: "gate của 2.4".
- Dữ kiện sản phẩm không ghi vào lệnh hoặc checklist. Ghi vào `domain.md` hoặc KB, để lệnh trỏ tới.
- Mã ngắn `ST1`, `BR1` chỉ dùng trong tài liệu của PO. Ra ngoài dùng mã đầy đủ.
