# Xu hướng doanh thu theo tháng

> Khóa: **Intermediate SQL** · Chủ đề: **Case study: business review e-commerce** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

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

- Doanh thu = tổng `amount` của đơn **delivered**.
- Theo tháng (`month_start`, DATE): `revenue`; `mom_pct` = (revenue − doanh thu tháng trước) / doanh thu tháng trước × 100, làm tròn 1 chữ số (NULL ở tháng đầu tiên); `ytd_revenue` = lũy kế **trong năm dương lịch** (bắt đầu lại từ tháng 1).

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `month_start` | ngày đầu tháng |
| 2 | `revenue` | doanh thu đơn delivered |
| 3 | `mom_pct` | % thay đổi so với tháng trước, 1 chữ số |
| 4 | `ytd_revenue` | doanh thu lũy kế từ đầu năm |

**Sắp xếp:** Theo `month_start` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (6/6 dòng)

| month_start | revenue | mom_pct | ytd_revenue |
|---|---|---|---|
| 2025-10-01 | 2175000 | NULL | 2175000 |
| 2025-11-01 | 3425000 | 57.5 | 5600000 |
| 2025-12-01 | 1475000 | -56.9 | 7075000 |
| 2026-01-01 | 6250000 | 323.7 | 6250000 |
| 2026-02-01 | 5950000 | -4.8 | 12200000 |
| 2026-03-01 | 3050000 | -48.7 | 15250000 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
