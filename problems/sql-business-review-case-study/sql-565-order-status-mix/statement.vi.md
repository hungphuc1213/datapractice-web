# Cơ cấu trạng thái đơn theo thành phố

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

- Mọi đơn. Theo thành phố, cộng thêm một dòng tổng `'All cities'` (`ROLLUP`):
- `orders`; `delivered_pct`, `cancelled_pct`, `returned_pct` = số đơn của trạng thái đó / số đơn × 100, làm tròn 1 chữ số;
- `lost_revenue` = amount của đơn cancelled + returned (0 nếu không có).

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `city` | thành phố hoặc 'All cities' |
| 2 | `orders` | số đơn |
| 3 | `delivered_pct` | % delivered |
| 4 | `cancelled_pct` | % cancelled |
| 5 | `returned_pct` | % returned |
| 6 | `lost_revenue` | amount của đơn hủy và trả |

**Sắp xếp:** Các thành phố A→Z, dòng `'All cities'` ở cuối.

## Kết quả mẫu trên dữ liệu ví dụ (5/5 dòng)

| city | orders | delivered_pct | cancelled_pct | returned_pct | lost_revenue |
|---|---|---|---|---|---|
| Da Nang | 11 | 63.6 | 18.2 | 18.2 | 6700000 |
| Ha Noi | 6 | 50 | 33.3 | 16.7 | 4050000 |
| Hai Phong | 4 | 50 | 25 | 25 | 4000000 |
| Ho Chi Minh City | 6 | 66.7 | 33.3 | 0 | 850000 |
| All cities | 27 | 59.3 | 25.9 | 14.8 | 15600000 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
