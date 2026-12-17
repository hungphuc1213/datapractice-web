# Bảng KPI hằng tháng

> Khóa: **Intermediate SQL** · Chủ đề: **Case study: business review e-commerce** · Độ khó: **khó** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại NovaMart, một sàn thương mại điện tử giả lập. Mỗi tháng bạn chuẩn bị bản business review cho ban lãnh đạo từ hai bảng `customers` và `orders`. Trang đầu của bản review là bảng KPI mỗi tháng một dòng.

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

- `orders`: mọi đơn đặt trong tháng (mọi trạng thái); `delivered`: số đơn delivered; `revenue`: amount của đơn delivered.
- `aov` = revenue / delivered, làm tròn 0. `buyers`: số khách khác nhau có đơn delivered trong tháng.
- `new_signups`: số khách có `signup_date` thuộc tháng đó (0 nếu không có).
- `revenue_mom_pct`: % thay đổi doanh thu so với tháng trước, làm tròn 1 chữ số (NULL ở tháng đầu).
- Các tháng = những tháng có ít nhất một đơn.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `month_start` | ngày đầu tháng |
| 2 | `orders` | mọi đơn |
| 3 | `delivered` | đơn delivered |
| 4 | `revenue` | doanh thu |
| 5 | `aov` | revenue / delivered, 0 chữ số |
| 6 | `buyers` | số người mua |
| 7 | `new_signups` | số đăng ký mới trong tháng |
| 8 | `revenue_mom_pct` | % so với tháng trước, 1 chữ số |

**Sắp xếp:** Theo `month_start` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (6/6 dòng)

| month_start | orders | delivered | revenue | aov | buyers | new_signups | revenue_mom_pct |
|---|---|---|---|---|---|---|---|
| 2025-10-01 | 5 | 1 | 2175000 | 2175000 | 1 | 2 | NULL |
| 2025-11-01 | 4 | 2 | 3425000 | 1712500 | 1 | 0 | 57.5 |
| 2025-12-01 | 2 | 1 | 1475000 | 1475000 | 1 | 0 | -56.9 |
| 2026-01-01 | 6 | 5 | 6250000 | 1250000 | 4 | 3 | 323.7 |
| 2026-02-01 | 5 | 4 | 5950000 | 1487500 | 2 | 0 | -4.8 |
| 2026-03-01 | 5 | 3 | 3050000 | 1016667 | 2 | 0 | -48.7 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
