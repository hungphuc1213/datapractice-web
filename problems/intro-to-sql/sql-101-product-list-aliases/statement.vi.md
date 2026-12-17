# Danh sách sản phẩm với alias cột dễ đọc

> Chủ đề: **SQL cơ bản: SELECT & lọc dữ liệu** · Độ khó: **dễ** · Dialect: **PostgreSQL**

## Bối cảnh

Bạn là Data Analyst tại **PawPantry**, một cửa hàng đồ thú cưng trực tuyến. Bảng `products` là danh mục sản phẩm do nhóm merchandising quản lý. Nhóm marketing muốn một danh sách đơn giản gồm mọi sản phẩm, với tên cột dễ đọc khi dán vào bảng tính.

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

- Trả về **mọi** sản phẩm trong danh mục (không lọc).
- Chỉ chọn bốn cột dưới đây và đổi tên bằng `AS` đúng như ghi ở phần Kết quả.
- Giữ nguyên giá trị (không làm tròn, không thay thế gì).

## Kết quả

Tên cột chính xác, theo đúng thứ tự:

| # | Cột | Mô tả |
|---|---|---|
| 1 | `product_id` | Mã sản phẩm (giữ tên gốc) |
| 2 | `item_name` | `product_name` |
| 3 | `unit_price_usd` | `price` |
| 4 | `pack_weight_g` | `weight_g` |

**Sắp xếp:** Không bắt buộc (các dòng có thể theo thứ tự bất kỳ).

## Kết quả ví dụ trên dữ liệu mẫu (21/21 dòng)

| product_id | item_name | unit_price_usd | pack_weight_g |
|---|---|---|---|
| 1 | Cat Tree Tower | 89.99 | 12500 |
| 2 | Catnip Mice Trio | 6.49 | 60 |
| 3 | Dog Dental Chews | 12.99 | 340 |
| 4 | CAT WATER FOUNTAIN | 34.50 | 1800 |
| 5 | cat grooming glove | 9.99 | 120 |
| 6 | Parakeet Seed Mix | 7.25 | 1000 |
| 7 | Aquarium Gravel Blend | 15.00 | 5000 |
| 8 | Hamster Hideaway Hut | 18.75 | 450 |
| 9 | Kitty Cat Scratcher | 21.00 | 900 |
| 10 | Catalina Ceramic Bowl | 24.00 | 700 |
| 11 | Cat Litter Starter Bundle | 42.00 | 9000 |
| 12 | Dog Rope Tug | 8.99 | 250 |
| 13 | Goldfish Flakes | 4.50 | 50 |
| 14 | Canary Swing Perch | 11.20 | 150 |
| 15 | Rabbit Hay Bales | 13.40 | 2000 |
| 16 | Dog Orthopedic Bed | 129.00 | 4200 |
| 17 | Puppy Training Treats | 9.99 | 200 |
| 18 | Betta Leaf Hammock | 5.75 | 30 |
| 19 | Dog Salmon Jerky | 14.25 | 300 |
| 20 | Dog Cooling Mat | 39.00 | 1500 |
| 21 | Dog Paw Balm | 11.50 | 60 |

## Ghi chú

- `AS` đặt tên mới cho cột trong kết quả; nó không thay đổi bảng.
- Chỉ cho phép câu lệnh `SELECT` / `WITH` (một câu lệnh).
- Câu truy vấn của bạn được chấm trên Test case 1-3 (dữ liệu công khai, hiện kèm expected output sau khi nộp) và một bài kiểm tra ẩn với dữ liệu mới, giữ kín; không gán cứng giá trị.
