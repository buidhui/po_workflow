---
intent: <slug>
artifact: traceability
version: 0.1
---
# Traceability: <Tên tính năng>

Trạng thái: OK có đích · GAP chưa có · ORPHAN không truy về đâu · Deferred để stage hoặc đợt sau, ghi rõ · N/A không áp dụng, ghi lý do.

File do `po-tools.py trace --write` sinh, không sửa tay. Chuỗi đầy đủ trong phạm vi PO: mục tiêu O → hạng mục In scope S → Unit U → FR → US → BR → AC → kế hoạch kiểm thử.

## Chuỗi theo user story
| Mục tiêu | In scope | Unit | FR | US | BR | AC | AC có kế hoạch kiểm thử |
|---|---|---|---|---|---|---|---|

## Mục tiêu sang Unit và tiêu chí thành công
| Mục tiêu | Unit | Tiêu chí thành công | Trạng thái |
|---|---|---|---|

## Hạng mục In scope sang Unit
| In scope | Unit | Trạng thái |
|---|---|---|

## Unit sang FR
| Unit | FR | Trạng thái |
|---|---|---|

## FR sang US
| FR | US | Trạng thái | Ghi chú |
|---|---|---|---|

## US sang FR
| US | FR | Trạng thái |
|---|---|---|

## BR sang US
| BR | US | Trạng thái |
|---|---|---|

## AC sang BR
| AC | US | BR | Trạng thái |
|---|---|---|---|

## AC sang kế hoạch kiểm thử
| AC | Có trong test-design.md | Trạng thái |
|---|---|---|

## Kết luận
Đạt hoặc Không đạt. Số GAP, số ORPHAN, danh sách từng mục. Lưu ý về FR và US khác Unit không tính vào kết luận.
