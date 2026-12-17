# Khách hàng chưa mua

> Khóa: **SQL Fundamentals** · Chủ đề: **Case study: báo cáo bán hàng** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại GreenMart, một chuỗi siêu thị giả lập. Báo cáo bán hàng hằng quý được dựng từ bốn bảng: khách hàng, sản phẩm, đơn hàng và các dòng hàng của từng đơn. Marketing muốn kéo lại các khách chưa có đơn hoàn thành nào trong quý.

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

- Liệt kê khách **không có đơn hoàn thành nào** (chưa đặt đơn, hoặc chỉ có đơn bị hủy).
- `cancelled_orders`: số đơn bị hủy của khách đó (0 nếu không có).

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `customer_id` | mã khách |
| 2 | `full_name` | tên khách |
| 3 | `city` | thành phố |
| 4 | `cancelled_orders` | số đơn bị hủy |

**Sắp xếp:** Theo `customer_id` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (4/4 dòng)

| customer_id | full_name | city | cancelled_orders |
|---|---|---|---|
| 1 | Vo Ha | Can Tho | 0 |
| 2 | Do Minh | Ho Chi Minh City | 0 |
| 11 | Le Chi | Quy Nhon | 1 |
| 12 | Hoang Giang | Quy Nhon | 0 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
