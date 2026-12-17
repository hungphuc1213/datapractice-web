# Kích thước giỏ hàng theo thành phố

> Khóa: **SQL Fundamentals** · Chủ đề: **Case study: báo cáo bán hàng** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại GreenMart, một chuỗi siêu thị giả lập. Báo cáo bán hàng hằng quý được dựng từ bốn bảng: khách hàng, sản phẩm, đơn hàng và các dòng hàng của từng đơn.

## Dữ liệu

**`customers`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `customer_id` | INTEGER | mã khách hàng |
| `full_name` | TEXT | tên khách hàng (hai khách có thể trùng tên) |
| `city` | TEXT | thành phố |
| `segment` | TEXT | 'Consumer' hoặc 'Business' |

**`products`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `product_id` | INTEGER | mã sản phẩm |
| `product_name` | TEXT | tên sản phẩm |
| `category` | TEXT | danh mục |
| `unit_price` | INTEGER | giá niêm yết mỗi đơn vị (VND) |

**`orders`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `order_id` | INTEGER | mã đơn |
| `customer_id` | INTEGER | khách đặt đơn |
| `order_date` | DATE | ngày đặt |
| `channel` | TEXT | 'store' hoặc 'online' |
| `status` | TEXT | 'completed' hoặc 'cancelled' |

**`order_items`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `order_id` | INTEGER | đơn hàng |
| `product_id` | INTEGER | sản phẩm |
| `quantity` | INTEGER | số lượng mua |
| `discount_pct` | INTEGER | giảm giá trên dòng này, tính bằng % (0-30) |

## Yêu cầu

- Chỉ đơn **completed**. Thành phố là thành phố của khách.
- Theo thành phố: `orders` (số đơn hoàn thành), `avg_units` = tổng số đơn vị / số đơn, `avg_lines` = số dòng hàng / số đơn, cả hai làm tròn 2 chữ số.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `city` | thành phố của khách |
| 2 | `orders` | số đơn hoàn thành |
| 3 | `avg_units` | số đơn vị mỗi đơn, 2 chữ số |
| 4 | `avg_lines` | số dòng hàng mỗi đơn, 2 chữ số |

**Sắp xếp:** Theo `city` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (4/4 dòng)

| city | orders | avg_units | avg_lines |
|---|---|---|---|
| Can Tho | 2 | 8.5 | 3.5 |
| Da Nang | 4 | 4.25 | 2 |
| Ha Noi | 2 | 12.5 | 3.5 |
| Ho Chi Minh City | 6 | 6.33 | 2.17 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
