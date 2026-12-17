# Sản phẩm mới thiếu rating hoặc tồn kho

> Chủ đề: **SQL cơ bản: SELECT & lọc dữ liệu** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **PawPantry**, một cửa hàng đồ thú cưng trực tuyến. Bảng `products` là danh mục sản phẩm do nhóm merchandising quản lý. Nhóm chất lượng dữ liệu đang dọn các sản phẩm mới thêm vào danh mục. Họ muốn các sản phẩm ra mắt sau năm 2020 đang thiếu điểm đánh giá hoặc số tồn kho.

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

- Chỉ sản phẩm có `launch_year` **sau 2020** (**không** tính chính năm 2020).
- Trả về sản phẩm nếu `rating` là NULL, **hoặc** `stock_qty` là NULL, hoặc cả hai.
- `stock_qty` bằng `0` là giá trị thật (hết hàng), không phải bị thiếu.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `product_id` | Mã sản phẩm |
| 2 | `product_name` | Tên sản phẩm |
| 3 | `launch_year` | Năm ra mắt |
| 4 | `rating` | Điểm đánh giá (có thể NULL) |
| 5 | `stock_qty` | Tồn kho (có thể NULL) |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (5/5 dòng)

| product_id | product_name | launch_year | rating | stock_qty |
|---|---|---|---|---|
| 3 | Dog Dental Chews | 2022 | 4.4 | NULL |
| 4 | CAT WATER FOUNTAIN | 2023 | NULL | 22 |
| 8 | Hamster Hideaway Hut | 2021 | 4.7 | NULL |
| 13 | Goldfish Flakes | 2022 | NULL | NULL |
| 20 | Dog Cooling Mat | 2021 | NULL | 12 |

## Ghi chú

- Dùng `IS NULL`; `= NULL` không bao giờ đúng.
- `AND` được tính trước `OR`. Dùng dấu ngoặc khi kết hợp chúng.
- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
