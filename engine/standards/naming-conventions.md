# Quy ước đặt tên và liên kết

Áp cho mọi thứ sinh ra từ một tính năng sau khi PO chia story: file Story Brief, story trên Jira, intent AWS AI-DLC của từng story, nhánh và commit. Mục tiêu: từ một mã story, người và agent tìm ra được brief, issue Jira, intent AWS và code của story đó; khi PO đổi brief thì biết intent nào bị chạm. Bảng mã nằm ở `id-conventions.md`; tài liệu này quy định cách các mã đó xuất hiện ở từng nơi.

Trạng thái: mục 1 tới 5 áp dụng cho repo PO. Mục 6 và 7 nằm ở repo code và Jira, có hiệu lực khi phía phát triển đồng ý; cách đặt tên bên trong code, test, API là việc của phía phát triển, theo ADR 0005.

## 1. Cơ sở

| Quy ước | Nguồn |
|---|---|
| Mã không đổi, không dùng lại kể cả khi yêu cầu bị xoá | ISO/IEC/IEEE 29148:2018 mục 5.2.8.2; BABOK v3 3.4, thuộc tính absolute reference |
| Mã là khoá truy vết, stage sau giữ nguyên, không đánh lại | AWS AI-DLC 2.11, `requirements-analysis.md` bước 10: "permanent traceability keys" |
| Thư mục intent `<YYMMDD>-<nhãn>`, tên artifact chữ thường và gạch nối | AWS AI-DLC, `docs/guide/03-spaces-and-intents.md` |
| Tài liệu nêu tên khi bắt đầu được ghi vào knowledge của chính intent đó | AWS AI-DLC 2.11.5, `docs/guide/08-knowledge.md` |
| Commit theo `<loại>(<phạm vi>): <mô tả>`, phần chân theo dạng trailer | Conventional Commits 1.0.0; `git interpret-trailers` |
| Nhánh `<loại>/<mô tả>` | Conventional Branch 1.1.0 |
| Jira tự liên kết khi key viết hoa có trong tên nhánh, commit, tiêu đề PR | Atlassian, Reference issues in your development work |
| ADR đặt tên `NNNN-tieu-de.md` | MADR 4.0.0 |

## 2. Ba nguyên tắc

1. Mã tính năng là khoá gốc của yêu cầu; mã story đầy đủ là khoá của mọi thứ sau đó. Mọi thứ thuộc một story mang mã story đầy đủ trong tên, trong khoá `story` của frontmatter, hoặc trong nhãn trên Jira.
2. Ngoài repo PO chỉ dùng mã đầy đủ. Mã ngắn như `ST1`, `BR1` chỉ có nghĩa trong một intent của PO và trùng dạng với mã của AWS AI-DLC; mã đầy đủ như `APP-F012-ST1` là duy nhất trong toàn công ty nên tìm bằng `git grep` không lẫn.
3. Mã không đổi, tên thì đổi được. Tên story có thể sửa; mã giữ nguyên. Agent tìm theo mã, không tìm theo tên hay đường dẫn.

## 3. Cú pháp của mã đầy đủ

Mọi mã đầy đủ chỉ dùng chữ hoa, chữ số và gạch nối, nên dùng được làm nhãn Jira và giá trị trailer mà không cần đổi:

```
\b([A-Z][A-Z0-9]*-F\d{3,})-ST(\d+)\b     mã story
\bBR-([A-Z][A-Z0-9]*-F\d{3,})-(\d+)\b    rule mới của yêu cầu
```

Mã trong KB của domain, như `BR-EDIT-07`, theo `domain-kb.md` và không khớp biểu thức thứ hai vì không có `-F<NNN>`. Mã tính năng `<SP>-F<NNN>` có chữ F đứng trước số, nên khác dạng key issue của Jira là key dự án, gạch nối, số, như `APP-123`.

## 4. Thư mục và tên file trong repo PO

| Thứ | Quy ước | Ví dụ |
|---|---|---|
| Intent | `intents/<YYMMDD>-<slug>/`, giống `intents/<YYMMDD>-<label>/` của AWS | `intents/261201-khoa-tai-khoan/` |
| Artifact | `<giai đoạn>/<stage>/<artifact>.md`, tên artifact theo `^[a-z][a-z0-9-]*$` | `inception/story-breakdown/stories.md` |
| Bản đã duyệt | `archive/<stage>/<artifact>-v<version>-<YYYYMMDD>.md` và tag git `<intent>/<artifact>-v<version>` | tag `261201-khoa-tai-khoan/stories-v1.0` |
| Story Brief | `stories/<mã story đầy đủ>.md`, do `po-tools.py stories --write` sinh | `stories/APP-F012-ST1.md` |
| Story List | `stories/story-list-v<version>.csv` | `stories/story-list-v1.1.csv` |

Slug viết chữ thường, không dấu, nối bằng gạch, không quá 64 ký tự. Phía phát triển lấy brief theo tag, nên luôn đọc đúng bản đã duyệt.

## 5. Khoá frontmatter

| Khoá | Ý nghĩa | Ở đâu | Ví dụ |
|---|---|---|---|
| `feature` | Mã tính năng | Mọi artifact của intent, file brief | `APP-F012` |
| `story` | Mã story đầy đủ | File brief | `APP-F012-ST1` |
| `artifact` | Loại tài liệu, chữ thường và gạch nối | Mọi artifact | `stories` |
| `version` | Phiên bản `X.Y`; bản duyệt đầu là 1.0 | Mọi artifact; file brief ghi phiên bản của `stories.md` | `1.0` |
| `status` | `draft`, `approved` | Mọi artifact | `approved` |
| `inputs` | Tài liệu và phiên bản đã đọc khi viết, dạng `<artifact>@<version>` | Mọi artifact | `scope-document@1.0, impact-matrix@1.1` |

## 6. Intent AWS AI-DLC của một story

- Nhãn intent chứa mã story đầy đủ viết thường, để thư mục `aidlc/spaces/<space>/intents/<YYMMDD>-<nhãn>/` tìm được theo mã: `261208-app-f012-st1-khoa-tai-khoan`.
- Lời mở intent nêu tên file brief, để AWS ghi brief vào knowledge của intent đó: `/aidlc Read ./po/APP-F012-ST1.md and build what it describes`. Đường dẫn là nơi phía phát triển đặt bản brief theo tag.
- Dòng nào trong artifact AWS có mã riêng của AWS mà bắt nguồn từ rule mới của PO thì ghi mã đầy đủ trong ngoặc ngay sau, như `BR1.1 (BR-APP-F012-1)`. Bộ kiểm truy vết của AWS chỉ nhận mã của nó (`core/tools/aidlc-sensor-traceability.ts`), nên mã của PO đứng trong ngoặc không làm hỏng kiểm của AWS.

## 7. Git và Jira

Nhánh: `<loại>/<JIRA-KEY>-<mô-tả>`, key Jira là key của story, viết hoa vì Jira chỉ nhận key viết hoa. Commit theo Conventional Commits; mã ghi ở trailer cuối thông điệp:

```
feat(auth): khoá tạm tài khoản sau nhiều lần đăng nhập sai

Refs: APP-123
Feature: APP-F012
Story: APP-F012-ST1
```

| Trailer | Giá trị | Bắt buộc |
|---|---|---|
| `Refs` | Key Jira của story | Có |
| `Feature` | Mã tính năng | Có |
| `Story` | Mã story đầy đủ | Có |

AWS AI-DLC không đọc thông điệp commit; nguồn gốc commit của AI-DLC lấy từ mã băm nội dung. Trailer phục vụ Jira và việc tìm code của một story.

## 8. Khi PO đổi brief

1. `stories.md` duyệt lại lên phiên bản mới; `po-tools.py stories` in story mới, story đổi và story bị bỏ so với Story List trước; dòng change request trong `decisions.md` ghi mã bị chạm.
2. Story chưa mở intent AWS: phía phát triển lấy brief mới theo tag mới.
3. Story đang chạy trong AWS: PO báo phía phát triển và trả lời trong intent đang chạy; không mở intent mới cho cùng một story.
4. Story đã merge: thay đổi là yêu cầu mới, đi qua intent mới của repo này hoặc thẳng vào AWS nếu chỉ là một story.
