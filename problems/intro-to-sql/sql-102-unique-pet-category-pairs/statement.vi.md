# Các cặp loại thú cưng × danh mục không trùng lặp

> Chủ đề: **SQL cơ bản: SELECT & lọc dữ liệu** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **PawPantry**, một cửa hàng đồ thú cưng trực tuyến. Bảng `products` là danh mục sản phẩm do nhóm merchandising quản lý. Nhóm website đang thiết kế lại menu điều hướng. Với menu *Hàng mới về*, họ cần mọi tổ hợp loại thú cưng và nhóm sản phẩm có trong các sản phẩm mới ra mắt, mỗi tổ hợp chỉ một lần.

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

- Chỉ xét sản phẩm có `launch_year` **từ 2022 trở đi** (tính cả 2022).
- Trả về mỗi tổ hợp (`pet_type`, `category`) **một lần**, kể cả khi nhiều sản phẩm cùng tổ hợp.

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `pet_type` | Loại thú cưng |
| 2 | `category` | Nhóm sản phẩm |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (9/9 dòng)

| pet_type | category |
|---|---|
| Cat | Health |
| Small Pet | Food |
| Dog | Treats |
| Cat | Toys |
| Dog | Habitat |
| Fish | Habitat |
| Dog | Accessories |
| Cat | Habitat |
| Fish | Food |

## Ghi chú

- `SELECT DISTINCT a, b` loại các **dòng** trùng, tức các tổ hợp `a` và `b` trùng nhau.
- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
