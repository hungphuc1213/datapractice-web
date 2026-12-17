# Doanh thu theo danh mục

> Khóa: **SQL Fundamentals** · Chủ đề: **Case study: báo cáo bán hàng** · Độ khó: **dễ** · Dialect: **PostgreSQL**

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

- Chỉ tính các dòng hàng của đơn **completed**.
- Doanh thu một dòng = quantity × unit_price × (100 − discount_pct) / 100.
- Theo danh mục: `units` (tổng quantity), `revenue` (tổng doanh thu dòng, làm tròn 0 chữ số).
- Danh mục không có doanh số hoàn thành thì không hiện.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `category` | danh mục |
| 2 | `units` | số đơn vị bán |
| 3 | `revenue` | doanh thu sau giảm giá, 0 chữ số |

**Sắp xếp:** Theo `revenue` giảm dần, rồi `category` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (3/3 dòng)

| category | units | revenue |
|---|---|---|
| Pantry | 43 | 3668450 |
| Dairy | 33 | 1742100 |
| Produce | 21 | 695000 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
