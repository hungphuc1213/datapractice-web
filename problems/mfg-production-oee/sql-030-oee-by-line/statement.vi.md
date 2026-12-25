# OEE theo chuyền

> Khóa: **Manufacturing & Quality Analytics** · Chủ đề: **Sản xuất và OEE** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **Kova Works**, một nhà máy sản xuất xe đạp (hư cấu). Có ca 450 phút, có ca chỉ 240 phút. Hãy tính OEE của từng chuyền cho cả tuần.

## Dữ liệu

**`shifts`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `shift_date` | DATE | ngày |
| `line` | TEXT | chuyền |
| `planned_min` | INTEGER | số phút kế hoạch |
| `run_min` | INTEGER | số phút chuyền chạy |
| `ideal_cycle_min` | NUMERIC(10,2) | số phút lý tưởng mỗi sản phẩm |
| `total_units` | INTEGER | số sản phẩm làm ra |
| `good_units` | INTEGER | số sản phẩm đạt |

## Yêu cầu

- Cộng các ca **trước**, rồi mới chia. Mọi kết quả tính theo %, 1 chữ số.
- `availability_pct` = chạy / kế hoạch, `performance_pct` = tổng sản phẩm × cycle lý tưởng / chạy, `quality_pct` = đạt / tổng.
- `oee_pct` = sản phẩm đạt × cycle lý tưởng / kế hoạch.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `line` | chuyền |
| 2 | `availability_pct` | availability |
| 3 | `performance_pct` | performance |
| 4 | `quality_pct` | quality |
| 5 | `oee_pct` | OEE |

**Sắp xếp:** Theo `line` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (3/3 dòng)

| line | availability_pct | performance_pct | quality_pct | oee_pct |
|---|---|---|---|---|
| Line 1 | 90.5 | 91 | 96.9 | 79.8 |
| Line 2 | 68.8 | 93.1 | 95.8 | 61.3 |
| Line 3 | 91.3 | 64.7 | 98.3 | 58.1 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
