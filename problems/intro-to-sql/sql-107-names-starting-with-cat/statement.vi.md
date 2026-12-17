# Tên sản phẩm bắt đầu bằng từ "Cat"

> Chủ đề: **SQL cơ bản: SELECT & lọc dữ liệu** · Độ khó: **trung bình** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **PawPantry**, một cửa hàng đồ thú cưng trực tuyến. Bảng `products` là danh mục sản phẩm do nhóm merchandising quản lý. Nhóm tìm kiếm đang làm trang *Mua theo thú cưng*. Với trang cho mèo, họ muốn mọi sản phẩm có tên bắt đầu bằng **từ** "Cat", nhưng chỉ sản phẩm lẻ, không lấy combo.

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

- Tên bắt đầu bằng từ `Cat` theo sau là một **dấu cách**, với **chữ hoa thường bất kỳ** (`Cat Bed`, `CAT BED`, `cat bed` đều khớp).
- Tên mà `Cat` chỉ là phần đầu của một từ dài hơn thì **không** khớp (ví dụ `Catnip Mice`, `Catalina Bowl`, `Cats Cradle Toy`, `Cat-Proof Guard`).
- Tên chỉ chứa "cat" ở phía sau (ví dụ `Kitty Cat Scratcher`) thì **không** khớp.
- Loại các combo: tên chứa từ `bundle` ở bất kỳ đâu, với **chữ hoa thường bất kỳ** (`Bundle`, `bundle`, `BUNDLE`).

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `product_id` | Mã sản phẩm |
| 2 | `product_name` | Tên đúng như đã lưu |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (3/3 dòng)

| product_id | product_name |
|---|---|
| 1 | Cat Tree Tower |
| 4 | CAT WATER FOUNTAIN |
| 5 | cat grooming glove |

## Ghi chú

- `LIKE` phân biệt chữ hoa thường: muốn so không phân biệt, hãy đưa cột về chữ thường bằng `LOWER(...)` trước. `%` khớp với chuỗi ký tự bất kỳ (kể cả rỗng).
- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
