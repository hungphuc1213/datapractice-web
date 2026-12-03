# KPI e-commerce theo ngày

> Khóa: **KPI Metrics** · Chủ đề: **KPI theo mô hình kinh doanh** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại ShopNest, một sàn thương mại điện tử giả lập. Mỗi sáng đội kinh doanh xem lại các KPI e-commerce chính của những ngày trước.

## Dữ liệu

**`daily_traffic`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `day` | DATE | ngày (mỗi ngày một dòng) |
| `sessions` | INTEGER | số phiên truy cập web / app trong ngày |

**`orders`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `order_id` | INTEGER | mã đơn |
| `order_date` | DATE | ngày đặt đơn |
| `status` | TEXT | 'completed', 'cancelled' hoặc 'returned' |
| `amount` | INTEGER | giá trị đơn (VND) |

## Yêu cầu

- Chỉ đơn **completed** được tính vào số đơn và GMV.
- Một dòng cho **mọi** ngày trong `daily_traffic`, kể cả ngày không có đơn hoàn thành (orders 0, GMV 0).
- `aov` = GMV / số đơn, làm tròn 0 chữ số; NULL khi không có đơn.
- `conversion_rate` = số đơn / số phiên × 100, làm tròn 2 chữ số.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `day` | ngày |
| 2 | `sessions` | số phiên |
| 3 | `orders` | số đơn hoàn thành |
| 4 | `gmv` | tổng giá trị đơn hoàn thành |
| 5 | `aov` | giá trị đơn trung bình |
| 6 | `conversion_rate` | số đơn trên 100 phiên |

**Sắp xếp:** Theo `day` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (6/6 dòng)

| day | sessions | orders | gmv | aov | conversion_rate |
|---|---|---|---|---|---|
| 2026-03-06 | 809 | 6 | 3720000 | 620000 | 0.74 |
| 2026-03-07 | 662 | 6 | 4270000 | 711667 | 0.91 |
| 2026-03-08 | 791 | 6 | 3780000 | 630000 | 0.76 |
| 2026-03-09 | 583 | 0 | 0 | NULL | 0 |
| 2026-03-10 | 425 | 11 | 6840000 | 621818 | 2.59 |
| 2026-03-11 | 422 | 8 | 6240000 | 780000 | 1.9 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
