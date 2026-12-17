# Mua lại trong 30 ngày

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
- Với mỗi khách có ít nhất một đơn delivered: ngày đơn đầu tiên, và họ có **đơn delivered khác trong 30 ngày sau đó** không (order_date − ngày đầu từ 1 đến 30; đơn thứ hai cùng ngày không tính).
- Theo thành phố: `first_buyers` (số khách), `repeaters` (số khách mua lại), `repeat_rate` = repeaters / first_buyers × 100, làm tròn 1 chữ số.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `city` | thành phố |
| 2 | `first_buyers` | số khách có đơn delivered |
| 3 | `repeaters` | mua lại trong 30 ngày |
| 4 | `repeat_rate` | % mua lại, 1 chữ số |

**Sắp xếp:** Theo `city` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (4/4 dòng)

| city | first_buyers | repeaters | repeat_rate |
|---|---|---|---|
| Da Nang | 3 | 2 | 66.7 |
| Ha Noi | 1 | 1 | 100 |
| Hai Phong | 1 | 1 | 100 |
| Ho Chi Minh City | 2 | 0 | 0 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
