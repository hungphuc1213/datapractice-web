# MTBF và MTTR theo máy

> Khóa: **Manufacturing & Quality Analytics** · Chủ đề: **Bảo trì và kế hoạch sản xuất** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **Kova Works**, một nhà máy sản xuất xe đạp (hư cấu). Một đội bảo trì, bốn máy. Máy nào hay hỏng, máy nào sửa lâu?

## Dữ liệu

**`machines`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `machine` | TEXT | máy |
| `run_hours` | INTEGER | số giờ chạy trong tháng 6 |

**`maintenance`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `job_id` | INTEGER | công việc |
| `machine` | TEXT | máy |
| `kind` | TEXT | 'failure' hoặc 'planned' |
| `minutes` | INTEGER | thời lượng (phút) |

## Yêu cầu

- Chỉ đếm công việc `failure`. Bảo trì theo kế hoạch không phải hỏng máy.
- `mtbf_hours` = giờ chạy / số lần hỏng, 1 chữ số. `mttr_hours` = thời gian sửa trung bình tính bằng **giờ**, 2 chữ số. Cả hai NULL khi không hỏng lần nào.
- `availability_pct` = giờ chạy / (giờ chạy + giờ sửa) × 100, 1 chữ số (100 khi không hỏng lần nào).

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `machine` | máy |
| 2 | `failures` | số lần hỏng |
| 3 | `mtbf_hours` | số giờ giữa hai lần hỏng |
| 4 | `mttr_hours` | số giờ mỗi lần sửa |
| 5 | `availability_pct` | availability kỹ thuật |

**Sắp xếp:** Theo `machine` A→Z.

## Kết quả mẫu trên dữ liệu ví dụ (4/4 dòng)

| machine | failures | mtbf_hours | mttr_hours | availability_pct |
|---|---|---|---|---|
| Conveyor | 0 | NULL | NULL | 100 |
| Paint robot | 3 | 132 | 2.38 | 98.2 |
| Press | 10 | 32.4 | 0.88 | 97.4 |
| Welder | 2 | 195.5 | 8.97 | 95.6 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
