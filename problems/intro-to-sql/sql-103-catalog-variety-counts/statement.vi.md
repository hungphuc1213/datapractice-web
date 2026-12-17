# Quy mô danh mục: đếm dòng và đếm giá trị khác nhau

> Chủ đề: **SQL cơ bản: SELECT & lọc dữ liệu** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **PawPantry**, một cửa hàng đồ thú cưng trực tuyến. Bảng `products` là danh mục sản phẩm do nhóm merchandising quản lý. Cho bản cập nhật nhà đầu tư hằng quý, CEO muốn bốn con số nhanh cho thấy danh mục đa dạng đến đâu.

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

- Trả về **một dòng** gồm bốn phép đếm trên toàn bảng `products`.
- `total_products`: số sản phẩm (số dòng).
- `brand_count`: số thương hiệu **khác nhau**.
- `origin_city_count`: số thành phố sản xuất đã biết **khác nhau** (NULL không phải thành phố).
- `rated_products`: số sản phẩm có đánh giá (`rating` khác NULL).
- Giá trị được so sánh đúng như đã lưu (không cần cắt khoảng trắng hay đổi chữ hoa thường).

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `total_products` | Số sản phẩm |
| 2 | `brand_count` | Số thương hiệu khác nhau |
| 3 | `origin_city_count` | Số thành phố sản xuất khác nhau (khác NULL) |
| 4 | `rated_products` | Số sản phẩm có đánh giá |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (1/1 dòng)

| total_products | brand_count | origin_city_count | rated_products |
|---|---|---|---|
| 21 | 7 | 7 | 18 |

## Ghi chú

- `COUNT(*)` đếm số dòng, `COUNT(col)` đếm giá trị khác NULL, `COUNT(DISTINCT col)` đếm các giá trị khác NULL khác nhau.
- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
