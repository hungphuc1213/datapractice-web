# Báo cáo kênh theo tháng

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

- Chỉ đơn **completed**.
- Theo tháng (`month_start` = ngày đầu tháng của `order_date`, DATE) và `channel`: `orders` (số đơn hoàn thành), `revenue` (doanh thu dòng hàng, làm tròn 0), `aov` = revenue / orders (giá trị trung bình **mỗi đơn**, không phải mỗi dòng), làm tròn 0.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `month_start` | ngày đầu tháng |
| 2 | `channel` | store / online |
| 3 | `orders` | số đơn hoàn thành |
| 4 | `revenue` | doanh thu, 0 chữ số |
| 5 | `aov` | doanh thu mỗi đơn, 0 chữ số |

**Sắp xếp:** Theo `month_start`, rồi `channel` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (6/6 dòng)

| month_start | channel | orders | revenue | aov |
|---|---|---|---|---|
| 2026-01-01 | online | 2 | 1174100 | 587050 |
| 2026-01-01 | store | 3 | 2163700 | 721233 |
| 2026-02-01 | online | 1 | 559000 | 559000 |
| 2026-02-01 | store | 1 | 514600 | 514600 |
| 2026-03-01 | online | 1 | 384750 | 384750 |
| 2026-03-01 | store | 6 | 1309400 | 218233 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
