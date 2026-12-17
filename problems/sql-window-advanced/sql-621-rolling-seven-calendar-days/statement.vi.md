# Cửa sổ trượt 7 ngày lịch

> Khóa: **Intermediate SQL** · Chủ đề: **Window function nâng cao** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại FreshBox, một công ty giao bộ nguyên liệu nấu ăn giả lập có bếp ở nhiều thành phố. `daily_boxes` có một dòng cho mỗi bếp và mỗi ngày **có giao hàng**; ngày không giao thì không có dòng.

## Dữ liệu

**`daily_boxes`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `kitchen` | TEXT | tên bếp |
| `day` | DATE | ngày (ngày không có đơn thì không có dòng) |
| `boxes` | INTEGER | số hộp giao trong ngày |

## Yêu cầu

- Với mỗi dòng: `boxes_7d` = số hộp của cùng bếp trong **7 ngày lịch** kết thúc ở `day` (day − 6 … day). Ngày thiếu tính là 0, nên khi có khoảng trống cửa sổ có thể ít hơn 7 dòng.
- Dùng frame `RANGE` trên ngày (`RANGE BETWEEN INTERVAL '6 days' PRECEDING AND CURRENT ROW`), không dùng `ROWS`.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `kitchen` | bếp |
| 2 | `day` | ngày |
| 3 | `boxes` | số hộp trong ngày |
| 4 | `boxes_7d` | số hộp trong 7 ngày lịch kết thúc ở ngày đó |

**Sắp xếp:** Theo `kitchen`, rồi `day` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (15/17 dòng)

| kitchen | day | boxes | boxes_7d |
|---|---|---|---|
| Brightwater | 2026-02-02 | 53 | 53 |
| Brightwater | 2026-02-07 | 50 | 103 |
| Brightwater | 2026-02-10 | 18 | 68 |
| Brightwater | 2026-02-13 | 15 | 83 |
| Brightwater | 2026-02-15 | 60 | 93 |
| Brightwater | 2026-02-16 | 42 | 135 |
| Brightwater | 2026-02-17 | 20 | 137 |
| Brightwater | 2026-02-18 | 16 | 153 |
| Brightwater | 2026-02-23 | 40 | 76 |
| Lumora | 2026-02-03 | 52 | 52 |
| Lumora | 2026-02-05 | 50 | 102 |
| Lumora | 2026-02-06 | 16 | 118 |
| Lumora | 2026-02-07 | 33 | 151 |
| Lumora | 2026-02-09 | 21 | 172 |
| Lumora | 2026-02-10 | 32 | 152 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
