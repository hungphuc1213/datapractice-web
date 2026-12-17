# Doanh thu khách mới và khách quay lại

> Khóa: **Intermediate SQL** · Chủ đề: **Case study: business review e-commerce** · Độ khó: **khó** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại NovaMart, một sàn thương mại điện tử giả lập. Mỗi tháng bạn chuẩn bị bản business review cho ban lãnh đạo từ hai bảng `customers` và `orders`.

## Dữ liệu

**`customers`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `customer_id` | INTEGER | mã khách hàng |
| `city` | TEXT | thành phố |
| `signup_date` | DATE | ngày tạo tài khoản |

**`orders`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `order_id` | INTEGER | mã đơn |
| `customer_id` | INTEGER | khách hàng |
| `order_date` | DATE | ngày đặt |
| `status` | TEXT | 'delivered', 'cancelled' hoặc 'returned' |
| `amount` | INTEGER | giá trị đơn (VND) |

## Yêu cầu

- Chỉ đơn **delivered**.
- Một khách là **khách mới** trong tháng có **đơn delivered đầu tiên** của họ, và là **khách quay lại** ở mọi tháng sau đó.
- Theo tháng (`month_start`): `new_customers`, `returning_customers` (số khách khác nhau), `new_revenue`, `returning_revenue`.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `month_start` | ngày đầu tháng |
| 2 | `new_customers` | số khách mới |
| 3 | `returning_customers` | số khách quay lại |
| 4 | `new_revenue` | doanh thu khách mới |
| 5 | `returning_revenue` | doanh thu khách quay lại |

**Sắp xếp:** Theo `month_start` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (6/6 dòng)

| month_start | new_customers | returning_customers | new_revenue | returning_revenue |
|---|---|---|---|---|
| 2025-10-01 | 1 | 0 | 2175000 | 0 |
| 2025-11-01 | 1 | 0 | 3425000 | 0 |
| 2025-12-01 | 0 | 1 | 0 | 1475000 |
| 2026-01-01 | 3 | 1 | 5525000 | 725000 |
| 2026-02-01 | 1 | 1 | 3200000 | 2750000 |
| 2026-03-01 | 1 | 1 | 2200000 | 850000 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
