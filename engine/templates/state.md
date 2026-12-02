---
intent: <slug>
profile: <M|L>
depth: <Minimal|Standard|Comprehensive>
status: Running
---
# State: <slug>

| | |
|---|---|
| Profile | <M / L>, lý do: <một dòng> |
| Depth | <Minimal / Standard / Comprehensive> |
| Answer mode | <chưa chọn / Guide me / Edit file / Chat> |
| Switches | summary confirmation: <on/off> · reviewer: <on/off> · learnings: <on/off> |
| Created | <YYYY-MM-DD> |

## Stages
Ký hiệu: `[ ]` chưa làm · `[-]` đang làm · `[?]` chờ duyệt · `[R]` đang sửa · `[x]` đã duyệt · `[S]` bỏ qua kèm lý do

### IDEATION
- [ ] 1.1 intent-capture
- [ ] 1.2 market-research
- [ ] 1.4 scope-definition
- [ ] 1.7 approval-handoff
### INCEPTION
- [ ] 2.31 impact-analysis
- [ ] 2.32 solution-options
- [ ] 2.4 story-breakdown

## Current
| | |
|---|---|
| Stage | <mã và slug> |
| Next action | <một dòng: ai phải làm gì> |
| Blocking questions open | <số> |
| Open CR | <none / CR1> |
| Parked | <no / yes, ngày> |

## Versions
| Artifact | Version | Status | Approved | Bản đăng |
|---|---|---|---|---|
| initiative-brief | | | | |
| stories | | | | |

## Story
`/po-stories` tạo mỗi story một dòng, trạng thái `chưa mở`; `/story-status` cập nhật khi story `started`, `merged`, `released`. Trạng thái quyết định cách xử lý thay đổi theo `engine/commands/change-request.md`; số sprint thực tế dùng để hiệu chỉnh cỡ story.

| Story | Jira | Intent AWS | Trạng thái | Bắt đầu | Merge | Phát hành | Số sprint | Câu AWS hỏi PO | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|
| <APP-F012-ST1> | <mã issue> | <nhãn intent AWS> | <chưa mở, started, merged, released> | | | | | | |

## Log
- <YYYY-MM-DD HH:MM> created, profile <X>, bởi <tên>
