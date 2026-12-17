# Tổng hợp bán hàng theo thành phố

> Khóa: **SQL Fundamentals** · Chủ đề: **Case study: báo cáo bán hàng** · Độ khó: **khó** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại GreenMart, một chuỗi siêu thị giả lập. Báo cáo bán hàng hằng quý được dựng từ bốn bảng: khách hàng, sản phẩm, đơn hàng và các dòng hàng của từng đơn. Báo cáo kết thúc bằng một dòng tổng hợp cho mỗi thành phố.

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

- Một dòng cho **mọi** thành phố có khách hàng, kể cả thành phố chưa ai có đơn hoàn thành.
- `customers`: số khách sống ở thành phố; `buyers`: số khách có ít nhất một đơn hoàn thành.
- `buyer_rate` = buyers / customers × 100, làm tròn 1 chữ số.
- `revenue`: doanh thu các đơn hoàn thành của khách thuộc thành phố, làm tròn 0; bằng **0** với thành phố không có người mua.

## Kết quả

Đúng tên cột, theo thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `city` | thành phố |
| 2 | `customers` | số khách |
| 3 | `buyers` | số khách có đơn hoàn thành |
| 4 | `buyer_rate` | tỉ lệ khách có mua, 1 chữ số |
| 5 | `revenue` | doanh thu, 0 chữ số |

**Sắp xếp:** Theo `revenue` giảm dần, rồi `city` tăng dần.

## Kết quả mẫu trên dữ liệu ví dụ (5/5 dòng)

| city | customers | buyers | buyer_rate | revenue |
|---|---|---|---|---|
| Ha Noi | 2 | 2 | 100 | 2685200 |
| Ho Chi Minh City | 2 | 1 | 50 | 1625000 |
| Da Nang | 4 | 4 | 100 | 1516450 |
| Can Tho | 2 | 1 | 50 | 25000 |
| Quy Nhon | 2 | 0 | 0 | 0 |

## Lưu ý

- Chỉ được dùng câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Query được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm kết quả mong đợi sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không chép cứng giá trị.
