# Top 5 sản phẩm cho chó có rating cao nhất (2019-2023)

> Chủ đề: **SQL cơ bản: SELECT & lọc dữ liệu** · Độ khó: **khó** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **PawPantry**, một cửa hàng đồ thú cưng trực tuyến. Bảng `products` là danh mục sản phẩm do nhóm merchandising quản lý. Cho banner *Khách hàng yêu thích* trên trang dành cho chó, nhóm trang chủ cần năm sản phẩm cho chó được đánh giá cao nhất, ra mắt từ 2019 đến 2023.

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

- Chỉ sản phẩm có `pet_type = 'Dog'`.
- `launch_year` **từ 2019 đến 2023, tính cả hai năm**.
- Sản phẩm chưa có đánh giá (`rating` là NULL) không xếp hạng được và phải bị loại.
- Xếp hạng theo `rating` từ cao xuống thấp. **Phân định khi bằng nhau**: nếu hai sản phẩm cùng `rating`, sản phẩm **rẻ hơn** (`price` nhỏ hơn) đứng trước; nếu cùng cả giá, `product_id` nhỏ hơn đứng trước.
- Chỉ trả về **5** sản phẩm đầu của bảng xếp hạng (ít hơn nếu không đủ sản phẩm thỏa điều kiện).

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `product_id` | Mã sản phẩm |
| 2 | `product_name` | Tên sản phẩm |
| 3 | `launch_year` | Năm ra mắt |
| 4 | `rating` | Điểm đánh giá |
| 5 | `price` | Giá (USD) |

**Sắp xếp:** `rating` DESC, rồi `price` ASC, rồi `product_id` ASC. **Thứ tự dòng có được chấm.**

## Kết quả ví dụ trên dữ liệu mẫu (5/5 dòng)

| product_id | product_name | launch_year | rating | price |
|---|---|---|---|---|
| 12 | Dog Rope Tug | 2019 | 4.6 | 8.99 |
| 17 | Puppy Training Treats | 2020 | 4.6 | 9.99 |
| 19 | Dog Salmon Jerky | 2023 | 4.6 | 14.25 |
| 21 | Dog Paw Balm | 2021 | 4.4 | 11.50 |
| 3 | Dog Dental Chews | 2022 | 4.4 | 12.99 |

## Ghi chú

- `ORDER BY rating DESC` đặt NULL lên **đầu** trong PostgreSQL, nên chúng sẽ chiếm chỗ trong top 5 nếu bạn không loại bỏ.
- Dùng `LIMIT 5` sau `ORDER BY`.
- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
