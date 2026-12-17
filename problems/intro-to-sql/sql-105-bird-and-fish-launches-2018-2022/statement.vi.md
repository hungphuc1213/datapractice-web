# Sản phẩm cho chim và cá ra mắt giai đoạn 2018-2022

> Chủ đề: **SQL cơ bản: SELECT & lọc dữ liệu** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **PawPantry**, một cửa hàng đồ thú cưng trực tuyến. Bảng `products` là danh mục sản phẩm do nhóm merchandising quản lý. Quản lý ngành hàng chim và cá đang xem lại sự phát triển của dòng sản phẩm. Cô ấy cần các sản phẩm cho chim và cá ra mắt trong khoảng năm năm.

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

- `pet_type` là `'Bird'` **hoặc** `'Fish'`.
- `launch_year` **từ 2018 đến 2022, tính cả hai năm**.
- Mọi sản phẩm được trả về phải thỏa cả hai điều kiện.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `product_id` | Mã sản phẩm |
| 2 | `product_name` | Tên sản phẩm |
| 3 | `pet_type` | Loại thú cưng |
| 4 | `launch_year` | Năm ra mắt |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (3/3 dòng)

| product_id | product_name | pet_type | launch_year |
|---|---|---|---|
| 6 | Parakeet Seed Mix | Bird | 2018 |
| 13 | Goldfish Flakes | Fish | 2022 |
| 18 | Betta Leaf Hammock | Fish | 2021 |

## Ghi chú

- `BETWEEN a AND b` tính cả hai đầu.
- `AND` được tính trước `OR`. Dùng dấu ngoặc khi kết hợp chúng.
- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
