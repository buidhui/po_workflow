# PO-Workflow

PO-Workflow là quy trình phân tích yêu cầu dành cho Product Owner (PO) làm việc cùng AI. Quy trình đi từ yêu cầu ban đầu tới danh sách story nghiệp vụ; mỗi story có một Story Brief và là đầu vào của một intent AWS AI-DLC do phía phát triển chạy trong một sprint. AI đảm nhận việc đọc tài liệu, đặt câu hỏi, soạn bản nháp và tự kiểm tra; PO trả lời câu hỏi, ra quyết định và phê duyệt ở cuối mỗi stage.

Mọi câu trả lời, quyết định và bản đã duyệt được lưu trong repo git của sản phẩm. Nhờ đó, PO và phía phát triển tra cứu được người ra quyết định, nội dung và thời điểm của từng quyết định liên quan tới một yêu cầu.

| Tài liệu | Người đọc | Nội dung |
|---|---|---|
| README.md | Mọi người | Giới thiệu quy trình: phạm vi, nguyên lý, stage, kiểm tra chất lượng, chuẩn đầu ra |
| [USER-GUIDE.md](USER-GUIDE.md) | PO, phía phát triển | Thao tác hằng ngày |
| [GLOSSARY.md](GLOSSARY.md) | Mọi người | Thuật ngữ và họ mã |
| [DOMAIN-SETUP.md](DOMAIN-SETUP.md) | Người phụ trách quy trình | Đưa một sản phẩm mới vào quy trình |
| [engine/standards/](engine/standards/) | PO, phía phát triển | Nguyên tắc chia story, quy ước mã, quy ước đặt tên và liên kết, quy tắc bàn giao, ADR |
| [AGENTS.md](AGENTS.md) | Công cụ AI | Quy tắc AI phải tuân thủ khi làm việc với PO; `CLAUDE.md` chỉ nạp lại file này |
| [CHANGELOG.md](CHANGELOG.md) | Người phụ trách quy trình | Thay đổi của từng phiên bản và cách nâng cấp |

## Mục lục

1. [Tổng quan](#1-tổng-quan)
2. [Nguyên lý nền](#2-nguyên-lý-nền)
3. [Quy trình](#3-quy-trình)
4. [Từng stage](#4-từng-stage)
5. [Kiểm tra chất lượng](#5-kiểm-tra-chất-lượng)
6. [Đầu ra chuẩn và bàn giao](#6-đầu-ra-chuẩn-và-bàn-giao)
7. [Sau khi chia story](#7-sau-khi-chia-story)
8. [Cấu trúc repo và nâng cấp](#8-cấu-trúc-repo-và-nâng-cấp)
9. [Cơ sở phương pháp](#9-cơ-sở-phương-pháp)

## 1. Tổng quan

### 1.1 Phạm vi

Mỗi yêu cầu phải chia thành từ hai story trở lên là một intent, lưu tại `intents/<YYMMDD-slug>/`. Yêu cầu chỉ là một story không đi qua repo này: PO đưa thẳng vào AWS AI-DLC. Intent đi qua tối đa 7 stage thuộc hai phase. Ideation xác định vấn đề, mục tiêu và phạm vi. Inception phân tích ảnh hưởng lên nghiệp vụ đang vận hành, so sánh phương án nghiệp vụ khi cần, sau đó chia yêu cầu thành story và viết Story Brief cho từng story. Mỗi stage tạo ra một artifact và kết thúc bằng một gate do PO phê duyệt.

Repo chỉ phân tích nghiệp vụ, không có bước nào của Design hay Tech. Phần đặc tả, gồm user story bên trong story, tiêu chí chấp nhận, field, màn hình, thiết kế và cách làm, diễn ra trong intent AWS của từng story. Quyết định này và lý do ghi tại `engine/standards/adr/0005-story-la-dau-vao-cua-aws.md`.

Quy trình dành cho sản phẩm đã có người dùng và dữ liệu. Trọng tâm của quy trình là xác định tác động của tính năng mới lên nghiệp vụ đang vận hành trước khi chia story.

| Áp dụng cho | Không áp dụng cho |
|---|---|
| Tính năng mới hoặc thay đổi tính năng của sản phẩm, khi yêu cầu phải chia thành từ hai story | Yêu cầu chỉ là một story; PO đưa thẳng vào AWS AI-DLC |
| Từ yêu cầu ban đầu tới danh sách story và Story Brief | Thay PO ra quyết định về phạm vi, nghiệp vụ và mức ưu tiên |
| Story List và story trên Jira | Đặc tả chi tiết, thiết kế giao diện, thiết kế kỹ thuật; các việc này do AWS AI-DLC làm trong từng intent |
| Cập nhật knowledge base theo từng story đã merge hoặc phát hành; User Guide khi việc của người dùng đã phát hành | Xây dựng, kiểm thử, phát hành và vận hành phần mềm |
| Change request; đánh giá sau phát hành | Quản lý tiến độ thay cho Jira; bàn giao tài liệu chưa được duyệt |

Điều kiện bắt đầu: sản phẩm đã có knowledge base, theo hướng dẫn trong [DOMAIN-SETUP.md](DOMAIN-SETUP.md), và `domain/domain.md` đã ghi độ dài sprint ở khoá `sprint_weeks`.

### 1.2 Vai trò

| Vai | Trách nhiệm |
|---|---|
| AI | Đọc knowledge base, schema, đặc tả API trước khi đặt câu hỏi; đặt câu hỏi có lựa chọn, kèm đề xuất và nguồn; soạn artifact theo template, ghi nguồn cho mọi khẳng định trong artifact nội bộ; tự kiểm tra bằng script và checklist; chỉ ra trùng lặp, xung đột và phần còn thiếu; đánh dấu `❓PO` ở phần chưa rõ thay vì suy đoán |
| PO | Cung cấp yêu cầu gốc và bối cảnh trong `inputs/`; trả lời câu hỏi; quyết định phạm vi, nghiệp vụ, cách chia story và mức ưu tiên; phê duyệt hoặc yêu cầu chỉnh sửa tại mỗi gate; quyết định bỏ qua stage, đổi profile, chấp nhận change request; đưa story lên Jira; trả lời câu hỏi nghiệp vụ trong intent AWS; báo story đã mở intent AWS, đã merge hoặc đã phát hành; chọn bài học cần lưu giữ |
| AI Reviewer | Agent độc lập, chỉ đọc artifact, không tiếp cận hội thoại giữa PO và AI; kết luận READY hoặc NOT-READY trước gate |
| Người phê duyệt | Người có thẩm quyền quyết định cuối cùng về việc tiếp tục hoặc dừng intent, ghi tại `intent.md` |
| Đầu mối phía phát triển | Mở intent AWS AI-DLC cho từng story theo Story Brief; báo PO khi mở intent, khi story merge, phát hành, hoặc khi story vượt một sprint; ghi tại `intent.md` |
| Người phụ trách quy trình | Duy trì quy trình và knowledge base của sản phẩm, tổng hợp bài học, hỗ trợ PO |

### 1.3 Đầu ra bàn giao

Quy trình có bốn đầu ra bàn giao. Các artifact còn lại là tài liệu phân tích nội bộ của PO.

| Đầu ra | Người nhận | Thời điểm |
|---|---|---|
| Initiative Brief | Người phê duyệt | Cuối Ideation, profile L |
| Story Brief, mỗi story một file | Phía phát triển, làm đầu vào của một intent AWS AI-DLC | Sau gate 2.4, khi PO chạy `/po-stories` |
| Story List trên Jira, mỗi story một issue | Phía phát triển | Sau gate 2.4, cùng lúc với Story Brief |
| User Guide | Người dùng cuối | Khi mọi story của một việc người dùng đã phát hành |

### 1.4 Đặc điểm chính

| Đặc điểm | Cơ chế |
|---|---|
| PO tập trung vào phân tích và ra quyết định | AI đọc tài liệu, đặt câu hỏi và soạn artifact theo template; PO trả lời và phê duyệt tại gate. Lời duyệt phải có trong lượt nhập của PO, nên AI không thể tự duyệt |
| Phân tích dựa trên hệ thống đang vận hành | AI tra cứu knowledge base trước khi đặt câu hỏi; phân tích ảnh hưởng theo 10 vùng nghiệp vụ được thực hiện trước khi chia story; nguồn sống như schema và đặc tả API được đọc lại khi intent liên quan tới vùng tương ứng |
| Không trùng việc với AWS AI-DLC | PO chốt trong Story Brief mọi điều mà nếu để trống thì AWS phải quay lại hỏi PO giữa sprint: phạm vi, rule nghiệp vụ, quyết định, điều không được thay đổi. Phần đặc tả do AWS làm trong intent của từng story |
| Story vừa một sprint | Chia story theo tiêu chí trần và tiêu chí sàn nghiệp vụ; thời gian kế hoạch chỉ dùng để kiểm; sau mỗi sprint, story vượt hoặc xong quá sớm được ghi lại để hiệu chỉnh ngưỡng cỡ story |
| Quyết định được lưu vết | Câu trả lời, lời duyệt và quyết định được ghi nguyên văn kèm người quyết định và thời điểm; quyết định ngoài gate chỉ ghi được bằng lệnh có lời PO |
| Truy vết từ mục tiêu tới code | Mã ổn định cho mục tiêu, hạng mục phạm vi, story và rule mới; story trên Jira, intent AWS, nhánh và commit dẫn chiếu tới mã story đầy đủ |
| Thay đổi yêu cầu được kiểm soát | Change request quay lại đúng stage bị ảnh hưởng; bản đã duyệt được lưu trong `archive/`; Story Brief và Story List được sinh lại và đối chiếu với bản trước |
| Knowledge base theo kịp hệ thống | Knowledge base được cập nhật theo từng story khi story merge hoặc phát hành, nên lần phân tích ảnh hưởng sau không dựa trên dữ liệu cũ |
| Chuyển giao người phụ trách không mất bối cảnh | `decisions.md` và `state.md` lưu toàn bộ diễn biến của intent; `/po-replay` tóm lược cho người tiếp nhận |
| Sử dụng chung cho nhiều sản phẩm | Phần quy trình dùng chung tách khỏi knowledge base của từng sản phẩm; có hướng dẫn đưa sản phẩm mới vào, lệnh nâng cấp và bộ kiểm thử đi kèm |

### 1.5 Khác biệt so với việc soạn tài liệu trực tiếp bằng AI hội thoại

| Khía cạnh | Soạn trực tiếp bằng AI hội thoại | PO-Workflow |
|---|---|---|
| Hiểu biết về hệ thống hiện hành | AI suy luận từ kiến thức chung | AI đọc knowledge base của sản phẩm, phân tích ảnh hưởng, đọc lại nguồn sống |
| Thông tin còn thiếu | AI tự bổ sung phần còn thiếu | AI đánh dấu `❓PO` hoặc đặt câu hỏi chặn, tạm dừng cho tới khi PO trả lời |
| Lưu vết quyết định | Phân tán trong lịch sử hội thoại | Ghi nguyên văn, kèm người quyết định và thời điểm |
| Kiểm soát chất lượng | PO tự rà soát thủ công | Script kiểm tra, checklist có mục chặn, AI Reviewer độc lập |
| Cỡ của đơn vị bàn giao | Không có tiêu chí | Tiêu chí trần, tiêu chí sàn và kiểm theo số sprint được cấp; ngưỡng được hiệu chỉnh sau mỗi sprint |
| Truy vết | Cấu trúc tài liệu không thống nhất giữa các lần soạn | Mã ổn định; story mang mã đầy đủ từ Jira tới intent AWS, nhánh và commit |
| Thay đổi yêu cầu | Soạn lại hoặc sửa thủ công | Change request quay lại đúng stage liên quan, giữ nguyên bản đã duyệt |
| Chuyển giao người phụ trách | Bối cảnh không được lưu giữ | Hồ sơ đầy đủ cho từng intent, kèm bản tóm lược tự động |

## 2. Nguyên lý nền

Mọi quy tắc của quy trình xuất phát từ bảy nguyên lý dưới đây. Khi một quy tắc chưa rõ lý do, người đọc tra cứu nguyên lý tương ứng.

| Nguyên lý | Nội dung | Áp dụng trong quy trình |
|---|---|---|
| Human-in-the-loop | AI đề xuất, PO quyết định; không bước nào được thực hiện tiếp khi PO chưa phê duyệt | Gate cuối mỗi stage; lời duyệt được ghi nguyên văn vào `decisions.md` |
| Requirements Engineering | Khơi gợi, phân tích, đặc tả, kiểm chứng và xác nhận là các việc tách biệt | Questions file, phân tích ảnh hưởng, Story Brief, checklist, AI Reviewer; đặc tả chi tiết do AWS AI-DLC làm trong từng intent |
| Context Engineering | AI được cung cấp đúng và đủ thông tin cho công việc đang thực hiện | Bước Load đầu mỗi stage đọc knowledge base của sản phẩm, nhật ký quyết định và bài học; Story Brief tự đứng được để intent AWS có đủ bối cảnh |
| Quality Gate | Mỗi đầu ra được kiểm tra trước khi làm nền tảng cho đầu ra tiếp theo | Script kiểm tra, checklist có mục chặn, AI Reviewer, bốn lựa chọn tại gate |
| Iterative Refinement | Mức chi tiết tăng theo mức chắc chắn | Profile M, L; story nháp ở 1.4, chốt ở 2.4; đặc tả chi tiết trong intent AWS của từng story |
| Requirement Traceability | Mục tiêu, hạng mục phạm vi, story và rule mới truy được về nhau và về nguồn | Mã ổn định, thẻ nguồn, bảng truy vết, mã đầy đủ khi bàn giao |
| Responsible AI | AI không tự điền khi thiếu thông tin; con người chịu trách nhiệm cuối cùng | Ký hiệu `❓PO`, đọc lại nguồn sống, chỉ bàn giao bản đã duyệt |

Từ các nguyên lý trên, quy trình đặt bốn quy tắc làm việc cho mọi stage:

- AI không tự điền dữ kiện. Khi thiếu thông tin nhỏ, AI ghi giả định. Khi thiếu thông tin làm thay đổi phạm vi, rule, dữ liệu hoặc luồng, AI ghi câu hỏi mở và tạm dừng. Nội dung không thể suy ra từ nguồn được đánh dấu `❓PO`.
- AI dừng ở mức phân tích nghiệp vụ. Khi cần xác định sự tồn tại của một cơ chế kỹ thuật, AI đặt câu hỏi cho PO. Một endpoint có trong đặc tả API chưa chứng minh tính năng còn hoạt động.
- Knowledge base là bản chụp tại một thời điểm. Schema dữ liệu, đặc tả API và tài liệu người dùng là nguồn sống; khi yêu cầu liên quan tới vùng nào, AI đọc lại nguồn của vùng đó. Nguồn quá 30 ngày chưa đối chiếu cũng phải được đọc lại.
- Câu trả lời và quyết định của PO được ghi nguyên văn. AI tra cứu nhật ký quyết định trước khi đặt câu hỏi.

## 3. Quy trình

### 3.1 Sơ đồ

```mermaid
flowchart TD
    IN["Yêu cầu ban đầu<br/>inputs/"] --> NI["0 Khởi tạo<br/>/new-intent"]
    NI -->|"chỉ một story"| DIRECT["Đưa thẳng vào AWS AI-DLC"]
    NI --> S11["1.1 Intent Capture & Framing"]
    S11 --> S12["1.2 Market Research<br/>có điều kiện"]
    S11 --> S14["1.4 Scope Definition<br/>story nháp"]
    S12 --> S14
    S14 ==>|"gate"| S17["1.7 Approval & Handoff<br/>profile L"]
    S17 ==>|"gate"| S231["2.31 Impact Analysis<br/>Impact Matrix"]
    S14 ==>|"gate, profile M"| S231
    S231 ==>|"gate"| S232["2.32 Solution Options<br/>có điều kiện"]
    S231 --> S24["2.4 Story Breakdown<br/>Story Brief"]
    S232 ==>|"gate"| S24
    S24 ==>|"gate"| PS["/po-stories<br/>file brief, Story List, Jira"]
    PS --> AWSI["Intent AWS AI-DLC<br/>mỗi story một intent, một sprint"]
    AWSI --> SD["/story-status<br/>knowledge base theo story"]
    SD --> UG["User Guide<br/>theo việc của người dùng"]
    SD --> EV["/po-evaluate<br/>đo theo mục tiêu"]
```

### 3.2 Các stage

| Stage | Mục đích | Artifact chính | Profile |
|---|---|---|---|
| 0 Khởi tạo | Xét yêu cầu có phải chỉ là một story; tạo thư mục intent, cấp mã tính năng, chọn profile | `intent.md`, `state.md`, `decisions.md` | M, L |
| 1.1 Intent Capture & Framing | Xác định vấn đề, mục tiêu đo được, các bên liên quan; tách giải pháp người yêu cầu đề xuất khỏi vấn đề | `intent-statement.md` | M, L |
| 1.2 Market Research | So sánh với sản phẩm khác theo khía cạnh đã chọn | `competitive-analysis.md` | L, có điều kiện |
| 1.4 Scope Definition | Xác định In, Out, Potential; thời gian kế hoạch; chia nhu cầu thành story nháp có mức ưu tiên | `scope-document.md` | M, L |
| 1.7 Approval & Handoff | Tóm tắt Ideation thành một trang để người phê duyệt quyết định tiếp tục hoặc dừng | `initiative-brief.md` | L |
| 2.31 Impact Analysis | Xác định phần nghiệp vụ bị ảnh hưởng của hệ thống đang vận hành; tìm xung đột; xác định điều không được thay đổi | `impact-matrix.md` | M, L |
| 2.32 Solution Options | So sánh các phương án nghiệp vụ theo bảy tiêu chí | `solution-options.md` | L, có điều kiện; M khi PO thêm stage |
| 2.4 Story Breakdown | Chia yêu cầu thành story nghiệp vụ, mỗi story vừa một sprint; viết Story Brief tự đứng được cho từng story | `stories.md` | M, L |

Định nghĩa đầy đủ của từng stage nằm trong `engine/stages/`. Các stage khác của AWS AI-DLC, gồm phần Inception còn lại, Construction và Operation, chạy trong intent AWS của từng story.

### 3.3 Profile và depth

Khi tạo intent, AI rà soát nhanh yêu cầu và knowledge base. Trước hết AI xét yêu cầu có phải chỉ là một story; nếu đúng, AI không tạo intent. Sau đó AI đề xuất profile kèm lý do; PO có quyền thay đổi. Khi chưa xác định rõ giữa hai profile, chọn profile lớn hơn. Mọi dấu hiệu đều là dấu hiệu nghiệp vụ mà PO tự nhận ra được, không dùng tiêu chí kỹ thuật như data model hay migration. Chi tiết nằm trong `engine/protocol/profiles.md`.

| Trường hợp | Quy mô và độ phức tạp | Stage thực hiện | AI Reviewer | Số gate |
|---|---|---|---|---|
| Một story | Một vai và một mục tiêu, hoặc vài mục tiêu cùng vai, cùng giá trị; chạm một module; không đổi rule mà tính năng khác đang dùng; không chạm tính năng ẩn; vừa một sprint; không có tiêu chí trần nào | Không tạo intent; PO đưa thẳng vào AWS AI-DLC | Không có | 0 |
| Profile M | Từ hai story; chạm tối đa hai module; không đổi rule đang được tính năng khác dùng; hướng giải quyết đã rõ | 1.1 và 1.4 duyệt chung, 2.31, 2.4 | 2.4 | 3 |
| Profile L | Có ít nhất một yếu tố: từ ba module trở lên, đổi rule đang được tính năng khác dùng, chạm tính năng ẩn, nhiều hướng giải quyết, không hoàn tác được về nghiệp vụ | 1.1, 1.4, 1.7, 2.31, 2.4; 1.2 và 2.32 khi cần | 1.1, 2.4 | 5 đến 7 |

Depth quyết định mức chi tiết của artifact. Template đánh dấu mục tuỳ chọn bằng `<!-- tuỳ chọn -->`; mục không có dấu là bắt buộc. Story Brief luôn đủ mười mục ở mọi depth, vì brief đi thẳng vào AWS.

| Depth | Mục bắt buộc | Mục tuỳ chọn |
|---|---|---|
| Minimal | Viết ngắn, chỉ ghi điều đã quyết định | Bỏ qua |
| Standard | Viết đầy đủ | Viết khi có nội dung |
| Comprehensive | Viết đầy đủ | Viết toàn bộ; mục không áp dụng ghi lý do |

### 3.4 Chuỗi đầu ra

Artifact được tạo theo thứ tự: mục tiêu tại 1.1, hạng mục In scope và story nháp tại 1.4, Impact Matrix tại 2.31, danh sách story, rule mới và Story Brief tại 2.4. Sau gate 2.4, mỗi story trở thành một story trên Jira và một intent AWS AI-DLC. Repo của PO dừng ở mức nghiệp vụ; mọi phần đặc tả nằm trong intent AWS.

```mermaid
flowchart LR
    subgraph PO["PO-Workflow"]
        direction LR
        OBJ["1.1 Mục tiêu<br/>O1, O2"] --> SCO["1.4 Hạng mục In scope<br/>S1, S2, story nháp"]
        SCO --> IMP["2.31 Impact Matrix<br/>điều không được thay đổi"]
        IMP --> LST["2.4 Danh sách story<br/>ST1, ST2, rule mới BR1"]
        LST --> BRF["/po-stories<br/>Story Brief, Story List"]
    end
    subgraph DEV["AWS AI-DLC, mỗi story một intent"]
        direction LR
        I1["Intent của ST1<br/>đặc tả, thiết kế, xây dựng"]
        I2["Intent của ST2<br/>bắt đầu sau khi ST1 merge"]
    end
    BRF ==> I1
    BRF ==> I2
    I1 -.->|"merge"| I2
```

Story là lát cắt dọc nghiệp vụ, nghiệm thu được và phát hành được riêng. Story lập ở 1.4 là bản nháp; 2.4 chốt danh sách và viết brief. Bên trong mỗi story, AWS tự chia user story, tiêu chí chấp nhận và Unit kỹ thuật, xem mục 6.3.

### 3.5 Bảy bước của một stage

Mọi stage thực hiện cùng bảy bước, định nghĩa trong `engine/protocol/stage-protocol.md`.

| Bước | AI thực hiện | PO thực hiện |
|---|---|---|
| 1. Load | Đọc trạng thái, quyết định trước đó, artifact đầu vào, knowledge base và bài học | |
| 2. Ask | Lập bảng độ phủ các chủ đề của stage, đặt câu hỏi cho mọi chủ đề đầu vào chưa được trả lời; gom những điều knowledge base đã trả lời thành một câu đầu tiên để PO xác nhận; mỗi câu ghi rõ người trả lời, tối đa bốn lựa chọn, đề xuất kèm nguồn và cờ chặn; phân tích câu trả lời mơ hồ, mâu thuẫn và hỏi tiếp | Trả lời câu hỏi |
| 3. Confirm | Tóm tắt câu trả lời | Xác nhận hoặc yêu cầu sửa |
| 4. Generate | Soạn artifact theo template, ghi thẻ nguồn ở mỗi khẳng định của artifact nội bộ; tại 1.1 và 1.4, trình bày giả định để PO chấp nhận hoặc chuyển thành câu hỏi | Xác nhận giả định |
| 5. Verify | Chạy script kiểm tra và checklist, gọi AI Reviewer theo profile | |
| 6. Learn | Ghi nhật ký vào `memory.md` của intent; ghi lại mỗi lần PO sửa AI | |
| 7. Gate | Trình thông điệp hoàn thành; nếu PO đã sửa AI trong stage, hỏi có giữ lần sửa đó cho lần sau không; đề nghị phê duyệt; ghi kết quả bằng script | Quyết định giữ bài học; phê duyệt hoặc chọn phương án khác |

Stage tạm dừng khi còn câu hỏi chặn chưa được trả lời. PO chọn một trong ba cách trả lời cho cả intent: Guide me, AI hỏi từng câu qua hộp chọn; Edit file, PO điền trực tiếp vào questions file; Chat, PO trả lời bằng ngôn ngữ tự nhiên và AI tách theo từng câu. Câu trả lời luôn được ghi vào questions file trước khi kết thúc lượt, để không bị mất khi phiên làm việc được nén.

### 3.6 Gate và quyết định

Thông điệp tại gate gồm năm phần: stage đã hoàn thành; bảng artifact, tóm tắt bằng số liệu; kết quả review và finding còn mở; đường dẫn tới artifact; stage kế tiếp và người thực hiện. PO có bốn lựa chọn:

| Lựa chọn | Trường hợp áp dụng | Hệ quả |
|---|---|---|
| Approve | Mọi gate | Script ghi phiên bản, lưu bản chụp bản duyệt, ghi quyết định, chuyển sang stage kế tiếp |
| Request Changes | Mọi gate | AI chỉnh sửa theo nội dung PO nêu và trình lại |
| Accept as-is | Từ lần Request Changes thứ ba | Chấp nhận bản hiện tại kèm điều kiện và lý do |
| Approve, và thêm stage | Ideation và Inception, khi stage hiện tại cho thấy cần một stage đã bị bỏ qua | Phê duyệt stage hiện tại, thêm stage đó vào kế hoạch của intent và thực hiện ngay sau |

Dừng hẳn intent không phải một lựa chọn tại gate. PO nêu yêu cầu dừng bằng lời vào bất cứ lúc nào; AI xác nhận lại, ghi quyết định kèm lý do và chuyển intent sang trạng thái Archived. Khi giữa chừng PO nhận ra yêu cầu thực ra chỉ là một story, PO cũng dừng intent theo cách này và đưa yêu cầu thẳng vào AWS AI-DLC.

PO phê duyệt bằng ngôn ngữ tự nhiên. Với câu trả lời như "Ok nhưng đổi tên story ST2", AI chỉnh sửa trước, xác nhận lại bằng một câu hỏi và chỉ ghi nhận Approve khi PO trả lời. Khi PO yêu cầu thêm một việc mà không nêu lời duyệt, gate vẫn mở. Tại gate 2.4, Approve là xác nhận cả danh sách story lẫn nội dung từng Story Brief, vì brief đi thẳng vào AWS.

Quyết định chỉ đến từ PO, được bảo đảm bằng ba lớp:

1. Hook của Claude Code ghi mỗi lượt PO nhập hoặc chọn vào `.po/turns.jsonl`. Lời duyệt chỉ được ghi nhận khi có nguyên văn trong một lượt nhập của PO sau lần sửa artifact cuối cùng.
2. Lời chấp nhận chung chỉ áp dụng cho cảnh báo thông thường của bước kiểm tra bằng máy. Ba loại mục sau phải được sửa, hoặc PO quyết định riêng từng mục bằng một câu nêu rõ mã: câu hỏi chặn chưa được trả lời; liên kết truy vết ở trạng thái GAP hoặc ORPHAN; mã có trong bản duyệt trước nhưng không còn trong bản hiện tại. Ví dụ lời PO: "Hoãn Q3 về cách tính phí sang đợt sau, ST4 xuất báo cáo chuyển sang intent khác."
3. Năm quyết định ngoài gate, gồm bỏ qua stage, đổi profile, bật hoặc tắt AI Reviewer và các bước tuỳ chọn, quyết định change request, mở lại gate đã ghi nhầm, chỉ được ghi bằng lệnh kèm lời PO trong ba lượt nhập gần nhất. Mỗi quyết định thêm một dòng vào `decisions.md`; hook ngăn AI sửa thủ công các dòng tương ứng trong `state.md`. Danh sách lệnh nằm trong `engine/protocol/gate-protocol.md`, mục Quyết định của PO ngoài gate; thao tác nằm trong USER-GUIDE.md mục 5.4.

Bản nháp mang phiên bản 0.x. Lần duyệt đầu là 1.0; mỗi lần duyệt lại sau change request tăng số phụ, ví dụ 1.0 thành 1.1. Bản trong `archive/` không bao giờ bị sửa.

## 4. Từng stage

### 0 Khởi tạo, lệnh /new-intent

Trước khi tạo thư mục, AI đọc mô tả yêu cầu, `domain/domain.md`, chỉ mục knowledge base và ngưỡng cỡ story đã hiệu chỉnh trong `memory/project.md`, sau đó xét yêu cầu có phải chỉ là một story. Khi mọi dấu hiệu một story đều đúng, AI không tạo intent và nói với PO một dòng: yêu cầu này là một story, đưa thẳng vào AWS AI-DLC bằng plan bỏ Ideation như `classic`, kèm lý do theo từng dấu hiệu. Khi thiếu dữ kiện để kết luận, hoặc PO vẫn muốn tạo intent, AI làm tiếp.

AI tạo thư mục intent từ template và cấp mã tính năng dạng `<mã sản phẩm>-F<NNN>`; mã sản phẩm lấy từ `domain/domain.md`. Khi chưa có mô tả yêu cầu, AI đặt sẵn mẫu `inputs/request.md` để người yêu cầu điền: hiện trạng, điều cần thay đổi, trong và ngoài phạm vi, điều không được thay đổi, mốc thời gian, câu hỏi mở. AI rà soát nhanh đầu vào và knowledge base để ước lượng vùng bị tác động và thời gian kế hoạch, đề xuất profile M hoặc L và ghi quyết định chọn profile thành `DEC1`.

### 1.1 Intent Capture & Framing

AI tách giải pháp người yêu cầu nêu sẵn khỏi vấn đề. "Thêm nút export" là một giải pháp; vấn đề có thể là "không lấy được dữ liệu để đối chiếu". Câu hỏi tập trung vào vấn đề theo góc nhìn người dùng, cách xử lý hiện tại, tiêu chí đo lường thành công, lý do thực hiện vào thời điểm này, các bên liên quan và phạm vi loại trừ. Artifact `intent-statement.md` có mục tiêu mã `O1`, `O2`, mỗi mục tiêu có chỉ số, giá trị hiện tại, giá trị mục tiêu và thời điểm đo; `/po-evaluate` đo lại các mục tiêu này sau phát hành. Artifact có thẻ nguồn ở mọi khối khẳng định và có mục Giả định và câu hỏi mở.

### 1.2 Market Research

Stage có điều kiện, thực hiện khi PO cần so sánh với sản phẩm khác hoặc khi cách làm phổ biến trên thị trường ảnh hưởng tới phạm vi. Danh sách sản phẩm so sánh mặc định ghi trong `domain.md`. AI trích nguồn kèm link và ngày đọc, không suy diễn tính năng từ tên menu. Artifact gồm bảng so sánh, các điểm nên và không nên áp dụng, và đối chiếu với yêu cầu hiện tại.

### 1.4 Scope Definition

AI phân loại In, Out, Potential. Mỗi hạng mục In scope có mã `S1`, `S2` và thuộc một story nháp. Story nháp mang mã `ST1`, `ST2`, sắp xếp theo MoSCoW, và ghi mục tiêu `O<n>` mà nó phục vụ. Bốn quy tắc chia: theo lát cắt dọc nghiệp vụ thay vì theo màn hình; xác định hạng mục nền; tách riêng hạng mục tác động toàn hệ thống như phân quyền, bật tắt, lịch sử; phụ thuộc chỉ đi một chiều. AI hỏi thêm thời gian kế hoạch của yêu cầu, như mốc trong kế hoạch năm, và mốc cứng gắn với từng hạng mục. Hạng mục Won't vẫn được định nghĩa để bước phân tích ảnh hưởng rà soát đúng phạm vi. Story ở stage này là bản nháp, được chốt ở 2.4. Profile M duyệt 1.1 và 1.4 chung một gate.

### 1.7 Approval & Handoff

AI tóm tắt phase Ideation thành Initiative Brief một trang gửi người phê duyệt: vấn đề và mục tiêu, phạm vi, story nháp và mức ưu tiên, rủi ro lớn, quyết định đã đưa ra, khuyến nghị tiếp tục hoặc dừng. Khi người phê duyệt quyết định dừng, PO nêu yêu cầu dừng intent bằng lời. Trước gate, AI kiểm tra ranh giới phase: mọi mục tiêu có hạng mục phục vụ, mọi story nháp truy về một mục tiêu, phạm vi loại trừ không mâu thuẫn với phạm vi thực hiện, câu hỏi chặn đã được đóng.

### 2.31 Impact Analysis

Stage chỉ phân tích ở mức nghiệp vụ, không phân tích API, bảng dữ liệu hay cách làm; phần đó AWS AI-DLC làm trong từng intent. AI lập Related Features Map từ phạm vi, knowledge base và các nguồn ghi trong `domain.md` để PO rà soát; rà soát một bản nháp giúp phát hiện thiếu sót dễ hơn so với liệt kê từ đầu. Sau khi PO xác nhận bản đồ, AI lập Impact Matrix theo năm bước: hiện trạng và phụ thuộc, trạng thái mong muốn, ma trận 10 vùng nghiệp vụ, chuyển đổi, các câu hỏi kiểm tra chiều khách hàng ghi trong `domain.md`. Xung đột theo bốn chiều rule, quy trình, dữ liệu, phân quyền được chuyển cho PO quyết định, mỗi xung đột một dòng quyết định. Ảnh hưởng được xét theo hai chiều: từ tính năng mới sang phần hiện có và ngược lại. Kết quả là nguồn của mục Không được thay đổi trong từng Story Brief.

### 2.32 Solution Options

Stage có điều kiện, thực hiện khi có từ hai hướng giải quyết hoặc PO chưa có hướng. AI xây dựng phương án nghiệp vụ từ các hướng khác nhau: đổi quy trình, cấu hình, mở rộng tính năng có sẵn, làm mới, mua hoặc tích hợp, cắt giảm phạm vi; luôn có phương án giữ nguyên để so sánh. Mọi phương án được đánh giá theo bảy tiêu chí có trọng số: đóng góp cho từng mục tiêu, tác động người dùng và quy trình, tác động hệ thống và dữ liệu, công sức tương đối, rủi ro, phụ thuộc, mức gắn cứng theo khách hàng. Công sức và rủi ro ghi Cao, Trung bình, Thấp kèm lý do, không ước lượng số giờ. Cách làm kỹ thuật của phương án được chọn do AWS AI-DLC quyết trong từng intent.

### 2.4 Story Breakdown

AI dựng bản đồ story theo vai và bước trong hành trình người dùng, áp tiêu chí trần và tiêu chí sàn theo `engine/standards/story-splitting.md`, sau đó đề xuất danh sách story kèm tiêu chí đã áp. Câu hỏi của stage gồm: story nháp ở 1.4 còn đúng không; thứ tự và phụ thuộc; thời gian kế hoạch so với số story; nội dung và story gốc của từng rule mới; điều không được thay đổi, điều kiện nghiệm thu và nhánh đáng kể của từng story; story hoàn thành việc nào của người dùng. Câu nào mà AWS sẽ phải hỏi lại PO giữa sprint nếu để trống thì được hỏi ở đây và gắn cờ chặn. Câu chỉ là chi tiết đặc tả thì không hỏi, mà ghi vào mục Câu hỏi còn mở của brief để AWS hỏi tiếp.

Artifact `stories.md` có ba mục chung và một Story Brief cho mỗi story:

1. Danh sách story: mã `ST<n>`, tên theo hành vi người dùng, vai, mục tiêu phục vụ, hạng mục In scope, mức ưu tiên, phụ thuộc, việc của người dùng mà story hoàn thành hoặc làm một phần. Từ ba story có sơ đồ phụ thuộc.
2. Kiểm cỡ: thời gian kế hoạch, độ dài sprint, số sprint được cấp, số story; mỗi story ghi dấu hiệu trần hoặc sàn còn giữ kèm lý do.
3. Rule mới: mã `BR<n>`, nội dung một câu khẳng định về nghiệp vụ, story gốc và các story dùng rule.

Mỗi Story Brief đủ mười mục, xem mục 6.5. Script truy vết kiểm mọi mục tiêu và hạng mục In scope có story, mọi story truy về mục tiêu và hạng mục có thật, và mỗi rule mới có story gốc đứng trước mọi story dùng nó. Sau gate, PO chạy `/po-stories`; repo không còn stage kế tiếp, mỗi story đi vào một intent AWS AI-DLC.

## 5. Kiểm tra chất lượng

Mỗi gate có hai lớp kiểm tra: lớp do máy thực hiện và lớp cần đánh giá chuyên môn. Hook đứng ngoài hai lớp này và ngăn các thao tác trái quy trình.

| Lớp | Công cụ | Nội dung kiểm tra |
|---|---|---|
| Máy | `po-tools.py check` | Heading bắt buộc theo template; thẻ nguồn; `[Qn]` và `[DECn]` tồn tại; questions file có bảng độ phủ đủ chủ đề và mọi câu đã có câu trả lời; nội dung mẫu chưa được thay thế; cú pháp mọi sơ đồ Mermaid; mã có trong bản duyệt trước nhưng không còn trong bản hiện tại; story giữ mã nhưng đổi tên hoàn toàn. Tại 2.4, kiểm tra thêm bảng Danh sách story khớp các Story Brief, brief đủ mười mục, rule mới được trích đúng nguyên văn, mã mục tiêu và mã hạng mục nội bộ lọt vào brief, phụ thuộc hai chiều, và hai dấu hiệu story quá lớn: từ hai vai, luồng hơn bảy bước |
| Máy | `po-tools.py trace` | Chuỗi mục tiêu, hạng mục In scope, story; rule mới có story gốc đứng trước mọi story dùng nó; báo GAP và ORPHAN; ghi toàn bộ vào `traceability.md`; dừng với lỗi khi không đọc được mã nào |
| Máy | `po-tools.py dor` | Năm điều kiện sẵn sàng của từng story, xem mục 6.7 |
| Đánh giá chuyên môn | Checklist trong `engine/verification/` | Các nội dung cần đọc hiểu; gate chỉ mở khi mọi mục có nhãn BLOCK đã đạt |
| Đánh giá chuyên môn | AI Reviewer, định nghĩa trong `engine/agents/ai-reviewer.md` | Mỗi story vào được AWS mà không phải đoán quyết định nghiệp vụ; điều kiện nghiệm thu quan sát được; brief tự đứng được; giả định ngầm chưa được PO xác nhận; nội dung vượt phạm vi; ranh giới trong và ngoài phạm vi; kết luận READY hoặc NOT-READY |
| Ngăn chặn | Hook `engine/scripts/po-hook.py` | AI không tự ghi duyệt, không sửa artifact đã duyệt, không sửa dòng quyết định cũ, không tự bỏ qua stage, đổi profile, tắt bước tuỳ chọn, đổi trạng thái change request hoặc mở lại stage; không sửa tay bảng đối chiếu story với issue Jira; AI Reviewer chỉ ghi file review của mình |

| Mức finding | Ý nghĩa | Chặn READY |
|---|---|---|
| Critical | Tài liệu thiếu hoặc mâu thuẫn cơ bản, không thể triển khai | Có |
| Major | Tài liệu triển khai được nhưng sẽ phải làm lại hoặc gây hiểu lầm | Có, khi có quá hai Major |
| Minor | Nội dung nên sửa | Không |

AI Reviewer chỉ nhận đường dẫn file và kết quả kiểm tra bằng máy. Trước khi review, phiên bản artifact được ghi dấu; nếu artifact thay đổi sau mốc đó, việc phê duyệt yêu cầu review lại hoặc lời chấp nhận của PO. Kết luận READY khi không có lỗi Critical và có tối đa hai lỗi Major đã có phương án xử lý. Finding dựa trên sở thích chủ quan chỉ được xếp tối đa ở mức Minor. Từ lần review thứ hai, reviewer nhận sổ finding của stage; finding đã được PO chấp nhận rủi ro hoặc bác bỏ không bị đánh giá lại. AI không tự sửa theo finding; PO quyết định chỉnh sửa hoặc ghi nhận Accepted risk.

Phase check thực hiện ở ranh giới phase: Ideation tại 1.7, hoặc tại gate chung của 1.1 và 1.4 với profile M; Inception tại gate 2.4. Lệnh `po-tools.py status` phát hiện thêm artifact đã duyệt bị sửa ngoài change request, artifact được lập trên bản cũ của đầu vào, và nguồn knowledge base quá hạn đối chiếu.

Bản thân các script cũng được kiểm tra. Lệnh `po-tools.py selftest` chạy bộ tình huống mẫu trong `engine/tests/fixtures/`; mỗi tình huống là một intent nhỏ lập sẵn, kèm lệnh cần chạy và kết quả đúng. Selftest còn kiểm tra mọi lệnh đều có tình huống kiểm thử, tài liệu chỉ nêu lệnh và đường dẫn tồn tại; GitHub Actions chạy lại selftest ở mỗi lần đẩy code lên repo. Người sửa quy trình thực hiện theo `AGENTS.md`, mục Sửa engine.

## 6. Đầu ra chuẩn và bàn giao

Đầu ra của PO là đầu vào của phía phát triển chạy AWS AI-DLC. Mọi bên sử dụng chung một cách chia story, một quy ước mã, một mẫu Story Brief, một Story List và một bộ điều kiện sẵn sàng. Chuẩn đầy đủ nằm trong `engine/standards/`; quy tắc bàn giao nằm trong `engine/standards/handoff-rules.md`.

### 6.1 Mỗi bên nhận gì

| Bên | Đầu vào | Nơi nhận | Thời điểm |
|---|---|---|---|
| Người phê duyệt | Initiative Brief | `ideation/` của intent | Cuối Ideation, profile L |
| Phía phát triển | Story Brief theo tag của bản danh sách story đã duyệt; story trên Jira | `stories/` của intent, `intents/INDEX.md`, Jira | Sau gate 2.4, khi PO chạy `/po-stories` |
| Intent AWS AI-DLC của một story | Story Brief của story đó; knowledge base của sản phẩm trong knowledge của space AWS | Knowledge của intent và của space | Khi story tới lượt trong sprint và story nó phụ thuộc đã merge |
| Người dùng cuối | User Guide | Nơi ghi trong `domain.md` mục 4 | Khi mọi story của một việc người dùng đã phát hành |

### 6.2 Mốc bàn giao và mở intent AWS

| Mốc | Thời điểm | Đầu vào | Kết quả |
|---|---|---|---|
| Bàn giao story | Sau gate 2.4 Story Breakdown | `stories.md` đã duyệt; `/po-stories` sinh file brief và đẩy story lên Jira | Mỗi story một issue Jira và một file brief, đạt điều kiện sẵn sàng |
| Mở intent AWS | Story tới lượt trong sprint, story nó phụ thuộc đã merge | File brief theo tag | Một intent AWS AI-DLC cho story đó |
| Story bắt đầu, merge, phát hành | Khi PO được phía phát triển báo | `/story-status` | Bảng Story trong `state.md` có trạng thái từng story; knowledge base cập nhật theo story; số sprint thực tế; xét viết User Guide |

Phía phát triển mở intent AWS cho từng story theo các quy tắc sau:

- Dùng plan bỏ phase Ideation, như `classic`. Plan chạy Ideation sẽ làm lại phần Intent Capture và Scope Definition đã làm ở repo PO.
- Lời mở intent nêu tên file brief, để AWS ghi brief vào knowledge của intent đó và các stage Inception đọc nó. Nhãn intent chứa mã story đầy đủ viết thường, ví dụ `261208-app-f012-st1-khoa-tai-khoan`.
- Knowledge base của sản phẩm được đặt trong knowledge của space AWS và đồng bộ lại mỗi khi knowledge base đổi, để mọi intent cùng đọc rule đang có. Knowledge base chỉ mô tả hệ thống như nó đang có; rule mới của story chưa merge chỉ nằm trong brief.
- Story ghi "bắt đầu sau ST<n> đã merge" thì không mở intent trước khi story đó merge, để AWS đọc được code thật.
- Câu hỏi AWS gắn vai Product owner được PO trả lời trong intent. Câu trả lời chạm tới story chưa bắt đầu thì PO sửa brief của story đó qua `/change-request` trước khi mở intent của nó.
- Khi bước Units Generation của AWS cho thấy story vượt một sprint, phía phát triển dừng và báo PO; PO tách story qua `/change-request`.

### 6.3 Nguyên tắc chia story

Story là đơn vị nghiệm thu và đơn vị phát hành: một mục tiêu hoàn chỉnh của một vai, hoặc một nhóm mục tiêu cùng vai, cùng giá trị, đi trọn từ thao tác của người dùng tới rule và dữ liệu. Làm xong story thì hệ thống ở trạng thái dùng được và phát hành được, dù các story sau chưa làm. Mỗi story là một story trên Jira và một intent AWS AI-DLC, phải xong trong một sprint. Việc chia chỉ dựa vào nghiệp vụ; bên trong mỗi story, AWS tự chia user story, tiêu chí chấp nhận và Unit kỹ thuật. Nguyên tắc đầy đủ nằm trong `engine/standards/story-splitting.md`.

Số story do tiêu chí nghiệp vụ quyết định, gồm ba nhóm:

| Nhóm | Tiêu chí | Hệ quả |
|---|---|---|
| Tiêu chí trần, gặp một dấu hiệu thì tách | T1 Thời gian: theo phán đoán của PO hoặc ngưỡng đã hiệu chỉnh, story vượt một sprint · T2 Năng lực: từ hai năng lực dùng được riêng · T3 Vai: từ hai vai hưởng giá trị khác nhau · T4 Cấu hình và sử dụng: gồm cả phần quản trị lẫn phần người dùng cuối · T5 Ưu tiên: trộn Must với Should, Could · T6 Mốc: một phần có hạn riêng · T7 Điểm chưa quyết: một phần còn chờ quyết định · T8 Module: chạm từ ba module · T9 Luồng: hơn bảy bước hoặc hơn ba nhánh đáng kể | Tách theo tám cách: theo bước trong luồng; theo vai; theo biến thể nghiệp vụ; theo biến thể dữ liệu; theo thao tác xem, tạo, sửa, xoá; luồng đơn giản trước; chạy được trước, chạy nhanh sau; theo kênh |
| Tiêu chí sàn, gặp một dấu hiệu thì gộp | S1 Giá trị riêng: không nghiệm thu được độc lập · S2 Trạng thái dùng được: làm xong mà hệ thống dở dang · S3 Chi phí một intent: phần việc nhỏ hơn nhiều so với chi phí cố định của một intent AWS · S4 Gắn chặt: hai story cùng dựng một khái niệm hay rule mới · S5 Phụ thuộc hai chiều | Gộp vào story cùng vai, cùng mục tiêu |
| Tiêu chí bắt buộc | Brief tự đứng được và đủ mười mục; phụ thuộc chỉ một chiều, story dựng khái niệm mới đứng trước; mọi mục tiêu và hạng mục In scope có story phủ; rule mới có một story gốc; story ghi nó hoàn thành việc nào của người dùng | Thiếu thì sửa trước gate |

Mã T và S ở bảng trên là mã tiêu chí, khác với mã hạng mục In scope `S<n>`. Story còn giữ một dấu hiệu trần hoặc sàn thì ghi lý do ở bảng Kiểm cỡ. Không chia theo màn hình, tầng kỹ thuật, từng business rule, việc thuần kỹ thuật, người thực hiện hoặc giải pháp giao diện.

Thời gian kế hoạch chỉ dùng để kiểm, không dùng để suy ra số story, vì ngân sách thời gian không phải ước lượng công việc. Số sprint được cấp bằng thời gian kế hoạch chia cho độ dài sprint ở khoá `sprint_weeks` của `domain.md`, làm tròn xuống. Độ dài sprint ghi một lần cho cả sản phẩm, vì sprint là nhịp của team. Khi số story nhiều hơn số sprint được cấp và không gộp được, PO quyết định cắt phạm vi, chuyển story Could sang đợt sau hoặc xin thêm thời gian; AI không tự cắt. Khi số story ít hơn, quy trình không tách thêm cho đủ số; phần thời gian dư là vùng đệm.

Story được xác định qua ba mốc:

| Mốc | Story | Người quyết định |
|---|---|---|
| 1.4 Scope Definition | Bản nháp, chia theo giá trị để xác định phạm vi và thứ tự ưu tiên | PO |
| 2.4 Story Breakdown | Chốt danh sách, mỗi story một brief | PO |
| Intent AWS của story | Units Generation của AWS cho thấy story vượt một sprint: tách qua change request, mở lại 2.4 | PO |

Không có bước xác nhận cỡ story từ phía kỹ thuật. Rủi ro story vượt sprint được giảm bằng vòng hiệu chỉnh cỡ: sau mỗi sprint, PO ghi story nào vượt sprint, story nào xong quá sớm, kèm đặc điểm nghiệp vụ như số vai, số rule mới, số module, số nhánh. Bài học được giữ qua vòng học tại gate vào `memory/project.md`, ví dụ "story có từ bốn rule mới và hai module trở lên thường vượt sprint". Ngưỡng này thay cho phán đoán ở tiêu chí T1 Thời gian và S3 Chi phí một intent.

### 6.4 Mã chung

Artifact của PO sử dụng mã ngắn để dễ đọc. Khi sinh file brief và Story List, script chuyển sang mã đầy đủ có mã tính năng; từ đó mọi bên chỉ sử dụng mã đầy đủ.

| Đối tượng | Mã đầy đủ | Ví dụ | Người cấp |
|---|---|---|---|
| Tính năng | `<SP>-F<NNN>` | `APP-F012` | PO, khi tạo intent |
| Story | `<tính năng>-ST<n>` | `APP-F012-ST1` | PO, nháp tại 1.4, chốt tại 2.4 |
| Rule mới của yêu cầu | `BR-<tính năng>-<n>` | `BR-APP-F012-1` | PO, tại 2.4; nhận thêm mã của knowledge base khi story gốc merge |
| Rule đã có trong hệ thống | `BR-<MODULE>-NN` | `BR-AUTH-03` | Người giữ knowledge base |
| Nhánh code | `<loại>/<key Jira>-<mô tả>` | `feat/APP-123-khoa-tai-khoan` | Phía phát triển |
| Commit | Trailer `Refs`, `Feature`, `Story` | `Story: APP-F012-ST1` | Phía phát triển |

Mã nội bộ của PO không đi ra ngoài: `O<n>` mục tiêu, `S<n>` hạng mục In scope, `OQ<n>` câu hỏi mở, `DEC<n>` quyết định, `RK<n>` rủi ro, `CR<n>` change request, `Q<n>` câu hỏi của stage. Brief viết nội dung của mục tiêu và phạm vi bằng lời. Yêu cầu chức năng, user story và tiêu chí chấp nhận do AWS đánh mã trong từng intent; dòng nào có mã riêng của AWS mà bắt nguồn từ rule mới của PO thì ghi mã đầy đủ trong ngoặc ngay sau, như `BR1.1 (BR-APP-F012-1)`.

Mã đã cấp không thay đổi và không được tái sử dụng. Khi tách một story, story cũ giữ mã và phần tách ra nhận số mới; story bị gộp giữ dòng và ô Tên ghi "gộp vào ST<n>"; story bỏ giữ dòng và ô Tên ghi "bỏ", có thể kèm lý do sau dấu phẩy. Script đối chiếu mã của mỗi bản với bản đã duyệt trước và chặn khi một mã bị mất. Chi tiết nằm trong `engine/standards/id-conventions.md`; cách mã xuất hiện ở tên file brief, nhãn intent AWS, nhánh và commit nằm trong `engine/standards/naming-conventions.md`. Nhờ đó, người và agent tìm được brief, issue Jira, intent AWS và code của một story bằng mã story đầy đủ.

### 6.5 Story Brief

Story Brief là đầu vào của một intent AWS AI-DLC. Brief tự đứng được: người đọc chỉ có brief và knowledge base của sản phẩm vẫn hiểu đủ để phân tích tiếp. Quy trình không có file tổng quan dùng chung cho các story, vì file dùng chung là tài liệu sống: một quyết định đổi giữa chừng thì intent đang chạy và intent sắp chạy đọc hai bản khác nhau. Brief là bản chụp của từng story, khớp với vòng đời của intent.

Mỗi brief có mười mục, theo template `engine/templates/stories.md`; mục không có nội dung ghi "không có":

1. Bối cảnh: hệ thống hiện làm gì ở vùng này, người dùng đang gặp khó khăn gì.
2. Vai và mục tiêu.
3. Vị trí trong yêu cầu: mục tiêu story phục vụ, phần do story khác làm, story phải merge trước, phần đã có từ story trước.
4. Trong phạm vi.
5. Ngoài phạm vi, kể cả phần thuộc story khác.
6. Luồng nghiệp vụ: ba tới bảy bước ở mức hành vi, kèm nhánh đáng kể.
7. Business rule: rule mới trích đúng nguyên văn mục Rule mới; rule đã có trong knowledge base trích nguyên văn kèm mã.
8. Không được thay đổi: rule, tính năng, dữ liệu hiện có không được đổi, kể cả tính năng ẩn, theo Impact Matrix.
9. Điều kiện nghiệm thu: kết quả nghiệp vụ quan sát được khi story xong.
10. Câu hỏi còn mở: câu không chặn để AWS hỏi tiếp trong intent.

Brief chốt mọi điều mà nếu để trống thì AWS phải quay lại hỏi PO giữa sprint. Brief không có user story con, tiêu chí chấp nhận Given/When/Then, field, validate, câu thông báo, mô tả giao diện hay cách làm kỹ thuật; các phần này AWS viết trong intent. Rule mới dùng cho nhiều story có một story gốc, và brief của mọi story dùng rule đó trích nguyên văn; script kiểm các bản trích giống nhau. Ví dụ một phần brief của story thứ hai trong yêu cầu khoá tài khoản:

```
### Vị trí trong yêu cầu
- Yêu cầu: khoá tài khoản khi người dùng đăng nhập sai nhiều lần liên tiếp
- Mục tiêu story phục vụ: giảm số tài khoản bị dò mật khẩu
- Phần do story khác làm: APP-F012-ST1 khoá tạm và mở khoá tài khoản
- Bắt đầu sau: APP-F012-ST1 đã merge
- Đã có từ story trước: trạng thái khoá tạm của tài khoản

### Business rule
- BR-APP-F012-1: Tài khoản bị khoá tạm khi số lần đăng nhập sai liên tiếp đạt ngưỡng.
```

`po-tools.py stories --write` tách mỗi brief của `stories.md` đã duyệt thành file `stories/<tính năng>-ST<n>.md`, đổi mã ngắn sang mã đầy đủ, ghi frontmatter `feature`, `story`, `version` theo phiên bản `stories.md` và `status: approved`, kèm dòng đầu ghi tên yêu cầu, mã story, bản danh sách story và người duyệt.

### 6.6 Story List

Mỗi story là một issue trên Jira, mã `<tính năng>-ST<n>`, Description là Story Brief. Lệnh `/po-stories` đưa story lên Jira theo một trong hai cách với cùng nội dung: đẩy trực tiếp qua Jira MCP, hoặc nhập file `stories/story-list-v<phiên bản>.csv` theo mẫu import CSV của Jira. Story List chỉ được ghi từ `stories.md` đã duyệt; nội dung nghiệp vụ chỉ có một nguồn là `stories.md`.

| Cột | Nội dung |
|---|---|
| Project key, Project name, Project type | Dự án Jira, lấy từ frontmatter `domain/domain.md` |
| Issue Type | `Story`, thay đổi được bằng khoá `jira_story_type` của `domain.md` |
| Summary | Tên story, cột Tên của bảng Danh sách story |
| Priority | Cột Ưu tiên: Must chuyển thành Highest, Should thành High, Could thành Medium |
| Description | Story Brief theo cú pháp Jira, mã đầy đủ |
| Epic Link | Mã Epic ở dòng Jira Epic của `intent.md` |
| Labels | Mã tính năng, mã story đầy đủ |
| Comment | Bản danh sách story và tag, kết quả điều kiện sẵn sàng, story phải merge trước |

Khi đẩy qua Jira MCP, Description viết bằng Markdown, và story ở cột Phụ thuộc thành liên kết "is blocked by". Script lập kế hoạch tạo, cập nhật, giữ nguyên hoặc gắn nhãn cho từng story; AI gọi công cụ Jira; script không gọi Jira, nên engine không phụ thuộc MCP. Issue đã bị sửa tay trên Jira được báo để PO quyết định giữ bản trên Jira hoặc ghi đè. Kết quả được ghi vào `stories/jira-map.json` kèm một dòng quyết định, chỉ khi lời đồng ý của PO có trong ba lượt nhập gần nhất.

Story chưa đạt điều kiện sẵn sàng vẫn được đưa lên Jira, gắn nhãn `not-ready` kèm lý do. Story không còn trong danh sách được gắn nhãn `removed-from-stories`; issue không bị xoá. PO xác nhận trước mỗi lần đưa story lên Jira. Thao tác của hai cách nằm trong USER-GUIDE.md mục 7.1. Câu hỏi nghiệp vụ phát sinh trong intent AWS được PO trả lời trong intent; câu trả lời làm thay đổi story khác được xử lý qua change request. Quy tắc đầy đủ nằm trong `engine/standards/handoff-rules.md` và `engine/standards/adr/0002-story-tren-jira.md`.

### 6.7 Điều kiện sẵn sàng

Một story được mở intent AWS khi đạt đủ năm điều kiện:

1. `stories.md` đã duyệt.
2. Brief đủ mười mục, mục không có nội dung ghi "không có".
3. Brief không còn `❓PO`, và mục Câu hỏi còn mở không có câu ghi `(chặn)`.
4. Rule mới trích trong brief đúng nguyên văn mục Rule mới.
5. Story ở cột Phụ thuộc cũng đạt các điều kiện trên.

Đây là bản hẹp phía PO của Definition of Ready. Thiết kế, ước lượng và tiêu chí chấp nhận chi tiết diễn ra trong intent AWS. Script kiểm tra năm điều kiện cho từng story bằng `po-tools.py dor` và ghi kết quả vào cột Comment của Story List; cách chạy nằm trong USER-GUIDE.md mục 7.3.

### 6.8 Phiên bản, tag và chỉ mục

Mỗi bản `stories.md` đã duyệt được gắn tag git dạng `<intent>/stories-v1.0`. File brief và Story List mang phiên bản `stories.md` đã sinh ra chúng. Chỉ mục `intents/INDEX.md` do `po-tools.py index` sinh, mỗi story một dòng: tên, bản danh sách story, story phải merge trước, điều kiện sẵn sàng, mã issue Jira, file brief và tag git. Phía phát triển lấy brief theo tag, nên luôn đọc đúng bản đã duyệt. Thao tác gắn tag và cập nhật chỉ mục nằm trong USER-GUIDE.md mục 7.2.

### 6.9 Thay đổi yêu cầu sau bàn giao

Thay đổi liên quan tới stage đã duyệt được xử lý qua change request, xem mục 7; `stories.md` được duyệt lại thành bản mới, ví dụ 1.1, và chỉ story bị chạm được sửa. File brief và Story List được sinh lại; script in story nào đổi, story nào mới, story nào bị bỏ so với bản trước. Trên Jira, story đổi được cập nhật, story mới được tạo, story bị bỏ được gắn nhãn `removed-from-stories`. Cách xử lý tuỳ theo trạng thái của story:

| Trạng thái của story | Cách xử lý |
|---|---|
| Chưa mở intent AWS | Phía phát triển lấy brief mới theo tag mới |
| Đang chạy trong AWS | PO báo phía phát triển và trả lời trong intent đang chạy; không mở intent mới cho cùng một story |
| Đã merge | Thay đổi là yêu cầu mới, đi qua intent mới của repo này hoặc thẳng vào AWS nếu chỉ là một story |

### 6.10 Nơi lưu và quyền truy cập

File brief, Story List, `jira-map.json` và kế hoạch đẩy Jira lưu trong `intents/<intent>/stories/` của repo PO, mỗi phiên bản `stories.md` một file CSV. Việc chia và theo dõi công việc nằm trên Jira. Phía phát triển lấy brief theo tag nên cần quyền đọc repo, và do đó đọc được cả phần làm việc nội bộ của PO. Trước khi cấp quyền, PO rà soát thông tin nhạy cảm như tài khoản môi trường thử nghiệm; workflow gitleaks rà soát thông tin nhạy cảm ở mỗi lần đẩy code lên repo. AI chỉ đọc nguồn ghi trong `domain.md`; dữ liệu cá nhân của người dùng hoặc khách hàng không được đưa vào `inputs/`. Các bước rà soát trước khi mở quyền nằm trong USER-GUIDE.md mục 7.6.

## 7. Sau khi chia story

`/change-request` phân loại thay đổi trước. Thay đổi nhỏ trong stage đang mở chỉ cần sửa và trình lại gate. Với thay đổi liên quan tới stage đã duyệt, AI ghi `CR<n>` ở trạng thái chờ PO quyết định, đánh giá các mã bị tác động và story nào đã lên Jira, đang chạy trong AWS hoặc đã merge, mục tiêu bị ảnh hưởng, công sức và độ khẩn; PO quyết định nhận, hoãn hoặc bác. Khi PO nhận, stage thấp nhất bị sai lệch được mở lại; AI lưu bản chụp artifact bị tác động với nhãn pre-CR, sửa phần bị tác động và trình lại gate. Thao tác chi tiết nằm trong USER-GUIDE.md mục 6.

| Loại thay đổi | Quay lại stage |
|---|---|
| Vấn đề, mục tiêu, bên liên quan | 1.1 |
| Phạm vi, hạng mục In scope, thời gian kế hoạch | 1.4 |
| Phát hiện ảnh hưởng mới | 2.31 |
| Hướng giải quyết | 2.32 |
| Rule nghiệp vụ; tách, gộp, thêm story; nội dung brief | 2.4, chỉ story bị chạm; sinh lại brief, Story List và đẩy lại Jira |
| Units Generation của AWS cho thấy story vượt một sprint | 2.4; story đang chạy trong AWS giữ mã, phần tách ra nhận số mới |
| Quyết định PO đưa ra trong một intent AWS chạm tới story chưa bắt đầu | 2.4; sửa brief của story đó trước khi mở intent của nó |
| Chỉ đổi User Guide | User Guide |

`/story-status` ghi trạng thái một story: `started` khi phía phát triển mở intent AWS, `merged`, `released`; PO là người báo, AI không tự suy trạng thái từ Jira hay repo code. Trạng thái quyết định cách xử lý khi yêu cầu đổi: story chưa mở thì sửa brief, story đang chạy thì PO trả lời trong intent AWS, story đã merge thì thay đổi là yêu cầu mới. Khi story merge, AI cập nhật knowledge base theo story đó: phần story thay đổi được ghi vào file module, rule mới của story nhận mã của knowledge base kèm nguồn là mã story đầy đủ, tính năng chưa hiện cho người dùng mang trạng thái Hidden; story sau đang chờ story này được báo là bắt đầu được. Khi story phát hành, phần của story chuyển từ Hidden sang Active. Rule chưa được xây không vào knowledge base, vì knowledge base mô tả hệ thống như nó đang có và AWS đọc knowledge của cả space. Khi story merge, AI ghi số sprint thực tế và số câu AWS hỏi lại PO; story vượt một sprint hoặc xong trong chưa tới nửa sprint thì AI hỏi PO có ghi lại cho vòng hiệu chỉnh cỡ ở mục 6.3 không, PO đồng ý thì ghi ngay vào `memory/project.md`. Thao tác nằm trong USER-GUIDE.md mục 7.4.

`/generate-user-guide` viết hướng dẫn theo việc của người dùng, khi mọi story hoàn thành hoặc làm một phần việc đó đã phát hành; quy trình không viết theo story và không đợi mọi story của yêu cầu xong. Nguồn theo thứ tự tin cậy: sản phẩm đang chạy, artifact AWS của các intent liên quan, Story Brief, knowledge base. Bài viết theo `engine/templates/user-guide.md`, lưu trong `user-guide/` của intent và chép sang nơi ghi trong `domain/domain.md`. Việc đã có bài thì bài được cập nhật thay vì viết bài mới.

`/po-evaluate` thực hiện sau phát hành, theo thời điểm đo của từng mục tiêu `O<n>` trong Intent Statement, khi mọi story phục vụ mục tiêu đó đã phát hành. AI hỏi số liệu thực tế của từng mục tiêu, so với giá trị hiện tại và giá trị mục tiêu, tìm hạn chế của giải pháp và của tổ chức; PO quyết định giữ nguyên, cải tiến bằng intent mới, điều chỉnh vận hành hoặc quay lui. Thao tác của hai lệnh này nằm trong USER-GUIDE.md mục 7.5.

Bản chính thức của mọi artifact là file trong repo: bản đã duyệt có tag git và bản chụp trong `archive/`. Quy trình không tự đăng tài liệu lên wiki. Khi team cần bản đọc ở nơi khác, người phụ trách quy trình thêm lệnh đăng cho repo của sản phẩm và ghi nơi đăng ở khoá `published` của frontmatter; `po-tools.py status` báo khi bản đăng lệch phiên bản với file. Bản đăng chỉ để đọc, không được chỉnh sửa tại đó.

## 8. Cấu trúc repo và nâng cấp

| Thư mục | Nội dung | Thuộc về |
|---|---|---|
| `engine/` | Stage, lệnh, protocol, template, checklist, agent, script, chuẩn bàn giao, kiến thức vai PO | Quy trình dùng chung |
| `domain/` | Knowledge base của sản phẩm theo `engine/standards/domain-kb.md`, gồm `domain.md`, các file KB, corner checklist | Sản phẩm |
| `intents/` | Hồ sơ từng yêu cầu và chỉ mục `INDEX.md` | Sản phẩm |
| `memory/` | `team.md` bài học dùng chung; `project.md` bài học của sản phẩm, gồm ngưỡng cỡ story đã hiệu chỉnh | Cả hai |
| `.claude/` | Cấu hình riêng cho Claude Code: lối tắt cho lệnh và cho AI Reviewer, dẫn chiếu tới file trong `engine/`; quyền và hook trong `settings.json` | Công cụ |
| `.po/` | Sổ ghi các lượt nhập của PO trên thiết bị đang sử dụng, để kiểm tra lời duyệt; không commit | Công cụ |
| `AGENTS.md`, `CLAUDE.md` | Quy tắc cho AI; `CLAUDE.md` nạp lại `AGENTS.md` | Quy trình dùng chung |

Lệnh chính của PO là `/po`: AI đọc trạng thái và thực hiện stage kế tiếp. Ngoài stage 0 với `/new-intent`, stage không có lệnh riêng. Khi sử dụng công cụ AI khác Claude Code, AI đọc `AGENTS.md` trước, sau đó đọc lệnh hoặc stage cần thực hiện trong `engine/commands/`, `engine/stages/`.

| Lệnh | Việc |
|---|---|
| `/new-intent` | Xét yêu cầu có phải chỉ là một story; tạo intent, cấp mã tính năng, đề xuất profile M hoặc L |
| `/po` | Xem trạng thái intent, làm tiếp bước còn dở, chạy stage kế tiếp |
| `/po-status` | Bảng trạng thái mọi intent, kèm kiểm tra lệch giữa trạng thái và file |
| `/po-review` | AI Reviewer đánh giá độc lập một artifact, hoặc một tài liệu do người khác viết |
| `/po-replay` | Tóm lược diễn biến của intent khi bàn giao cho PO khác |
| `/change-request` | Đổi hoặc bổ sung yêu cầu sau khi stage đã duyệt |
| `/po-stories` | Sau gate 2.4: sinh file Story Brief, kiểm điều kiện sẵn sàng, đẩy story lên Jira hoặc ghi CSV |
| `/story-status` | Ghi trạng thái story: đã mở intent AWS, đã merge, đã phát hành; cập nhật knowledge base theo story, ghi số sprint thực tế, xét viết User Guide |
| `/generate-user-guide` | Viết User Guide cho một việc của người dùng đã phát hành trọn vẹn |
| `/po-evaluate` | Đánh giá giải pháp sau phát hành theo mục tiêu của Intent Statement |
| `/new-domain` | Đưa một sản phẩm mới vào quy trình |

Mỗi intent có cấu trúc:

```
intents/<YYMMDD-slug>/
├── intent.md        bối cảnh, mã tính năng, người phụ trách, Jira Epic, thời gian kế hoạch
├── state.md         trạng thái từng stage, việc kế tiếp, phiên bản, trạng thái từng story, nhật ký
├── decisions.md     quyết định nguyên văn, change request, sổ rủi ro
├── memory.md        nhật ký của AI trong quá trình làm việc
├── inputs/          yêu cầu gốc và tài liệu đầu vào
├── ideation/  inception/   artifact theo stage
├── stories/         file Story Brief, Story List theo phiên bản, bảng đối chiếu story với issue Jira
├── user-guide/      User Guide theo việc của người dùng
├── evaluation/      đánh giá giải pháp sau phát hành
├── reviews/         review của AI Reviewer, dấu artifact lúc review
├── verification/    phase check, kết quả kiểm tra bằng máy
└── archive/         bản đã duyệt và bản trước change request, không chỉnh sửa
```

Khi quy trình có bản mới, người phụ trách quy trình cập nhật repo của sản phẩm theo DOMAIN-SETUP.md mục 2. Script phát hiện file của quy trình bị sửa thủ công, bài học dùng chung được gộp theo dòng, và bộ kiểm thử xác nhận script vẫn chạy đúng. Dòng Tương thích của mỗi bản trong CHANGELOG cho biết các intent đang thực hiện có phải xử lý thêm, và mục Nâng cấp của bản đó nêu cách xử lý.

## 9. Cơ sở phương pháp

Quy trình được xây dựng trên các phương pháp và chuẩn sau.

| Nguồn | Phần áp dụng trong quy trình |
|---|---|
| [AWS AI-DLC Workflows](https://github.com/awslabs/aidlc-workflows) 2.11.5, commit `30d674e`, giấy phép MIT-0 | Cấu trúc phase, stage và gate; bảy bước của một stage; vai review độc lập; cách tách phần quy trình dùng chung khỏi công cụ AI; vòng bài học dùng chung và bài học của sản phẩm; gói kiến thức vai Product trong `engine/knowledge/`, gồm INVEST và các cách tách story. Mỗi story là đầu vào của một intent AWS chạy bằng plan bỏ Ideation; các mục của Story Brief theo hướng dẫn viết đầu vào cho intent của AWS. Quyết định và so sánh ghi tại `engine/standards/adr/0005-story-la-dau-vao-cua-aws.md` |
| BABOK v3, IIBA | Sáu nhóm nghiệp vụ phân tích: lập kế hoạch và giám sát (profile, gate, nhật ký quyết định); khơi gợi và cộng tác (questions file, Related Features Map); phân tích chiến lược (phase Ideation); phân tích yêu cầu và định nghĩa thiết kế ở mức nghiệp vụ (2.31 đến 2.4); quản lý vòng đời yêu cầu (mã ổn định, truy vết, change request, cập nhật knowledge base theo story); đánh giá giải pháp (`/po-evaluate`). Kỹ thuật business rule (10.9) cho rule mới |
| Scrum Guide 2020 | Bốn trách nhiệm của PO với backlog: mục tiêu sản phẩm (1.1, Initiative Brief); hạng mục backlog (Story List, mỗi story vừa một sprint); thứ tự backlog (MoSCoW và phụ thuộc giữa các story, Priority trên Jira); backlog minh bạch (repo, tag, `intents/INDEX.md`) |
| ISO/IEC/IEEE 29148:2018 | Mã ổn định, không đổi và không dùng lại |
| Stage-Gate, Robert G. Cooper, 1986 | Gate giữa các stage |
| Bohner và Arnold, 1996 | Phân tích ảnh hưởng trước khi thay đổi, Impact Matrix |
| Architecture Decision Record, Michael Nygard, 2011 | Nhật ký quyết định `decisions.md` |
| NIST AI RMF 1.0, 2023 | Nguyên lý Responsible AI |
| Conventional Commits 1.0.0, Conventional Branch 1.1.0, MADR 4.0.0 | Quy ước đặt tên và liên kết, chi tiết tại `engine/standards/naming-conventions.md` |

Thay đổi của từng phiên bản nằm trong [CHANGELOG.md](CHANGELOG.md).
