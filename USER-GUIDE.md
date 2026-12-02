# Hướng dẫn sử dụng PO-Workflow

Tài liệu này mô tả thao tác. Phương pháp và lý do của từng stage ở [README.md](README.md); thuật ngữ và họ mã ở [GLOSSARY.md](GLOSSARY.md).

| Người đọc | Mục cần đọc |
|---|---|
| PO | 1 tới 7, 9 tới 11 |
| Phía phát triển chạy AWS AI-DLC, kể cả agent AI của họ | 1, 8 |
| Người phụ trách quy trình | 2, 10 và [DOMAIN-SETUP.md](DOMAIN-SETUP.md) |

## Mục lục

1. [Quy trình tóm tắt](#1-quy-trình-tóm-tắt)
2. [Cài đặt](#2-cài-đặt)
3. [Cấu trúc thư mục](#3-cấu-trúc-thư-mục)
4. [Chạy một intent tới danh sách story](#4-chạy-một-intent-tới-danh-sách-story)
5. [Trả lời AI và duyệt](#5-trả-lời-ai-và-duyệt)
6. [Thay đổi yêu cầu sau khi duyệt](#6-thay-đổi-yêu-cầu-sau-khi-duyệt)
7. [Bàn giao sau khi duyệt](#7-bàn-giao-sau-khi-duyệt)
8. [Dành cho phía phát triển](#8-dành-cho-phía-phát-triển)
9. [Lệnh](#9-lệnh)
10. [Knowledge base của sản phẩm](#10-knowledge-base-của-sản-phẩm)
11. [Xử lý tình huống](#11-xử-lý-tình-huống)

## 1. Quy trình tóm tắt

Repo này chỉ phân tích nghiệp vụ. Mỗi yêu cầu phải chia thành từ hai story trở lên là một intent. Intent đi qua hai phase: Ideation xác định vấn đề, mục tiêu và phạm vi; Inception phân tích ảnh hưởng nghiệp vụ, so sánh phương án khi cần, sau đó chia yêu cầu thành các story. Mỗi story có một Story Brief và là đầu vào của một intent AWS AI-DLC do phía phát triển chạy trong một sprint. Thiết kế, đặc tả chi tiết và cách làm diễn ra trong intent AWS đó, không diễn ra ở repo này. Mỗi stage tạo một artifact và dừng ở một gate cho tới khi PO duyệt.

| Stage | Artifact | Gate | Thư mục trong intent |
|---|---|---|---|
| 1.1 Intent Capture & Framing | `intent-statement.md`, mục tiêu `O1` | Profile L: gate riêng. Profile M: duyệt chung với 1.4 | `ideation/intent-capture/` |
| 1.2 Market Research | `competitive-analysis.md` | Chỉ khi PO muốn so với sản phẩm khác | `ideation/market-research/` |
| 1.4 Scope Definition | `scope-document.md`, hạng mục In scope `S1`, story nháp | Có | `ideation/scope-definition/` |
| 1.7 Approval & Handoff, profile L | Initiative Brief một trang | Có | `ideation/approval-handoff/` |
| 2.31 Impact Analysis | `related-features-map.md`, `impact-matrix.md`, chỉ ở mức nghiệp vụ | Có | `inception/impact-analysis/` |
| 2.32 Solution Options | `solution-options.md`, phương án nghiệp vụ | Chỉ khi có từ hai hướng giải | `inception/solution-options/` |
| 2.4 Story Breakdown | `stories.md`: danh sách story `ST1`, rule mới `BR1`, một Story Brief cho mỗi story | Có | `inception/story-breakdown/` |
| Sau gate 2.4 | File Story Brief của từng story, Story List, story trên Jira | Không | `stories/` |
| Mỗi khi một story merge hoặc phát hành | Knowledge base cập nhật theo story, bảng Story trong `state.md` | Không | `domain/`, `state.md` |
| Khi một việc của người dùng đã phát hành trọn vẹn | User Guide | Không | `user-guide/` |

Profile quyết định số stage. Khi tạo intent, AI xét trước yêu cầu có phải chỉ là một story không, sau đó đề xuất profile kèm lý do; PO có quyền đổi. Khi phân vân giữa hai profile, chọn profile lớn hơn. Mọi dấu hiệu chọn profile đều là dấu hiệu nghiệp vụ, theo `engine/protocol/profiles.md`.

| Profile | Khi nào | Stage chạy | Số gate |
|---|---|---|---|
| Không tạo intent | Một vai và một mục tiêu, chạm một module, không đổi rule mà tính năng khác đang dùng, không chạm tính năng Hidden, vừa một sprint, không có tiêu chí trần nào | PO đưa thẳng yêu cầu vào AWS AI-DLC | 0 |
| M | Từ hai story, chạm tối đa hai module, không đổi rule đang được tính năng khác dùng, hướng giải đã rõ | 1.1 và 1.4 duyệt chung, 2.31, 2.4 | 3 |
| L | Một trong các dấu hiệu: từ ba module, đổi rule đang được tính năng khác dùng, chạm tính năng Hidden, nhiều hướng giải, không hoàn tác được về nghiệp vụ | 1.1, 1.4, 1.7, 2.31, 2.4; 1.2 và 2.32 khi cần | 5 tới 7 |

Gate là điểm dừng bắt buộc. AI không chuyển sang stage tiếp theo khi chưa có lời duyệt rõ ràng, vì mỗi artifact là nền cho artifact sau: lỗi ở Impact Matrix không được phát hiện sẽ đi thẳng vào Story Brief và vào intent AWS của từng story.

Đầu ra cho phía phát triển gồm Story Brief của từng story và story trên Jira. Quy tắc chia story, mã, điều kiện sẵn sàng và cách mở intent AWS nằm trong `engine/standards/`.

## 2. Cài đặt

### 2.1 Công cụ AI

PO dùng được nhiều công cụ AI, vì quy trình nằm trong `engine/` và `AGENTS.md`. Với Claude Code, bản terminal, ứng dụng desktop hoặc extension cho IDE đều dùng được; các lệnh như `/po`, `/new-intent` có sẵn trong `.claude/commands/`. Với công cụ khác, yêu cầu AI đọc `AGENTS.md`, sau đó đọc `engine/commands/<lệnh>.md` hoặc `engine/stages/<stage>.md` và làm theo.

### 2.2 Mở đúng thư mục gốc

Claude Code phải mở đúng thư mục gốc của repo, nơi có `AGENTS.md`, `engine/` và `.claude/`. Trong VS Code, chọn File, Open Folder, mở thư mục repo, sau đó mở một phiên Claude Code mới. Ở terminal, chuyển vào thư mục repo bằng `cd`, sau đó chạy `claude`.

Nếu Claude Code mở ở thư mục cha, hoặc repo chỉ được thêm như một thư mục phụ của phiên khác, Claude Code không nạp `.claude/settings.json` và `AGENTS.md` của repo. Khi đó hook không chạy và không có sổ ghi lời PO, nên lệnh duyệt và các lệnh quyết định đều từ chối và yêu cầu PO tự chạy trong terminal.

### 2.3 Git

Trên Windows, tải Git tại https://git-scm.com/download/win và giữ cài đặt mặc định. Trên Mac, Git có sẵn, hoặc chạy `xcode-select --install`.

Cấu hình một lần. Tên này được ghi vào cột Người quyết của mọi quyết định, nên dùng tên thật:

```bash
git config --global user.name "Họ Tên"
git config --global user.email "email@congty.vn"
```

### 2.4 Python và hook

Script `engine/scripts/po-tools.py` và hook `engine/scripts/po-hook.py` cần Python 3.9 trở lên. Không có Python thì quy trình vẫn chạy, nhưng AI phải kiểm thủ công thay cho bước kiểm bằng máy, và hook không ngăn được AI tự ghi duyệt.

Hook ghi mỗi câu PO gõ và mỗi lựa chọn PO bấm vào `.po/turns.jsonl` trên máy; file này không được commit. Lệnh duyệt và các lệnh quyết định dựa vào sổ này để xác nhận lời đó là của PO.

Kiểm tra môi trường sau khi cài đặt và mỗi khi thấy bất thường:

```bash
python3 engine/scripts/po-tools.py doctor
```

Lệnh kiểm tên git, Python, thư mục đang mở, hook ghi lượt PO đã chạy chưa, file chưa commit, nguồn knowledge base quá hạn đối chiếu, knowledge base của sản phẩm, độ dài sprint trong `domain/domain.md`, mã tính năng trùng, intent có danh sách story mà chưa có mã tính năng, và tên sản phẩm lọt vào phần quy trình dùng chung. Mỗi dòng không đạt có gợi ý cách sửa. Dòng "Hook ghi lượt PO" chuyển sang Đạt sau khi PO gõ câu đầu tiên trong một phiên mở đúng thư mục gốc.

### 2.5 Chụp màn hình cho User Guide

`.mcp.json` cấu hình sẵn Playwright để chụp màn hình. Lần đầu mở repo, Claude Code hỏi có cho phép MCP server này không; chọn đồng ý. Không dùng Playwright thì gõ `skip-screenshot` khi viết User Guide.

## 3. Cấu trúc thư mục

```
po-workflow/
├── AGENTS.md                  quy tắc cho mọi công cụ AI
├── CLAUDE.md                  một dòng, nạp AGENTS.md cho Claude Code
├── README.md                  phương pháp, chuẩn bàn giao, mức độ sẵn sàng áp dụng
├── USER-GUIDE.md              file này
├── DOMAIN-SETUP.md            đưa một sản phẩm mới vào quy trình
├── GLOSSARY.md                thuật ngữ, tên stage, họ mã
├── CHANGELOG.md · VERSION     phiên bản quy trình và cách nâng cấp
├── engine/                    quy trình dùng chung cho mọi sản phẩm
│   ├── stages/                mỗi stage một file
│   ├── commands/              lệnh: po, new-intent, po-status, po-review, po-replay, po-stories, story-status, po-evaluate, change-request, generate-user-guide, new-domain
│   ├── protocol/              quy định chung: stage, gate, review, câu hỏi, profile
│   ├── templates/             mẫu artifact, mẫu domain, mẫu yêu cầu
│   ├── verification/          checklist của từng stage và từng lệnh
│   ├── agents/ai-reviewer.md  reviewer độc lập
│   ├── standards/             nguyên tắc chia story, quy ước mã, quy ước đặt tên, quy tắc bàn giao, sơ đồ, chuẩn knowledge base, ADR
│   ├── knowledge/             kiến thức vai PO lấy từ AWS
│   ├── scripts/               po-tools.py: kiểm tra, truy vết, duyệt, quyết định, Story Brief, Story List, chỉ mục; po-hook.py: hook của Claude Code
│   └── tests/                 dữ liệu kiểm thử của script, dành cho người sửa quy trình
├── domain/                    knowledge base của sản phẩm: domain.md, các file KB, corner checklist
├── memory/
│   ├── team.md                bài học dùng chung, đi theo quy trình
│   └── project.md             bài học của sản phẩm đang cài, kể cả ngưỡng cỡ story đã hiệu chỉnh
├── .claude/                   cấu hình riêng cho Claude Code: lối tắt cho lệnh, quyền, hook
├── .po/                       sổ lượt người trên máy này, không commit
└── intents/
    ├── INDEX.md               chỉ mục story cho phía phát triển: brief, tag, điều kiện sẵn sàng, issue Jira
    └── 261009-ten-intent/
        ├── intent.md          bối cảnh, mã tính năng, người phụ trách, Jira Epic, thời gian kế hoạch
        ├── state.md           đang ở stage nào, việc kế tiếp, trạng thái từng story
        ├── decisions.md       quyết định nguyên văn, change request, sổ rủi ro
        ├── memory.md          nhật ký của AI trong lúc làm
        ├── inputs/            tài liệu đầu vào
        ├── ideation/  inception/
        ├── stories/           Story Brief của từng story, Story List, bảng ghép story với issue Jira
        └── reviews/  verification/  archive/  user-guide/  evaluation/
```

`state.md` cho biết intent đang ở đâu, ai làm gì tiếp, và sau gate 2.4 thì story nào đã merge, đã phát hành. `decisions.md` là bộ nhớ của intent; AI tra file này để không hỏi lại câu đã có đáp án. Không xoá hai file này. `archive/` chứa bản đã duyệt và không được sửa.

## 4. Chạy một intent tới danh sách story

### 4.1 Tạo intent

```
/new-intent Báo cáo giai đoạn 1
```

Trước khi tạo gì, AI đọc mô tả yêu cầu, knowledge base và ngưỡng cỡ story trong `memory/project.md` để xét yêu cầu có phải chỉ là một story không. Nếu đúng mọi dấu hiệu ở mục 1, AI không tạo intent mà nói một dòng kèm lý do: đưa thẳng yêu cầu vào AWS AI-DLC bằng plan bỏ Ideation như `classic`. PO vẫn muốn tạo intent thì nói, AI làm tiếp.

Khi tạo intent, AI tạo thư mục `intents/<YYMMDD>-bao-cao-giai-doan-1/`, cấp mã tính năng, đọc nhanh knowledge base để ước lượng vùng bị chạm, sau đó hỏi một câu để xác nhận profile, ví dụ "Profile M: 4 stage, 3 gate, Depth Standard, reviewer ở 2.4. Đồng ý, đổi profile, hay đổi depth?".

Đặt tài liệu đầu vào như mô tả yêu cầu, email, biên bản họp, ảnh vào `inputs/`. Khi chưa có mô tả, AI chép mẫu `inputs/request.md` gồm hiện trạng, điều muốn thay đổi, trong và ngoài phạm vi, điều không được thay đổi, mốc thời gian, câu hỏi mở; PO gửi mẫu cho người yêu cầu điền. Mục "Điều không được thay đổi" có tác động lớn nhất tới phân tích ảnh hưởng và đi thẳng vào Story Brief. Trong `intent.md`, ghi mã Jira Epic, thời gian kế hoạch nếu có, và tên người phụ trách: PO, người phê duyệt, đầu mối phía phát triển là người mở intent AWS cho các story.

### 4.2 Gọi /po

```
/po 261009-bao-cao-giai-doan-1
```

Mỗi lần gọi, AI đọc `state.md` và chạy stage kế tiếp hoặc tiếp tục stage đang làm dở. Khi làm nhiều intent song song, luôn ghi tên intent trong lệnh. Không có lệnh riêng cho từng stage; muốn chạy một stage cụ thể thì yêu cầu "chạy 2.31". Khi mọi stage đã duyệt hoặc bỏ qua, `/po` gợi ý việc tiếp theo: `/po-stories`, `/story-status` hoặc `/generate-user-guide`.

Mỗi stage đi qua bảy bước: AI đọc thông tin nền, hỏi, tóm tắt để PO xác nhận, viết artifact, tự kiểm tra, ghi nhật ký, trình gate. Cách trả lời ở mục 5.

### 4.3 Ideation

Ở 1.1, AI hỏi về vấn đề, cách người dùng xử lý hiện tại, mục tiêu đo được, lý do làm lúc này, các bên liên quan và người phê duyệt. Mỗi mục tiêu có mã `O1`, `O2`, kèm chỉ số, giá trị hiện tại, giá trị mục tiêu và thời điểm đo; `/po-evaluate` đo lại các mục tiêu này sau phát hành.

Ở 1.4, AI hỏi về phạm vi In, Out, Potential, mức ưu tiên Must, Should, Could, Won't, phụ thuộc, thời gian kế hoạch và mốc cứng. Mỗi hạng mục In scope có mã `S1`, `S2`. AI chia nhu cầu thành story nháp `ST1`, `ST2`, mỗi story nháp ghi mục tiêu mà nó phục vụ; 2.4 chốt danh sách sau. Profile M duyệt 1.1 và 1.4 chung một gate.

Stage 1.2 chỉ chạy khi PO muốn so sánh với sản phẩm khác; danh sách sản phẩm so sánh mặc định ghi trong `domain/domain.md`.

Stage 1.7 chỉ có ở profile L. AI tóm tắt phase thành Initiative Brief một trang. Người phê duyệt quyết định dừng thì PO nói "dừng intent này"; AI hỏi lại một câu, ghi quyết định kèm lý do và chuyển intent sang Archived. Cách này dùng được ở mọi lúc, không riêng 1.7.

### 4.4 Inception

Ở 2.31 Impact Analysis, AI trình Related Features Map gồm module, màn hình, dữ liệu nghiệp vụ, vai, rule hiện tại, thông báo, báo cáo và tính năng Hidden liên quan. PO rà soát và bổ sung phần thiếu; nhận ra phần thiếu trong một bản nháp nhanh hơn tự liệt kê từ đầu. Sau đó AI dựng Impact Matrix 10 vùng ở mức nghiệp vụ và chuyển mọi xung đột cho PO quyết định. Stage không phân tích API, bảng dữ liệu hay cách làm; phần đó AWS làm trong từng intent. Kết quả của stage này là nguồn của mục Không được thay đổi trong từng Story Brief.

Stage 2.32 Solution Options chỉ chạy khi có từ hai hướng giải hoặc PO chưa có hướng. Phương án được so ở mức nghiệp vụ: đổi quy trình, cấu hình, mở rộng tính năng có sẵn, làm mới, mua hoặc tích hợp, cắt phạm vi. PO đã có định hướng thì AI nhận xét và đề xuất thêm; chưa có thì AI dựng hai tới ba phương án cùng phương án giữ nguyên, chấm theo bảy tiêu chí có trọng số và đưa khuyến nghị. Duyệt gate nghĩa là chọn phương án.

Ở 2.4 Story Breakdown, AI chia yêu cầu thành story theo `engine/standards/story-splitting.md`:

1. AI dựng bản đồ story theo vai và bước trong hành trình, áp tiêu chí trần T1 tới T9 để tách và tiêu chí sàn S1 tới S5 để gộp, sau đó đề xuất danh sách story kèm tiêu chí đã áp. Ví dụ, T3 nghĩa là story có từ hai vai hưởng giá trị khác nhau thì tách; S1 nghĩa là phần không nghiệm thu được độc lập thì gộp.
2. Số story do tiêu chí nghiệp vụ quyết. Thời gian kế hoạch chỉ dùng để kiểm: mục Kiểm cỡ so số story với số sprint được cấp, tính từ độ dài sprint ghi ở khoá `sprint_weeks` của `domain/domain.md`. Số story nhiều hơn số sprint thì PO quyết cắt phạm vi hoặc xin thêm thời gian; ít hơn thì không tách thêm.
3. Rule mới của yêu cầu mang mã `BR1`, `BR2`, mỗi rule có một story gốc. Brief của mọi story dùng rule đó trích nguyên văn.
4. Mỗi story ghi thứ tự, phụ thuộc, và việc của người dùng mà nó hoàn thành hay chỉ làm một phần; User Guide viết theo cột này.
5. Mỗi story có một Story Brief tự đứng được, gồm mười mục: Bối cảnh, Vai và mục tiêu, Vị trí trong yêu cầu, Trong phạm vi, Ngoài phạm vi, Luồng nghiệp vụ, Business rule, Không được thay đổi, Điều kiện nghiệm thu, Câu hỏi còn mở. Người đọc brief chỉ có brief và knowledge base của sản phẩm, nên brief không dùng mã mục tiêu hay mã hạng mục mà viết nội dung bằng lời. Điều kiện nghiệm thu ghi kết quả nghiệp vụ quan sát được, không viết Given/When/Then, không ghi field hay màn hình.

Brief chốt mọi điều mà nếu để trống thì AWS phải quay lại hỏi PO giữa sprint: phạm vi, rule, quyết định, điều không được thay đổi. AWS viết phần đặc tả trong từng intent: user story bên trong story, tiêu chí chấp nhận chi tiết, field, validate, thông báo, màn hình. Câu hỏi chỉ là chi tiết đặc tả thì AI không hỏi PO, mà ghi vào mục Câu hỏi còn mở của brief để AWS hỏi tiếp.

Trước gate, script kiểm mỗi brief đủ mười mục, rule mới trích giống nhau giữa các brief, mã mục tiêu và mã hạng mục không lọt vào brief, phụ thuộc không hai chiều, story có từ hai vai hoặc luồng hơn bảy bước. Script cũng truy vết: mọi mục tiêu và hạng mục In scope có story, mọi story truy về mục tiêu và hạng mục có thật, rule mới có story gốc đứng trước story dùng nó. Duyệt gate 2.4 là xác nhận cả danh sách lẫn nội dung từng brief, vì brief đi thẳng vào AWS. Sau gate 2.4 không còn stage nào trong repo này; việc tiếp theo ở mục 7.

## 5. Trả lời AI và duyệt

### 5.1 Questions file

Mỗi stage có một file câu hỏi, ví dụ `story-breakdown-questions.md`. Mỗi câu gồm:

- nhãn người trả lời: `[PO]`, `[Người yêu cầu]`, hoặc vai khác theo `engine/protocol/question-format.md` và `domain.md`;
- tối đa bốn lựa chọn và `X. Khác`; lựa chọn AI đề xuất có ghi nguồn;
- dòng `Chặn: có` khi AI không viết tiếp được nếu thiếu đáp án;
- dòng `[Answer]:` để ghi câu trả lời.

Lần đầu, AI hỏi PO muốn trả lời theo cách nào và dùng cách đó cho cả intent:

| Cách | PO làm gì |
|---|---|
| Guide me | AI hỏi từng câu trong cửa sổ hội thoại, PO chọn, AI ghi vào file |
| Edit file | PO mở file, điền sau `[Answer]:`, báo đã điền xong |
| Chat | PO viết tự nhiên trong một lượt, AI tách ra từng câu |

AI coi người trả lời là người có đủ thông tin, nên đặt đủ câu hỏi để lấy thông tin đó. Đầu file câu hỏi có bảng Độ phủ: mỗi chủ đề của stage hoặc đã có câu trả lời trong đầu vào, hoặc có câu hỏi. Số câu tăng theo depth và theo mức mơ hồ của đầu vào; mỗi câu có lựa chọn "Chưa xác định" để người trả lời không phải chọn bừa.

Điều knowledge base đã trả lời thì AI không hỏi từng câu, mà gom thành câu đầu tiên "Những điều KB đã trả lời": mỗi dòng gồm câu hỏi, đáp án, nguồn và một đoạn trích ngắn. PO trả lời Đúng hết, hoặc nêu điểm cần sửa. Knowledge base là bản chụp và có thể đã cũ, nên PO cần đọc kỹ danh sách này; điểm PO sửa được ghi làm câu trả lời và AI cập nhật knowledge base theo.

AI ghi câu trả lời nguyên văn và phân tích lại toàn bộ trước khi viết artifact. Câu còn trống, câu trả lời mơ hồ như "tuỳ", "chắc là", "như cũ", hoặc hai câu mâu thuẫn nhau thì AI hỏi tiếp; AI không viết artifact khi còn câu chưa trả lời. Các câu cùng nhãn đứng cạnh nhau, để PO chuyển cả nhóm cho đúng người hoặc họp theo nhóm, sau đó điền theo cách Edit file.

PO có thể giao cho AI chọn theo đề xuất ở một câu hỏi. AI ghi `[uỷ quyền]` kèm nguyên văn và báo đã chọn gì. Uỷ quyền chỉ áp cho câu hỏi của stage đang chạy, không áp cho bước xác nhận tóm tắt, xác nhận giả định hoặc gate.

### 5.2 Tóm tắt và giả định

Trước khi viết artifact, AI tóm tắt mọi câu trả lời và hỏi Looks correct hoặc Request changes. Ở 1.1 và 1.4, AI liệt kê thêm các giả định để PO chấp nhận hoặc chuyển thành câu hỏi. Đây là bước phát hiện hiểu nhầm với chi phí thấp nhất.

### 5.3 Gate

AI trình thông điệp hoàn thành gồm tiêu đề, bảng artifact tóm tắt bằng số, kết quả review và finding còn mở, đường dẫn để mở, stage kế tiếp và việc của từng người. Nếu PO đã sửa AI trong stage, trước khi hỏi duyệt AI hỏi có giữ lần sửa đó cho lần sau không, theo mục 5.5. PO chọn một trong bốn lựa chọn:

| Lựa chọn | Kết quả |
|---|---|
| Approve | Đi tiếp. Script đặt phiên bản, chụp bản duyệt vào `archive/`, ghi quyết định |
| Request Changes | AI sửa theo nội dung PO nêu và trình lại |
| Accept as-is | Từ lần Request Changes thứ ba, nhận bản hiện tại kèm điều kiện và lý do |
| Approve, và thêm stage | Duyệt stage này và chạy ngay sau một stage ngoài profile, ví dụ 2.32 |

AI hiểu lời duyệt viết bằng câu tự nhiên. Câu "Ok nhưng đổi tên story ST2" là duyệt kèm chỉ thị: AI sửa, báo một dòng, hỏi lại "Duyệt bản đã sửa?", và chỉ ghi duyệt sau khi PO trả lời. Câu trả lời không rõ thì AI hỏi lại và không coi đó là lời duyệt.

AI không tự duyệt được. Lệnh duyệt chỉ ghi khi lời duyệt có nguyên văn trong một lượt của PO sau lần sửa artifact cuối. Khi script từ chối, AI nêu lý do và hỏi lại PO. PO được hỏi thêm trong bốn trường hợp:

| Trường hợp | PO làm gì |
|---|---|
| Bước kiểm bằng máy còn cảnh báo thông thường | Yêu cầu sửa, hoặc trả lời chấp nhận kèm lý do |
| Còn câu chặn chưa trả lời, GAP hoặc ORPHAN của truy vết ở 2.4, hoặc mã có ở bản duyệt trước mà bản này không còn | AI liệt kê từng mục kèm mã và nội dung. PO yêu cầu sửa, hoặc quyết định riêng từng mục bằng một câu có nêu đúng mã, ví dụ "Hoãn Q3 sang đợt sau, ST4 xuất báo cáo tháng chuyển sang intent khác" |
| Artifact đổi sau lần AI Reviewer xem | Chạy review lại, hoặc xác nhận duyệt mà không review lại |
| Dùng công cụ AI không có hook | Tự chạy lệnh duyệt trong terminal theo lệnh AI đưa |

Bản nháp mang phiên bản 0.x. Lần duyệt đầu là 1.0; mỗi lần duyệt lại sau change request tăng số phụ.

### 5.4 Quyết định ngoài gate

Năm quyết định dưới đây đổi trạng thái của intent, nên chỉ được ghi khi PO nói rõ. AI hỏi, chờ PO trả lời, sau đó chạy lệnh với lời PO; lời đó phải nằm trong ba lượt gần nhất của PO. Hook không cho AI sửa tay các dòng tương ứng.

| Quyết định | PO nói, ví dụ | Lệnh AI chạy |
|---|---|---|
| Bỏ qua một stage | "Bỏ qua 1.2 vì không cần so với sản phẩm khác" | `po-tools.py skip` |
| Đổi profile giữa M và L | "Nâng lên profile L vì đổi rule mà tính năng khác đang dùng" | `po-tools.py profile` |
| Bật, tắt AI Reviewer, bước tóm tắt, câu hỏi bài học | "Tắt reviewer cho intent này" | `po-tools.py switch` |
| Nhận, hoãn, bác hoặc đóng một change request | "Nhận CR2, mở lại 2.4" | `po-tools.py cr` |
| Mở lại gate đã ghi nhầm Approve | "Ghi nhầm duyệt 1.4, mở lại gate" | `po-tools.py reopen` |

Stage 1.2 và 2.32 là stage có điều kiện. Khi điều kiện không xảy ra, AI tự ghi bỏ qua kèm lý do và báo một dòng; PO muốn chạy thì chọn Approve, và thêm stage ở gate trước, hoặc nói "thêm stage 2.32".

Giữa chừng phát hiện yêu cầu thực ra chỉ là một story thì AI nói ngay. PO quyết dừng intent bằng lời, theo cách ở mục 4.3, và đưa yêu cầu thẳng vào AWS AI-DLC.

### 5.5 Bài học

AI chỉ hỏi về bài học khi PO đã sửa AI trong stage: PO chọn Request Changes, hoặc nói AI làm sai hay hiểu sai. Lần sửa nào là một cách làm đúng cả cho lần sau thì AI hỏi: "Anh/chị đã yêu cầu <thay đổi>. Giữ cho lần sau không?" với ba lựa chọn: Có, cho sản phẩm này, ghi vào `memory/project.md`; Có, cho mọi sản phẩm, ghi vào `memory/team.md`, file đi theo engine; Không. Sửa một lần cho xong như lỗi chính tả hay một tên sai thì AI không hỏi. Không có lần sửa nào thì AI đi thẳng vào câu hỏi duyệt. PO muốn AI nhớ một điều thì nói thẳng, như "lần sau nhớ..."; AI ghi luôn và báo đã ghi ở đâu. Bài học có hiệu lực từ stage kế tiếp và không áp ngược cho stage đã duyệt.

## 6. Thay đổi yêu cầu sau khi duyệt

Thay đổi nhỏ trong stage đang mở chỉ cần sửa và trình lại gate. Mọi thay đổi chạm stage đã duyệt đi qua `/change-request`; lệnh cũng tự kích hoạt khi PO nói "đổi yêu cầu" hoặc "bổ sung". Thứ tự xử lý:

1. AI ghi `CR<n>` vào bảng Change requests của `decisions.md` với trạng thái Chờ quyết.
2. AI đánh giá: mã bị chạm, story nào đã lên Jira, đang chạy trong AWS hay đã merge, mục tiêu bị ảnh hưởng, công sức, độ khẩn, rủi ro mới. AI đề xuất stage phải quay lại.
3. PO quyết định Nhận, Hoãn hoặc Bác. AI ghi quyết định bằng `po-tools.py cr`; với Nhận, lệnh mở lại các stage đã duyệt bị chạm.
4. AI chụp artifact bị chạm vào `archive/` với nhãn pre-CR, chạy xuôi từ stage đó và chỉ sửa phần bị chạm.
5. Mỗi artifact sửa xong được trình lại gate. Khi mọi stage mở lại đã được duyệt lại, AI đóng CR bằng `po-tools.py cr` với lời PO.

Ba trường hợp thường gặp sau khi story đã vào AWS đều mở lại 2.4:

| Trường hợp | Cách xử lý |
|---|---|
| Phía phát triển báo AWS Units Generation cho thấy story vượt một sprint | PO tách story qua change request. Story đang chạy trong AWS giữ mã; phần tách ra nhận số story mới |
| PO trả lời một câu trong intent AWS, và câu trả lời chạm tới story chưa bắt đầu | PO sửa brief của story đó qua change request trước khi mở intent AWS của nó |
| Đổi rule nghiệp vụ, tách, gộp hoặc thêm story | Chỉ sửa story bị chạm; sinh lại brief và Story List, đẩy lại Jira |

Thay đổi chạm một story đang chạy trong AWS là việc của intent AWS đó: PO trả lời trong intent và không mở intent mới cho cùng một story; chỉ sửa `stories.md` khi cần giữ các story khác nhất quán. Thay đổi chạm story đã merge là yêu cầu mới, đi qua intent mới của repo này, hoặc thẳng vào AWS nếu chỉ là một story.

Khi duyệt lại, script so mã với bản đã duyệt trước. Mã nào bị bỏ phải được giữ dòng kèm chữ "bỏ", "chuyển sang" hoặc "gộp vào"; mã biến mất không có ghi chú thì lệnh duyệt từ chối. Mã story không đánh lại. Khi `stories.md` đổi, phiên bản tăng, PO gắn tag mới, chạy lại `/po-stories` để sinh lại brief, Story List và đẩy lại Jira, sau đó cập nhật chỉ mục. Story đã có intent AWS mà brief đổi thì AI nhắc PO báo phía phát triển một dòng: story nào, đổi gì.

## 7. Bàn giao sau khi duyệt

### 7.1 Sinh Story Brief và đưa story lên Jira

```
/po-stories <intent>
```

AI trình bản xem trước: mỗi story một dòng, mã đầy đủ như `APP-F012-ST1`, kèm tên, ưu tiên, phụ thuộc, Epic, kết quả điều kiện sẵn sàng và mã issue trên Jira nếu đã đẩy. Bảng Danh sách story không khớp các mục `## ST<n>` của `stories.md` làm lệnh dừng và báo lý do; sửa `stories.md` sau khi đã duyệt phải qua change request. Muốn xem riêng một story thì dùng `po-tools.py stories intents/<intent> --story ST2`.

Khi PO đồng ý, AI chạy `po-tools.py stories intents/<intent> --write` và ghi hai loại file, chỉ khi `stories.md` đã duyệt:

- `intents/<intent>/stories/<tính năng>-ST<n>.md`: Story Brief của từng story, mã ngắn đổi sang mã đầy đủ, kèm dòng ghi bản danh sách story và người duyệt. Đây là đầu vào của intent AWS. Hook chặn sửa tay các file này.
- `intents/<intent>/stories/story-list-v<phiên bản>.csv`: Story List theo mẫu import CSV của Jira, mỗi story một dòng. Description là Story Brief; Priority lấy từ cột Ưu tiên: Must thành Highest, Should thành High, Could thành Medium; Labels là mã tính năng và mã story đầy đủ; Comment ghi bản danh sách story, kết quả điều kiện sẵn sàng và story phải merge trước. So với bản CSV trước, script in story đổi, mới, bỏ.

Phiên Claude Code đã nối Jira MCP thì AI đẩy story thẳng lên Jira, không cần import:

1. AI chạy `po-tools.py jira-sync intents/<intent>` và trình bảng kế hoạch: story nào tạo, cập nhật, giữ nguyên, hoặc gắn nhãn `removed-from-stories` vì không còn trong danh sách. Story chưa đạt điều kiện sẵn sàng vẫn được đẩy, mang nhãn `not-ready` và comment ghi lý do. Issue không bao giờ bị xoá; story được phụ thuộc, theo cột Phụ thuộc của bảng Danh sách story, trở thành liên kết "is blocked by".
2. Story đã đẩy trước đó mà bị sửa tay trên Jira thì AI báo; PO chọn giữ bản trên Jira hoặc ghi đè.
3. PO đồng ý, ví dụ "đồng ý đẩy lên Jira". AI tạo, cập nhật issue qua MCP, sau đó ghi kết quả bằng `jira-sync --record`. Script chỉ ghi khi lời đồng ý có trong 3 lượt gần nhất của PO.
4. PO commit `stories/` và `decisions.md`.

Không có Jira MCP thì PO import file CSV bằng chức năng import CSV của Jira. Có story đổi so với bản CSV trước thì PO sửa các story đó trên Jira; story mới thì import riêng.

Trước lần đầu đưa story lên Jira, kiểm hai điểm:

- `domain/domain.md` có `jira_project_key` và `jira_project_name` ở frontmatter. Hai khoá này được khai báo khi dựng knowledge base của sản phẩm, theo DOMAIN-SETUP.md.
- Dòng Jira Epic trong `intent.md` có mã Epic.

### 7.2 Gắn tag và cập nhật chỉ mục

Mỗi lần duyệt `stories.md`, script in tên tag gợi ý `<intent>/stories-v<phiên bản>`. PO commit `stories.md` đã duyệt cùng thư mục `stories/`, gắn tag và đẩy tag lên:

```bash
git tag <intent>/stories-v1.0
git push origin <intent>/stories-v1.0
python3 engine/scripts/po-tools.py index --write
```

Lệnh cuối cập nhật `intents/INDEX.md`, mỗi story một dòng: tên, bản danh sách story, story phải merge trước, điều kiện sẵn sàng, mã issue Jira, file brief và tag. Commit file này. Phía phát triển lấy brief theo tag, nên luôn đọc đúng bản đã duyệt.

### 7.3 Trước khi bàn giao cho phía phát triển

```bash
python3 engine/scripts/po-tools.py dor intents/<intent>
```

Thêm `--story ST2` để kiểm riêng một story. Script in story nào đạt, story nào chưa và lý do, theo năm điều kiện ở `engine/standards/handoff-rules.md` mục Điều kiện sẵn sàng: `stories.md` đã duyệt; brief đủ mười mục; brief không còn `❓PO` và không còn câu hỏi ghi `(chặn)`; rule mới trích đúng nguyên văn; story phụ thuộc cũng đạt. Kết quả cũng ghi ở cột Comment của file CSV. Chỉ bàn giao các story đạt. Thiết kế, ước lượng và tiêu chí chấp nhận chi tiết diễn ra trong intent AWS.

Knowledge base của sản phẩm cần nằm trong knowledge của space AWS để mọi intent cùng đọc rule đang có. PO đưa knowledge base vào đó, và đồng bộ lại mỗi khi knowledge base đổi, nhất là sau `/story-status`.

### 7.4 Khi story bắt đầu, merge hoặc phát hành

`/po-stories` tạo bảng Story trong `state.md`, mỗi story một dòng, trạng thái `chưa mở`. Phía phát triển báo PO khi mở intent AWS cho một story, khi story merge và khi story phát hành tới người dùng. PO chạy:

```
/story-status 261009-bao-cao-giai-doan-1 ST1 started
/story-status 261009-bao-cao-giai-doan-1 ST1 merged
/story-status 261009-bao-cao-giai-doan-1 ST1 released
```

AI không tự suy trạng thái từ Jira hay repo code; PO là người báo. Trạng thái này quyết định cách xử lý khi yêu cầu đổi: story `chưa mở` thì sửa brief, story `started` thì PO trả lời trong intent AWS đang chạy, story đã `merged` thì thay đổi là yêu cầu mới.

Với `started`, AI kiểm story đạt điều kiện sẵn sàng và story phụ thuộc đã merge, sau đó ghi nhãn intent AWS và ngày bắt đầu.

Với `merged`, AI:

1. Cập nhật knowledge base theo phần story thay đổi. Rule mới của story, như `BR1`, nhận thêm mã của knowledge base dạng `BR-<MODULE>-NN`, giữ kèm mã đầy đủ, ghi nguồn là mã story đầy đủ và bản danh sách story. Story làm khác brief thì AI ghi theo cái đã làm và nói PO một dòng.
2. Ghi phần của story là Hidden khi người dùng chưa thấy tính năng.
3. Ghi số sprint thực tế, tính từ ngày bắt đầu tới ngày merge theo độ dài sprint, và số câu AWS hỏi lại PO.
4. Story vượt một sprint hoặc xong trong chưa tới nửa sprint: AI hỏi PO có ghi lại để chia story lần sau không, kèm đặc điểm nghiệp vụ của story. PO đồng ý thì AI ghi ngay vào `memory/project.md` mục Cỡ story, không chờ gate.
5. Báo story nào đang chờ story này merge và nay bắt đầu được, và nhắc đồng bộ knowledge base sang space AWS.

Với `released`, AI đổi trạng thái phần của story trong knowledge base từ Hidden sang Active; chưa chạy bước `merged` thì AI làm bước đó trước. Sau đó AI xét cột Việc của người dùng trong bảng Danh sách story: việc nào có mọi story liên quan đã phát hành thì AI đề xuất viết User Guide cho việc đó.

Mọi trạng thái đều ghi vào bảng Story của `state.md`, cùng một dòng Log. Bài học về cỡ story cho tiêu chí T1 về thời gian một ngưỡng thật cho lần chia story sau. Mọi story đã phát hành thì AI đề xuất đóng intent. `/story-status` không sửa `stories.md` hay file brief.

### 7.5 User Guide và đánh giá sau phát hành

```
/generate-user-guide <intent>
```

User Guide viết theo việc của người dùng, không viết theo story. AI hỏi việc nào cần viết; mọi story của việc đó phải đã ghi `released` qua `/story-status`, nếu chưa thì AI dừng và nói story nào còn thiếu. Nguồn theo thứ tự tin cậy: sản phẩm đang chạy, artifact AWS của các intent liên quan khi đường dẫn đã ghi trong `domain.md`, Story Brief, knowledge base. Bài viết nằm ở `user-guide/` trong intent; việc đã có bài thì story sau cập nhật bài đó.

```
/po-evaluate <intent>
```

Chạy theo thời điểm đo của từng mục tiêu `O<n>` trong Intent Statement, khi mọi story phục vụ mục tiêu đó đã phát hành. AI hỏi người đo giá trị thực tế, so với giá trị mục tiêu và đưa khuyến nghị để PO quyết.

### 7.6 Trước khi mở quyền repo

Phía phát triển cần quyền đọc repo của PO để lấy brief theo tag, nên họ cũng đọc được `decisions.md`, `memory.md` và questions file. Rà thông tin nhạy cảm như tài khoản môi trường thử nghiệm trước khi mở quyền. Workflow gitleaks trong `.github/` quét mỗi lần đẩy lên.

## 8. Dành cho phía phát triển

Repo của PO không có bước nào của Design hay Tech. Mỗi story là một intent AWS AI-DLC do phía phát triển chạy trong một sprint; thiết kế, đặc tả chi tiết, xây dựng và kiểm thử diễn ra trong intent đó. Quy tắc đầy đủ ở `engine/standards/handoff-rules.md` và `engine/standards/naming-conventions.md`.

### 8.1 Nhận Story Brief

1. Đọc `intents/INDEX.md` để biết story nào đã sẵn sàng, file brief, tag, mã issue Jira và story phải merge trước.
2. Lấy brief theo tag, bằng `git show <intent>/stories-v<phiên bản>:intents/<intent>/stories/<mã story đầy đủ>.md` hoặc qua GitHub MCP server của công cụ đang dùng. Description của story trên Jira là cùng nội dung, nhưng bản chính thức là file theo tag.
3. Brief tự đứng được: người đọc chỉ cần brief và knowledge base của sản phẩm. Rule mới của yêu cầu có mã đầy đủ như `BR-APP-F012-1` và được trích nguyên văn trong mọi brief dùng nó; rule đã có trong hệ thống ghi mã knowledge base kèm chữ `(KB)`.
4. Chỉ nhận story đạt điều kiện sẵn sàng. Story mang nhãn `not-ready` trên Jira thì chờ PO xử lý lý do ghi ở comment. Story mang nhãn `removed-from-stories` không còn trong danh sách; không làm tiếp.

### 8.2 Mở intent AWS cho một story

- Dùng plan bỏ Ideation, như `classic`. Plan chạy Ideation sẽ làm lại phần Intent Capture và Scope Definition đã làm ở repo của PO.
- Lời mở intent nêu tên file brief, để AWS ghi brief vào knowledge của intent đó, ví dụ `/aidlc Read ./po/APP-F012-ST1.md and build what it describes`. Đường dẫn là nơi phía phát triển đặt bản brief lấy theo tag.
- Nhãn intent chứa mã story đầy đủ viết thường, ví dụ `261208-app-f012-st1-khoa-tai-khoan`, để tìm được intent theo mã story.
- Brief ghi "Bắt đầu sau ST<n> đã merge" thì không mở intent trước khi story đó merge, để AWS đọc được code thật.
- Dòng nào trong artifact AWS có mã riêng của AWS mà bắt nguồn từ rule mới của PO thì ghi mã đầy đủ trong ngoặc ngay sau, như `BR1.1 (BR-APP-F012-1)`.
- Không sửa Description của story trên Jira. Nội dung nghiệp vụ chỉ đổi khi PO đổi danh sách story qua change request; khi đó PO cập nhật story và báo phía phát triển.

### 8.3 Câu hỏi nghiệp vụ trong intent

Câu hỏi AWS gắn vai Product owner do PO trả lời ngay trong intent AWS. Brief đã chốt phạm vi, rule, quyết định và điều không được thay đổi, nên phần hỏi của AWS chủ yếu là xác nhận; câu ở mục Câu hỏi còn mở của brief là câu PO để AWS hỏi tiếp. Câu trả lời chạm tới story chưa bắt đầu thì PO sửa brief của story đó trước khi phía phát triển mở intent của nó.

### 8.4 Báo PO

| Khi nào | Báo PO | PO làm gì |
|---|---|---|
| Mở intent AWS cho story | Mã story đầy đủ, nhãn intent AWS | Chạy `/story-status <intent> ST<n> started` |
| Story merge | Mã story đầy đủ, mã issue Jira, số câu AWS đã hỏi PO | Chạy `/story-status <intent> ST<n> merged`: cập nhật knowledge base, ghi số sprint thực tế, mở đường cho story phụ thuộc |
| Story phát hành tới người dùng | Mã story đầy đủ | Chạy `/story-status <intent> ST<n> released`, xét viết User Guide |
| AWS Units Generation cho thấy story vượt một sprint | Dừng intent, báo story nào và phần nào lớn | Tách story qua `/change-request`; story đang chạy giữ mã, phần tách ra nhận số mới |
| Story xong quá sớm hoặc vượt sprint | Thời gian thực tế | Ghi lại để hiệu chỉnh ngưỡng cỡ story |

### 8.5 Nhánh và commit

Quy ước này có hiệu lực khi phía phát triển đồng ý, theo `engine/standards/naming-conventions.md` mục 7. Đặt tên nhánh `<loại>/<key Jira>-<mô tả>`, ví dụ `feat/APP-123-khoa-tai-khoan`; key Jira viết hoa để Jira tự liên kết nhánh với story. Viết commit theo Conventional Commits và thêm trailer ở cuối thông điệp:

```
feat(auth): khoá tạm tài khoản sau nhiều lần đăng nhập sai

Refs: APP-123
Feature: APP-F012
Story: APP-F012-ST1
```

`Refs` là key Jira của story, `Feature` là mã tính năng, `Story` là mã story đầy đủ. Cách đặt tên bên trong code, test và API là việc của phía phát triển.

## 9. Lệnh

| Lệnh | Dùng khi |
|---|---|
| `/new-intent <tên>` | Xét yêu cầu có phải chỉ là một story không; nếu không, tạo intent, cấp mã tính năng, chọn profile M hoặc L |
| `/po <intent>` | Chạy stage kế tiếp hoặc tiếp tục stage đang làm dở |
| `/po-status [intent]` | Xem trạng thái mọi intent, phát hiện lệch giữa `state.md` và file |
| `/po-review <file>` | Review độc lập bằng AI Reviewer; thêm `--shadow` cho tài liệu người khác viết |
| `/po-replay <intent>` | Tóm lược diễn biến của intent theo dòng thời gian: quyết định, review, story theo trạng thái, việc còn chặn. Dùng khi chuyển intent cho PO khác |
| `/po-stories <intent>` | Sau gate 2.4: sinh Story Brief của từng story, kiểm điều kiện sẵn sàng, đẩy story lên Jira qua MCP hoặc sinh Story List để import |
| `/story-status <intent> <ST n> <started\|merged\|released>` | Ghi trạng thái một story: đã mở intent AWS, đã merge, đã phát hành. Cập nhật bảng Story trong `state.md`, knowledge base, số sprint thực tế; xét viết User Guide |
| `/change-request <intent>` | Đổi hoặc bổ sung yêu cầu sau khi đã duyệt, tách story vượt sprint; PO quyết định Nhận, Hoãn hoặc Bác trước khi sửa |
| `/generate-user-guide <intent>` | Viết User Guide cho một việc của người dùng khi mọi story của việc đó đã phát hành |
| `/po-evaluate <intent>` | Đánh giá giải pháp sau phát hành theo mục tiêu `O<n>` của Intent Statement |
| `/new-domain <sản phẩm>` | Dựng khung knowledge base trong repo của sản phẩm mới |

Lệnh của script, chạy từ thư mục gốc. Phần lớn lệnh do AI chạy; PO chạy trực tiếp khi dùng công cụ không có hook.

| Lệnh | Việc |
|---|---|
| `po-tools.py doctor` | Kiểm môi trường và knowledge base của sản phẩm, kể cả độ dài sprint |
| `po-tools.py status` | Trạng thái mọi intent, artifact bị sửa ngoài change request, mã tính năng trùng, nguồn quá hạn |
| `po-tools.py next <intent>` | Stage cần làm tiếp và số câu hỏi còn trống |
| `po-tools.py check <intent> <stage>` | Kiểm bằng máy trước gate |
| `po-tools.py trace <intent> [--write]` | Truy vết từ mục tiêu `O<n>`, hạng mục In scope `S<n>` tới story `ST<n>`, và rule mới `BR<n>` có story gốc đứng trước story dùng; `--write` ghi `traceability.md` và phase check Inception |
| `po-tools.py review-start <intent> <stage>` | Ghi dấu artifact trước khi gọi AI Reviewer |
| `po-tools.py approve <intent> <stage> --words "<lời PO>"` | Ghi kết quả duyệt. Câu chặn, GAP, ORPHAN, mã biến mất phải được sửa, hoặc PO quyết định từng mục qua `--accept-items` và `--item-words` |
| `po-tools.py skip`, `profile`, `switch`, `cr`, `reopen` | Ghi quyết định của PO ngoài gate, theo mục 5.4 |
| `po-tools.py archive <intent> <stage> <artifact> [--label <nhãn>]` | Chụp artifact vào `archive/`, dùng trước khi sửa theo change request |
| `po-tools.py feature-id [--assign <intent>]` | In mã tính năng kế tiếp, hoặc ghi mã vào `intent.md` |
| `po-tools.py replay <intent>` | Tóm lược diễn biến của intent cho người tiếp nhận |
| `po-tools.py stories <intent> [--write] [--story ST2]` | Xem trước bảng story; `--write` ghi file Story Brief của từng story và Story List |
| `po-tools.py jira-sync <intent>` | Lập kế hoạch đẩy story lên Jira qua MCP; `--remote` đối chiếu bản trên Jira, `--record` ghi kết quả |
| `po-tools.py dor <intent> [--story ST2]` | Kiểm điều kiện sẵn sàng của từng story |
| `po-tools.py index --write` | Cập nhật `intents/INDEX.md` |
| `po-tools.py engine-check` | Liệt kê file của quy trình đã bị sửa tay, trước khi nâng cấp |
| `po-tools.py selftest` | Chạy dữ liệu kiểm thử của script sau khi nâng cấp hoặc sửa quy trình |

## 10. Knowledge base của sản phẩm

Mọi dữ kiện riêng của sản phẩm nằm trong `domain/`. AI đọc `domain/domain.md` ở đầu mỗi phiên. File này có sáu mục:

| Mục | Nội dung |
|---|---|
| 1. Sản phẩm và phạm vi | Sản phẩm là gì, phần nào ngoài phạm vi, nhịp sprint |
| 2. Nguồn sống và bản chốt | Nguồn nào còn cập nhật, đọc ở đâu, đối chiếu lần cuối ngày nào |
| 3. Bản đồ KB | File KB nào trả lời câu gì, stage nào dùng |
| 4. Dữ kiện cho từng stage | Sản phẩm so sánh, thực thể dùng chung, ví dụ chia story của sản phẩm, nơi lưu User Guide |
| 5. Ví dụ dùng trong engine | Ví dụ thật của sản phẩm để AI hiểu đúng quy tắc |
| 6. Thành phần của domain pack | Danh sách file |

Frontmatter của `domain.md` có khoá `sprint_weeks` là độ dài một sprint, dùng ở mục Kiểm cỡ của 2.4, và các khoá dự án Jira dùng khi đưa story lên Jira.

Cùng thư mục có các file KB theo `engine/standards/domain-kb.md`: mục lục, glossary, mô hình khái niệm, mỗi module một file, mô hình dữ liệu, phân quyền, tích hợp, sự kiện, số liệu phi chức năng, định hướng sản phẩm, và `corner-checklist.md` liệt kê corner case thường bị bỏ sót. Domain không chứa template; template của mọi artifact, kể cả danh sách story và User Guide, nằm trong `engine/templates/`. Kiến thức vai PO không phụ thuộc sản phẩm nằm ở `engine/knowledge/`.

Knowledge base mô tả hệ thống như nó đang có. Rule mới của một story chỉ vào knowledge base khi story đó merge, qua `/story-status`; trước đó rule chỉ nằm trong brief. Lý do: knowledge base cũng nằm trong knowledge của space AWS, nên rule chưa được xây mà vào knowledge base sẽ làm AWS hiểu sai hệ thống ở các intent khác.

Knowledge base có ba giới hạn:

- Knowledge base thường không phủ toàn hệ thống. Vùng chưa phủ được ghi trong bản đồ KB; trước khi kết luận một vùng không bị ảnh hưởng, AI đối chiếu với danh sách này.
- Rule do AI trích từ văn xuôi chưa được duyệt. PO xác nhận trước khi dùng làm ràng buộc trong Story Brief.
- Knowledge base là bản chụp. Yêu cầu chạm vùng nào thì AI đọc lại nguồn sống của vùng đó. Bản chốt không còn nguồn gốc thì AI hỏi PO thay vì suy đoán. `doctor` cảnh báo nguồn quá 30 ngày chưa đối chiếu.

Ký hiệu chung trong artifact:

| Ký hiệu | Nghĩa |
|---|---|
| `❓PO` | Chưa rõ, không dùng làm căn cứ |
| `[suy ra]` | AI suy luận; nguồn không nói trực tiếp |
| `[Q3]`, `[DEC5]`, `[KB-04 §3]` | Thẻ nguồn: câu trả lời, quyết định, đoạn knowledge base. Story Brief không có thẻ nguồn |
| Hidden | Tính năng có code nhưng đang ẩn, vẫn phải xét khi phân tích ảnh hưởng |

Để đưa một sản phẩm khác vào quy trình, đọc [DOMAIN-SETUP.md](DOMAIN-SETUP.md), sau đó chạy `/new-domain` trong repo mới. Phần quy trình dùng chung giữ nguyên; chỉ knowledge base trong `domain/` và `memory/project.md` thay đổi.

## 11. Xử lý tình huống

| Tình huống | Cách xử lý |
|---|---|
| AI chọn nhầm intent | Báo intent đúng; AI chuyển ngay |
| AI hỏi lại câu đã trả lời | Kiểm `decisions.md` và questions file; câu trả lời có thể chưa được ghi |
| Không biết intent đang ở đâu | Chạy `/po-status` |
| AI viết dài hoặc mở rộng phạm vi | Yêu cầu AI quay về phạm vi đã duyệt |
| AI viết tiêu chí chấp nhận, field hay màn hình vào brief | Yêu cầu bỏ; phần đặc tả do AWS viết trong intent của từng story |
| Phiên làm việc dài, AI bắt đầu bỏ sót | Nén phiên, sau đó gọi lại `/po`. Trạng thái và câu trả lời đã ghi vào file thì không mất; thời điểm an toàn nhất để nén là ngay sau một gate |
| Xung đột git ở `state.md`, `decisions.md` hoặc `memory/` | Với `decisions.md`, giữ dòng của cả hai bên và đánh lại số DEC trùng; với `state.md`, lấy trạng thái mới hơn, sau đó chạy `/po-status`. Gỡ xung đột trong trình soạn thảo, vì hook chặn AI sửa dòng DEC cũ |
| Lệnh duyệt hoặc lệnh quyết định từ chối vì không thấy lời PO | Kiểm Claude Code có mở đúng thư mục gốc của repo không, theo mục 2.2. Chạy `po-tools.py doctor` và xem dòng Hook ghi lượt PO. Không mở lại được thì tự chạy lệnh trong terminal |
| Hook chặn AI sửa một file | Đọc lý do AI báo lại. Artifact đã duyệt hoặc file Story Brief thì chạy `/change-request`; quyết định đổi thì thêm dòng DEC mới; bỏ qua stage, đổi profile, tắt reviewer thì trả lời câu hỏi của AI để AI chạy lệnh tương ứng |
| Vô tình sửa tay artifact đã duyệt | `/po-status` báo lệch. Thay đổi có chủ đích thì chạy `/change-request`; nếu không, lấy lại bản trong `archive/` |
| Chọn nhầm tại gate | Báo ngay. Ghi nhầm Request Changes thì AI trình lại gate; ghi nhầm Approve thì AI chạy `po-tools.py reopen` với lời PO |
| Reviewer báo NOT-READY nhưng PO chấp nhận | Nêu finding nào được chấp nhận; AI ghi Accepted risk vào `decisions.md` |
| Số story nhiều hơn số sprint được cấp | AI trình ở gate 2.4 và không tự cắt. PO quyết cắt phạm vi, chuyển story Could sang đợt sau, hoặc xin thêm thời gian. Story không phụ thuộc nhau chạy song song được khi team đủ người; PO ghi giả định này ở bảng Kiểm cỡ |
| `doctor` báo thiếu độ dài sprint | Khai báo khoá `sprint_weeks` ở frontmatter `domain/domain.md` |
| `/po-stories` dừng vì bảng Danh sách story không khớp các mục `## ST<n>` | Sửa `stories.md` qua `/change-request`, vì danh sách đã duyệt |
| Story không đạt điều kiện sẵn sàng | Chạy `po-tools.py dor`, xử lý theo lý do script in ra |
| Phía phát triển báo story vượt sprint | Chạy `/change-request` để tách story, theo mục 6 |
| AWS hỏi PO nhiều câu nghiệp vụ trong một intent | Trả lời trong intent. Câu trả lời chạm story chưa bắt đầu thì sửa brief của story đó qua `/change-request`. Số câu AWS hỏi lại PO là thước đo brief đã chốt đủ quyết định chưa |
| `/generate-user-guide` dừng vì còn story chưa phát hành | Chờ story đó phát hành, hoặc chạy `/story-status` nếu story đã phát hành mà chưa ghi |
| Không chụp được màn hình | Gõ `skip-screenshot`; AI để trống vị trí ảnh và liệt kê ảnh còn thiếu |

Các hành vi sau là đúng thiết kế:

| Hiện tượng | Nguyên nhân |
|---|---|
| `/new-intent` không tạo intent | Yêu cầu chỉ là một story; PO đưa thẳng vào AWS AI-DLC |
| AI dừng, không sang stage sau | Đang chờ PO duyệt gate |
| AI không ghi duyệt khi đã sửa thêm sau câu duyệt của PO | Lời duyệt phải đến sau lần sửa cuối; AI hỏi lại một câu |
| AI hỏi PO trước khi bỏ qua một stage hoặc tắt reviewer | Các quyết định này cần lời PO, theo mục 5.4 |
| AI hỏi nhiều câu `Chặn: có` | Thiếu thông tin làm đổi phạm vi, rule, dữ liệu hoặc luồng |
| AI không hỏi chi tiết field, validate, thông báo | Đó là phần đặc tả do AWS hỏi trong intent của từng story |
| Artifact có nhiều `❓PO` | Knowledge base chưa phủ vùng đó và AI không được đoán |
| AI không tự sửa theo finding của reviewer | PO quyết định sửa hoặc chấp nhận rủi ro |
| Rule mới chưa có trong knowledge base sau khi duyệt 2.4 | Rule chỉ vào knowledge base khi story gốc merge, qua `/story-status` |

Người mới nên chạy trước một intent profile M với một yêu cầu nhỏ có thật gồm hai story, thử Request Changes ở một gate, đọc lại `decisions.md` và `state.md`, sau đó đưa một story vào AWS AI-DLC và ghi nhận bằng `/story-status` khi story đó merge.
