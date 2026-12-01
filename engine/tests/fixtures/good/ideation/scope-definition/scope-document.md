---
intent: good
artifact: scope-document
version: 1.0
status: approved
inputs: intent-statement@1.0
---
# Scope: Nhắc lịch học

## In scope
| Mã | Hạng mục | Story | Vì sao | Nguồn |
|---|---|---|---|---|
| S1 | Nhắc trước buổi học | ST1 | Giảm vắng mặt | [desc] |
| S2 | Học viên tắt nhắc | ST2 | Không làm phiền | [desc] |

## Out of scope
| # | Không làm | Vì sao: chưa yêu cầu, chờ tính năng khác, đã cân nhắc và loại, thuộc tính năng khác | Nguồn |
|---|---|---|---|
| 1 | Nhắc qua tin nhắn điện thoại | Chưa yêu cầu | [desc] |

## Constraints
- Nghiệp vụ: chỉ nhắc buổi học có trong lịch của học viên. [desc]

## Intent backlog, story nháp
| Story | Tên | Phục vụ | Portal | MoSCoW | Phụ thuộc | Trùng tính năng có sẵn? | Nguồn |
|---|---|---|---|---|---|---|---|
| ST1 | Nhận nhắc trước buổi học | O1 | Ứng dụng học viên | Must | không | không | [desc] |
| ST2 | Tắt nhắc lịch học | O1 | Ứng dụng học viên | Should | ST1 | không | [desc] |

Thứ tự gợi ý: ST1 trước ST2 theo phụ thuộc. [desc]
Thời gian kế hoạch: 1 tháng. [desc]

## Assumptions & Open Questions
None
