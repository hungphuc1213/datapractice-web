# Hai thành phố dẫn đầu mỗi quý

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

- Doanh thu = đơn delivered; thành phố là thành phố của khách.
- Theo quý (`quarter_start` = `DATE_TRUNC('quarter', order_date)::date`), xếp hạng các thành phố theo doanh thu bằng **DENSE_RANK** (cao nhất = 1) và giữ hạng 1 và 2 (đồng hạng có thể trả về nhiều hơn hai thành phố).

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `quarter_start` | ngày đầu quý |
| 2 | `city` | thành phố |
| 3 | `revenue` | doanh thu |
| 4 | `city_rank` | DENSE_RANK trong quý |

**Sắp xếp:** Theo `quarter_start`, `city_rank`, rồi `city`.

## Kết quả mẫu trên dữ liệu ví dụ (4/4 dòng)

| quarter_start | city | revenue | city_rank |
|---|---|---|---|
| 2025-10-01 | Ho Chi Minh City | 3650000 | 1 |
| 2025-10-01 | Ha Noi | 3425000 | 2 |
| 2026-01-01 | Da Nang | 9775000 | 1 |
| 2026-01-01 | Ho Chi Minh City | 2550000 | 2 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
