# Sản phẩm đủ điều kiện lên bản tin khuyến mãi

> Chủ đề: **SQL cơ bản: SELECT & lọc dữ liệu** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **PawPantry**, một cửa hàng đồ thú cưng trực tuyến. Bảng `products` là danh mục sản phẩm do nhóm merchandising quản lý. Bản tin tuần tới nhắm đến người nuôi mèo, chim và thú nhỏ. Các sản phẩm đang xả hàng hoặc dành riêng cho giảm giá nhân viên không được quảng bá.

## Dữ liệu

**`products`**

| Cột | Kiểu | Mô tả |
|---|---|---|
| `product_id` | INTEGER | Mã sản phẩm (khóa chính, duy nhất) |
| `product_name` | TEXT | Tên sản phẩm như trên cửa hàng (chữ hoa thường khác nhau, ví dụ `Cat ...`, `CAT ...`, `cat ...`) |
| `brand` | TEXT | Tên thương hiệu (không bao giờ NULL) |
| `pet_type` | TEXT | Thú cưng mục tiêu: `'Dog'`, `'Cat'`, `'Bird'`, `'Fish'` hoặc `'Small Pet'` (không bao giờ NULL) |
| `category` | TEXT | Nhóm sản phẩm, ví dụ `'Food'`, `'Toys'`, `'Habitat'` (không bao giờ NULL) |
| `price` | NUMERIC(8,2) | Giá bán (USD) |
| `weight_g` | INTEGER | Khối lượng vận chuyển (gram) |
| `rating` | NUMERIC(2,1) | Điểm đánh giá trung bình của khách từ 1.0 đến 5.0, NULL khi sản phẩm chưa có đánh giá |
| `stock_qty` | INTEGER | Số lượng trong kho, NULL khi thiếu lần kiểm kho gần nhất (0 nghĩa là hết hàng) |
| `launch_year` | INTEGER | Năm sản phẩm được đưa vào danh mục |
| `origin_city` | TEXT | Thành phố sản xuất, có thể NULL (không rõ) |
| `discount_code` | TEXT | Mã giảm giá đang áp dụng, ví dụ `'CLEAR90'`, `'STAFF50'`, `'SPRING10'`, hoặc NULL (không giảm giá) |

## Yêu cầu

- `pet_type` là một trong `'Cat'`, `'Bird'`, `'Small Pet'`.
- `discount_code` **không phải** `'CLEAR90'` (xả hàng) và **không phải** `'STAFF50'` (chỉ dành cho nhân viên).
- Sản phẩm **không có** mã giảm giá (`discount_code` là NULL) **đủ điều kiện** và phải được trả về.
- Các mã khác như `'SPRING10'` hay `'WELCOME5'` đều được.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `product_id` | Mã sản phẩm |
| 2 | `product_name` | Tên sản phẩm |
| 3 | `pet_type` | Loại thú cưng |
| 4 | `discount_code` | Mã giảm giá (có thể NULL) |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (7/7 dòng)

| product_id | product_name | pet_type | discount_code |
|---|---|---|---|
| 1 | Cat Tree Tower | Cat | SPRING10 |
| 2 | Catnip Mice Trio | Cat | NULL |
| 6 | Parakeet Seed Mix | Bird | NULL |
| 8 | Hamster Hideaway Hut | Small Pet | NULL |
| 9 | Kitty Cat Scratcher | Cat | WELCOME5 |
| 11 | Cat Litter Starter Bundle | Cat | NULL |
| 15 | Rabbit Hay Bales | Small Pet | NULL |

## Ghi chú

- `x NOT IN ('A', 'B')` là **NULL** (không phải true) khi `x` là NULL, nên các dòng đó bị lọc mất nếu bạn không xử lý NULL rõ ràng.
- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
