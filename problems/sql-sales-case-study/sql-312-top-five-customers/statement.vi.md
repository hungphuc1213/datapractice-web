# Năm khách hàng chi tiêu nhiều nhất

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

- Doanh thu như báo cáo danh mục: dòng hàng của đơn **completed**, quantity × unit_price × (100 − discount_pct) / 100.
- Theo **khách hàng** (hai khách có thể trùng tên: GROUP BY `customer_id`): `orders` = số đơn hoàn thành, `revenue` làm tròn 0 chữ số.
- Trả về 5 khách có doanh thu cao nhất; nếu bằng doanh thu thì `customer_id` nhỏ hơn đứng trước.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `customer_id` | mã khách |
| 2 | `full_name` | tên khách |
| 3 | `orders` | số đơn hoàn thành (không trùng) |
| 4 | `revenue` | doanh thu, 0 chữ số |

**Sắp xếp:** Theo `revenue` giảm dần, rồi `customer_id` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (5/5 dòng)

| customer_id | full_name | orders | revenue |
|---|---|---|---|
| 5 | Le Chi | 5 | 2299600 |
| 8 | Dang Khanh | 2 | 1302000 |
| 9 | Tran Binh | 1 | 688200 |
| 7 | Do Minh | 1 | 514600 |
| 10 | Tran Binh | 2 | 483950 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
